# karwin7664/Qwen4-35B-A3B-KO-DMTP-v3

## Resumen

Qwen4-35B-A3B-KO-DMTP-v3 es un drafter especulativo bilingüe coreano-inglés desarrollado por karwin7664 para el modelo base Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje completo: su función es acelerar la decodificación de Qwen4-35B-A3B mediante decodificación especulativa paralela DMTP (Diffusion-MTP), prediciendo hasta siete tokens futuros (T2..T7) a partir de la condición T1 generada por el cabezal MTP embebido del modelo objetivo.

El drafter tiene cinco capas, dimensión oculta H=2048, interfaz 6144 y 16 cabezales de atención, con pesos totales de unos 403,5 millones de parámetros en safetensors y un repositorio de 0,8 GB. Se apoya en los taps de atención `attn_mix` de las capas 20, 24, 28, 32 y 36 de Qwen4 y está diseñado específicamente para ejecutarse junto al motor VoltaXceed sobre GPUs NVIDIA Volta (V100).

Su relevancia radica en que reduce la latencia de generación de un modelo MoE de 35B en hardware V100 sin mecanismos de tensor cores modernas, y en que publica telemetría de entrenamiento y un vocabulario de borrador de 64K orientado a hangul. La versión v3 ha sido sustituida por la v4 del mismo autor, re-destilada sobre los GGUF `FITQ-5.1bpw` y el MTP oficial del 7 de diciembre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 5 capas con `tap_mode = attn_mix` y conditioning T1 |
| Parámetros totales | 403.551.488 (según metadatos del Hub) |
| Parámetros activos | No disponible (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | No disponible (ventana deslizante de 2048 en el drafter; bloque de borrador de 8 tokens) |
| Tipos de cuantización | No disponible en la model card de este repositorio (se mencionan GGUF `KO-FITQ-*` y `KO-Q8_0` del ecosistema relacionado) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (0,8 GB en el repositorio) |
| Modelo base | Qwen/Qwen4-35B-A3B (`qwen4exp`) |
| Dimensión oculta | 2048 |
| Dimensión intermedia | 6144 |
| Cabezales de atención | 16 |
| Ventana deslizante | 2048 |
| Tamaño de bloque de borrador | 8 |
| Capas objetivo (taps) | 20, 24, 28, 32, 36 |
| Vocabulario de borrador | 64K (`qwen4_ko_vocab64k_ids.txt`) |

## Arquitectura y entrenamiento

El drafter es una red de cinco capas con atención bidireccional sobre un bloque de hasta ocho posiciones, que recibe como condición la representación T1. En tiempo de ejecución, VoltaXceed ejecuta el cabezal MTP embebido de una capa del modelo objetivo (`--drafter @embedded`) para predecir T1 y transmitir de forma asíncrona su estado oculto post-norm (`h_MTP`) a una V100 auxiliar mediante P2P (`VX_DMTP_P2P`). El drafter fusiona `[T1_embedding, h_MTP]` en el módulo `mtp_prefix_conditioner` y genera T2..T7 en una única pasada paralela. Después aplica un `CandidateSelector` en dos etapas (248K a top-16) para filtrar los candidatos.

Los taps de atención `attn_mix` se detectan automáticamente (H=2048) tanto en las ventanas de decodificación como en el prefill por bloques con tensor cores S4 (`VX_DFLASH2_S4_PREFILL=1`). El repositorio incluye telemetría completa de entrenamiento (`metrics_dmtp.json`), pero la model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO en el entrenamiento del drafter. El autor documenta una re-destilación para la versión v4 sobre los GGUF `FITQ-5.1bpw` con el MTP oficial `e45bb95`.

## Capacidades

- Predicción especulativa paralela de continuaciones de tokens (T2..T7) condicionada por la representación T1 del cabezal MTP embebido de Qwen4-35B-A3B.
- Decodificación especulativa en modo estricto (`--no-relax`) y en modo relajado (`--relax 0.30`).
- Integración nativa con el ecosistema CUDAXceed/VoltaXceed sobre GPUs `sm_70` (V100, Titan V).
- Vocabulario de borrador de 64K con cobertura completa de hangul y cobertura de inglés, código y matemáticas.
- Compatibilidad con concurrencia por lotes GPU: `dmtp_batch_min_cap = 3`, entrada hasta N=4 peticiones concurrentes con R=16.
- Ejecución en prefill por bloques S4 con tensor cores y ventanas de decodificación de longitud variable.
- No es un modelo de chat ni un modelo generativo independiente: no genera texto por sí solo fuera del pipeline de decodificación especulativa.

## Casos de uso

- Aceleración de la inferencia de Qwen4-35B-A3B en flotas de V100: el drafter se ejecuta en una V100 auxiliar y genera hasta siete tokens por pasada del modelo objetivo, reduciendo la latencia por token en despliegues con hardware Volta.
- Servidores de inferencia multi-tenant con concurrencia limitada: con `dmtp_batch_min_cap = 3` y entrada por lotes hasta N=4, el pipeline puede atender varias peticiones simultáneas y amortizar el coste del drafter entre las mismas.
- Procesamiento de texto en coreano: el vocabulario de borrador de 64K está construido para hangul, lo que hace que las continuaciones en coreano tengan alta tasa de aceptación y menor sobrecarga de lecturas redundantes del modelo objetivo.
- Pipelinas de generación de código y matemáticas en inglés: el vocabulario incluye cobertura explícita de código y matemáticas, adecuada para autocompletado asistido en entornos de desarrollo.
- Servicios de chat y atención al cliente en coreano e inglés: el drafter funciona en decodificación autoregresiva sobre el modelo objetivo, por lo que cualquier aplicación conversacional multiuso puede beneficiarse sin cambios en la lógica de la aplicación.
- Evaluación y benchmarking de decodificación especulativa: el repositorio incluye métricas de aceptación y la model card publica tablas comparativas con y sin MTP, útiles para calibrar presupuestos de latencia y throughput en producción.
- Entrenamiento de nuevos drafters: el vocabulario, los taps `attn_mix` y la telemetría (`metrics_dmtp.json`) sirven como material de referencia para re-destilaciones sobre otras cuantizaciones del modelo objetivo, como la propia v4 del autor.

## Benchmarks y rendimiento

La model card anuncia una tabla titulada "Verified Pure Stock 877.5 MHz V100 Benchmarks (`4× V100-16GB NVLink + 1× Aux V100`, `0` Misses)" con columnas para "No-MTP (`S1`)", "@embedded Strict", "`4+1 DMTP-v3` Strict (`--no-relax`)" y "`4+1 DMTP-v3` Relax (`--relax 0.30`)". Los datos numéricos de esas columnas no aparecen en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el drafter: 0,8 GB de pesos en safetensors (menos de 1 GB), más buffers de activación y gráficos CUDA; el consumo completo depende del modelo objetivo Qwen4-35B-A3B.
- Configuración documentada: 4× V100-16GB NVLink para el modelo objetivo más 1× V100 auxiliar de 16 GB para el drafter, con comunicación P2P (`VX_DMTP_P2P`).
- GPUs soportadas por el ecosistema CUDAXceed: `sm_70` (Volta, destino primario de este drafter), además de `sm_75` (Turing), `sm_80/86` (Ampere), `sm_89` (Ada), `sm_90a` (Hopper) y `sm_100a/103a/120a/121a` (Blackwell).
- No cabe ejecutar el pipeline completo en una GPU de consumidor única: el modelo objetivo de 35B requiere memoria y ancho de banda superiores a los de tarjetas como RTX 4090 en configuración individual.
- Opciones de despliegue: motor VoltaXceed (fork de CUDAXceed) con las opciones `--drafter @embedded`, `--no-relax` y `--relax 0.30`; prefill S4 con `VX_DFLASH2_S4_PREFILL=1`; buckets de grafo CUDA calibrados para Qwen4 con costes de 6,65 / 7,55 / 10,20 / 13,90 ms.
- Latencia y throughput: la documentación menciona `dmtp_min_t1_p = 0.45`, `dmtp_batch_min_cap = 3` y entrada por lotes hasta N=4 con R=16; los valores concretos de tok/s de la tabla de benchmarks no están disponibles en la información proporcionada. La versión v4 se anuncia con `+13,27 tok/s` en Relax `chain7c0.5`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v3 | Drafter especulativo DMTP de 5 capas | 403,5 M | No disponible | Apache 2.0 | Hugging Face (ID del autor) |
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter especulativo DMTP re-destilado | No disponible | No disponible | No disponible | Hugging Face (ID del autor) |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE (no drafter) | 35B totales (A3B activos) | No disponible | Apache 2.0 (según metadatos del base_model) | Hugging Face |
| Drafters MTP nativos (`--drafter @embedded`) | Cabezal MTP embebido de una capa | No disponible | No disponible | Apache 2.0 (viene con el modelo objetivo) | Incluido en Qwen4-35B-A3B |

No hay datos de comparación con drafters de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: no genera texto por sí solo ni puede usarse fuera de un pipeline de decodificación especulativa con Qwen4-35B-A3B y VoltaXceed.
- Requiere hardware específico: la ejecución verificada usa 4× V100-16GB NVLink más 1× V100 auxiliar con `sm_70`; en otras arquitecturas el soporte depende de los forks de CUDAXceed (TuringXceed, AmpereXceed, etc.).
- Idiomas limitados a coreano e inglés: no se documenta soporte para otros idiomas.
- Ventana deslizante de 2048 en el drafter y bloque de borrador de 8 tokens: la longitud efectiva de la especulación está acotada aunque el modelo objetivo pueda manejar contextos mayores.
- El repositorio está en proceso de sustitución: la v4 reemplaza a la v3 para los GGUF parcheados del 8 de diciembre y el MTP oficial `e45bb95`; usar la v3 con esas versiones puede degradar la tasa de aceptación.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre la calidad y las salidas del drafter recae en quien despliega, no en el autor.
- Riesgo de alucinación: al ser un drafter, la alucinación efectiva depende del modelo objetivo; una tasa de aceptación baja solo aumenta el coste, pero una aceptación errónea puede propagar tokens incorrectos dentro de una secuencia especulada.
- El repositorio no documenta el dataset de entrenamiento ni los filtros aplicados, por lo que no se pueden auditar sesgos conocidos.
- La model card no incluye resultados numéricos completos de los benchmarks anunciados; la tabla aparece truncada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Versión posterior (v4): https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador interactivo de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X del proyecto: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
