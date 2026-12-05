# elrashid/Llama-3.1-8B-Instruct-HQQ-3bit

## Resumen

Llama-3.1-8B-Instruct-HQQ-3bit es una versión cuantizada a 3 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario elrashid. La cuantización se ha realizado con la herramienta HQQ (Half-Quadratic Quantization) en su versión 0.2.8.post1, con un tamaño de grupo de 64 y aritmética en bfloat16. El resultado se distribuye como una copia guardada de los pesos cuantizados, que ocupan 5,3 GB en el repositorio.

El modelo hereda íntegramente la arquitectura y las capacidades del Llama 3.1 8B Instruct original de Meta: un transformer decoder-only denso de 8.030 millones de parámetros con una ventana de contexto de 128.000 tokens, entrenado con instrucciones y optimizado para diálogo, razonamiento, código y uso de herramientas. La contribución de esta ficha no es un modelo nuevo, sino una compresión agresiva que reduce el peso en memoria a costa de cierta pérdida de precisión.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de 8B en hardware con recursos limitados de VRAM, manteniendo el formato de pesos compatible con el ecosistema de transformers y con la licencia Llama 3.1. No obstante, la model card es extremadamente escueta y no documenta métricas de degradación, idiomas, ni procedimientos de evaluación, por lo que su uso en producción exige validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 3 bits con HQQ, group size 64, aritmetica bfloat16 |
| Idiomas soportados | no disponible en la model card (el modelo base soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (copia guardada de pesos cuantizados HQQ) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con aproximadamente 15 billones de tokens y posteriormente ajustado con instrucciones y preferencias humanas (SFT y RLHF/DPO), lo que le confiere su comportamiento conversacional y su capacidad de seguir instrucciones.

La innovación de esta publicación es exclusivamente la cuantización. HQQ es un método de cuantización post-entrenamiento que aproxima los pesos mediante una optimización de medio cuadrático (half-quadratic), sin necesidad de datos de calibración, y que en esta configuración comprime cada grupo de 64 pesos a 3 bits. La model card indica que el método cuantiza el modelo fuente en memoria en cada carga y que los archivos publicados son una copia guardada de esos pesos; no se documenta ningún proceso de ajuste posterior a la cuantización ni de recuperación de precisión (por ejemplo, QLoRA o destilación).

## Capacidades

- Generación de texto y diálogo multi-turno en formato chat, con soporte de system prompt.
- Razonamiento y resolución de problemas de matemáticas de nivel medio.
- Generación y explicación de código en múltiples lenguajes de programación.
- Tool calling y function calling estructurado, capacidad nativa del Llama 3.1 Instruct.
- Capacidad para flujos agénticos y razonamiento multi-paso, apoyada en la ventana de 128.000 tokens.
- Capacidades multilingües heredadas del modelo base (ocho idiomas oficiales), aunque la cuantización puede degradar los idiomas menos representados.
- No dispone de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar unos 5,3 GB de pesos, el modelo cabe en GPUs con 8-12 GB de VRAM, lo que permite prototipar asistentes conversacionales sin infraestructura de datacenter.
- Atención al cliente automatizada: la ventana de 128.000 tokens permite mantener conversaciones largas con historial extenso y documentación de producto adjunta, aunque la calidad en contextos muy largos debe validarse tras la cuantización.
- Generación de código en pipelines de desarrollo: el soporte de tool calling permite integrarlo en flujos de CI/CD o como asistente en el IDE, siempre que se acepte una ligera pérdida de precisión frente al modelo de 16 bits.
- Procesamiento de documentos largos: resumen, extracción de entidades y preguntas sobre contratos o informes de decenas de miles de tokens en un solo paso.
- Agentes de automatización con acceso a herramientas: planificación multi-paso con llamadas a APIs, cálculo y consulta de bases de datos.
- Experimentación e investigación en cuantización: sirve como referencia para medir la degradación de HQQ a 3 bits frente a otras técnicas (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base.
- Inferencia en el borde o en entornos con memoria restringida: despliegue en portátiles con GPU modesta para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad frente al modelo base sin cuantizar, por lo que no es posible cuantificar la degradación introducida por la cuantización a 3 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB solo para los pesos; con overhead de activaciones y caché KV, se recomienda un mínimo de 8 GB para contextos cortos y 12-16 GB para contextos largos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100. Las GPUs de 8 GB pueden funcionar con contextos reducidos.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM, especialmente si se limita la longitud de contexto.
- Opciones de despliegue: transformers con el runtime de HQQ, y conversión a GGUF para llama.cpp u Ollama si se desea un formato alternativo. vLLM y TGI no soportan HQQ de forma nativa sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-HQQ-3bit | 8,03B | 128k | 3 bits HQQ | llama3.1 | Hugging Face (este repo) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | bfloat16 | llama3.1 | Hugging Face oficial |
| Llama-3.1-8B-Instruct en GGUF Q4_K_M | 8,03B | 128k | 4 bits (llama.cpp) | llama3.1 | Repos comunitarios en Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32k | bfloat16 / cuantizable | Apache 2.0 | Hugging Face oficial |

La comparación directa con el modelo base es la más relevante: esta versión reduce el peso a menos de la mitad, a costa de una precisión no documentada. Frente a una cuantización GGUF de 4 bits, ofrece menor huella de memoria pero también menor fidelidad numérica; frente a Mistral 7B, gana en contexto (128k frente a 32k) pero pierde en permisividad de licencia.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación de precisión no cuantificada; puede afectar especialmente a matemáticas, código y razonamiento complejo.
- La model card no documenta evaluación alguna, ni idiomas, ni comparación con el modelo base; el usuario debe realizar su propia validación antes de producción.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la compresión de pesos.
- El rendimiento multilingüe puede degradarse más que el inglés, ya que los idiomas con menos datos de entrenamiento son más sensibles a la cuantización.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de desplegar el modelo en productos.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación comunitaria; se recomienda verificar la integridad de los pesos antes de usarlos.
- El formato HQQ requiere el runtime específico de la librería hqq; no es un formato universal como GGUF o safetensors estándar.
- No se garantiza compatibilidad con versiones futuras de transformers o de hqq sin revisar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Llama-3.1-8B-Instruct-HQQ-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Documentación de HQQ: https://github.com/mobiusml/hqq
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Blog de Meta sobre Llama 3.1: https://ai.meta.com/blog/meta-llama-3-1/
