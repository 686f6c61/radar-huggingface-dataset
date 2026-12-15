# brhncck/gallery-ai-siglip2

## Resumen
`brhncck/gallery-ai-siglip2` es un repositorio de modelos derivados de SigLIP 2 (Google) preparados para ejecutarse en dispositivos moviles dentro de la aplicacion Gallery AI. Incluye dos variantes: SigLIP 2 B/32 a 256 px para Android y SigLIP 2 B/16 a 256 px para iPhone. El modelo resuelve busqueda de imagenes por texto en el propio telefono, sin depender de la nube, mediante embeddings conjuntos de imagen y texto.

La arquitectura subyacente es SigLIP 2, un modelo de vision-lenguaje con codificador de vision tipo ViT y codificador de texto, entrenado con perdida sigmoidea. Ambas variantes tienen 256 px de resolucion de entrada y producen embeddings de 768 dimensiones. El repositorio no contiene pesos en formato convencional (safetensors), sino artefactos optimizados: ONNX con cuantizacion de 4 bits y 8 bits para el lado de texto, y paquetes Core ML con pesos de 8 bits para el lado de vision en iPhone.

Es relevante porque muestra un flujo completo de despliegue en el borde: exportacion a ONNX y Core ML, cuantizacion selectiva, recorte de la tabla de embeddings de tokens y verificacion de fidelidad frente al modelo original. Todo el material es Apache 2.0, igual que los modelos base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT para vision + codificador de texto), exportado a ONNX y Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | ONNX: 4 bits en MatMulNBits con `accuracy_level` 4 (computo en int8); Core ML: pesos lineales en 8 bits por canal de salida, activaciones float16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), Core ML (`.mlmodel`, `.weight.bin`), tabla de tokens binaria (`.bin`), tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento
SigLIP 2 es un modelo de vision-lenguaje con dos torres: un Vision Transformer que procesa la imagen y un codificador de texto que procesa la consulta. El entrenamiento original de Google utiliza una perdida sigmoidea sobre pares imagen-texto, lo que permite obtener embeddings alineados en un espacio comun de 768 dimensiones. En este repositorio no se ha reentrenado nada: se parte de `google/siglip2-base-patch32-256` y `google/siglip2-base-patch16-256` (y de sus exportaciones ONNX de `onnx-community`) y se aplican transformaciones de despliegue.

Las optimizaciones son especificas de produccion movil. En el lado de texto se elimina la tabla de embeddings de tokens del grafo ONNX y se sustituye por una entrada `token_rows` de forma `[batch, 64, 768]` en float32, de modo que solo se leen las 64 filas que una consulta necesita. La tabla completa se reduce a las 183.541 filas alcanzables por consultas en minusculas, cuantizadas a int8 con escala por fila. En el lado de vision de iPhone se convierte el `SiglipVisionModel` a un ML Program de iOS 18 con activaciones float16 y pesos lineales en 8 bits simetricos por canal de salida. Segun la model card, sobre 3.600 fotos de Crossmodal-3600 los embeddings del modelo Core ML alcanzan una similitud coseno media de 0,9994 frente al modelo float32 (minimo 0,990) y el 95% de las fotos conservan el vecino mas cercano. En un Apple M4 la inferencia tarda 5,6 ms por foto, con todas las operaciones en el Neural Engine.

## Capacidades
- Generacion de embeddings de imagen y de texto en un espacio comun para busqueda multimodal.
- Busqueda de fotos por consulta textual en el dispositivo, sin conexion a servicios externos.
- Clasificacion zero-shot de imagenes mediante comparacion de embeddings con etiquetas textuales.
- Recuperacion de imagenes similares (vecino mas cercano) a partir de una foto de referencia.
- Ejecucion en Android mediante ONNX Runtime y en iPhone mediante Core ML y Neural Engine.
- Tokenizacion SentencePiece compartida entre las variantes B/32 y B/16 (mismo `tokenizer.model`, SHA-256 `61a7b147…d4c8e2`).
- No es un modelo generativo: no produce texto, codigo ni razonamiento multi-paso, y no soporta tool calling ni agentes.

## Casos de uso
- Busqueda de fotos en galerias moviles: la aplicacion calcula embeddings de las fotos con el modelo de vision y los de la consulta con el modelo de texto; la busqueda se resuelve por similitud coseno en el propio telefono, sin enviar imagenes a la nube.
- Clasificacion zero-shot en el borde: para etiquetar fotos por categorias definidas como texto (por ejemplo, "recibo", "documento", "paisaje"), se comparan los embeddings de la imagen con los de las etiquetas, sin entrenar un clasificador nuevo.
- Deduplicacion y agrupacion de fotos: los embeddings permiten detectar imagenes casi identicas o agrupar rafagas por similitud, usando el vecino mas cercano sobre los embeddings almacenados.
- Filtrado previo en pipelines de datos: en un servidor se puede usar la variante ONNX para puntuar y filtrar grandes lotes de imagenes por relevancia respecto a una consulta antes de un procesamiento mas costoso.
- Prototipado rapido de buscadores multimodales: el repositorio ofrece grafos ONNX listos para ejecutar con ONNX Runtime junto con el tokenizador, lo que simplifica montar una demo local de recuperacion texto-imagen.
- Aplicaciones de accesibilidad: descripcion y localizacion de fotos mediante consultas textuales en dispositivos sin conexion, aprovechando que todo el calculo ocurre en el terminal.
- Evaluacion de cuantizacion: el material sirve como referencia para medir el impacto de la cuantizacion int8 y de 4 bits sobre la calidad de recuperacion, con las cifras de fidelidad ya publicadas en la model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo. La model card si aporta metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Similitud coseno media frente a float32 (Core ML B/16, Crossmodal-3600) | 0,9994 |
| Similitud coseno minima frente a float32 | 0,990 |
| Fotos que conservan el vecino mas cercano | 95% |
| Latencia de inferencia de vision en Apple M4 | 5,6 ms por foto |

## Requisitos de hardware
- Inferencia en movil: disenado para Android (ONNX Runtime) y iPhone con Neural Engine (Core ML, iOS 18); el paquete Core ML de vision ocupa unos 93,4 MB en pesos.
- Repo completo: 0,6 GB, incluyendo ambos lados (vision y texto) de las dos variantes.
- GPU de escritorio o servidor: no disponible; no se publican requisitos de VRAM ni GPU recomendadas.
- Cabe en GPU de consumo: no disponible como dato explicito, aunque los tamanos de los artefactos (decenas de MB por componente) son compatibles con equipos modestos.
- Opciones de despliegue: ONNX Runtime (Android y servidor) y Core ML (iOS); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings.
- Throughput: 5,6 ms por foto en Apple M4 con el modelo Core ML de vision; no hay datos de throughput para el lado de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `brhncck/gallery-ai-siglip2` (este) | no disponible | no disponible | Apache 2.0 | Hugging Face, artefactos ONNX y Core ML |
| `google/siglip2-base-patch16-256` | base (tamano no detallado) | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| `google/siglip2-base-patch32-256` | base (tamano no detallado) | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| `onnx-community/siglip2-base-patch16-256-ONNX` | base | no disponible | Apache 2.0 | Hugging Face, exportacion ONNX |

La diferencia principal frente a los modelos base es el formato y la optimizacion para movil: este repositorio entrega grafos ONNX recortados, tablas de tokens comprimidas y paquetes Core ML, mientras que los originales de Google y `onnx-community` sirven como punto de partida en float32 o cuantizacion generica. No se dispone de datos de rendimiento comparativo entre variantes mas alla de las metricas de fidelidad citadas.

## Limitaciones y advertencias
- Los embeddings de B/32 y B/16 no son compatibles entre si: las fotos indexadas con un modelo no se pueden buscar con el otro, segun advierte la model card.
- La tabla de tokens se recorta a las 183.541 filas alcanzables por consultas en minusculas; los identificadores fuera de ese conjunto leen la fila del token desconocido, lo que puede degradar consultas con caracteres o mayusculas no contemplados.
- El modelo es de recuperacion, no generativo: no responde preguntas ni genera descripciones; solo produce embeddings.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver resultados poco relevantes si la consulta queda fuera de la distribucion de entrenamiento.
- No se documentan sesgos conocidos ni cobertura de idiomas; la model card no especifica que idiomas maneja el tokenizador ni el codificador de texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y las atribuciones de los modelos base de Google.
- La variante Core ML esta fijada a iOS 18 y a iPhone con Neural Engine; en otros dispositivos no se garantiza el rendimiento indicado.
- El repositorio tiene muy poca traccion (6 descargas, 0 likes) y no incluye pipeline declarado, por lo que la integracion requiere trabajo manual con los archivos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/brhncck/gallery-ai-siglip2
- Modelo base B/32: https://huggingface.co/google/siglip2-base-patch32-256
- Modelo base B/16: https://huggingface.co/google/siglip2-base-patch16-256
- Exportacion ONNX B/32: https://huggingface.co/onnx-community/siglip2-base-patch32-256-ONNX
- Exportacion ONNX B/16: https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
