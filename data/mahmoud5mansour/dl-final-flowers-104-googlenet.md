# Mahmoud5Mansour/dl-final-flowers-104-googlenet

## Resumen

`dl-final-flowers-104-googlenet` es un modelo de clasificacion de imagenes basado en GoogLeNet (la arquitectura Inception v1 de 2014, disponible en torchvision con pesos preentrenados en ImageNet) y reentrenado para la tarea Flowers-104, un dataset de 104 especies de flores. Lo publica el usuario de Hugging Face Mahmoud5Mansour como resultado de un ejercicio de fine-tuning, derivado de un notebook de Kaggle llamado `dl-final-frozen-stage`.

La aproximacion es deliberadamente sencilla: el backbone convolucional se mantiene congelado y solo se entrena una nueva cabeza de clasificacion durante 2 epocas, con learning rate 1e-3, batch de 32, dropout de 0.4 y entradas de 224 px. El modelo se distribuye en formato PyTorch bajo licencia MIT y su unico proposito es la clasificacion de imagenes de flores en 104 categorias.

Es relevante como referencia de un pipeline minimo de transfer learning con backbone congelado, no como un modelo de proposito general. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que se trata de un artefacto academico o de practica personal y no de un modelo mantenido para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GoogLeNet / Inception v1 (CNN) con backbone congelado y nueva cabeza clasificadora |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint de torchvision) |

## Arquitectura y entrenamiento

El modelo parte de GoogLeNet, una red neuronal convolucional con modulos Inception que combinan convoluciones de distintos tamanos de kernel en paralelo dentro de cada bloque. El backbone se carga con los pesos preentrenados de ImageNet que proporciona torchvision y se congela por completo; solo la cabeza de clasificacion se inicializa de cero y se entrena para las 104 clases de Flowers-104. El preprocesado usa imagenes de 224 px y `transform_input=True`, el ajuste que torchvision aplica por defecto a los pesos preentrenados de GoogLeNet.

El entrenamiento documentado es muy corto: 2 epocas, learning rate 1e-3, batch de 32 y dropout de 0.4 en la cabeza. El checkpoint proviene del notebook de Kaggle `mahmoud5mansour/dl-final-frozen-stage`. No se informa del numero de tokens ni de imagenes vistas, ni de tecnicas de aumento de datos, regularizacion adicional, RLHF o decodificacion especulativa, que no aplican a un clasificador de vision. Tampoco se detalla si la cabeza sustituye la capa final de 1000 clases de ImageNet por una lineal de 104 salidas o si se anaden capas intermedias.

## Capacidades

- Clasificacion de imagenes de flores en 104 categorias (dataset Flowers-104).
- Salida de probabilidades por clase, apta para extraer top-1 y top-5.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagen.

## Casos de uso

- Clasificacion automatica de fotos de flores en aplicaciones de botanica divulgativa: el modelo recibe una imagen de 224 px y devuelve la especie mas probable entre 104 clases, con una precision top-1 del 61.80 % y top-5 del 85.64 % en el conjunto de test, suficiente para sugerir candidatas al usuario.
- Etiquetado asistido de datasets botanicos: usar la prediccion top-5 como preetiqueta para revision humana en un flujo de curacion de imagenes, reduciendo el trabajo manual a confirmar o descartar entre cinco opciones.
- Linea base en experimentos de transfer learning: sirve como referencia de partida para comparar backbone congelado frente a fine-tuning completo o arquitecturas mas modernas (ResNet, EfficientNet, ViT) en la misma tarea.
- Prototipado docente de vision por computador: el pipeline completo (carga de torchvision, congelado del backbone, sustitucion de la cabeza, entrenamiento en 2 epocas) es reproducible en un notebook y adecuado para ensenar transfer learning.
- Filtrado de imagenes en una galeria o archivo personal: descartar o etiquetar imagenes que no correspondan a flores, o agrupar por especie aproximada, siempre con revision humana dado el nivel de acierto.
- Demo interactiva de bajo coste: al ser un modelo pequeno con backbone GoogLeNet, puede ejecutarse en CPU o en una GPU consumer para una demo web de clasificacion de flores en tiempo real.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de test del propio autor:

| Metrica | Valor |
|---|---|
| Accuracy top-1 | 61.80 % |
| Macro F1 | 0.4643 |
| Accuracy top-5 | 85.64 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible, ni metricas por clase, matriz de confusion o resultados en validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; GoogLeNet tiene del orden de 6-7 millones de parametros, por lo que en precision FP32 el peso de los parametros es de decenas de MB y la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o GTX moderna, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (torchvision), exportacion a TorchScript u ONNX, y servidores de inferencia genericos compatibles con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Flowers-104 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dl-final-flowers-104-googlenet | no disponible (GoogLeNet, ~6-7 M aprox.) | Imagen 224 px | 61.80 % top-1, 0.4643 macro F1, 85.64 % top-5 | MIT | Hugging Face |
| ResNet-50 con backbone congelado | no disponible en la fuente | Imagen 224 px | no disponible | no disponible | no disponible |
| EfficientNet-B0 con backbone congelado | no disponible en la fuente | Imagen 224 px | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no puede completarse.

## Limitaciones y advertencias

- El modelo solo distingue entre las 104 clases de Flowers-104; cualquier imagen que no sea una de esas flores se clasificara igualmente en una de las 104 categorias, sin opcion de rechazo.
- Precision top-1 del 61.80 % y macro F1 de 0.4643: el macro F1 bajo en relacion con el accuracy sugiere un rendimiento desigual entre clases, probablemente por desbalanceo del dataset; no se publica matriz de confusion para confirmarlo.
- Entrenamiento de solo 2 epocas con backbone congelado: es una linea base, no un modelo afinado en profundidad; un fine-tuning completo o mas epocas probablemente mejoraria los resultados.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos de los pesos preentrenados de ImageNet en las caracteristicas visuales extraidas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en el sentido de que siempre devuelve una clase con cierta confianza aunque la imagen no corresponda a ninguna flor conocida.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: repositorio sin descargas ni likes, sin mantenimiento declarado, sin versionado de pesos mas alla del checkpoint de PyTorch, y sin documentacion de preprocesado detallada mas alla de 224 px y `transform_input=True`; conviene fijar la version de torchvision para reproducir la carga del backbone.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Mahmoud5Mansour/dl-final-flowers-104-googlenet
- Notebook de origen citado en la model card: `mahmoud5mansour/dl-final-frozen-stage` en Kaggle (no se proporciona URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
