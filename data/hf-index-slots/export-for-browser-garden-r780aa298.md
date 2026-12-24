# hf-index-slots/export-for-browser-garden-r780aa298

## Resumen

El modelo `hf-index-slots/export-for-browser-garden-r780aa298`, publicado por el usuario `hf-index-slots`, es una exportación a ONNX del modelo base `intfloat/multilingual-e5-small`, afinado por el autor sobre notas de cuidado de un centro de jardinería. Está concebido para ejecutarse en el navegador mediante transformers.js y su tarea declarada en el pipeline es la extracción de características (generación de embeddings). El repositorio ocupa 0,2 GB y se distribuye con licencia MIT.

No es un modelo generativo, sino un encoder BERT multilingüe de la familia e5 orientado a búsqueda semántica. La model card describe el uso previsto: los textos se prefijan con `query: ` cuando son preguntas y con `passage: ` cuando son notas, y el vector devuelto es la media de los vectores de token, normalizada a longitud unitaria. Es relevante para desarrolladores que quieran recuperación semántica local en el navegador, sin backend, con cuantización adaptada para reducir la descarga.

La información disponible es escasa: no se publican datos de parámetros, contexto, benchmarks ni idiomas en la ficha de Hugging Face. Todos los datos no presentes en la model card o en los metadatos se indican como «no disponible».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder), base model `intfloat/multilingual-e5-small`; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportación ONNX mixta: tabla de embeddings en int8 con escala por token, capas lineales en fp16, resto en fp32 |
| Idiomas soportados | no disponible (el modelo base e5-small es multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX (carpeta `onnx/`), equivalente a los pesos originales de PyTorch |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del encoder BERT de `intfloat/multilingual-e5-small`, orientado a extracción de características. El autor declara un ajuste fino («fine-tuned») sobre notas de cuidado de un centro de jardinería, pero no se detallan el número de tokens de entrenamiento, la composición del dataset, el método de optimización ni si hubo etapas de RLHF/DPO (no aplicables a un encoder). No hay información sobre innovaciones técnicas adicionales.

La parte destacable es la conversión: el ONNX de `onnx/` mantiene los mismos pesos que el original en PyTorch y aplica una cuantización mixta específica para descarga en navegador. La tabla de embeddings se almacena en int8 con escala por token, las capas lineales en fp16 y el resto en fp32. El pooling es la media de los vectores de token con normalización unitaria, y se asume el esquema de prefijos e5 (`query: ` y `passage: `) para diferenciar consultas y documentos.

## Capacidades

- Extracción de embeddings de texto para búsqueda semántica y recuperación (pipeline `feature-extraction`).
- Ajuste fino sobre notas de cuidado de plantas de un centro de jardinería.
- Prefijos e5 para distinguir consultas (`query: `) de pasajes (`passage: `).
- Ejecución en navegador mediante transformers.js con backend ONNX.
- Multilingüismo heredado del modelo base e5-small (no verificado en la ficha).
- No es un modelo generativo: no produce texto, código ni razonamiento.
- Soporte de tool calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Búsqueda semántica de notas de jardinería en el navegador: el usuario introduce una pregunta prefijada como `query: `, el modelo genera el embedding y se compara contra los vectores de los pasajes (`passage: `) almacenados en el cliente; todo ocurre sin servidor.
- Asistente de ayuda en una web de centro de jardinería: se indexan las notas de cuidado como pasajes y se recuperan los tres fragmentos más similares a la consulta del visitante para mostrarlos en la interfaz.
- Recuperación dentro de una aplicación de notas personal: los apuntes del usuario se convierten en pasajes y se usa el embedding de la consulta para localizar entradas relacionadas por significado, no por palabra clave.
- Filtrado y deduplicación de contenido: generar embeddings de documentos y agrupar por similitud coseno para eliminar duplicados o categorizar por temáticas de cuidado.
- Detección de preguntas frecuentes: agrupar consultas de usuarios por similitud de embedding para identificar las FAQ más habituales sin usar etiquetas manuales.
- Demostraciones en navegador de transformers.js: el tamaño de 0,2 GB y la cuantización mixta permiten cargar el modelo en un tutorial o demo interactivo de búsqueda semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 0,2 GB, cifra coherente con una carga en memoria del orden de unos cientos de MB tras la cuantización mixta.
- GPU recomendadas: no especificadas; el modelo está pensado para ejecutarse en navegador (CPU/WebGPU mediante transformers.js) y, por su tamaño, funcionaría en GPU de gama baja.
- Cabe en GPU consumer: sí, con alta probabilidad, por el tamaño reducido del repo; no se documentan requisitos concretos.
- Opciones de despliegue: transformers.js en navegador; también ONNX Runtime en otros entornos; vLLM/llama.cpp/Ollama no son aplicables a un encoder BERT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/export-for-browser-garden-r780aa298` | no disponible (modelo base `intfloat/multilingual-e5-small`) | no disponible | no disponible | MIT | ONNX para navegador |
| `intfloat/multilingual-e5-small` | no disponible en la ficha | no disponible | no disponible | MIT | Pesos PyTorch originales |
| `intfloat/multilingual-e5-base` | no disponible en la ficha | no disponible | no disponible | MIT | Pesos PyTorch originales |

## Limitaciones y advertencias

- No se han documentado sesgos del ajuste fino sobre notas de jardinería; el modelo base e5 pequeño puede heredar sesgos lingüísticos no especificados.
- Riesgo de alucinación no aplica a la tarea de embeddings, pero sí puede haber falsos positivos en la recuperación cuando las notas son cortas o ambiguas.
- La calidad multilingüe no está verificada en la ficha; depende del modelo base.
- Licencia MIT: permite uso comercial, pero el autor no publica detalles del dataset de ajuste fino ni de su procedencia.
- El pipeline requiere respetar los prefijos `query: ` y `passage: `; usarlo sin prefijos puede degradar la calidad de la recuperación.
- La cuantización mixta int8/fp16/fp32 es una elección del autor documentada solo en la model card; no se publican evaluaciones de la pérdida de calidad frente al modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni casos de uso contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/export-for-browser-garden-r780aa298
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX: https://onnx.ai/
