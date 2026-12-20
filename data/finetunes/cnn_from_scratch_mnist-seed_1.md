# finetunes/cnn_from_scratch_mnist-seed_1

## Resumen

`cnn_from_scratch_mnist-seed_1` es una red neuronal convolucional pequena entrenada desde cero sobre el conjunto de datos MNIST de digitos manuscritos. Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones identicas (semillas 0 a 4) que solo difieren en la semilla aleatoria, con el objetivo de estudiar la variacion entre inicializaciones y orden de datos.

No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de imagenes de 28x28 pixeles en escala de grises con 1.199.882 parametros y una precision declarada de 0,9914 sobre las 10.000 imagenes de test de MNIST. Su interes es metodologico y educativo: sirve como referencia reproducible (codigo, configuracion, `uv.lock`, commit y stack de software documentados) para medir cuanto varian los resultados de un entrenamiento corto segun la semilla.

La relevancia practica es limitada fuera de ese contexto experimental: el modelo resuelve un problema saturado (MNIST) y no generaliza a otras tareas. Su valor esta en la trazabilidad y en servir de base para comparaciones de reproducibilidad y de coste de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, dropout 0,25/0,5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 1x28x28 pixeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial de dos capas convolucionales (32 y 64 filtros), seguidas de max pooling y dos capas totalmente conectadas (128 y 10 unidades), con dropout de 0,25 y 0,5. La entrada espera tensores de forma `(batch, 1, 28, 28)` en coma flotante, escalados a [0, 1] y normalizados con media 0,1307 y desviacion tipica 0,3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y `StepLR` con gamma 0,7. El conjunto de datos es `ylecun/mnist`, fijado al commit `77f3279092a1c1579b2250db8eafed0ad422088c`. La ejecucion se hizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, cuDNN 92801, Python 3.13.18 y torch 2.16.0, con algoritmos deterministas activados. La semilla global (Python, NumPy, torch, inicializacion, dropout y orden de datos) es 1; el autor advierte que la igualdad bit a bit solo cabe esperar en la misma GPU y el mismo stack de software. El commit del repositorio de entrenamiento es `a7533786e6d7128db66f1996710a268653e24c07`.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) en imagenes de 28x28 pixeles en escala de grises.
- Inferencia determinista en CPU o GPU mediante PyTorch; el modelo se carga con `MnistCNN.from_pretrained(...)` desde el codigo de entrenamiento incluido en el repositorio.
- No soporta generacion de texto, codigo, matematicas ni razonamiento.
- No tiene tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No incluye modo de razonamiento, vision general ni audio.
- Pensado como pieza de un experimento de reproducibilidad: cinco ejecuciones con semillas 0-4 para cuantificar la varianza.

## Casos de uso

- Estudio de variabilidad entre semillas: ejecutar las cinco variantes (seed 0-4) y comparar precision y curvas de perdida para estimar cuanto afecta la inicializacion y el orden de datos en un entrenamiento corto.
- Referencia docente de entrenamiento desde cero: usar el codigo y la configuracion como ejemplo minimo y reproducible de una CNN con PyTorch, con `uv.lock` y versiones fijadas.
- Validacion de pipelines de reproducibilidad: comprobar que el entorno (CUDA, cuDNN, versiones de torch y transformers) produce resultados consistentes en la misma GPU, tal como documenta el autor.
- Pruebas de integracion de `from_pretrained` con safetensors: verificar la carga de pesos y el preprocesado (escalado a [0, 1] y normalizacion con media 0,1307 y desviacion 0,3081) en una canalizacion de PyTorch.
- Benchmark de infraestructura: medir tiempos de entrenamiento e inferencia de una CNN pequena (1,2 M de parametros) en GPU consumer como la RTX 5070 Ti.
- Prototipado de clasificacion de digitos en entornos controlados: reconocimiento de digitos manuscritos segmentados en formularios o conjuntos academicos, siempre que las imagenes se ajusten al formato 28x28 en escala de grises de MNIST.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | ylecun/mnist | test | accuracy | 0,9914 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (1,2 M de parametros en float32, unos 4,8 MB de pesos, mas activaciones y overhead de PyTorch).
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor entreno en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en cualquier GPU consumer, incluso en modelos antiguos, y tambien en CPU sin problema.
- Opciones de despliegue: PyTorch nativo (unica via documentada, con la clase `MnistCNN` del repositorio `training/models/cnn_from_scratch_mnist/`). No hay conversiones publicadas a ONNX, GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, el propio autor indica que este modelo forma parte de una serie de cinco ejecuciones (semillas 0-4) del mismo entrenamiento, que serian las alternativas directas para medir varianza entre semillas.

| Modelo | Parametros | Contexto | Precision MNIST test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_1 | 1.199.882 | no disponible (entrada 1x28x28) | 0,9914 | MIT | Hugging Face |
| cnn_from_scratch_mnist-seed_0 a seed_4 | no disponible | no disponible | no disponible | MIT | Hugging Face (misma serie) |

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica digitos manuscritos en imagenes de 28x28 en escala de grises; no generaliza a otras tareas ni a imagenes de mayor resolucion o color.
- Precision declarada sin verificar (`verified: false` en el model-index); conviene reproducirla antes de citarla.
- Entrenamiento corto (10 epocas) y sin aumento de datos documentado; el margen de mejora frente a un CNN pequeno en MNIST es amplio.
- Reproducibilidad bit a bit solo garantizada en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0); en otro hardware pueden aparecer diferencias numericas.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Sin informacion sobre sesgos, alucinacion o comportamiento fuera de distribucion; al ser un clasificador de imagenes, el riesgo relevante es la degradacion de precision ante entradas distintas de MNIST.
- El repositorio ocupa 0.0 GB y tiene 0 descargas y 0 likes; no hay senales de mantenimiento ni de soporte comunitario.
- No se documentan cuantizaciones ni formatos alternativos de despliegue, lo que limita su uso fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_1
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Commit del dataset: `77f3279092a1c1579b2250db8eafed0ad422088c`
- Commit del repositorio de entrenamiento: `a7533786e6d7128db66f1996710a268653e24c07`
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (incluye `model.py`, configuracion y `uv.lock`)
