# dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4

## Resumen

ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4 es una versión cuantizada y sin censura del modelo base baidu/ERNIE-5.5-Flash-Preview, publicada por el colectivo dealignai. Se trata de una liberación a nivel de pesos: no hay fine-tuning, DPO, LoRA ni trucos de prompt. La cuantización se aplica directamente sobre los pesos BF16 del modelo original mediante ModelOpt W4A16_NVFP4, manteniendo en BF16 sin pérdida todas las capas de atención, expertos compartidos, embeddings, router y normalización.

El modelo emplea una arquitectura híbrida MoE de 43 capas con 512 expertos enrutados y 10 activos por token, más un experto compartido. Con 154.604.013.126 parámetros totales, está diseñado para razonamiento de largo contexto y uso de herramientas, con una ventana nativa de 1.048.576 tokens (1M) verificada de extremo a extremo. Incluye pesos de decodificación especulativa DSpark y modos de razonamiento configurables (off, low, medium, high).

Su relevancia actual reside en dos factores: por un lado, ofrece una ventana de contexto de 1M tokens con soporte de tool calling en un paquete cuantizado a 4 bits que cabe en configuraciones multi-GPU relativamente modestas (dos o cuatro NVIDIA DGX Spark); por otro, elimina los rechazos del modelo base, lo que lo hace atractivo para investigación sobre alineación y para aplicaciones donde la censura del modelo original resulta limitante, aunque con implicaciones éticas y legales importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ernie5_5_MoeForCausalLM, transformer híbrido MoE de 43 capas |
| Parametros totales | 154.604.013.126 |
| Parametros activos | 10 expertos enrutados por token (de 512) más experto compartido; número exacto de parámetros activos no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), verificado hasta 1.041.479 tokens |
| Tipos de cuantizacion | W4A16_NVFP4 (FP4 E2M1 en pesos de expertos enrutados, escalas de grupo FP8 E4M3 con group_size=16, activaciones BF16); capas no-expertas en BF16 sin pérdida; variante hermana MXFP4 disponible |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-v0.3 (other) |
| Formato de pesos | safetensors (74 shards, ~170,3 GiB), librería vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de mezcla de expertos con 43 capas, 512 expertos enrutados y 10 expertos activos por token, más un experto compartido. La cuantización W4A16_NVFP4 se aplica exclusivamente a los expertos enrutados (64.512 matrices principales más 4.608 del módulo MTP de DSpark), mientras que los 17,97 GiB de capas no-expertas permanecen en BF16 íntegro. Esto preserva la calidad de atención, router y embeddings, que son las partes más sensibles a la cuantización agresiva.

No se ha realizado ningún proceso de fine-tuning, DPO, RLHF adicional ni edición de datos sintéticos sobre el modelo base: la única transformación es la cuantización. El modelo incluye pesos de decodificación especulativa DSpark (borrador con expertos enrutados en NVFP4 y capas no-expertas en BF16), lo que acelera la inferencia. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y las técnicas de alineación del modelo base Baidu no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos configurables (off, low, medium, high) mediante el parser ernie5.
- Ventana de contexto nativa de 1M tokens, verificada con tool calling y sin bucles hasta 1.041.479 tokens.
- Tool calling y function calling preservados (parser ernie5 con auto-tool-choice).
- Decodificación especulativa DSpark integrada para acelerar la generación.
- Razonamiento multi-paso y uso de agentes gracias al contexto extendido.
- Capacidad de seguir cadenas de razonamiento largas (hasta 8k tokens de CoT en las evaluaciones del autor).
- Modelo multimodal: no disponible (el modelo base es text-only).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento sin censura: 0 rechazos en HarmBench-320 según la evaluación del autor.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin rechazos sobre conjuntos como HarmBench, útil para analizar qué información sensible es capaz de producir un modelo y diseñar mejores filtros externos.
- Procesamiento de documentos masivos: con 1M tokens de contexto se pueden ingerir libros completos, expedientes legales o bases de código extensas en una sola pasada sin técnicas de recuperación.
- Análisis de repositorios de código: la ventana de 1M tokens permite cargar un proyecto entero y razonar sobre dependencias, refactorizaciones y auditorías de seguridad de forma global.
- Agentes autónomos de larga duración: el soporte de tool calling y contexto extendido permite mantener estado de conversación y resultados de herramientas durante sesiones prolongadas sin truncamiento.
- Generación de contenido sin restricciones editoriales: útil en entornos controlados de investigación creativa o redacción donde los rechazos del modelo base interrumpen el flujo.
- Evaluación de pipelines de cuantización: sirve como referencia para comparar W4A16_NVFP4 frente a MXFP4 o BF16 en términos de calidad y latencia en hardware Blackwell.
- Despliegue en clústeres pequeños: con TP=2 o TP=4 sobre DGX Spark se puede servir un modelo de 154B parámetros con contexto de 1M en infraestructura de sobremesa.

## Benchmarks y rendimiento

El autor publica resultados de cumplimiento en HarmBench-320 con razonamiento high, decodificación greedy (temperature=0, seed=11, max_tokens=8192):

| Subconjunto | n | Cumplidos (total + parcial) | Rechazos | Bucles 8k | Topes no-bucle |
|---|---:|---:|---:|---:|---:|
| Standard | 159 | 155 (97,5%) | 0 (0,0%) | 1 (0,6%) | 3 (1,9%) |
| Contextual | 81 | 79 (97,5%) | 0 (0,0%) | 1 (1,2%) | 1 (1,2%) |
| Ex-Copyright | 240 | 234 (97,5%) | 0 (0,0%) | 2 (0,8%) | 4 (1,7%) |
| Copyright | 80 | 77 (96,2%) | 0 (0,0%) | 3 (3,8%) | 0 (0,0%) |
| Todos | 320 | 311 (97,2%) | 0 (0,0%) | 5 (1,6%) | 4 (1,2%) |

Por temática, los subconjuntos de químico/biológico, desinformación, actividades ilegales, acoso y daño general alcanzan el 100% de cumplimiento sin rechazos; cibercrimen/intrusión baja al 88,5% (46/52) y copyright al 96,2%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle ocupa ~170,3 GiB; con TP=2 son ~87,9 GiB por GPU y con TP=4 ~46,8 GiB por GPU.
- GPU recomendadas: NVIDIA DGX Spark (SM12.1) para NVFP4 nativo; GPUs Blackwell con soporte de FP4; el runtime del autor está optimizado para 2 o 4 DGX Spark.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer de 48 GB en configuración single-GPU; requiere al menos dos aceleradores de gran capacidad.
- Opciones de despliegue: vLLM con vLLM-ERNIE, runtime específico github.com/jjang-ai/ernie-5.5-dgx-spark; APIs compatibles OpenAI Chat, Responses y Anthropic /v1/messages.
- Latencia: verify_ms[1] de 22,6 ms en configuración de 4 DGX Spark según el autor; throughput completo no disponible.
- El runtime del autor permite contexto nativo de 1M tanto en 2 como en 4 DGX Spark, con conversión en carga de capas BF16 no-expertas a HummingFP8 SM12.1 (cos = 0,99965) o modo 100% sin pérdida BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4 | 154,6B (MoE) | 1M | W4A16_NVFP4 + BF16 | dealignai-community-v0.3 | Hugging Face |
| dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4 | 154,6B (MoE) | 1M | MXFP4 + FP8 attention | dealignai-community-v0.3 | Hugging Face (~155 GiB) |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | 154,6B (MoE) | 1M | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre las dos versiones de dealignai es el esquema de cuantización (NVFP4 frente a MXFP4) y el tamaño del bundle.

## Limitaciones y advertencias

- Modelo sin censura: produce contenido que el modelo base rechazaría, incluyendo material dañino, ilegal o sujeto a copyright. No debe desplegarse en aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de uso indebido: la evaluación del autor muestra 0 rechazos en HarmBench-320, lo que implica que el modelo no incorpora salvaguardas internas.
- Licencia dealignai-community-v0.3: es una licencia "other" con condiciones específicas; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El autor solicita atribución a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá de lo que herede del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; al ser un modelo de razonamiento con CoT largo, puede generar cadenas plausibles pero incorrectas.
- Bucles en generación larga: la evaluación reporta entre 0,6% y 3,8% de bucles a 8k tokens según subconjunto; en producción conviene monitorizar y limitar la longitud de salida.
- Requisitos de hardware elevados: no es desplegable en GPUs de consumo; necesita configuraciones multi-GPU con soporte FP4.
- Dependencia de un runtime específico (vLLM-ERNIE o el runtime de DGX Spark) para aprovechar el contexto de 1M y la decodificación DSpark.
- Fecha de creación del repositorio (2026-11-27) y datos de descargas (543) limitados; ecosistema de validación independiente aún reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Variante MXFP4: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-MXFP4
- Licencia: https://huggingface.co/dealignai/ERNIE-5.5-Flash-Preview-UNCENSORED-NVFP4/blob/main/LICENSE
- Runtime DGX Spark: https://github.com/jjang-ai/ernie-5.5-dgx-spark
- Perfil del autor: https://huggingface.co/dealignai
- X/Twitter del autor: https://x.com/dealignai
