# Kaelyn01/VisAlloc-4B

## Resumen

VisAlloc-4B es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por el usuario Kaelyn01, construido sobre la familia Qwen/Qwen3.5-4B y entrenado mediante el marco de autodestilación visual VisAlloc, presentado en el articulo *VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation* (arXiv 2611.25069). El modelo resuelve el problema de la comprension visual de grano fino: en lugar de depender de recortes o herramientas de zoom en tiempo de inferencia, aprende a extraer evidencia visual relevante directamente de la imagen completa.

La innovacion central es un esquema de destilacion con vistas emparejadas: durante el entrenamiento, un profesor con parametros EMA congelados evalua la misma respuesta generada por el alumno desde un recorte positivo centrado en la evidencia y desde un recorte negativo desplazado espacialmente. La sensibilidad entre ambas vistas y la divergencia entre distribuciones determinan que tokens reciben supervision adicional. En inferencia, el modelo solo necesita la imagen completa y la pregunta.

Con 5.174.964.736 parametros reales en safetensors (etiquetado comercialmente como 4B), licencia Apache 2.0 y soporte para ingles y chino, VisAlloc-4B es relevante para desarrolladores que necesitan un VLM compacto con capacidad de razonamiento visual detallado sin infraestructura de aumento de imagen en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) sobre Qwen3.5-4B; vision encoder + LLM decoder |
| Parametros totales | 5.174.964.736 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el release oficial; no se documentan otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), configuracion, tokenizer, processor y chat template incluidos |

## Arquitectura y entrenamiento

VisAlloc-4B parte de Qwen/Qwen3.5-4B, un transformer multimodal con encoder de vision y decoder de lenguaje. El pipeline es `image-text-to-text` y se carga con `AutoModelForImageTextToText` y `AutoProcessor` de transformers (>=5.16.1).

El entrenamiento usa el dataset VisAlloc-6K, derivado de Vision-OPD-6K: de 6.241 pares fuente se retuvieron 5.795 ejemplos tras filtrado de calidad. El procedimiento VisAlloc opera en cinco fases: (1) construccion de vistas emparejadas, un recorte positivo centrado en la evidencia y un recorte negativo desplazado geometricamente, filtrados por un profesor fijo que exige acierto en positivo y fallo en negativo; (2) generacion de una trayectoria unica del alumno sobre la imagen completa; (3) asignacion de pesos por token combinando una base continua de sensibilidad (diferencias de log-probabilidad entre vistas) con peso adicional admitido por sensibilidad o divergencia JSD profesor-profesor, bajo compuertas de prior congelado, bigramas de plantilla y JSD alumno-profesor; (4) redistribucion por frecuencia inversa para preservar el peso total por micro-batch; (5) destilacion desde el profesor positivo minimizando JSD ponderada por token sobre el top-100 de vocabulario seleccionado por el alumno mas un bucket residual. La regularizacion EMA acumula gradientes por micro-batch antes de cada paso del optimizador y actualiza el profesor una vez por actualizacion del alumno.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (VQA) sobre imagen completa sin recortes en inferencia.
- Comprension visual de grano fino: localizacion de evidencia, descripcion de objetos principales y razonamiento sobre detalles espaciales.
- Conversacion multi-turno mediante chat template estandar de Qwen.
- Procesamiento de imagenes por URL o locales a traves del processor.
- Soporte bilingue en ingles y chino.
- Compatibilidad con endpoints y despliegue OpenAI-compatible via vLLM.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Inspeccion visual de documentos y capturas: el modelo responde preguntas sobre el contenido de una imagen completa, adecuado para extraer datos de facturas o pantallas sin preprocesar recortes.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes en pipelines automatizados, aprovechando la inferencia sobre imagen completa para reducir etapas de preprocesado.
- Asistencia a personas con discapacidad visual: descripcion detallada de escenas y objetos principales mediante una unica llamada al modelo, con latencia propia de un modelo de ~5B.
- Analisis de imagenes medicas o tecnicas de apoyo: preguntas guiadas sobre regiones de interes, donde el entrenamiento con recortes de evidencia mejora la atencion a detalles locales.
- Catalogacion y etiquetado de productos: generacion de descripciones y atributos a partir de fotos de producto en ingles o chino.
- Chatbot multimodal de atencion al cliente: gestion de conversaciones multi-turno con imagenes adjuntas (capturas de error, fotos de producto) usando el chat template incluido.
- Prototipado e investigacion en destilacion visual: reproducible con el codigo y dataset publicados, util para experimentar con asignacion de supervision visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,4 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda 16 GB o mas para inferencia comoda.
- Cuantizacion a 8 bits o 4 bits no esta documentada oficialmente; requeriria conversion manual (por ejemplo, con herramientas de cuantizacion de transformers o vLLM) y no hay garantias de calidad.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 en una sola GPU.
- En GPUs consumer de 16 GB (RTX 4080, 4070 Ti Super) puede requerir cuantizacion o offload parcial; en 12 GB o menos no cabe en BF16.
- Despliegue: transformers (>=5.16.1) con accelerate, y vLLM con API compatible con OpenAI (`vllm serve Kaelyn01/VisAlloc-4B --port 8000`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VisAlloc-4B | 5,17B | no disponible | Apache 2.0 | VLM con destilacion visual de grano fino; en/zh |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Modelo base sin el entrenamiento VisAlloc |
| VisAlloc-9B | no disponible | no disponible | no disponible | Version mayor de la misma familia VisAlloc |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion inherente a los VLM: puede describir objetos o detalles no presentes en la imagen, especialmente en escenas complejas.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o imagenes de alta resolucion.
- No se documentan capacidades de tool calling ni agentes; no asumir su disponibilidad en produccion.
- El modelo se entreno con destilacion sobre un dataset filtrado de 5.795 ejemplos; puede heredar sesgos de Vision-OPD-6K y de Qwen3.5-4B.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B y del dataset fuente antes de uso comercial.
- El modelo tiene muy poca adopcion (181 descargas, 1 like en el momento de la consulta); no hay validacion independiente de su calidad.
- Requiere transformers >=5.16.1; versiones anteriores pueden no cargar la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaelyn01/VisAlloc-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version 9B: https://huggingface.co/Kaelyn01/VisAlloc-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/Kaelyn01/VisAlloc-6K
- Dataset fuente: https://huggingface.co/datasets/yuanqianhao/Vision-OPD-6K
- Paper: https://huggingface.co/papers/2611.25069
- Codigo: https://github.com/Kaelyn01/VisAlloc
