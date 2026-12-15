# alphaedge-ai/siglip2-so400m-patch16-512-sin-32768

## Resumen

`siglip2-so400m-patch16-512-sin-32768` es una version reducida ("trimmed") del codificador vision-lenguaje `google/siglip2-so400m-patch16-512`, publicada por `alphaedge-ai` y optimizada especificamente para sinhala. La reduccion se ha realizado mediante truncado de vocabulario: el vocabulario original de 256.000 tokens se recorta a 32.768 tokens, lo que elimina el 87,20 % de las entradas y reduce el numero de parametros de 1.136.555.698 a 879.392.434 (un 22,63 % menos). El objetivo es disminuir la huella de memoria del modelo manteniendo un comportamiento cercano al original en la lengua seleccionada.

El modelo conserva la arquitectura SigLIP 2 (par de codificadores de vision y texto con entrenamiento contrastivo tipo sigmoide) y el mismo tamanio de parche (patch 16) y resolucion de entrada (512) que el modelo base. Se distribuye en formato `safetensors` con integracion en `sentence-transformers` y `transformers`, y se usa tanto para clasificacion de imagenes zero-shot como para calculo de similitud texto-imagen mediante embeddings. Su licencia es Apache 2.0 y el repositorio ocupa 3,5 GB.

La relevancia de esta ficha radica en que muestra el patron de "trimming" aplicado a codificadores multilingues: un modelo de 879 millones de parametros con vocabulario recortado que cabe en GPU de gama media y que sirve para tareas de recuperacion y clasificacion visual en sinhala, aunque degrada su rendimiento fuera de ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (par de codificadores vision y texto, entrenamiento contrastivo sigmoide) |
| Parametros totales | 879.392.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; ventana de texto no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | sinhala (si) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamanio del repositorio | 3,5 GB |
| Tamanio de parche | 16 |
| Resolucion de entrada | 512 |
| Vocabulario | 32.768 tokens (original: 256.000) |
| Modelo base | google/siglip2-so400m-patch16-512 |
| Libreria | sentence-transformers |
| Tarea (pipeline) | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo es un SigLIP 2, es decir, un codificador vision-lenguaje formado por dos torres (una de vision y otra de texto) que se entrenan de forma contrastiva con una funcion de perdida sigmoide en lugar de softmax. La variante `so400m` corresponde a un tamano de aproximadamente 400 millones de parametros por torre en el modelo original; el recorte de vocabulario afecta principalmente a la matriz de embeddings de la torre de texto. El parche de vision es de 16x16 y la resolucion de entrada es 512, lo que determina el coste computacional de la rama visual.

El proceso de "trimming" consistio en reducir el vocabulario de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en sinhala. Para decidir que tokens conservar se minaron 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`. Segun la model card, el modelo recortado deberia comportarse de forma similar al original con solo 32.768 tokens y una huella de memoria mucho menor, pero puede degradarse en otros idiomas porque se eliminaron tokens no usados en la lengua seleccionada. No se documenta en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o calibracion tras el recorte, ni datos sobre el numero de tokens de entrenamiento originales de SigLIP 2.

## Capacidades

- Clasificacion de imagenes zero-shot: permite asignar una imagen a un conjunto de etiquetas candidatas en sinhala sin entrenamiento especifico.
- Calculo de similitud texto-imagen mediante embeddings: genera vectores para imagenes y textos y calcula su similitud coseno.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual (y viceversa) en sinhala.
- Codificacion de imagenes a resolucion 512 con parches de 16x16.
- Integracion con `sentence-transformers` (`encode`, `similarity`) y con el pipeline `zero-shot-image-classification` de `transformers`.
- Capacidad multilingue limitada: el vocabulario recortado esta orientado a sinhala, por lo que el soporte de otros idiomas es residual.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni modo de pensamiento: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en sinhala: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas escritas en sinhala para etiquetar fotos de producto, escenas o documentos sin entrenar un clasificador especifico.
- Busqueda visual en sinhala: indexar embeddings de imagenes y consultar con descripciones textuales en sinhala para construir un buscador multimodal en una aplicacion web.
- Moderacion de contenido visual: comparar imagenes subidas por usuarios con un conjunto de etiquetas de categoria en sinhala para filtrar contenido antes de la revision humana.
- Organizacion de archivos multimedia: generar embeddings de imagenes y agruparlas por similitud con descripciones en sinhala para clasificar bibliotecas de fotos o archivos de una organizacion.
- Recuperacion aumentada en aplicaciones de comercio: asociar imagenes de catalogo con descripciones en sinhala para mejorar la busqueda de productos cuando el usuario consulta en ese idioma.
- Etiquetado de datasets: preetiquetar imagenes con etiquetas zero-shot en sinhala antes de una anotacion humana, reduciendo el coste de construccion de conjuntos de datos.
- Sistemas de accesibilidad: generar descripciones o etiquetas en sinhala para imagenes y alimentar lectores de pantalla o interfaces de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de reduccion (vocabulario de 256.000 a 32.768 tokens, 22,63 % menos parametros) y la afirmacion cualitativa de que el modelo recortado deberia rendir de forma similar al original en sinhala, sin cifras de MMLU, ImageNet, retrieval u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,5 GB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 1,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; A100, H100 o L40S si se necesita alto throughput en lote.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con margen amplio; en tarjetas de 4-8 GB puede requerir fp16 y lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de zero-shot-image-classification), `sentence-transformers`, y servidores de embeddings compatibles con la API de sentence-transformers; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-so400m-patch16-512-sin-32768 | 879.392.434 | 32.768 | imagen 512, patch 16 | apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch16-512 | 1.136.555.698 | 256.000 | imagen 512, patch 16 | no disponible en la informacion | Hugging Face |
| SigLIP 2 (familia, otras variantes de tamano) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa es con el modelo base: el recortado tiene un 22,63 % menos de parametros y un vocabulario un 87,20 % menor, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento para comparar numericamente con el original ni con otras variantes de SigLIP 2.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no frecuentes en sinhala, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.
- No hay benchmarks publicados que confirmen la afirmacion de rendimiento similar al modelo original en sinhala.
- Es un modelo de embeddings y clasificacion, no generativo: no sirve para tareas de generacion de texto, razonamiento o agentes.
- Riesgo de sesgo heredado del modelo base y de los datos de minado (`lbourdois/fineweb-2-trimming`); no se documenta analisis de sesgos.
- La seleccion de tokens se baso en 200.000 textos, una muestra limitada que puede no representar todos los dominios del sinhala.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las obligaciones de la licencia del modelo base y de los datos de minado.
- El modelo tiene muy poca traccion en el Hub (34 descargas, 0 likes) y no se documenta mantenimiento ni soporte del autor.
- No se especifica la longitud maxima de texto de la torre de texto, lo que limita planificar consultas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-sin-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
