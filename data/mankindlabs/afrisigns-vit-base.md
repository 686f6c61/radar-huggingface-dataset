# mankindlabs/AfriSigns-ViT-Base

## Resumen

AfriSigns-ViT-Base es un modelo de clasificacion de imagenes de senales de trafico desarrollado por MANKIND Research Labs (Sandton), obtenido mediante fine-tuning de Google ViT-B/16 (`google/vit-base-patch16-224-in21k`) sobre un subconjunto del dataset Afri-Roadsigns. El modelo clasifica recortes de senales de trafico en 109 categorias y esta orientado a investigacion sobre reconocimiento de senales en entornos africanos, no a la toma de decisiones de conduccion.

Con 85,9 millones de parametros, arquitectura Vision Transformer con parches de 16x16 y entrada de 224x224 pixeles, el checkpoint alcanza un 90,73% de accuracy y un macro F1 de 0,4232 en el split de test (9.784 imagenes). La brecha entre ambas metricas refleja un fuerte desequilibrio de clases: las senales de direccion generica representan 46.081 de las primeras 100.000 muestras del dataset, por lo que el rendimiento por clase es muy desigual.

Su relevancia radica en que aborda un nicho poco cubierto (senalizacion vial africana) con un modelo ligero y desplegable en infraestructura modesta, aunque con limitaciones importantes de licencia y de generalizacion geografica que deben tenerse en cuenta antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch size 16, resolucion de entrada 224x224) |
| Parametros totales | 85.882.477 (85,9 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones de terceros no documentadas) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | No disponible (la model card indica que CC BY-SA 4.0 describe el dataset, no los pesos) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Google ViT-B/16 preentrenado en ImageNet-21k y se ajusta como clasificador de imagenes con 109 clases de salida. El procesador de imagenes prepara entradas de 224x224 pixeles, que se dividen en parches de 16x16 proyectados a un transformer encoder estandar. No se documentan innovaciones adicionales como atencion lineal, decodificacion especulativa ni mecanismos híbridos.

El entrenamiento se realizo sobre las primeras 100.000 filas del dataset Afri-Roadsigns (revision `97620a8d94e1c4b0cb7d77a15e5955d13c750b1b`), con filtros de tamano minimo de senal de 64 pixeles y al menos 20 ejemplos de entrenamiento por clase retenida. La division train/validation/test se hizo agrupando por senal fisica mediante el hash SHA-256 de `sign_id` modulo 10 (0 para test, 1 para validacion, 2-9 para entrenamiento), lo que evita fuga de datos entre splits de la misma senal. El split final de entrenamiento contiene 78.769 imagenes. Se realizo fine-tuning durante 3 epocas con batch efectivo de 128 y learning rate de 2e-5, seleccionando el checkpoint por macro F1 de validacion. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador.

## Capacidades

- Clasificacion de imagenes de recortes de senales de trafico en 109 categorias.
- Prediccion de etiqueta unica con puntuaciones de confianza ordenables (`top_k`).
- Entrada esperada: recorte de una sola senal, no escenas de calle completas.
- Capacidad de devolver una etiqueta incluso cuando no hay ninguna senal presente (no hay clase de rechazo explicita).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No predice ubicacion de la senal ni el texto impreso en ella.

## Casos de uso

- Investigacion academica sobre reconocimiento de senalizacion vial africana: el modelo sirve como linea base reproducible para comparar tecnicas de vision por computador en dominios geograficos poco representados, dado que el split agrupa por senal fisica y evita fuga de datos.
- Anotacion asistida de datasets de senales: en pipelines de etiquetado humano, el modelo puede preclasificar recortes con `top_k` para que un anotador revise y corrija, reduciendo el coste de etiquetado manual en las clases mas frecuentes.
- Analisis de calidad y cobertura de datos: ejecutando el modelo sobre muestras de un corpus, los errores por clase senalan que categorias estan subrepresentadas o son ambiguas, util para priorizar la recoleccion de datos.
- Prototipado de sistemas de inventario vial: combinado con un detector de senales (que recorte cada senal), el clasificador puede etiquetar recortes para estudios de inventario de senalizacion en municipios o carreteras, siempre en fase de investigacion y con revision humana.
- Filtrado de imagenes en estudios de movilidad: para separar recortes que contienen senales de trafico de los que no, aunque la ausencia de clase de rechazo obliga a fijar umbrales de confianza y validar manualmente.
- Evaluacion comparativa de backbones de vision: por su tamano reducido (85,9 M parametros) y su formato transformers estandar, es util como referencia ligera frente a modelos mayores en experimentos de eficiencia y precision en dominios especificos.

## Benchmarks y rendimiento

| Split | Imagenes | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Validacion | 9.843 | 90,66% | 0,4097 |
| Test | 9.784 | 90,73% | 0,4232 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los splits de validacion y test del propio dataset. La model card advierte explicitamente que la accuracy del 90,7% no debe interpretarse como rendimiento uniforme por tipo de senal, dado el desequilibrio de clases (las senales de direccion generica suponen 46.081 de las primeras 100.000 muestras).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en FP32 (85,9 M parametros x 4 bytes), alrededor de 0,2 GB en FP16/BF16, mas el overhead de activaciones y del procesador de imagenes (tipicamente por debajo de 1 GB en total para inferencia por lotes pequenos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card), servidores de inferencia compatibles con transformers (por ejemplo TGI), exportacion a ONNX mediante `optimum` para despliegue en edge. No se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama, al tratarse de un modelo de vision y no de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera inferencia en decenas de milisegundos por imagen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| AfriSigns-ViT-Base | 85,9 M | Clasificacion de senales (109 clases) | Imagen 224x224 | 90,73% accuracy, 0,4232 macro F1 en test | No disponible |
| google/vit-base-patch16-224-in21k | 85,8 M | Clasificacion de imagenes generica (ImageNet-21k) | Imagen 224x224 | No comparable (otras clases) | No disponible en la informacion proporcionada |
| Modelos especificos de senales (GTSRB, etc.) | No disponible | Clasificacion de senales europeas | Imagen variable | No disponible | No disponible |

La comparativa con alternativas concretas de clasificacion de senales africanas no esta disponible en la informacion proporcionada. El modelo base de Google es el punto de partida directo del fine-tuning, pero sus clases (ImageNet-21k) no son comparables con las 109 categorias de senales.

## Limitaciones y advertencias

- Licencia no declarada para los pesos: la model card indica que CC BY-SA 4.0 corresponde al dataset Afri-Roadsigns, no a una licencia de los pesos. El uso comercial queda en zona incierta hasta que el autor lo aclare.
- No apto para decisiones de conduccion: la model card lo prohibe explicitamente; es un modelo de investigacion.
- Fuerte desequilibrio de clases: el macro F1 (0,4232) es muy inferior a la accuracy (90,73%), lo que indica que muchas clases minoritarias tienen un rendimiento bajo. No debe asumirse un 90% de acierto por tipo de senal.
- Sesgo de seleccion de datos: las filas originales estaban ordenadas por calidad, por lo que la muestra puede sobrerrepresentar imagenes mas nitidas y con mejores condiciones de captura.
- Generalizacion geografica no medida: el split retiene `sign_id`, no regiones ni paises; el rendimiento en zonas no vistas no esta evaluado.
- Sin clase de rechazo: el modelo devuelve una etiqueta aunque no haya ninguna senal en la imagen, lo que exige umbrales de confianza y validacion adicional en cualquier pipeline real.
- Entrada restringida a recortes de una sola senal: no esta disenado para escenas completas ni para localizacion de senales.
- No predice ubicacion ni texto de la senal, solo la categoria.
- Riesgo de alucinacion de etiqueta: al carecer de mecanismo de absteccion, las predicciones de baja confianza pueden ser incorrectas sin senalizacion clara al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mankindlabs/AfriSigns-ViT-Base
- Organizacion MANKIND Research Labs: https://huggingface.co/mankindlabs
- Dataset Afri-Roadsigns: https://huggingface.co/datasets/mankindlabs/afri-roadsigns
- Revision del dataset usada en entrenamiento: https://huggingface.co/datasets/mankindlabs/afri-roadsigns/tree/97620a8d94e1c4b0cb7d77a15e5955d13c750b1b
- Modelo base Google ViT-B/16: https://huggingface.co/google/vit-base-patch16-224-in21k
