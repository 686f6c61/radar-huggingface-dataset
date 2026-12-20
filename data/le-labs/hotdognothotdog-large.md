# Le-Labs/HotDogNotHotDog-Large

## Resumen

HotDogNotHotDog-Large es un clasificador binario de imagenes especializado en distinguir perritos calientes de lo que no lo son, desarrollado por Le-Labs. Se trata de un ajuste fino (fine-tuning) del modelo de vision-lenguaje google/siglip2-so400m-patch14-384, un encoder SigLIP 2 de aproximadamente 428 millones de parametros, adaptado a una tarea de clasificacion de una sola etiqueta con dos clases (hot dog / not hot dog).

El modelo resuelve un problema deliberadamente acotado —el clasico chiste de la serie Silicon Valley— pero lo hace con rigor metodologico: el autor publica una evaluacion sobre 734 imagenes etiquetadas manualmente, con intervalos de confianza por bootstrap y comparaciones estadisticas frente a otros clasificadores de perritos calientes del Hub y frente al propio SigLIP 2 en modo zero-shot. Segun la model card, alcanza un 94,5 % de balanced accuracy, superando al mejor modelo de la Hub en 18,9 puntos y al SigLIP 2 zero-shot en 2,6 puntos (p = 0,035).

Es relevante ahora por dos motivos: demuestra como un modelo fundacional de vision de 428M puede especializarse con un dataset pequeno y bien etiquetado, y ofrece una comparativa reproducible y estadisticamente honesta que sirve como plantilla de evaluacion para clasificadores de dominio especifico. El modelo se distribuye en formato ONNX y safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (SigLIP 2 So400m, patch 14, resolucion 384) con cabeza de clasificacion binaria |
| Parametros totales | 428.226.753 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (ONNX); safetensors en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-so400m-patch14-384, un encoder de vision SigLIP 2 con parches de 14x14 y entrada de 384x384 pixeles. Sobre esa base se ha realizado un ajuste fino supervisado para una tarea de clasificacion binaria: predecir si una imagen contiene un perrito caliente o no. La entrada esperada es una imagen RGB redimensionada (squash, sin recorte) a 384x384; en ONNX el tensor de entrada se denomina `pixel_values`.

El entrenamiento utiliza el dataset Le-Labs/HotDogNotHotDog-Dataset, con reglas de etiquetado documentadas en su archivo LABELING.md. La model card define con precision que cuenta como hot dog (salchicha real dentro de un pan, con o sin toppings, entera o mordida, incluida bratwurst en pan) y que no (salchicha sin pan, corn dogs, pigs in a blanket, subs, banh mi, burritos, platanos en pan, y cualquier dibujo, cartel, juguete o disfraz). No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, algo por otra parte poco habitual en clasificacion de imagenes.

La innovacion destacable no es arquitectonica sino metodologica: el autor publica una evaluacion con 734 imagenes etiquetadas a mano (193 hot dogs, 541 no), balanced accuracy con intervalos de confianza al 95 % por bootstrap (2.000 remuestreos) y p-valores de un bootstrap pareado estratificado por clase (4.000 remuestreos). Ademas, se re-puntuan todas las variantes de formato (safetensors fp32, ONNX fp32 y ONNX fp16) sobre el mismo conjunto de test.

## Capacidades

- Clasificacion binaria de imagenes: distingue hot dog frente a not hot dog con una unica etiqueta de salida.
- Deteccion de falsos positivos en alimentos visualmente parecidos: la model card reporta una tasa de falsos positivos del 3,8 % sobre look-alikes (salchichas sin pan, corn dogs, etc.).
- Calibracion moderada: error de calibracion esperado (ECE) de 0,069, mejor que los modelos comparados de la Hub.
- Inferencia en dos formatos: PyTorch/safetensors y ONNX (fp32 y fp16), con precision practicamente identica entre formatos (94,5 % vs 94,4 % vs 94,3 %).
- Entrada de imagen RGB a 384x384 con redimensionado squash.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un clasificador de vision.

## Casos de uso

- Moderacion de contenido gastronomico en plataformas de recetas o redes sociales: el modelo puede filtrar automaticamente imagenes etiquetadas como "hot dog" para clasificarlas, indexarlas o moderarlas, gracias a su balanced accuracy del 94,5 % y a su baja tasa de falsos positivos en alimentos parecidos.
- Automatizacion de menus y catalogos de food delivery: integrar el clasificador en un pipeline de ingestion de imagenes de restaurantes para etiquetar productos como hot dog o no hot dog antes de la revision humana, reduciendo el trabajo manual.
- Control de calidad en cadenas de comida rapida: verificar que las fotos de producto publicadas corresponden realmente a un perrito caliente en pan y no a otro producto (corn dog, sub, burrito), usando la definicion estricta de etiquetado del dataset.
- Filtrado en buscadores de imagenes o apps de recetas: clasificar resultados de busqueda para separar recetas de hot dogs de platos visualmente similares, aprovechando el ECE de 0,069 para umbralizar con confianza.
- Demo educativa o prueba de concepto de clasificacion de dominio especifico: servir como ejemplo reproducible de fine-tuning de SigLIP 2 con evaluacion estadistica rigurosa, util en cursos y tutoriales de vision por computador.
- Integracion en dispositivos o servicios ligeros mediante ONNX fp16: el archivo `model_fp16.onnx` ocupa 857 MB y mantiene 94,3 % de balanced accuracy, lo que permite desplegarlo en entornos con recursos limitados o en runtimes ONNX Runtime sin dependencia de PyTorch.
- Investigacion sobre calibracion y comparativas de modelos: el conjunto de test y las comparativas publicadas permiten reutilizar el modelo como baseline en estudios de clasificacion binaria de imagenes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test de 734 imagenes etiquetadas manualmente (193 hot dogs, 541 no hot dogs), umbral 0,5:

| Modelo | Balanced accuracy [IC 95 %] | Hot dogs detectados | Falsas alarmas | Falsas alarmas en look-alikes | ECE |
|---|---|---|---|---|---|
| Le-Labs/HotDogNotHotDog-Large (428M) | 94,5 % [93-96] | 96,4 % [94-99] | 7,4 % [5-10] | 3,8 % | 0,069 |
| google/siglip2-so400m-patch14-384 zero-shot | 91,9 % [89-94] | 89,6 % [85-94] | 5,9 % [4-8] | 1,4 % | 0,025 |
| Le-Labs/HotDogNotHotDog-Base (93M) | 90,5 % [88-93] | 95,3 % [92-98] | 14,4 % [12-17] | 9,5 % | 0,120 |
| Le-Labs/HotDogNotHotDog-Tiny (4M) | 85,2 % [82-88] | 87,0 % [82-91] | 16,6 % [13-20] | 12,5 % | 0,146 |
| GaiusJuliusCeasar/hotdog-not-hotdog | 75,6 % [72-79] | 71,0 % [64-77] | 19,8 % [16-23] | 18,8 % | 0,201 |
| Sharon8y/my_hotdog_model | 73,9 % [70-77] | 49,7 % [43-57] | 2,0 % [1-3] | 1,1 % | 0,248 |
| mschreib28/not_hotdog | 70,6 % [68-73] | 90,7 % [86-94] | 49,5 % [45-54] | 48,1 % | 0,251 |
| osanseviero/hot_dog_or_sandwich | 64,0 % [61-66] | 94,3 % [91-97] | 66,4 % [63-70] | 60,6 % | 0,347 |
| julien-c/hotdog-not-hotdog | 53,7 % [53-55] | 100,0 % [100-100] | 92,6 % [90-95] | 94,0 % | 0,551 |
| chennaiai/my-hotdog-not-hotdog | 53,7 % [53-55] | 100,0 % [100-100] | 92,6 % [90-95] | 94,0 % | 0,551 |
| mschreib28/not_hotdog_vit_base_patch16_224_in21k | 50,0 % [50-50] | 0,0 % [0-0] | 0,0 % [0-0] | 0,0 % | 0,175 |

Diferencias estadisticas reportadas: frente a SigLIP 2 zero-shot, +2,6 puntos (p = 0,035); frente al mejor modelo de la Hub, +18,9 puntos (p < 0,001). Todas las variantes de formato re-puntuadas sobre el mismo test: safetensors fp32 94,5 %, ONNX fp32 94,4 %, ONNX fp16 94,3 %.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los pesos ocupan aproximadamente 1,7 GB, por lo que se necesitan alrededor de 2-3 GB de VRAM incluyendo activaciones y buffers; en ONNX fp16, los pesos ocupan 857 MB y la VRAM necesaria baja a aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (por ejemplo, RTX 3050, RTX 4060, RTX 4090); en entornos de servidor, A100, H100 o L4 funcionan sin problema, aunque el modelo es pequeno para esas GPUs.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con 4 GB o mas de VRAM, e incluso en CPU con ONNX Runtime para cargas ligeras.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo), PyTorch/safetensors con transformers, y servidores de inferencia compatibles con ONNX como Triton Inference Server. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, ya que no son adecuados para un clasificador de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Balanced accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Le-Labs/HotDogNotHotDog-Large | 428M | Imagen 384x384 | 94,5 % | Apache 2.0 | safetensors, ONNX fp32/fp16 |
| Le-Labs/HotDogNotHotDog-Base | 93M | Imagen 384x384 | 90,5 % | Apache 2.0 | No detallado en la informacion |
| Le-Labs/HotDogNotHotDog-Tiny | 4M | Imagen 384x384 | 85,2 % | Apache 2.0 | No detallado en la informacion |
| google/siglip2-so400m-patch14-384 (zero-shot) | 428M aprox. | Imagen 384x384 | 91,9 % | No disponible en la informacion | Modelo base en la Hub |
| GaiusJuliusCeasar/hotdog-not-hotdog | No disponible | No disponible | 75,6 % | No disponible en la informacion | Repo de la Hub |
| osanseviero/hot_dog_or_sandwich | No disponible | No disponible | 64,0 % | No disponible en la informacion | Repo de la Hub |

La comparativa muestra que HotDogNotHotDog-Large supera al modelo base zero-shot en 2,6 puntos y a los clasificadores especializados de la Hub por margenes de entre 9,6 y 41,9 puntos. La familia de Le-Labs ofrece un compromiso claro entre tamano y precision: Tiny (4M) alcanza 85,2 %, Base (93M) 90,5 % y Large (428M) 94,5 %.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero al ser un modelo entrenado sobre un dataset propio y acotado, su rendimiento puede degradarse en dominios visuales alejados de las fotos del dataset (ilustraciones, estilos artisticos, condiciones de iluminacion extremas).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea; la model card reporta un 7,4 % de falsas alarmas y una tasa de deteccion de hot dogs del 96,4 %, por lo que hay un 3,6 % de hot dogs no detectados.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene soporte multilingue; la informacion de idiomas no esta disponible. La clasificacion se limita a imagenes RGB redimensionadas a 384x384 con squash.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. El modelo base google/siglip2-so400m-patch14-384 tiene su propia licencia que conviene verificar antes de uso comercial.
- Caveats para produccion: el umbral recomendado es 0,5 segun la evaluacion publicada; el ECE de 0,069 indica una calibracion aceptable pero no perfecta, por lo que en aplicaciones sensibles conviene recalibrar o revisar umbrales. La definicion de "hot dog" es estricta y puede no coincidir con la del negocio (por ejemplo, excluye corn dogs y salchichas sin pan). El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que su adopcion y mantenimiento son inciertos. No se han publicado datos de latencia ni throughput.
- Formatos no soportados: no se ofrecen pesos GGUF ni cuantizaciones de menor precision que fp16; el despliegue en CPU o dispositivos muy limitados depende de ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/HotDogNotHotDog-Large
- Dataset: https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset
- Reglas de etiquetado (LABELING.md): https://huggingface.co/datasets/Le-Labs/HotDogNotHotDog-Dataset/blob/main/LABELING.md
- Variante Base: https://huggingface.co/Le-Labs/HotDogNotHotDog-Base
- Variante Tiny: https://huggingface.co/Le-Labs/HotDogNotHotDog-Tiny
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Referencia de la serie Silicon Valley (HBO): https://www.hbo.com/silicon-valley/season-4/4-teambuilding-exercise
