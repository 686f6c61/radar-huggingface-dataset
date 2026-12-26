# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw es una cuantización GGUF nativa en formato FITQ-128 a 2,8 bits por peso del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos con 40 capas, dimensión oculta de 2048 y un total de 256 expertos enrutados de los que se activan 8 más 1 experto compartido, con 56.376.690.560 parámetros en los pesos completos. El resultado completo del repositorio ocupa 26,7 GB.

La cuantización emplea la receta sin calibración (sin imatrix) FITQ-128 con `FITQ_T2P5` en `gate`/`up`, `FITQ_T3` en `down`, proyecciones densas en `Q8_0` y routers en `BF16`. Incorpora una adaptación LoRA para coreano (`m=0,15`) en las proyecciones densas `Q8_0`, que según el autor reduce la probabilidad de fuga de tokens extranjeros en un factor de 87,7 (de 1,9206 % a 0,0219 %). También incluye el borrador MTP oficial de Qwen del 7 de diciembre de 2026 (`blk.40`, con expertos en `IQ4_NL` y proyecciones densas `Q8_0`) para decodificación especulativa sin GPU adicional.

Su relevancia radica en que hace ejecutable un MoE de 35B/3B activos en un único Tesla V100 de 32 GB (o dos V100 de 16 GB), hardware que no ofrece soporte oficial en las pilas de inferencia estándar actuales. Para ello se apoya en el motor VoltaXceed, que implementa los tipos de tensor GGUF nativos `FITQ_T2..FITQ_T5` (identificadores 58..63) específicos de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp`), 40 capas, H = 2048, 256 expertos enrutados, 8 activos + 1 compartido, d.ff = 512 |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | No disponible (en el nombre del modelo figuran ~3B, no confirmado en la información) |
| Longitud de contexto | No disponible en la informacion proporcionada (el nombre del ticket se refiere a la cuantizacion) |
| Tipos de cuantizacion | FITQ-128: `FITQ_T2P5` (gate/up), `FITQ_T3` (down), `Q8_0` en proyecciones densas con LoRA coreana, `IQ4_NL` en el borrador MTP, routers en `BF16`; densidad global 2,8 bpw |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF con tipos nativos FITQ (`FITQ_T2..FITQ_T5`, IDs 58..63) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de mezcla de expertos con 40 capas y dimensión oculta de 2048. Cada capa MoE dispone de 256 expertos enrutados con dimensión feed-forward de 512, de los que se activan 8 por token más 1 experto compartido. La cuantización no entrena el modelo desde cero: convierte los pesos del modelo base a un formato GGUF propio compatible con el motor VoltaXceed.

La receta FITQ-128 es sin calibración (cero imatrix): cinco tipos de tensor FITQ definidos por el autor dentro de un rango de identificadores GGUF no estándar (58..63), con `FITQ_T2P5` para `gate`/`up` y `FITQ_T3` para `down`. Las proyecciones densas emplean `Q8_0` con una LoRA coreana de factor 0,15 destinada a mitigar fugas de tokens ajenos al coreano, idéntica a la usada en la variante `Q8_0` del autor. Incluye el borrador MTP oficial de Qwen del 7 de diciembre de 2026 (capa `blk.40`, proyecciones densas `Q8_0`, expertos `IQ4_NL`) que permite decodificación especulativa dentro del mismo GGUF, sin cargar un modelo drafter independiente. Opcionalmente puede combinarse con el drafter auxiliar `Qwen4-35B-A3B-KO-DMTP-v3` (770 MiB, con tomas `attn_mix` en las capas L20/24/28/32/36) en una segunda V100.

No se dispone de datos sobre composición del conjunto de entrenamiento del modelo base, uso de RLHF/DPO ni número de tokens de entrenamiento en la información proporcionada.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino (pipeline `text-generation`, tarea `conversational`).
- Cuantización optimizada numéricamente para coreano: la LoRA sobre proyecciones densas reduce la fuga de tokens extranjeros de 1,9206 % a 0,0219 % según el autor; con `--lang-guard auto` de VoltaXceed se alcanza 0/15 fugas en el conjunto de evaluación `komix15`, manteniendo intactos los prompts en chino y japonés y las peticiones estructuradas JSON/GBNF.
- Decodificación especulativa integrada mediante el borrador MTP oficial (capa `blk.40`) con vocabulario de borrador de 64K que preserva Hangul.
- Compatibilidad con peticiones estructuradas (JSON/GBNF) según el autor.
- Soporte de drafter auxiliar externo (`Qwen4-35B-A3B-KO-DMTP-v3`) para aceleración en una segunda GPU.
- Tool calling, uso de agentes y razonamiento multi-paso: no se documentan en la información disponible.
- Multimodalidad (visión, audio): no disponible.

## Casos de uso

- Inferencia de un MoE grande en GPUs antiguas: el formato FITQ-128 y el motor VoltaXceed permiten ejecutar un modelo MoE de 56,4B parámetros en una V100 de 32 GB (`15,15 GB` de núcleo en GPU + `11,52 GB` de fragmento PLE en RAM del host), lo que hace viable centros de cálculo con hardware Volta sin reemplazo.
- Despliegue multilingüe coreano-inglés-chino: la LoRA coreana y el vocabulario de borrador orientado a Hangul favorecen aplicaciones con predominio de coreano y mezcla de inglés.
- Aplicaciones conversacionales de bajo coste energético: al concentrar la cuantización a 2,8 bpw se reduce el ancho de banda de memoria en la inferencia, relevante en entornos con GPUs de 16-32 GB.
- Generación estructurada con salidas JSON/GBNF: el autor indica que las peticiones estructuradas pasan intactas incluso con el guardián de idioma activo, útil para integraciones con APIs y pipelines de datos.
- Aceleración mediante decodificación especulativa con el MTP integrado: para aplicaciones sensibles a la latencia en un solo V100, sin coste de memoria adicional de GPU.
- Servicio con dos expertos de inferencia en paralelo: la configuración recomendada de 2× V100-16 GB permite repartir el modelo (con 32 GB totales y 0 misses) para atender peticiones concurrentes.
- Investigación y evaluación de cuantizaciones FITQ/GGUF: el modelo y su verificación de KL (`KL_mean = 0,28141`, IC 95 % [0,2438, 0,3269] sobre 4.946 posiciones) sirven como referencia para estudiar cuantizaciones sin imatrix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio (profesor forzado) frente a KO-Q8_0 | 0,28141 (IC 95 % [0,2438, 0,3269]) |
| KL mediana | 0,08513 |
| KL percentil 95 | 1,16722 |
| Coincidencia argmax | 81,58 % (4.035/4.946) |
| Conjunto de evaluación | N = 27 prompts `bench12 + komix15`, n_pos = 4.946, bootstrap por clúster de prompts con 10.000 remuestreos |
| SQNR de routers BF16 | 13,05 / 15,88 dB |
| Fuga de tokens extranjeros (sin guardián) | 1,9206 % → 0,0219 % (×87,7) |
| Fugas CJK con `--lang-guard auto` en `komix15` | 0/15 |
| Mejora frente a la variedad compacta de 32 GB | KL medio reducido ×1,83 (texto del autor, parcialmente truncado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: configuración recomendada de 32 GB totales (1× V100-32GB o 2× V100-16GB), con 0 faltas; el núcleo en GPU ocupa 15,15 GB y el fragmento PLE en `IQ4_NL` (11,52 GB) reside en RAM del host.
- RAM del sistema: al menos 16 GB para alojar el fragmento PLE.
- GPU recomendadas: Tesla V100 (Volta, `sm_70`, soporte principal en VoltaXceed); también Titan V. Los forks compatibles de CUDAXceed cubren Ampere (`sm_80/86`: A100, RTX 30), Turing (`sm_75`: T4, RTX 20), Ada Lovelace (`sm_89`: RTX 40, L40S) y Blackwell (`sm_100a/120a/121a`: B200, RTX 50), aunque el autor marca Volta como objetivo primario.
- GPU de consumo: sí, con modelo compatible listado, por ejemplo RTX 20/30/40, siempre que quepa el núcleo de 15,15 GB más el fragmento PLE en RAM.
- Opciones de despliegue: VoltaXceed (PR #7 / PR #8+) o el hub unificado CUDAXceed y sus forks por arquitectura. No es compatible con llama.cpp estándar debido a los tipos de tensor FITQ (IDs 58..63); el autor remite a `VX-Qwen4-35B-A3B-KO-Q8_0` para una variante compatible con llama.cpp.
- Latencia y throughput: no se proporcionan cifras concretas en la información disponible, salvo las menciones cualitativas a la decodificación especulativa MTP y al drafter auxiliar DMTP-v3 en una segunda V100.
- Herramientas asociadas: `fitq-Volta` (cuantizador y verificador FITQ 1.0 / FITQ-128 trellis).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Liquido de cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | 56,38B totales | No disponible | 2,8 bpw, FITQ-128 | GGUF nativo (IDs 58..63) | apache-2.0 | Hugging Face, 1.496 descargas |
| VX-Qwen4-35B-A3B-KO-Q8_0 (mismo autor) | 56,38B totales (base) | No disponible | 8 bits (`Q8_0`) | GGUF estándar | apache-2.0 (presumible) | Hugging Face; compatible con llama.cpp |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB | N/A | `IQ4_NL` / mixto | GGUF | no disponible | Hugging Face; drafter para decodificación especulativa |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales | No disponible | pesos originales | safetensors (presumible) | no disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento entre estas variantes más allá de los valores de KL y fuga de tokens reportados por el autor frente a `KO-Q8_0`.

## Limitaciones y advertencias

- Tiros de tensor no estándar: usa `FITQ_T2..FITQ_T5` (IDs 58..63), por lo que no funciona en llama.cpp estándar ni en la mayoría de servidores (vLLM, TGI, Ollama) sin los forks de CUDAXceed/VoltaXceed. Esto lo hace inadecuado para pilas de inferencia convencionales.
- Cuantización agresiva a 2,8 bpw: aunque se reporta una KL media de 0,28141 frente a `KO-Q8_0`, la mediana y el percentil 95 (0,085 y 1,167) indican colas de degradación; conviene validar en el dominio de uso.
- Sesgos y alucinación: no hay información sobre sesgos; como todo modelo de lenguaje, existe riesgo de alucinación, y la cuantización puede agravarlo en colas largas.
- Idiomas: la adaptación específica es para coreano; no hay garantía para otros idiomas. La licencia Apache 2.0 permite uso comercial, pero el uso en producción depende de la disponibilidad de los motores no estándar.
- Calidad dependiente del motor y de la configuración: las ganancias de la LoRA coreana se miden con `--lang-guard auto` de VoltaXceed; otros motores pueden no reproducir el comportamiento.
- Decodificación especulativa: el MTP integrado y el drafter auxiliar añaden dependencias de versión (MTP oficial del 7 de diciembre de 2026) que pueden cambiar.
- Sin benchmarks estándar publicados: MMLU, HumanEval y GSM8K no están disponibles en la información proporcionada, lo que limita la evaluación comparativa.
- Datos del autor: las cifras de SQNR, KL y fugas de tokens proceden de la model card del propio autor, sin revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
