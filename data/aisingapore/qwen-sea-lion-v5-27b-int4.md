# aisingapore/Qwen-SEA-LION-v5-27B-INT4

## Resumen

Qwen-SEA-LION-v5-27B-INT4 es la version cuantizada a 4 bits del modelo Qwen-SEA-LION-v5-27B, desarrollado por el pilar de productos de IA de AI Singapore (AISG) y financiado por el National Research Foundation de Singapur. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos disenada especificamente para cubrir las lenguas del sudeste asiatico, una region tradicionalmente infrarrepresentada en los corpus de entrenamiento de los grandes modelos occidentales y chinos.

El modelo parte de una base Qwen 3.8 de 27B parametros con arquitectura de transformer causal y codificador de vision, lo que lo convierte en un modelo multimodal de entrada imagen-texto. La cuantizacion INT4 reduce el peso de los ficheros de 55,6 GB en BF16 a 20,6 GB, manteniendo el codificador de vision y la cabeza de prediccion multi-token (MTP) en BF16. El contexto declarado alcanza los 262.144 tokens.

Su relevancia actual reside en dos factores: por un lado, ofrece cobertura nativa de nueve idiomas (birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita) con licencia MIT, lo que facilita su adopcion comercial; por otro, la version INT4 permite desplegar un modelo de 27B multimillonario en infraestructura mas modesta sin renunciar al contexto largo ni al razonamiento con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision (familia Qwen 3.8) |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | INT4 (GPTQ simetrico, group size 32) para capas lineales; BF16 para vision encoder y cabeza MTP; FP8 y GGUF disponibles en variantes separadas |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno Qwen 3.8: un transformer causal de 27B parametros con un codificador de vision acoplado que permite entrada image-text-to-text. Incluye una cabeza de prediccion multi-token (MTP), un mecanismo de decodificacion especulativa que acelera la generacion al predecir varios tokens por paso. La cuantizacion se realizo con llm-compressor sobre las capas lineales, aplicando GPTQ simetrico con group size 32 y calibracion sobre datos de instrucciones del sudeste asiatico; el resto de pesos, incluido el vision encoder y la MTP head, permanece en BF16.

El modelo base Qwen-SEA-LION-v5-27B se construye sobre Qwen 3.8 27B con un proceso de adaptacion a las lenguas SEA, presumiblemente mediante entrenamiento continuado y ajuste por instrucciones sobre corpus regionales. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. El tokenizer, la plantilla de chat y los valores de muestreo por defecto se mantienen identicos al modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activado por defecto (etiquetas think), desactivable mediante `enable_thinking: False`.
- Comprension de imagenes y video como entrada (image-text-to-text), heredada de Qwen 3.8.
- Generacion de codigo y soporte de tool calling / function calling mediante los parsers `qwen3_coder` en vLLM y SGLang.
- Capacidades agenticas: razonamiento multi-step, uso de herramientas y preservacion del pensamiento (preserved thinking) para tareas encadenadas.
- Multilingue nativo en nueve idiomas del sudeste asiatico mas chino e ingles, con especial enfasis en indonesio, malayo, filipino, tailandes, vietnamita, birmano y tamil.
- Soporte de contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Ajuste de esfuerzo de razonamiento (reasoning effort) segun la complejidad de la tarea.

## Casos de uso

- Atencion al cliente en el sudeste asiatico: el modelo gestiona conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con una ventana de 262.144 tokens, lo que permite mantener historial completo de cliente y base de conocimiento en el mismo contexto.
- Tramitacion documental aduanera y logistica regional: con entrada de imagen y texto, puede leer facturas, conocimientos de embarque y certificados en varios idiomas SEA y extraer campos estructurados, como ilustra el ejemplo de exportacion de durian congelado de Medan a Singapur de la model card.
- Generacion de codigo en produccion: el soporte de tool calling con parser `qwen3_coder` permite integrarlo en pipelines de CI/CD y asistentes de IDE que invocan funciones externas (consulta de APIs, ejecucion de tests).
- Analisis de imagenes medicas o satelitales en contexto regional: el vision encoder en BF16 conserva precision para tareas de inspeccion visual donde la cuantizacion de la parte visual degradaria resultados.
- Agentes autonomos de investigacion multilingue: la combinacion de contexto largo, razonamiento con etiquetas think y tool calling lo hace apto para agentes que consultan fuentes en varios idiomas y sintetizan respuestas.
- Traduccion y localizacion entre lenguas SEA: util para empresas que operan en Indonesia, Malasia, Tailandia, Vietnam y Filipinas y necesitan traduccion bidireccional con matices culturales.
- Procesamiento de video para moderacion de contenido o analisis de vigilancia: la entrada de video permite describir y clasificar secuencias sin pipeline separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo INT4 no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas frente a otras variantes o modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21-24 GB en INT4 para los pesos, mas overhead de KV cache; con contexto completo de 262.144 tokens el KV cache puede requerir decenas de GB adicionales, por lo que el contexto largo exige GPUs de 80 GB o tensor parallelism.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB para contexto moderado; multiples GPUs para contexto maximo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto reducido y cuantizacion INT4; el contexto largo no cabe en una sola consumer GPU.
- Opciones de despliegue: vLLM (recomendado, con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`), SGLang (con parsers equivalentes), transformers; para llama.cpp existe la variante GGUF separada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la MTP head en BF16 deberia aportar aceleracion por decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-27B-INT4 | 27,36B | 262.144 | Imagen-texto | MIT | Hugging Face (INT4) |
| Qwen-SEA-LION-v5-27B (BF16) | 27,36B | 262.144 | Imagen-texto | MIT | Hugging Face (BF16, 55,6 GB) |
| Qwen-SEA-LION-v5-27B-FP8 | 27,36B | 262.144 | Imagen-texto | MIT | Hugging Face (FP8) |
| Qwen-SEA-LION-v5-27B-GGUF | 27,36B | 262.144 | Imagen-texto | MIT | Hugging Face (llama.cpp) |

No se dispone de datos de rendimiento comparativo frente a modelos de otros desarrolladores (por ejemplo, variantes de Qwen 3.8 sin adaptacion SEA o modelos regionales alternativos) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de proteccion antes de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de 27B, especialmente en tareas de razonamiento largo o en idiomas con menor representacion en el corpus de calibracion.
- La cuantizacion INT4 puede degradar ligeramente la precision frente al modelo BF16, sobre todo en tareas numericas o de codigo; la calibracion se hizo sobre datos de instrucciones SEA, lo que podria introducir sesgo hacia ese dominio.
- Cobertura limitada a nueve idiomas; no se garantiza calidad en otras lenguas del sudeste asiatico no listadas (por ejemplo, javanes, khmer o lao).
- El contexto de 262.144 tokens es teoricamente soportado, pero el rendimiento real en el extremo superior de la ventana no esta documentado y el KV cache asociado es costoso en memoria.
- La licencia MIT permite uso comercial sin restricciones, pero el autor declina toda responsabilidad por danos derivados del uso.
- El modelo deriva de Qwen 3.8; conviene revisar la licencia y condiciones del modelo base original por si imponen obligaciones adicionales no reflejadas en la ficha INT4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B-INT4
- Modelo base BF16: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B
- Variante FP8: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B-FP8
- Variante GGUF: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio oficial SEA-LION: https://sea-lion.ai
- Modelo Qwen 3.8 27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Receta vLLM para Qwen3.8-27B: https://recipes.vllm.ai/Qwen/Qwen3.8-27B
- Cookbook SGLang para Qwen3.8-27B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen3.8-27B
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
