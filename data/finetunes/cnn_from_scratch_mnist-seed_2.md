# finetunes/cnn_from_scratch_mnist-seed_2

## Resumen

`cnn_from_scratch_mnist-seed_2` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto de datos MNIST para clasificacion de digitos manuscritos (imagenes de 28x28 pixeles en escala de grises, 10 clases). Lo publica el usuario `finetunes` bajo licencia MIT y forma parte de una serie de cinco ejecuciones identicas (semillas 0 a 4) cuyo unico proposito es estudiar la variabilidad entre semillas en el entrenamiento.

El modelo tiene 1.199.882 parametros y una arquitectura convolucional clasica: dos capas convolucionales (32 y 64 filtros), max pooling, dos capas totalmente conectadas (128 y 10 neuronas) y dropout (0.25 y 0.5). Se entreno durante 10 epocas con Adam (lr 0.001) y un StepLR con gamma 0.7, alcanzando una precision de test de 0.9920 sobre las 10.000 imagenes de test de MNIST.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible y de bajo coste para experimentos de reproducibilidad, comparacion de semillas y validacion de pipelines de entrenamiento, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32 - conv64 - maxpool - fc128 - fc10, con dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN convolucional secuencial con dos bloques de convolucion (32 y 64 canales), seguidos de max pooling, y dos capas densas de 128 y 10 unidades. Se aplica dropout con probabilidades 0.25 y 0.5. La entrada son imagenes de 28x28 pixeles en un canal, escaladas a [0, 1] y normalizadas con media 0.1307 y desviacion tipica 0.3081.

El entrenamiento se realizo desde cero (sin pesos preentrenados) sobre el dataset `ylecun/mnist` (commit `77f3279092a1c1579b2250db8eafed0ad422088c`), durante 10 epocas, con tamano de lote 128, optimizador Adam con learning rate 0.001 y StepLR con gamma 0.7. El autor indica que se habilitaron algoritmos deterministas y que la igualdad bit a bit solo es esperable en el mismo modelo de GPU y stack de software. Hardware de entrenamiento: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18 sobre Linux. Versiones de librerias: torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, huggingface-hub 2.8.0, numpy 2.5.5, scikit-learn 1.10.0.

La semilla global (python/numpy/torch, inicializacion, dropout y orden de datos) es 2. El codigo completo de entrenamiento, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) a partir de entradas de 1x28x28 pixeles en escala de grises.
- Inferencia determinista y reproducible bajo el mismo stack de software y hardware.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo linguistico).
- No incluye modo de razonamiento, vision general, audio ni otras modalidades mas alla de la clasificacion de imagenes de 28x28.

## Casos de uso

- Estudio de reproducibilidad en investigacion: el modelo forma parte de una serie de cinco ejecuciones (semillas 0-4) que permiten medir la varianza entre semillas en la precision de test y validar que el pipeline de entrenamiento es determinista.
- Linea base educativa para aprendizaje profundo: su tamano reducido (1,2 M de parametros) y su arquitectura clasica lo hacen adecuado para demostrar el flujo completo de entrenamiento de una CNN desde cero con PyTorch.
- Validacion de pipelines de CI/CD de machine learning: al ser pequeno y rapido de entrenar, puede usarse como test de humo para verificar que el entorno (CUDA, cuDNN, versiones de librerias) produce resultados esperados.
- Prototipado de sistemas de reconocimiento de digitos en formularios o documentos escaneados: con 0.992 de precision en MNIST, sirve como punto de partida para tareas de OCR de digitos en condiciones controladas.
- Comparacion de tecnicas de regularizacion: la presencia de dropout (0.25/0.5) y StepLR permite experimentar con variantes de entrenamiento y comparar frente a esta referencia.
- Benchmarking de hardware de inferencia: al ser un modelo minimo, es util para medir latencia y throughput base de GPUs o CPUs en tareas de clasificacion de imagenes pequenas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | ylecun/mnist | test | accuracy | 0.992 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (1,2 M de parametros en float32); cabe holgadamente en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100, RTX 5070 Ti) ejecuta la inferencia con latencia despreciable. El autor entreno en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: PyTorch nativo (carga via `MnistCNN.from_pretrained`), exportacion a ONNX o TorchScript; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, la precision de 0.992 en MNIST es coherente con CNNs pequenas entrenadas desde cero, pero no se dispone de cifras de alternativas concretas para una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse solo con MNIST, el modelo no generaliza a otros dominios de imagenes ni a digitos con estilos muy distintos a los del dataset.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si puede clasificar erroneamente imagenes fuera de distribucion con alta confianza.
- Limitaciones de contexto o idioma: no aplica; el modelo solo acepta entradas de 1x28x28 en escala de grises normalizadas con media 0.1307 y std 0.3081.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion.
- Caveats para produccion: la precision de 0.992 es un dato declarado por el autor y no verificado; la reproducibilidad bit a bit solo se garantiza en el mismo hardware y stack de software; el modelo no incluye codigo de preprocesado en el repositorio mas alla de la referencia a `training/`; no se han publicado datos de cuantizacion ni de despliegue en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_2
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Repositorio de entrenamiento: directorio `training/` dentro del repositorio de Hugging Face (commit `a7533786e6d7128db66f1996710a268653e24c07`)
