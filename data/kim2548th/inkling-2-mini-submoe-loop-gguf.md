# kim2548TH/Inkling-2-Mini-SubMoE-Loop-GGUF

## Resumen

SubMoE-Inkling v2 es una colección de cuantizaciones GGUF derivadas del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura MoE (Mixture of Experts) y bucle iterativo (looped-transformer) de aproximadamente 26.070 millones de parámetros totales. El autor, kim2548TH, aplica técnicas de poda de expertos (expert pruning), destilación del router (router KD) y un mecanismo de memoria condicional externa denominado Engram para comprimir el modelo en archivos de 7,16 a 7,98 GB, aptos para GPUs de 4 a 8 GB de VRAM.

La propuesta principal es ejecutar un modelo MoE de 26B parámetros en hardware de consumo mediante cuantización agresiva combinada con poda selectiva de expertos y una memoria RAM externa (Engram) de 2,17 GB que aporta conocimiento específico en tailandés. El modelo está orientado a agentes, tool calling y generación de código, con soporte nativo para inglés y tailandés.

La relevancia actual radica en que demuestra que es posible mantener métricas cercanas a modelos de 20 GB (como Qwen4-35B-A3B Q4_K_S, con 91,87% Macro5) en un archivo de menos de 8 GB usando llama.cpp estándar, lo que habilita despliegues en portátiles y GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle iterativo (looped-transformer), router con destilación (router KD), memoria condicional Engram |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 126.976 tokens (64K y 124K documentados con configuraciones específicas; 16K por defecto en ejemplos) |
| Tipos de cuantizacion | GGUF con cuantización de caché KV q4_0; variantes Lite, UltraLite, Flagship y K108 con distintos niveles de poda de expertos |
| Idiomas soportados | inglés (en), tailandés (th), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y conserva su arquitectura MoE con un núcleo en bucle (looped-transformer), donde ciertas capas se ejecutan de forma iterativa para aumentar la profundidad efectiva sin incrementar el número de parámetros. Sobre esa base, el autor aplica poda de expertos con ratios documentados del -18,75% (variante Lite) y -25% (variante UltraLite), junto con destilación del router en 16 pasos (Router KD) para preservar el enrutamiento tras la poda.

La innovación técnica principal es el mecanismo Engram: una memoria externa de 2,17 GB en RAM, con tokenizador cruzado (cross-tokenizer) y formato Qwen4-FP8, que se activa mediante una puerta condicional (`--engram-gate-threshold 0.25`) y añade solo 10-13 MiB de VRAM. Según la model card, esta memoria aporta +6,0 puntos porcentuales en ThaiExam y eleva Thai Agent al 98,0%. El modelo se ejecuta con llama.cpp estándar (build b13385 o superior) para todos los GGUF; el soporte de Engram requiere un parche mínimo o un binario precompilado con Vulkan.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y tailandés.
- Razonamiento con presupuesto configurable (`--reasoning-budget 768` y formato deepseek).
- Tool calling y function calling, evaluado con BFCL (89,00 en v1).
- Soporte para agentes y razonamiento multi-paso (Thai Agent 96,00 en v1, 98,00 con Engram v2).
- Generación de código, evaluado con HumanEval (96,34 en v1).
- Matemáticas, evaluado con GSM8K (96,50 en v1; 97,50 en v2-K108).
- Seguimiento de instrucciones (IFEval 81,52 en v1; 80,59 en v2-Lite).
- Memoria condicional externa (Engram) para conocimiento específico en tailandés.
- Compatible con endpoints y con `--jinja` para plantillas de chat.

## Casos de uso

- Asistente de agentes en portátiles con GPU de 4-8 GB: el modelo cabe en 7,16-7,98 GB y soporta tool calling, por lo que puede gestionar flujos de agente multi-paso en un RTX 3050 Ti con 16K de contexto a ~30 t/s.
- Atención al cliente en tailandés e inglés: el Engram v2 aporta +6,0 pp en ThaiExam y 98,0% en Thai Agent, adecuado para despliegues en mercados del sudeste asiático con presupuesto de hardware limitado.
- Generación de código en pipelines de CI/CD: con HumanEval de 96,34 y soporte de tool calling, puede integrarse como asistente de revisión o generación de parches en entornos con llama-server.
- Razonamiento matemático en entornos educativos: GSM8K de 96,50-97,50 permite resolver problemas de nivel escolar en hardware de consumo.
- Despliegue en servidores con 64K-124K de contexto: las variantes Lite y UltraLite permiten 64K al 100% en 8 GB de VRAM (UltraLite) o 64K con capas externas en CPU (Flagship), útil para análisis de documentos largos.
- Prototipado de investigación en MoE y poda de expertos: el repositorio incluye resultados auditados y resultados negativos, útil para estudiar el efecto de la poda y la destilación del router.
- Ejecución local con Ollama o LM Studio: todos los GGUF son compatibles con llama.cpp estándar, lo que simplifica la distribución a usuarios finales.

## Benchmarks y rendimiento

Evaluación sobre 1.505 ítems deterministas oficiales (Exp 72 = 1.255 + SCB 10X ThaiExam = 250):

| Modelo | Tamano | Thai250 | BFCL (300) | IFEval (541) | HE / + (164) | GSM8K (200) | ThAg (50) | Macro3 | Macro5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Q4_K_S | 20,92 GB | 80,00 | 89,33 | 79,48 | 97,56 / 91,46 | 97,00 | 96,00 | 94,30 | 91,87 |
| Inkling-2-Mini UD-Q2_K_XL | 9,14 GB | — | 81,67 | 85,21 | 92,68 / 88,41 | 97,50 | 98,00 | 90,78 | 91,01 |
| SubMoE-Inkling-v1.gguf (OFF) | 7,98 GB | 73,20 | 89,00 | 81,52 | 96,34 / 87,80 | 96,50 | 96,00 | 93,78 | 91,87 |
| v1 + v1-memory (legacy) | 7,98+2,17 GB | 68,00 | 89,67 | 79,48 | 93,29 / 87,20 | 95,50 | 92,00 | 91,65 | 89,xx |

Datos adicionales de la model card para variantes v2: Lite-K104 obtiene 89,49% en Full 1.255, IFEval 80,59% y GSM8K 97,0%; K108 obtiene GSM8K 97,50%, ThaiExam 73,6% y th_16k 3,573 con Engram. La variante UltraLite-K96 reporta +54% de velocidad de decodificación (74,6 t/s).

## Requisitos de hardware

- VRAM estimada: 6.941 MiB (UltraLite-K96) a 7.724 MiB (Flagship v1) a 4K de contexto; 7.413 MiB para Lite-K104.
- GPU recomendadas: RTX 3050 Ti (4 GB, con caché MoE en CPU y Engram), GPUs de 8 GB (RTX 3060/4060, RTX 3070), y GPUs profesionales A100/H100 para despliegues con contexto extendido.
- Cabe en GPU de consumo: sí, desde 4 GB con configuraciones de caché MoE en CPU (`-cmoe`, `--moe-cache-cpu-share 0.90`); 8 GB permite 32K al 100% en Lite y 64K al 100% en UltraLite.
- Opciones de despliegue: llama.cpp (b13385+), llama-server, Ollama, LM Studio, submoe-serve (wrapper del autor); soporte de Engram requiere parche o binario Vulkan precompilado.
- Latencia y throughput: ~30,5-31,4 t/s en RTX 3050 Ti con 16K; 74,6 t/s en UltraLite-K96 (contexto no especificado); +35% más rápido en 64K para Lite frente a Flagship.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Macro5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubMoE-Inkling v1/v2 (GGUF) | 26,07B totales (activos no disponibles) | hasta 126.976 | 91,87 (v1) | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B Q4_K_S | 35B (A3B, MoE) | no disponible | 91,87 | no disponible | GGUF 20,92 GB |
| Inkling-2-Mini UD-Q2_K_XL | no disponible | no disponible | 91,01 | Apache-2.0 (base) | GGUF 9,14 GB |

El modelo iguala a Qwen4-35B-A3B en Macro5 (91,87) con un archivo 2,6 veces menor, aunque queda por debajo en Thai250 (73,20 frente a 80,00) y ligeramente por encima en BFCL y HumanEval. Frente a su propio modelo base cuantizado (Inkling-2-Mini UD-Q2_K_XL), SubMoE-Inkling v1 mejora BFCL, HumanEval y Macro5, pero empeora IFEval y GSM8K.

## Limitaciones y advertencias

- El rendimiento en tailandés sin Engram cae notablemente (Thai250 73,20 en v1 frente a 80,00 de Qwen4), y la memoria Engram legacy reduce algunas métricas (Macro5 89,xx frente a 91,87 sin memoria).
- Los parámetros activos no están documentados, lo que dificulta estimar el coste computacional real por token.
- La poda de expertos (-18,75% en Lite, -25% en UltraLite) implica pérdida de capacidad; Lite baja a 89,49% en Full 1.255 frente a 91,87% de Flagship.
- El soporte de Engram no es estándar: requiere un parche sobre llama.cpp b13385 o un binario precompilado, lo que añade fricción en producción.
- El contexto de 64K-124K exige configuraciones específicas de caché MoE y puede degradar el throughput.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo está orientado a agentes y tool calling, donde los errores de enrutamiento pueden propagarse.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales no están detallados en la información proporcionada.
- Solo se documentan inglés y tailandés; el resto de idiomas multilingües no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/kim2548TH/Inkling-2-Mini-SubMoE-Loop-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Explorador interactivo: https://kim2548th.github.io/submoe-explorer/?f=ink
- Paper v2 (PDF): https://github.com/KIM2548TH/submoe-splice/blob/main/models/inkling-2-mini/paper/submoe_loop_engram.pdf
- Resultados auditados: https://github.com/KIM2548TH/submoe-splice/blob/main/models/inkling-2-mini/results/README.md
- Repositorio submoe-splice: https://github.com/KIM2548TH/submoe-splice
- Parche llama.cpp Engram: https://github.com/KIM2548TH/submoe-splice/tree/main/models/inkling-2-mini/llama_cpp_engram
- Releases (binario Vulkan): https://github.com/KIM2548TH/submoe-splice/releases
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
