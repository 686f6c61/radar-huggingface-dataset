# karwin7664/VX-P6-Uncensored-T5-Q5K-Q51

## Resumen

VX-P6-Uncensored-T5-Q5K-Q51 es una cuantización GGUF de clase Q5 (5,72 bits por peso en la parte no PLE) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario karwin7664 dentro de su ecosistema de motores de inferencia Xceed (CUDAXceed, VoltaXceed, TuringXceed, etc.) y está pensado para ejecutarse en GPUs NVIDIA de distintos niveles de arquitectura, con especial atención a Volta (V100).

El modelo es un MoE de 176.943.899.520 parámetros totales según los metadatos del Hub, con pesos organizados en shards GPU (90,76 GB) más una parte PLE residente en RAM cuantizada en IQ4_NL (28,80 GB), para un total de 119,56 GB. Incorpora un borrador especulativo de una capa (`mtp.vxd`, 1,89 GB) que acelera la decodificación y destaca por una ventana de contexto larga verificada hasta 32K tokens en prefill.

Su relevancia actual radica en que permite desplegar un MoE de gran tamaño con cuantización estándar GGUF (compatible con llama.cpp) en configuraciones de 96–128 GB de VRAM, con tasas de decodificación de hasta 151,89 tok/s en 6× V100-16GB, y en que ofrece una variante "uncensored" para casos donde se requiere menor rechazo de peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, tipo `qwen4exp`; incluye borrador especulativo `mtp.vxd` de 1 capa |
| Parametros totales | 176.943.899.520 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; se reportan benchmarks de prefill a 4K, 16K y 32K tokens |
| Tipos de cuantizacion | Q5_K (gate/up), Q5_1 (down), IQ4_NL para PLE; 5,72 bpw en pesos no PLE; 2D F32 promovidos a BF16 |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (license_name: qwen-community-1.0, license: other) |
| Formato de pesos | GGUF (shards `-00001-of-00006.gguf`) más archivo `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo transformer con arquitectura experimental `qwen4exp`. Esta ficha corresponde a una cuantización, no a un entrenamiento desde cero: los pesos se cuantizaron recientemente con tipos GGUF estándar (Q5_K para gate y up, Q5_1 para down) y una calibración de imatrix "Uncensored" de 300.000 tokens. La capa PLE (parte del modelo) se mantiene en RAM cuantizada en IQ4_NL (28,80 GB), lo que reduce la presión sobre la VRAM.

Se incluye un borrador especulativo universal (`mtp.vxd`, huella 5a393b88a1ee86be) para decodificación especulativa. No se dispone de información sobre la composición del dataset de entrenamiento original, el número de tokens de preentrenamiento ni si hubo etapas de RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag `conversational`).
- Razonamiento y generación multi-turno, apoyado en la ventana de contexto larga (prefill verificado hasta 32K tokens).
- Decodificación especulativa mediante `mtp.vxd` para acelerar la generación.
- Soporte multilingüe limitado a inglés, coreano y chino.
- Variante sin censura: el modelo base es la versión `Uncensored` de Qwen3.8-Flash-Next, orientada a reducir rechazos.
- Compatibilidad con endpoints y despliegue en motores de inferencia con API (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling o razonamiento agéntico en la información disponible.

## Casos de uso

- Atención al cliente en inglés, coreano o chino: el modelo puede gestionar conversaciones multi-turno con prompts largos gracias al prefill verificado a 32K tokens, con un rendimiento de 1.185,5 tok/s en prefill sobre 6× V100-16GB.
- Generación de texto de gran calidad en entornos con GPUs de 96 GB (por ejemplo, 6× V100-16GB o 4× 32 GB): la cuantización Q5_K mantiene calidad cercana a Q5 completa con el 99,1 % de los pesos residentes en VRAM.
- Evaluación de modelos MoE de gran escala en investigación: permite reproducir experimentos con pesos GGUF estándar y un borrador especulativo, sin depender de formatos propietarios.
- Despliegue en clústeres con V100 o generaciones posteriores (Turing, Ampere, Ada, Blackwell) a través de los motores Xceed: el ecosistema soporta desde `sm_61` hasta `sm_121a`, lo que facilita reutilizar hardware antiguo.
- Servicio de API de generación de texto: el tag `endpoints_compatible` y el binario `vx serve` permiten exponer el modelo en un endpoint HTTP (por ejemplo, `--host 0.0.0.0 --port 8080`).
- Aplicaciones que requieren menor censura de contenido: al derivar de la versión Uncensored, es adecuado para prototipos de escritura creativa o investigación en los que los filtros del modelo base resultarían restrictivos.
- Benchmarking de decodificación especulativa: el archivo `mtp.vxd` incluido permite comparar rendimiento con y sin borrador especulativo sobre el mismo checkpoint.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son medidas de decodificación y prefill sobre V100-SXM2-16GB a 1.053 MHz, con un prompt de 12 entradas y 512 tokens, KV en f16 y relax 0.30:

| Hardware y modo | Residencia en VRAM | Decodificación (con `mtp.vxd`) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 6× V100-16GB (96 GB, 2 PIX x8 + 4 NV2, PP-6) | 99,1 % | 151,89 tok/s (2,32×) | 481,4 / 986,3 / 1.185,5 tok/s (27,7 s) |
| 4× V100-16GB NVLink (64 GB, PP-4 con offload a RAM) | ~66 % | 65,50 tok/s | 380,0 / 719,9 / 829,6 tok/s (39,5 s) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 119,56 GB (90,76 GB de shards GPU + 28,80 GB de PLE en RAM con IQ4_NL). Con 6× V100-16GB (96 GB) se alcanza el 99,1 % de residencia en VRAM; con 4× V100-16GB (64 GB) se requiere offload parcial a RAM (~66 % de residencia en VRAM).
- GPUs recomendadas: 6× V100-16GB con NVLink (2 PIX x8 + 4 NV2) o 4× GPU de 32 GB (128 GB totales). El ecosistema Xceed cubre desde `sm_61` hasta `sm_121a`, incluyendo Volta, Turing, Ampere, Ada y Blackwell.
- GPUs de consumo: no cabe en GPUs de consumo individuales (RTX 4090 con 24 GB o similares) en cuantización Q5; el propio autor recomienda configuraciones de 96–128 GB. Para 48 GB existe la variante `VX-P6-NL3-XXS` (2,96 bpw) del mismo autor.
- Opciones de despliegue: VoltaXceed (`vx chat`, `vx serve`), llama.cpp estándar y los forks de arquitectura Xceed (TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed).
- Latencia y throughput: 151,89 tok/s de decodificación y hasta 1.185,5 tok/s de prefill a 32K en 6× V100-16GB; 65,50 tok/s de decodificación y 829,6 tok/s de prefill a 32K en 4× V100-16GB con offload a RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño en disco | Notas |
|---|---|---|---|---|---|
| VX-P6-Uncensored-T5-Q5K-Q51 | 176.943.899.520 totales | Prefill verificado hasta 32K | qwen-community-1.0 | 121,5 GB | Q5_K/Q5_1, 5,72 bpw no PLE, con `mtp.vxd` |
| VX-P6-Uncensored-NL3-XXS (mismo autor) | no disponible | no disponible | no disponible | 46,5 GB GPU + 28,8 GB PLE | 2,96 bpw, 187–272 tok/s en 3×/4× |
| VX-P6-Uncensored-NL3-CNY256 (mismo autor) | no disponible | no disponible | no disponible | 55,5 GB GPU + 28,8 GB PLE | 3,55 bpw, 295–318 tok/s |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | Referencia original; esta ficha es su cuantización |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Base inmediata de la cuantización (versión Uncensored) |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~177 mil millones de parámetros) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos y alucinaciones: no se documentan análisis de sesgo ni tasas de alucinación; la versión "Uncensored" puede producir contenido sensible en producción y requiere moderación en aplicaciones públicas.
- Idiomas: solo inglés, coreano y chino; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: qwen-community-1.0; es necesario revisar el archivo LICENSE del repositorio para conocer los términos de uso comercial antes de desplegar en producción.
- Cuantización: 5,72 bpw (Q5_K/Q5_1) introduce degradación de calidad respecto a los pesos originales; la parte PLE en IQ4_NL (28,80 GB) reside en RAM y puede afectar a la latencia si la memoria no es rápida.
- Hardware: no cabe en GPUs de consumo; requiere 96–128 GB de VRAM o configuraciones multi-GPU con NVLink, lo cual limita su despliegue a servidores o estaciones de trabajo.
- Compatibilidad: los benchmarks se han medido en VoltaXceed con V100; el rendimiento en otros motores (llama.cpp estándar) puede variar.
- No se dispone de información sobre el dataset de entrenamiento, el número de parámetros activos, la longitud máxima de contexto oficial ni los resultados de benchmarks académicos.
- El nombre "Uncensored" no implica que el modelo sea seguro para todos los públicos; se recomienda supervisión y filtros adicionales en producción.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Variante 48 GB: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Variante 48 GB Uncensored: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante 64 GB Flagship: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Variante 64 GB Uncensored: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
