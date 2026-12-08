# chrisjcc/mnist-cnn

## Resumen

`chrisjcc/mnist-cnn` es una red neuronal convolucional (CNN) de referencia publicada por el desarrollador chrisjcc en Hugging Face. Su proposito no es competir con modelos de vision de gran escala, sino servir como implementacion reproducible y didactica de un pipeline completo de MLOps aplicado a clasificacion de digitos manuscritos sobre el dataset MNIST. El modelo resuelve una tarea acotada: clasificar una imagen en escala de grises de 28x28 pixeles en una de las diez clases de digito (0-9).

Arquitectonicamente es una CNN convencional de dos bloques convolucionales con normalizacion por lotes (BatchNorm), seguida de una cabeza clasificadora con dropout. Con 421.834 parametros entrenables, es un modelo extremadamente ligero: el checkpoint completo ocupa 3,24 MB y los pesos en formato SafeTensors 1,61 MB. El contrato de entrada es un tensor float32 de forma `(B, 1, 28, 28)` normalizado con media 0,1307 y desviacion tipica 0,3081; la salida es un tensor `(B, 10)` de logits sin normalizar.

Su relevancia actual reside en el aspecto metodologico: el autor documenta una pipeline reproducible basada en DVC, Hydra, Weights & Biases y Hugging Face Hub con semilla fija (42) y modo determinista, ademas de un espacio de demostracion interactivo en Streamlit. Es util como referencia educativa y como linea base de clasificacion de imagenes pequenas, no como modelo de produccion para vision general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (`MNISTConvNet`): 2 bloques Conv2d + BatchNorm + ReLU + MaxPool, cabeza con Dropout y dos capas Linear |
| Parametros totales | 421.834 entrenables (422.026 segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x28x28) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma del repo; la tarea es clasificacion numerica, no linguistica) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien checkpoint PyTorch completo de 3,24 MB) |

## Arquitectura y entrenamiento

La red sigue una estructura por capas bien definida. La entrada `(B, 1, 28, 28)` pasa por un primer bloque `Conv2d(1 -> 32, 3x3, pad=1)` + `BatchNorm2d` + `ReLU` + `MaxPool2d(2x2)`, que produce `(B, 32, 14, 14)`. El segundo bloque `Conv2d(32 -> 64, 3x3, pad=1)` + `BatchNorm2d` + `ReLU` + `MaxPool2d(2x2)` produce `(B, 64, 7, 7)`. La cabeza clasificadora aplana la salida a 3136 caracteristicas, aplica `Dropout(p=0,1662)`, `Linear(3136 -> 128)`, `ReLU`, otro `Dropout(p=0,1662)` y `Linear(128 -> 10)`, devolviendo logits para las diez clases.

El entrenamiento se realizo sobre `ylecun/mnist` con particion de 54.000 muestras de entrenamiento, 6.000 de validacion estratificada y 10.000 de test reservado. Se uso optimizador SGD con `lr = 0,006633680582431192` y `weight_decay = 5,205091526478775e-05`, 5 epocas, batch de 128 en entrenamiento y 256 en evaluacion, sobre CPU, con semilla global 42 y `deterministic = True`. No se documenta RLHF, DPO ni tecnicas de aumento de datos o decodificacion especulativa; la innovacion tecnica del proyecto es la reproducibilidad del pipeline (Hydra + DVC + W&B) y el empaquetado en SafeTensors.

## Capacidades

- Clasificacion de imagenes de un solo digito manuscrito (0-9) en escala de grises de 28x28 pixeles.
- Inferencia por lotes con contrato de entrada y salida fijo y documentado.
- Preprocesado integrado de imagenes PIL mediante `preprocess_pil_image`, con opcion de inversion de polaridad (`invert=True`).
- Carga directa desde Hugging Face Hub mediante `load_inference_model`, con fallback a checkpoint local.
- Integracion con pipeline reproducible de MLOps (DVC, Hydra, Weights & Biases).
- Demostracion interactiva empaquetada en Streamlit.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas ni vision general mas alla de la tarea de clasificacion de digitos.
- No dispone de capacidades multilingues en sentido linguistico; la etiqueta de idioma del repo es `en`.

## Casos de uso

- Linea base educativa de vision por computador: util para introducir a estudiantes en CNN, BatchNorm y dropout con un modelo de 421.834 parametros que entrena en CPU en pocas epocas.
- Referencia de pipeline reproducible de MLOps: sirve como plantilla de proyecto que combina Hydra para configuracion, DVC para versionado de datos y W&B para registro de experimentos, con semilla fija y modo determinista.
- Prueba de humo de infraestructura de inferencia: por su tamano (1,61 MB de pesos) permite validar despliegues de servidores de inferencia, contenedores o espacios de Hugging Face sin coste de GPU.
- Clasificacion de formularios y cupones escaneados en blanco y negro: con inversion de polaridad previa, puede clasificar digitos individuales recortados de formularios de papel, siempre que el recorte aislado sea correcto.
- Demostracion interactiva en docencia o talleres: el espacio Streamlit permite mostrar en vivo la prediccion y la confianza del modelo sobre dibujos del usuario.
- Comparacion de arquitecturas CNN frente a ViT a pequena escala: el autor publica un modelo hermano `chrisjcc/mnist-vit` que permite contrastar ambos enfoques sobre la misma tarea y dataset.
- Validacion de codigo de preprocesado: util para verificar que la normalizacion (media 0,1307, desviacion 0,3081) y la forma de entrada se aplican correctamente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test reservado de MNIST (N = 10.000). No verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| Test accuracy | 0,9896 (98,96 %) |
| Test cross-entropy loss | 0,0319 |
| Macro precision | 0,9896 |
| Macro recall | 0,9895 |
| Macro F1 | 0,9896 |
| Weighted F1 | 0,9896 |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| 0 | 0,9888 | 0,9949 | 0,9919 | 980 |
| 1 | 0,9921 | 0,9974 | 0,9947 | 1135 |
| 2 | 0,9874 | 0,9903 | 0,9889 | 1032 |
| 3 | 0,9930 | 0,9871 | 0,9901 | 1010 |
| 4 | 0,9899 | 0,9980 | 0,9939 | 982 |
| 5 | 0,9910 | 0,9888 | 0,9899 | 892 |
| 6 | 0,9906 | 0,9916 | 0,9911 | 958 |
| 7 | 0,9797 | 0,9854 | 0,9825 | 1028 |
| 8 | 0,9917 | 0,9846 | 0,9881 | 974 |
| 9 | 0,9920 | 0,9772 | 0,9845 | 1009 |

Latencia y throughput medidos en CPU sobre 50 pasadas cronometradas tras 10 de calentamiento:

| Batch | Latencia media (ms) | Desv. (ms) | P50 (ms) | P95 (ms) | P99 (ms) | Throughput (muestras/s) |
|---|---|---|---|---|---|---|
| 1 | 0,281 | 0,040 | 0,280 | 0,356 | 0,390 | 3553,9 |
| 32 | 4,875 | 0,706 | 4,786 | 5,848 | 7,307 | 6564,7 |
| 128 | 11,275 | 1,212 | 11,123 | 13,188 | 13,795 | 11352,1 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuracion; los pesos en SafeTensors ocupan 1,61 MB y el checkpoint completo 3,24 MB.
- GPU recomendadas: no requiere GPU. El autor entreno y evaluo en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) o incluso GPU integrada puede ejecutar la inferencia sin problemas.
- Cabe en cualquier GPU consumer y en dispositivos de borde; tambien funciona en CPU exclusivamente.
- Opciones de despliegue: PyTorch nativo, TorchServe, contenedores Docker (el autor documenta un Docker Space), FastAPI o Flask con el paquete `mnist_pipeline`, y el espacio Streamlit publicado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput en CPU: 0,281 ms por muestra con batch 1 (3553,9 muestras/s) y 11,275 ms por lote de 128 (11.352,1 muestras/s), segun mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy en MNIST (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chrisjcc/mnist-cnn` | 421.834 | Clasificacion de digitos | 0,9896 (declarada) | MIT | Hugging Face |
| `chrisjcc/mnist-vit` (modelo hermano del mismo autor) | no disponible | Clasificacion de digitos | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| CNN clasica tipo LeNet-5 (referencia historica) | ~60.000 | Clasificacion de digitos | no disponible en la informacion proporcionada | no disponible | Referencia academica |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda limitada a la cifra declarada por el autor para este modelo.

## Limitaciones y advertencias

- Modelo disenado exclusivamente para clasificacion de un unico digito manuscrito; no sirve para OCR de multiples digitos, reconocimiento alfanumerico ni deteccion de texto en escenas naturales (SVHN, ICDAR).
- Sensible a la polaridad primer plano/fondo: MNIST usa trazos blancos sobre fondo negro. Las imagenes reales de tinta oscura sobre papel blanco requieren inversion previa (`invert=True`).
- La metrica de accuracy (0,9896) esta declarada por el autor y marcada como no verificada (`verified: false`); no ha sido reproducida de forma independiente en esta ficha.
- Riesgo de sobreajuste al dominio MNIST: el modelo no ha sido evaluado sobre datos fuera de distribucion, por lo que su generalizacion a otros estilos de escritura o resoluciones es incierta.
- No se documentan analisis de sesgos; al tratarse de una tarea numerica, el riesgo de sesgo linguistico o cultural es bajo, pero puede existir sesgo por el estilo de escritura presente en MNIST.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- Entrenado solo con 5 epocas y sin aumento de datos documentado; la calibracion de las probabilidades de salida no ha sido validada.
- No apto como componente de un sistema de vision general ni como sustituto de modelos de OCR de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisjcc/mnist-cnn
- Modelo hermano ViT: https://huggingface.co/chrisjcc/mnist-vit
- Demo interactiva Streamlit: https://huggingface.co/spaces/chrisjcc/mnist-lab
- Dataset MNIST original: https://huggingface.co/datasets/ylecun/mnist
- Dataset del autor: https://huggingface.co/datasets/chrisjcc/mnist-dataset
