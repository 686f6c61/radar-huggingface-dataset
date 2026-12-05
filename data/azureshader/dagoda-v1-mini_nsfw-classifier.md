# azureshader/dagoda-v1-mini_nsfw-classifier

## Resumen

Dagoda V1-mini es un clasificador de imagenes para moderacion de contenido desarrollado por el usuario azureshader (publicado originalmente bajo el identificador imperialwool). Se trata de un fine-tuning de google/siglip-base-patch16-384, un modelo vision-lenguaje de tipo SigLIP con resolucion de entrada de 384x384 pixeles. El modelo resuelve la tarea de clasificar imagenes en tres categorias: contenido seguro, contenido NSFW y contenido gore, lo que lo hace util como filtro automatizado en plataformas que reciben imagenes generadas por usuarios.

Con 93,18 millones de parametros y un tamano de repositorio de 0,7 GB, es un modelo ligero que puede ejecutarse en hardware modesto. El autor lo describe explicitamente como "un experimento" y declara una precision global del 96,78% sobre una muestra de 4936 imagenes, con un conjunto de entrenamiento de 32905 imagenes. Su relevancia actual radica en la necesidad creciente de herramientas de moderacion automatizada de bajo coste computacional para plataformas sociales, foros y servicios de generacion de imagenes.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas, aunque el modelo esta marcado como no apto para todas las audiencias por la naturaleza de su tarea. No se dispone de informacion sobre los idiomas soportados, ya que la tarea es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision transformer con emparejamiento imagen-texto), base patch16-384 |
| Parametros totales | 93.178.371 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual definido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolucion de entrada | 384x384 pixeles |
| Clases de salida | safe, nsfw, gore |
| Tamano del repositorio | 0,7 GB |
| Modelo base | google/siglip-base-patch16-384 |
| Libreria | transformers |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo parte de google/siglip-base-patch16-384, un vision transformer con atencion sigmoidea (SigLIP) que fue preentrenado por Google para alinear representaciones de imagen y texto. SigLIP sustituye la funcion de perdida softmax contrastiva de CLIP por una perdida sigmoide por pares, lo que permite entrenar con lotes mas grandes y mejora la eficiencia en la clasificacion zero-shot. La variante base-patch16-384 emplea parches de 16x16 pixeles sobre imagenes de 384x384, lo que produce 576 tokens visuales por imagen.

El autor realizo un fine-tuning supervisado sobre un conjunto de 32905 imagenes etiquetadas en tres clases (safe, nsfw, gore) y evaluo sobre una muestra de 4936 imagenes. No se especifican en la informacion disponible el numero de epocas, la tasa de aprendizaje, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o balanceo de clases. Tampoco se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, algo esperable en un modelo de clasificacion visual. La innovacion principal es el aprovechamiento de un backbone SigLIP preentrenado para una tarea de moderacion de contenido con solo tres clases, lo que reduce el coste de entrenamiento frente a entrenar desde cero.

## Capacidades

- Clasificacion de imagenes en tres categorias: contenido seguro (safe), contenido NSFW y contenido gore.
- Deteccion de contenido explicito y violencia grafica en imagenes de entrada a resolucion 384x384.
- Integracion con la libreria transformers mediante el pipeline de image-classification.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de audio o video.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Moderacion automatica en plataformas de contenido generado por usuarios: el modelo puede filtrar imagenes subidas por usuarios antes de su publicacion, clasificando en safe, nsfw o gore con una precision declarada del 96,78%, lo que reduce la carga de moderadores humanos.
- Pre-filtrado en pipelines de generacion de imagenes: integrado como paso previo a la entrega de imagenes generadas por modelos de difusion, permite bloquear resultados no deseados antes de mostrarlos al usuario final.
- Moderacion de foros y comunidades: el bajo coste computacional (93 millones de parametros) permite desplegar el modelo en CPU o GPU de gama baja para procesar grandes volumenes de imagenes en tiempo casi real.
- Limpieza de datasets de entrenamiento: util para filtrar automaticamente conjuntos de datos de imagenes antes de entrenar otros modelos, eliminando contenido NSFW o gore que podria sesgar o comprometer el entrenamiento.
- Proteccion infantil en plataformas educativas: como capa de deteccion temprana en entornos escolares o infantiles, bloqueando contenido inapropiado en galerias y adjuntos.
- Investigacion en moderacion de contenido: al ser un modelo ligero con licencia Apache 2.0, sirve como linea base reproducible para experimentos academicos sobre deteccion de contenido nocivo.
- Integracion en APIs de validacion de imagenes: mediante el pipeline de transformers, se puede exponer como servicio REST que valide imagenes en aplicaciones moviles o web antes de su almacenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precision global (Validation Accuracy) | 96,78% |
| Muestra de evaluacion | 4936 imagenes |
| Imagenes de entrenamiento | 32905 |

Desglose por clase:

| Clase | Precision | Recall | F1-score | Numero de muestras |
|---|---|---|---|---|
| safe | 95,88% | 96,31% | 96,09% | 2031 |
| nsfw | 96,34% | 95,86% | 96,10% | 2030 |
| gore | 99,89% | 100,00% | 99,94% | 875 |

No se han publicado resultados comparativos con otros modelos de moderacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (93 millones de parametros, aproximadamente 0,37 GB de pesos mas activaciones); en FP16 aproximadamente 0,19 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo es tan pequeno que no aprovecha la capacidad de las GPU de gama alta.
- Cabe en cualquier GPU consumer, incluidas GTX 1050 Ti, RTX 2060, RTX 3050 y superiores; tambien puede ejecutarse en CPU con latencia aceptable para volumenes moderados.
- Opciones de despliegue: transformers pipeline (image-classification), Hugging Face Inference Endpoints (tag endpoints_compatible), ONNX Runtime, y potencialmente llama.cpp no aplica por ser modelo de vision; vLLM y TGI no estan orientados a clasificacion de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU (cientos de imagenes por segundo en A100) y decenas por segundo en CPU, aunque estas cifras no estan verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azureshader/dagoda-v1-mini_nsfw-classifier | 93,18 M | 384x384 | 96,78% accuracy (declarado) | Apache 2.0 | Hugging Face |
| google/siglip-base-patch16-384 (modelo base) | ~93 M | 384x384 | no disponible para esta tarea especifica | Apache 2.0 | Hugging Face |
| Clasificadores NSFW genericos basados en CLIP | variable | variable | no disponible | variable | Hugging Face |

No se dispone de datos comparativos verificados con otros clasificadores NSFW en la informacion proporcionada. El modelo base SigLIP no esta especializado en moderacion, por lo que la comparacion directa no es significativa sin un fine-tuning equivalente.

## Limitaciones y advertencias

- El autor indica que el modelo no separa las categorias "questionable"/"sexy" de "nsfw", por lo que algunas imagenes pueden clasificarse como nsfw de forma conservadora.
- Puede producir falsos positivos en memes, segun advierte el autor en la model card.
- La precision declarada del 96,78% no ha sido verificada de forma independiente (verified: false en el model-index).
- El modelo fue descrito por el autor como "un experimento", sin garantias de robustez en produccion.
- No se documentan sesgos conocidos, pero al ser un fine-tuning sobre un dataset no descrito, pueden existir sesgos en la composicion del conjunto de entrenamiento (posible sobrerrepresentacion de ciertos tipos de contenido).
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador, no un generador), pero si existe riesgo de clasificaciones erroneas en imagenes ambiguas o de baja calidad.
- No se dispone de informacion sobre el rendimiento en imagenes de distintas culturas, etnias o contextos, lo que puede generar disparidades.
- La licencia Apache 2.0 permite uso comercial, pero el contenido de la tarea (NSFW/gore) puede estar sujeto a regulaciones locales; el modelo esta marcado como not-for-all-audiences.
- No se dispone de informacion sobre cuantizacion ni sobre optimizaciones para despliegue en produccion.
- El modelo solo clasifica imagenes; no procesa texto ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/azureshader/dagoda-v1-mini_nsfw-classifier
- Modelo base: https://huggingface.co/google/siglip-base-patch16-384
- Repositorio original referenciado en la model card: https://huggingface.co/imperialwool/dagoda-v1-nsfw-classifier
- Paper de SigLIP: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
