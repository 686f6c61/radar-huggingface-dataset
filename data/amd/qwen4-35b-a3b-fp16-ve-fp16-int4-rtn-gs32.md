# amd/Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32

## Resumen

Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32 es una version cuantizada y convertida a ONNX del modelo Qwen/Qwen4-35B-A3B, publicada por AMD a traves del flujo de trabajo ONNX Runtime GenAI Model Builder. El modelo original es un transformer de tipo mezcla de expertos (MoE) multimodal, orientado a tareas de imagen-texto-a-texto, con un total de 35.000 millones de parametros de los que aproximadamente 3.000 millones se activan por token (de ahi el sufijo A3B). Esta version concreta esta optimizada para su despliegue sobre hardware AMD mediante el execution provider HIP.

La relevancia de esta publicacion radica en que empaqueta un modelo MoE multimodal de gran tamano en un formato ONNX ejecutable con onnxruntime-genai, aplicando una estrategia de cuantizacion mixta: activaciones, vision encoder y embeddings en FP16, lineales del decodificador y lm_head en INT4 con grupos de 32 y redondeo RTN, expertos MoE en INT4 con QMoE, y una tabla Engram en FP8 E4M3. El resultado es un repositorio de aproximadamente 42 GB que reduce el peso respecto a los pesos originales en FP16.

El modelo hereda la licencia Apache 2.0 del modelo fuente, lo que permite uso comercial, y esta pensado para inferencia de conversaciones multimodales con soporte de imagenes. La fecha de creacion del repositorio es diciembre de 2026 y, en el momento de la consulta, no registra descargas ni interacciones, lo que sugiere una publicacion reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal con vision encoder |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: FP16 (activaciones, vision encoder, embeddings), INT4 grupo 32 RTN (decodificador, lm_head, expertos MoE con QMoE), FP8 E4M3 (tabla Engram) |
| Idiomas soportados | ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai) |
| Tamano del repositorio | 42,0 GB |
| Pipeline | image-text-to-text |
| Autor | amd |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que le permite mantener un coste computacional por token relativamente bajo pese a su tamano total. Incorpora un vision encoder para el procesamiento de imagenes, por lo que la arquitectura es multimodal y admite entradas de imagen y texto para generar respuestas textuales. La model card del derivado de AMD no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo fuente, que no se proporciona en la informacion disponible.

La innovacion principal de esta version es el proceso de conversion y cuantizacion realizado con ONNX Runtime GenAI Model Builder. Se aplica una cuantizacion selectiva por componentes: las activaciones y el vision encoder se mantienen en FP16 para preservar precision en la parte perceptiva, mientras que los lineales del decodificador, el lm_head y los expertos MoE se cuantizan a INT4 con tamano de grupo 32 y redondeo round-to-nearest (RTN). Los expertos MoE emplean la variante QMoE, y la tabla Engram se almacena en FP8 E4M3. El modelo se distribuye como artefactos ONNX listos para ejecutarse con onnxruntime-genai sobre el execution provider HIP de AMD. No se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes y texto combinados (image-text-to-text), gracias al vision encoder en FP16.
- Razonamiento de multiples pasos y conversaciones multi-turno.
- Mezcla de expertos con activacion dispersa: solo se computan aproximadamente 3.000 millones de parametros por token.
- Ejecucion optimizada sobre hardware AMD mediante onnxruntime-genai y el execution provider HIP.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imagenes junto con texto y responder en ingles, adecuado para interfaces de chat que combinan capturas, diagramas o fotografias con preguntas del usuario.
- Analisis de documentos con imagenes: extraccion de informacion de capturas de pantalla, graficos o formularios escaneados acompanados de instrucciones textuales, aprovechando el vision encoder en FP16.
- Despliegue en infraestructura AMD: al estar empaquetado en ONNX y optimizado para HIP, encaja en entornos con GPUs AMD donde se prefiera onnxruntime-genai frente a otros runtimes.
- Prototipado de aplicaciones de vision-lenguaje: el formato ONNX y la cuantizacion mixta permiten integrar el modelo en pipelines de inferencia existentes basados en ONNX Runtime sin reescribir el codigo de serving.
- Descripcion y etiquetado de imagenes a escala: generacion de descripciones textuales o metadatos a partir de lotes de imagenes, con un coste por token contenido gracias a la activacion MoE de 3B parametros.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de la cuantizacion INT4 grupo 32 RTN con QMoE frente a los pesos originales en FP16 sobre tareas multimodales.
- Educacion y demostraciones: el modelo permite mostrar en entornos controlados como un MoE multimodal de 35B puede ejecutarse con pesos cuantizados en hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del derivado de AMD no incluye tablas de MMLU, HumanEval, GSM8K ni metricas multimodales, ni comparaciones con los pesos originales en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 42,0 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos; conviene anadir margen para el estado de activaciones y cache KV.
- GPU recomendadas: GPUs AMD con soporte del execution provider HIP (por ejemplo, Instinct MI200/MI300 o Radeon Pro con memoria suficiente). No se especifican modelos concretos en la informacion disponible.
- Encaje en GPU de consumo: no disponible; el tamano de 42 GB supera la VRAM de la mayoria de GPUs de consumo actuales, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: onnxruntime-genai con el execution provider HIP de AMD. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32 (este) | 35B / ~3B | no disponible | ONNX (onnxruntime-genai) | Apache 2.0 | Cuantizacion mixta optimizada para AMD |
| Qwen/Qwen4-35B-A3B (modelo fuente) | 35B / ~3B | no disponible | safetensors (previsiblemente) | Apache 2.0 | Pesos originales en FP16, sin cuantizar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros MoE multimodales comparables en la informacion proporcionada |

No se dispone de datos de rendimiento comparado para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Idiomas: los metadatos indican soporte unicamente de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto o inventado, especialmente en tareas de razonamiento o descripcion de imagenes ambiguas.
- Sesgos: no se documenta en la informacion disponible una evaluacion de sesgos del modelo fuente ni del derivado.
- Cuantizacion: la conversion a INT4 grupo 32 RTN en decodificador, lm_head y expertos MoE puede degradar la precision respecto a los pesos originales en FP16; no se aportan metricas de esa perdida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo fuente Qwen/Qwen4-35B-A3B y las condiciones de uso de ONNX Runtime GenAI.
- Dependencia de hardware: el modelo esta optimizado para el execution provider HIP de AMD; su ejecucion en GPUs NVIDIA u otros aceleradores no esta documentada.
- Madurez: el repositorio no registra descargas ni interacciones y fue creado en diciembre de 2026, por lo que su validacion en produccion es limitada.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo con precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ONNX Runtime GenAI: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
