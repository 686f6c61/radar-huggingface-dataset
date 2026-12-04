# kojesung/multilingual-e5-small-ko-v2-onnx

## Resumen

`koj esung/multilingual-e5-small-ko-v2-onnx` es una conversión a ONNX con cuantización int8 del modelo de embeddings `dragonkue/multilingual-e5-small-ko-v2`, un derivado afinado para coreano de la familia Multilingual E5 de Microsoft. No se trata de un modelo generativo, sino de un encoder BERT orientado a `feature-extraction`: su función es producir vectores densos (embeddings) de frases y documentos para tareas de recuperación semántica, búsqueda y clustering. El autor de esta copia es el usuario de Hugging Face `koj esung`, que la publica como artefacto para prototipos personales.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el propio autor indica que lo creó para uso propio en un prototipo. El valor técnico reside en el formato: pesos ONNX cuantizados dinámicamente a QInt8 (per-channel), pensados para ejecutarse en el navegador o en Node.js mediante transformers.js, sin necesidad de GPU ni de un runtime de Python.

Al derivar de `multilingual-e5-small`, hereda la arquitectura y el tamaño de la familia E5 small (encoder tipo BERT, del orden de 118 millones de parámetros, contexto de 512 tokens), aunque la model card de este repositorio no documenta explícitamente esos datos y no se dispone de ellos en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo BERT (heredado de la familia Multilingual E5 small); detalles no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia E5 small suele usar 512 tokens, dato no confirmado aqui) |
| Tipos de cuantizacion | ONNX QInt8 dinamica, per-channel (`onnx/model_quantized.onnx`) |
| Idiomas soportados | coreano (ko); el modelo base es multilingue, pero esta copia declara solo `ko` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (transformers.js, `dtype: "q8"`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional (familia BERT) empleado para generar embeddings de texto. La conversión se realizó con `optimum-cli export onnx --task feature-extraction` y posteriormente se aplicó `quantize_dynamic` de onnxruntime con configuración QInt8 per-channel, generando el fichero `onnx/model_quantized.onnx`. Los pesos son idénticos a los del modelo original; solo cambia el formato y la precisión numérica.

No se dispone de información sobre el entrenamiento del modelo base en la documentación de este repositorio: ni número de tokens, ni composición del dataset, ni si hubo fases de ajuste contrastivo, RLHF o DPO. La model card remite explícitamente al repositorio original `dragonkue/multilingual-e5-small-ko-v2` para cualquier detalle sobre entrenamiento y citación. Como convención de uso, el autor indica prefijar las consultas con `query: ` y aplicar mean pooling seguido de normalización L2 sobre las representaciones.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda semántica y recuperación densa.
- Codificación de consultas con el prefijo `query: ` y de pasajes sin prefijo, siguiendo el protocolo de la familia E5.
- Similitud semántica y ranking mediante producto escalar o similitud coseno tras normalización.
- Clustering y deduplicación de textos por proximidad vectorial.
- Ejecución en navegador y en Node.js mediante transformers.js con `pipeline("feature-extraction", ..., { dtype: "q8" })`.
- Soporte principal de coreano; capacidad multilingüe del modelo base no verificada en esta copia.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder puro.

## Casos de uso

- Búsqueda semántica en aplicaciones web coreanas: integrar el modelo en un frontend con transformers.js para calcular embeddings de consultas en el cliente y compararlos contra un índice vectorial de documentos, evitando llamadas a un backend de inferencia.
- Búsqueda en documentación técnica en coreano: indexar manuales o bases de conocimiento y recuperar fragmentos relevantes por similitud coseno, aprovechando el ajuste específico al coreano del modelo base.
- Chatbot de soporte con recuperación aumentada (RAG) en despliegues edge: usar la versión int8 para generar embeddings de baja latencia en entornos sin GPU, como funciones serverless o extensiones de navegador.
- Deduplicación de contenidos en coreano: agrupar artículos, tickets o reseñas casi idénticas mediante clustering sobre los vectores normalizados.
- Clasificación de textos por proximidad a prototipos: etiquetar tickets o correos calculando la similitud con embeddings de ejemplo por categoría, sin entrenar un clasificador adicional.
- Filtrado y moderación semántica: detectar mensajes próximos a patrones conocidos de spam o abuso comparando embeddings en tiempo real dentro del navegador.
- Prototipado rápido sin infraestructura: el tamaño del repositorio (0,1 GB) y el formato ONNX permiten probar pipelines de recuperación en local con un solo fichero de pesos cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (Recall@k, nDCG), MTEB ni comparaciones con el modelo original en precisión tras la cuantización.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,1 GB y el fichero cuantizado int8 es sustancialmente menor que los pesos originales en fp32, por lo que la inferencia cabe holgadamente en CPU.
- GPU recomendadas: no necesarias; el caso de uso declarado es transformers.js en navegador o Node.js, donde la ejecución es en CPU (WebAssembly o WebGPU opcional).
- Cabe en cualquier GPU de consumo y en entornos sin GPU; no se requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: transformers.js con `dtype: "q8"`; onnxruntime (Python, C++, JS) cargando `onnx/model_quantized.onnx`; el modelo original en formato PyTorch puede servirse con sentence-transformers o infraestructura de embeddings estándar.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta conversión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| kojesung/multilingual-e5-small-ko-v2-onnx | no disponible | no disponible | ko | Apache-2.0 | ONNX int8 | Copia cuantizada para transformers.js; 0 descargas |
| dragonkue/multilingual-e5-small-ko-v2 | no disponible | no disponible | ko (base multilingue) | Apache-2.0 | safetensors/PyTorch (no confirmado) | Modelo original del que deriva esta copia |
| intfloat/multilingual-e5-small | del orden de 118 M (no confirmado en la informacion) | 512 (no confirmado) | multilingue | MIT (segun la familia E5) | PyTorch, ONNX | Modelo base de la familia E5 small; referencia de calidad multilingue |

Los datos de los modelos comparables no están verificados en la información proporcionada y se indican como referencia de categoría, no como medición.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto ni responde preguntas directamente; debe combinarse con un recuperador y, si se desea respuesta, con un modelo generativo.
- El autor declara el repositorio como copia para prototipos personales, sin garantías de mantenimiento ni soporte.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación comunitaria de la calidad de la cuantización.
- La cuantización dinámica int8 puede degradar ligeramente la precisión de los embeddings frente a los pesos originales; no se han publicado evaluaciones de esa pérdida.
- El campo `language` declara únicamente coreano; el comportamiento en otros idiomas no está verificado en esta copia aunque el modelo base sea multilingüe.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo original, no documentado en esta ficha.
- Como todo modelo de recuperación, puede producir rankings erróneos por similitud superficial; conviene validar con un conjunto de evaluación propio antes de desplegar.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige conservar los avisos de licencia y atribución correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kojesung/multilingual-e5-small-ko-v2-onnx
- Modelo base: https://huggingface.co/dragonkue/multilingual-e5-small-ko-v2
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Herramienta de exportación ONNX (optimum): https://huggingface.co/docs/optimum/exporters/onnx/usage_guides/export_a_model
- Familia Multilingual E5 (referencia de la arquitectura): https://huggingface.co/intfloat/multilingual-e5-small
