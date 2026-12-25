# D3V3-AI/D3X-fashion-mnist-diffusion

## Resumen

D3X-fashion-mnist-diffusion es un modelo de difusion denoising (DDPM) compacto y condicionado por clase, desarrollado por D3V3-AI dentro de su plataforma de experimentos (ID `D3V3 Experiments #df918c4`). Genera imagenes en escala de grises de 28x28 pixeles correspondientes a las 10 clases de prendas del dataset Fashion-MNIST, con una U-Net de tan solo 814.305 parametros entrenada desde cero.

El modelo no pretende competir con modelos generativos de gran escala: su interes practico reside en ser una referencia reproducible y ligera de difusion condicionada, exportable a ONNX (opset 17) y apta para inferencia en navegador mediante `onnxruntime-web`. El checkpoint pesa practicamente nada, se entrena en minutos en una unica GPU consumer y permite estudiar el efecto de classifier-free guidance sobre fidelidad y variedad sin infraestructura pesada.

Es relevante ahora como pieza educativa y como base de prototipado: permite a desarrolladores e investigadores validar pipelines de difusion, exportacion ONNX e integracion web con un coste computacional minimo y con metricas de evaluacion replicables incluidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net compacta para DDPM, con 3 resoluciones (28x28, 14x14, 7x7), canales 32/64/128, bloques residuales GroupNorm + SiLU, skip connections y embedding de timestep sinusoidal de 128 dims mas condicionamiento de clase aprendido |
| Parametros totales | 814.305 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; sin contexto textual) |
| Tipos de cuantizacion | No disponible (solo se documentan pesos PyTorch y exportacion ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT + NO CLAUDE License (MITNC-1.0); dataset Fashion-MNIST bajo MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch) y `model.onnx` (opset 17, un solo fichero) |

## Arquitectura y entrenamiento

El modelo es una difusion DDPM condicionada por clase sobre una U-Net compacta de tres niveles de resolucion (28x28, 14x28 y 7x128 canales respectivamente), con bloques residuales GroupNorm + SiLU, conexiones skip y un embedding de timestep sinusoidal de 128 dimensiones concatenado con un embedding de clase aprendido. El objetivo de entrenamiento es prediccion de ruido con perdida MSE.

El entrenamiento usa un calendario de ruido lineal de 1.000 pasos (`beta` de 0,0001 a 0,02), optimizador Adam con `lr = 0.001`, batch size 128, 20 epocas (9.360 pasos) y semilla 0. Se aplica un 10% de label dropout para habilitar classifier-free guidance (CFG). El dataset es Fashion-MNIST (60.000 imagenes de entrenamiento y 10.000 de test de Zalando Research, MIT), reescalado a [-1, 1] sin aumentos de datos. Todo el entrenamiento se completo en una NVIDIA GeForce RTX 5060 Ti en 3,56 minutos.

La exportacion ONNX (opset 17) esta verificada frente a PyTorch con una diferencia absoluta maxima de 9,54e-07, lo que permite ejecutar el modelo en `onnxruntime-web` y usar muestreo DDIM de 50 pasos sobre los mismos pesos para inferencia rapida en navegador.

## Capacidades

- Generacion condicionada por clase de imagenes monocromo de 28x28 pixeles para las 10 clases de Fashion-MNIST (T-shirt/top, Trouser, Pullover, Dress, Coat, Sandal, Shirt, Sneaker, Bag, Ankle boot).
- Muestreo DDPM completo de 1.000 pasos y muestreo acelerado DDIM de 50 pasos con los mismos pesos.
- Classifier-free guidance configurable (guidance 1.0 sin CFG, 2.0 con CFG) gracias al 10% de label dropout durante el entrenamiento.
- Exportacion ONNX verificada numericamente y lista para `onnxruntime-web`.
- Inferencia en PyTorch y en ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision de entrada: es un generador de imagenes, no un modelo multimodal.

## Casos de uso

- Educacion y formacion en modelos de difusion: el modelo es lo bastante pequeno (814.305 parametros) para entrenarse en minutos y para inspeccionar el efecto de cada hiperparametro (calendario de ruido, CFG, pasos de muestreo) en un portatil.
- Prototipado de aplicaciones web de generacion de imagenes: la exportacion ONNX con opset 17 y error maximo de 9,54e-07 permite integrarlo en `onnxruntime-web` y servir generacion en el navegador sin backend.
- Generacion de datos sinteticos de prendas para clasificadores rapidos: con classifier score del 96,8% a guidance 2.0, las muestras pueden usarse para aumentar un conjunto de entrenamiento pequeno de clasificacion de prendas de 28x28.
- Validacion de pipelines de exportacion ONNX: sirve como caso de prueba controlado para comparar salidas PyTorch frente a ONNX Runtime antes de exportar modelos mucho mayores.
- Estudio de fidelidad frente a diversidad con CFG: comprobar empiricamente como subir guidance de 1.0 a 2.0 eleva la puntuacion del clasificador (85,8% a 96,8%) a costa de variedad (0,909 a 0,867).
- Benchmark de hardware de bajo consumo: medir latencia de 50 pasos DDIM en GPU consumer, CPU o navegador para dimensionar despliegues de difusion en entornos sin acelerador dedicado.

## Benchmarks y rendimiento

La evaluacion se realizo generando 500 imagenes por clase (5.000 en total) y clasificandolas con un CNN separado entrenado con imagenes reales de Fashion-MNIST, que alcanza un 91,3% de accuracy en el test real.

| Ajuste | Classifier score global | Variedad frente a real (media) |
|---|---|---|
| Guidance 1.0 (sin CFG) | 85,8% | 0,909 |
| Guidance 2.0 (CFG) | 96,8% | 0,867 |
| Imagenes reales de test (baseline) | 91,3% | 1,000 |

Clase mas debil segun la model card: Shirt, con 46,8% sin guiado y 74,0% a guidance 2.0 (el propio clasificador obtiene 64,9% en camisas reales por solapamiento con T-shirt, Pullover y Coat).

No se han publicado resultados de benchmarks comparativos con otros modelos de difusion en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible explicitamente; con 814.305 parametros, el checkpoint en precision estandar ocupa unos pocos megabytes y la inferencia cabria en cualquier GPU consumer, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: solo se documenta la usada para entrenar, una NVIDIA GeForce RTX 5060 Ti (3,56 minutos para 20 epocas). No se indican requisitos minimos para inferencia.
- GPU consumer: si, cualquier GPU con soporte CUDA apta para PyTorch, y tambien CPU o navegador mediante ONNX Runtime.
- Opciones de despliegue: PyTorch (`model.pt`), ONNX Runtime y `onnxruntime-web` (`model.onnx`, opset 17). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles en la model card; solo se indica que un muestreo DDPM completo requiere 1.000 pasos por imagen y que existe un muestreo DDIM de 50 pasos para inferencia rapida en navegador.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. La model card no incluye referencias a otras implementaciones de DDPM sobre Fashion-MNIST ni a modelos generativos de imagen de proposito general, por lo que no se dispone de datos para una comparativa cuantitativa en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo genera imagenes de 28x28 en escala de grises de las 10 clases de Fashion-MNIST; no es un modelo de difusion de proposito general.
- La clase Shirt es notablemente mas debil (46,8% sin guiado, 74,0% con guidance 2.0), con solapamiento evidente con T-shirt, Pullover y Coat.
- El muestreo DDPM completo requiere 1.000 pasos por imagen; para despliegue en produccion o navegador debe usarse el muestreo DDIM de 50 pasos.
- La licencia MIT + NO CLAUDE (MITNC-1.0) impone una restriccion adicional sobre la licencia MIT; debe revisarse el fichero LICENSE antes de uso comercial.
- El dataset Fashion-MNIST es de Zalando SE bajo MIT; los terminos del dataset aplican por separado a datos de entrenamiento y evaluacion.
- No hay informacion sobre sesgos, exactitud numerica en distintas plataformas mas alla del error maximo de 9,54e-07 frente a PyTorch en opset 17, ni sobre estabilidad del modelo en cuantizacion.
- El repositorio aparece con tamano 0,0 GB y sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/D3V3-AI/D3X-fashion-mnist-diffusion
- Codigo: https://github.com/D3V3-AI/D3X-fashion-mnist-diffusion
- Plataforma: https://d3v3.io/lab
- Dataset Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
