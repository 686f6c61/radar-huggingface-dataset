# mankindlabs/AfriSigns-ViT-Base

## Resumen

AfriSigns-ViT-Base es un modelo de clasificacion de imagenes desarrollado por MANKIND Research (organizacion mankindlabs) mediante fine-tuning de Google ViT-B/16 sobre un subconjunto del dataset Afri-Roadsigns. El modelo clasifica recortes de senales de trafico en 109 categorias y esta disenado especificamente para senaletica vial africana, un dominio poco cubierto por los clasificadores genericos entrenados con datos europeos o norteamericanos. Cuenta con 85.882.477 parametros y un repositorio de 0,3 GB en formato safetensors.

La relevancia del modelo reside en su especializacion: parte del checkpoint google/vit-base-patch16-224-in21k y se ajusta durante tres epocas sobre 78.769 imagenes de entrenamiento, alcanzando un 90,73% de accuracy en test. No obstante, el macro F1 de 0,4232 revela un fuerte desequilibrio entre clases, ya que las senales de direccion generica dominan el dataset. Es, por tanto, una herramienta de investigacion para clasificacion de recortes de senales, no un sistema de conduccion autonoma.

El modelo se publica bajo la libreria transformers con pipeline image-classification y es compatible con endpoints. Su licencia no esta declarada de forma explicita para los pesos, y la model card advierte que la designacion CC BY-SA 4.0 del dataset no constituye una licencia separada para el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolucion 224x224 |
| Parametros totales | 85.882.477 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de texto) |
| Licencia | no disponible (la model card remite a la licencia del dataset, CC BY-SA 4.0, sin declarar licencia propia de los pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer base con patch size 16 y resolucion de entrada 224x224, inicializado desde google/vit-base-patch16-224-in21k. La cabeza de clasificacion se reemplaza para producir 109 categorias de senales de trafico. El preprocesador de imagenes prepara tensores de 224x224 a partir de recortes RGB.

El entrenamiento parte de las primeras 100.000 filas del dataset Afri-Roadsigns en la revision de entrenamiento, con dos filtros: tamano de senal de al menos 64 pixeles y al menos 20 ejemplos de entrenamiento por clase retenida. La particion se realiza agrupando fotos por senal fisica mediante SHA-256 del campo sign_id modulo 10: resto 0 para test, resto 1 para validacion y restos 2 a 9 para entrenamiento, lo que evita fuga de datos entre particiones de la misma senal. El split final de entrenamiento contiene 78.769 imagenes. Se ajusta durante tres epocas con batch efectivo de 128 y learning rate 2e-5, seleccionando el checkpoint por macro F1 de validacion. No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos mas alla del preprocesado estandar.

## Capacidades

- Clasificacion de imagenes de recortes de senales de trafico en 109 categorias.
- Prediccion de etiqueta unica con puntuaciones de confianza ordenadas (top_k configurable en el pipeline).
- Procesamiento de imagenes RGB redimensionadas a 224x224.
- Inferencia local mediante pipeline de transformers con PyTorch y Pillow.
- Compatibilidad con endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Inventario de senaletica vial: dado un conjunto de recortes de senales recogidos en campo, el modelo asigna una de las 109 categorias para construir un catalogo de senales presentes en una via o region, aprovechando que el entrenamiento se hizo sobre datos africanos.
- Investigacion en vision por computador aplicada a infraestructura: sirve como baseline para estudiar el desequilibrio de clases en datasets de senaletica, ya que su macro F1 (0,4232) frente a su accuracy (90,73%) documenta el efecto de la dominancia de las senales de direccion generica.
- Anotacion asistida de datasets: el modelo puede preetiquetar recortes de senales para que un anotador humano revise y corrija, reduciendo el coste de construir nuevos conjuntos etiquetados en dominios africanos.
- Auditoria de calidad de datos: al comparar las predicciones del modelo con las etiquetas de un dataset, se pueden detectar clases con pocos ejemplos o imagenes mal etiquetadas, dado que el autor filtro clases con menos de 20 ejemplos.
- Prototipado de sistemas de asistencia a la conduccion en fase de investigacion: el modelo puede integrarse en un pipeline que primero detecte senales y luego las clasifique, siempre como componente experimental y nunca para decisiones de conduccion.
- Docencia y demostraciones de fine-tuning de ViT: el modelo y su model card documentan un flujo completo (filtrado de datos, particion por sign_id, seleccion por macro F1) que sirve como ejemplo reproducible de ajuste de un ViT base a un dominio especifico.

## Benchmarks y rendimiento

| Split | Imagenes | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Validacion | 9.843 | 90,66% | 0,4097 |
| Test | 9.784 | 90,73% | 0,4232 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. El autor advierte que la accuracy pondera cada imagen por igual y que las senales de direccion generica constituyen 46.081 de las primeras 100.000 muestras, por lo que el rendimiento por clase es muy heterogeneo y no debe asumirse un 90% para cada tipo de senal.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,9M parametros x 4 bytes) mas el overhead de activaciones y del pipeline; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 son mas que suficientes. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline de transformers con PyTorch, endpoints de Hugging Face, exportacion a ONNX o TorchScript para servir con infraestructura propia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriSigns-ViT-Base | 85,9M | imagen 224x224 | 90,73% accuracy, 0,4232 macro F1 en test | no disponible | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8M | imagen 224x224 | no disponible (checkpoint base, sin fine-tuning a senaletica) | Apache 2.0 (segun el modelo base) | Hugging Face |
| Clasificadores de senaletica genericos (p. ej. GTSRB) | variable | imagen variable | no comparable directamente (dominio europeo/aleman) | variable | variable |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion de rendimiento se limita a la del propio modelo.

## Limitaciones y advertencias

- El macro F1 de 0,4232 frente a una accuracy de 90,73% indica un fuerte desequilibrio: el modelo rinde bien en clases frecuentes (senales de direccion generica) y mal en clases raras. No debe asumirse un 90% de acierto por tipo de senal.
- El modelo espera un recorte de una sola senal, no una escena de calle completa. Puede devolver una etiqueta aunque no haya ninguna senal en la imagen.
- No predice la ubicacion de la senal ni el texto impreso en ella.
- Las filas de origen estaban ordenadas por calidad, por lo que la muestra puede sobrerrepresentar imagenes nitidas y el rendimiento en condiciones reales de baja calidad es incierto.
- La particion retiene identificadores de senal, no regiones ni paises; el rendimiento en regiones no vistas no se ha medido.
- No debe usarse para decisiones de conduccion bajo ninguna circunstancia.
- La licencia de los pesos no esta declarada explicitamente; la referencia a CC BY-SA 4.0 corresponde al dataset, no a los pesos. Es necesario aclarar los terminos antes de cualquier uso comercial.
- No se documentan sesgos demograficos ni geograficos mas alla de la advertencia sobre regiones no vistas.
- Riesgo de alucinacion de etiqueta: al ser un clasificador cerrado de 109 clases, siempre asigna una de ellas, sin opcion de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mankindlabs/AfriSigns-ViT-Base
- Dataset Afri-Roadsigns: https://huggingface.co/datasets/mankindlabs/afri-roadsigns
- Revision del dataset usada en entrenamiento: https://huggingface.co/datasets/mankindlabs/afri-roadsigns/tree/97620a8d94e1c4b0cb7d77a15e5955d13c750b1b
- Modelo base Google ViT-B/16: https://huggingface.co/google/vit-base-patch16-224-in21k
- Organizacion MANKIND Research: https://huggingface.co/mankindlabs
