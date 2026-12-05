# aisingapore/Qwen-SEA-LION-v5-27B-FP8

## Resumen

Qwen-SEA-LION-v5-27B-FP8 es la version cuantizada en FP8 del modelo Qwen-SEA-LION-v5-27B, desarrollado por el AI Products Pillar de AI Singapore y financiado por el National Research Foundation de Singapur. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos disenados especificamente para dar cobertura a las lenguas del sudeste asiatico, una region tradicionalmente infrarrepresentada en los grandes modelos genericos. El modelo parte de la base Qwen3.8-27B y la adapta a nueve idiomas: birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.

Se trata de un modelo causal con codificador de vision, lo que lo habilita para tareas de image-text-to-text ademas de generacion de texto puro. Su ventana de contexto alcanza los 262.144 tokens, un tamano que lo situa en la liga de los modelos de contexto largo y que resulta especialmente util para documentos extensos, conversaciones multi-turno y pipelines de agentes. Con 27.781.427.952 parametros totales, la version FP8 reduce el peso de los pesos de 55,6 GB (BF16) a 31,2 GB, lo que rebaja de forma notable los requisitos de memoria para despliegue en produccion.

La relevancia actual del modelo radica en tres factores: la licencia MIT, que permite uso comercial sin restricciones adicionales; la disponibilidad de variantes GGUF e INT4 para entornos con recursos limitados; y el soporte nativo de tool calling y modo de razonamiento (thinking), que lo alinean con las necesidades de los desarrolladores que construyen agentes y aplicaciones de IA en la region. La cuantizacion se realizo con llm-compressor y sigue el formato block-wise de las releases oficiales FP8 de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision (image-text-to-text) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (capas lineales, block-wise); vision encoder y cabeza MTP en BF16; variantes INT4 y GGUF disponibles |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8, compressed-tensors); GGUF disponible en variante separada |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de vision, construido sobre la base Qwen3.8-27B. La cuantizacion FP8 afecta a la mayoria de las capas lineales, almacenadas en el mismo formato block-wise que las releases oficiales FP8 de Qwen, mientras que el codificador de vision y la cabeza de prediccion multi-token (MTP) permanecen en BF16. El tokenizador, la plantilla de chat y los valores por defecto de muestreo son identicos a los del modelo base BF16, lo que facilita la migracion entre variantes sin reajustar prompts ni configuraciones.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la ficha del modelo base para los detalles del entrenamiento original. La innovacion tecnica destacable de esta version es la propia cuantizacion FP8 con llm-compressor, que reduce el peso de 55,6 GB a 31,2 GB manteniendo el resto del pipeline intacto, y la inclusion de una cabeza MTP que habilita decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en nueve idiomas del sudeste asiatico, con especial cobertura de indonesio, malayo, filipino, tailandes, vietnamita, birmano y tamil.
- Procesamiento de imagenes y video como entrada (image-text-to-text), gracias al codificador de vision integrado.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `enable_thinking: False` en la plantilla de chat.
- Soporte de tool calling y function calling, con parsers dedicados para vLLM (`qwen3_coder`) y SGLang.
- Capacidad de agentes y razonamiento multi-paso, con soporte de "preserved thinking" segun la documentacion del modelo base.
- Ajuste del esfuerzo de razonamiento (reasoning effort) configurable.
- Contexto largo de 262.144 tokens para documentos extensos y conversaciones multi-turno.
- Compatibilidad con endpoints y APIs estilo OpenAI a traves de vLLM y SGLang.

## Casos de uso

- Atencion al cliente automatizada en lenguas del sudeste asiatico: el modelo puede gestionar conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y consultar documentacion de producto sin perder el hilo.
- Procesamiento de documentos comerciales y logisticos: el ejemplo de la model card (exportacion de durian congelado de Medan a Singapur) ilustra su uso para generar explicaciones estructuradas de documentos de exportacion, tiempos de transito y riesgos de cadena de frio a partir de una consulta en lenguaje natural.
- Extraccion de informacion de imagenes y documentos escaneados: al aceptar entrada image-text-to-text, puede procesar facturas, albaranes o formularios en idiomas regionales y devolver datos estructurados, util en digitalizacion de pymes.
- Agentes con tool calling en produccion: integrado en vLLM o SGLang con los parsers `qwen3_coder`, puede orquestar llamadas a APIs (por ejemplo, consultas meteorologicas, sistemas de reservas o ERPs) dentro de pipelines de agentes multi-paso.
- Generacion de codigo y asistencia tecnica en contextos multilingues: util para equipos de desarrollo en la region que necesitan documentacion o comentarios de codigo en su idioma nativo ademas del ingles.
- Analisis de documentos legales o regulatorios extensos: el contexto de 262.144 tokens permite cargar contratos, normativas o expedientes completos y hacer preguntas sobre ellos sin fragmentacion.
- Traduccion y localizacion entre lenguas del sudeste asiatico: con cobertura de nueve idiomas, puede emplearse en pipelines de traduccion automatica y localizacion de contenido para mercados regionales.
- Despliegue en infraestructura con memoria limitada: la version FP8 (31,2 GB) y las variantes INT4 y GGUF permiten servir el modelo en GPUs de gama alta de consumo o en entornos con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 31,2 GB solo para los pesos, mas overhead de KV cache y activaciones; se recomienda un minimo de 40-48 GB de VRAM para contexto moderado.
- Para contexto completo de 262.144 tokens, la KV cache requiere memoria adicional significativa; el despliegue en contexto largo exige GPUs con 80 GB o configuraciones multi-GPU.
- GPUs recomendadas: A100 80 GB, H100 80 GB, H200, o multiples RTX 4090 (24 GB) en configuracion tensor-parallel.
- En consumer GPU: una RTX 4090 sola (24 GB) no cabe con FP8; seria necesario recurrir a la variante INT4 o GGUF con cuantizacion mas agresiva, o a configuraciones multi-GPU.
- Opciones de despliegue: vLLM (con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`), SGLang (mismos parsers), llama.cpp mediante la variante GGUF, y TGI como alternativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-27B-FP8 | 27,8 B | 262.144 | MIT | Hugging Face (FP8, BF16, INT4, GGUF) | Especializado en lenguas del sudeste asiatico; vision integrada |
| Qwen-SEA-LION-v5-27B (BF16) | 27,8 B | 262.144 | MIT | Hugging Face | Version sin cuantizar, 55,6 GB de pesos |
| Qwen3.8-27B | no disponible | no disponible | no disponible | Hugging Face | Modelo base sobre el que se construye SEA-LION v5 |
| SEA-LION v5 (otras variantes de la coleccion) | no disponible | no disponible | MIT | Hugging Face | Coleccion completa disponible en el repositorio de AI Singapore |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de proteccion antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad en la informacion disponible.
- La cuantizacion FP8 puede introducir degradacion menor en la calidad respecto al modelo BF16, especialmente en tareas de razonamiento complejo o generacion de codigo; se recomienda validar en el caso de uso concreto.
- La cobertura linguistica se limita a los nueve idiomas declarados; el rendimiento en otras lenguas, incluido el espanol, no esta garantizado ni documentado.
- El contexto de 262.144 tokens exige recursos de memoria considerables; en despliegues con VRAM limitada habra que truncar el contexto o usar cuantizaciones mas agresivas.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero los autores declinan toda responsabilidad por reclamaciones derivadas del uso de los pesos.
- Los ejemplos de la model card estan orientados a casos de uso del sudeste asiatico; la calidad en dominios muy especializados (medicina, derecho) no esta validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B-FP8
- Modelo base BF16: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B
- Variante INT4: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B-INT4
- Variante GGUF: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-27B-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio oficial de SEA-LION: https://sea-lion.ai
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Receta de vLLM para Qwen3.8-27B: https://recipes.vllm.ai/Qwen/Qwen3.8-27B
- Cookbook de SGLang para Qwen3.8-27B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen3.8-27B
- llm-compressor (herramienta de cuantizacion): https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
