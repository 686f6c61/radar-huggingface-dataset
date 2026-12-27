# finetunes/cnn_from_scratch_mnist-seed_8

## Resumen

`finetunes/cnn_from_scratch_mnist-seed_8` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre MNIST, el conjunto de imagenes de digitos manuscritos en escala de grises de 28x28 pixeles. Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones identicas (semillas 0 a 19) que difieren unicamente en la semilla aleatoria, con el objetivo de estudiar la variacion entre semillas en un pipeline reproducible.

El modelo cuenta con 1.199.882 parametros y una arquitectura sencilla (dos capas convolucionales, max pooling, dos capas densas y dropout), entrenada durante 10 epocas con Adam y StepLR sobre las 60.000 imagenes de entrenamiento de MNIST. Alcanza una precision de 0,9912 sobre las 10.000 imagenes de test.

Su relevancia es metodologica mas que de producto: sirve como linea base controlada para analisis de estabilidad de entrenamiento, comparacion de logits y embeddings entre semillas, y validacion de infraestructura de evaluacion. No es un modelo de proposito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32 - conv64 - maxpool - fc128 - fc10) con dropout 0,25/0,5 |
| Parametros totales | 1.199.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 1x28x28) |
| Tipos de cuantizacion | no disponible; pesos en safetensors en precision de entrenamiento (probablemente float32) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La red es una CNN secuencial: dos capas convolucionales con 32 y 64 filtros, seguidas de max pooling, una capa completamente conectada de 128 unidades y una capa de salida de 10 clases. El dropout aplicado es de 0,25 en la primera parte y 0,5 antes de la capa final. La entrada espera tensores de forma `(batch, 1, 28, 28)` en floats, escalados a [0, 1] y normalizados con media 0,1307 y desviacion tipica 0,3081.

El entrenamiento duro 10 epocas con lotes de 128, optimizador Adam con tasa de aprendizaje 0,001 y planificador StepLR con gamma 0,7. Los datos provienen de `ylecun/mnist` en un commit fijado (`77f3279092a1c1579b2250db8eafed0ad422088c`), lo que garantiza reproducibilidad. La semilla global 8 controla inicializacion, dropout, orden de datos y estado de Python/NumPy/torch. El hardware de referencia fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y la misma pila de software. El repositorio incluye, ademas de los pesos, los logits del conjunto de test (`eval_logits.npy`) y las activaciones de entrada a la capa lineal final (`eval_embeddings.npy`, float16).

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9).
- Inferencia sobre imagenes de 28x28 en escala de grises con normalizacion fija.
- Exportacion de logits y embeddings de la penultima capa para analisis comparativo entre semillas.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni uso en agentes.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision general: no transcribe digitos, no detecta objetos y no procesa im

## Casos de uso

- Estudio de variabilidad entre semillas: comparando la precision y los logits de esta ejecucion con los de las otras 19 semillas, se mide la dispersion del rendimiento y la correlacion entre representaciones.
- Validacion de infraestructura de entrenamiento reproducible: el repositorio incluye commit, `uv.lock` y versiones exactas de librerias, por lo que sirve para comprobar que un entorno contenido reproduce resultados deterministas.
- Linea base docente de redes convolucionales: 1,2 millones de parametros y 10 epocas permiten explicar convolucion, pooling, dropout y normalizacion sin coste computacional apreciable.
- Analisis de espacios de representacion: los `eval_embeddings.npy` permiten entrenar clasificadores lineales o aplicar tecnicas como t-SNE sobre la penultima capa para estudiar separabilidad de clases.
- Pruebas de pipelines de evaluacion: sirve como modelo "sintetico" de bajo coste para verificar metricas, splits y scripts de evaluacion de image-classification antes de pasar a modelos mayores.
- Deteccion de regresiones en codigo de inferencia: al ser pequeno y rapido, es util en CI para comprobar que cambios en el codigo de carga de pesos, normalizacion o preprocesado no alteran los logits esperados.
- Analisis de incertidumbre y calibracion: los logits guardados permiten calcular temperatura, fiabilidad y matrices de confusion sin volver a ejecutar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| MNIST (`ylecun/mnist`) | test | accuracy | 0,9912 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no son aplicables a este modelo) en la informacion disponible. Tampoco se aportan comparativas con otras semillas ni con otras arquitecturas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB con los pesos en float32 (1.199.882 parametros son aproximadamente 4,8 MB), mas el pequeno buffer de activaciones y los tensores de entrada.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo se entreno en una NVIDIA GeForce RTX 5070 Ti. No requiere GPU de datacenter.
- Cabe en GPU consumer muy antiguas y tambien en CPU: el coste de inferencia es minimo.
- Opciones de despliegue: PyTorch nativo con el `MnistCNN.from_pretrained(...)` descrito en la model card; tambien es plausible su exportacion a ONNX o su uso con TorchScript, aunque no consta que el autor haya publicado esos formatos. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a una CNN de clasificacion.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Espacio en disco: el repositorio ocupa aproximadamente 0,0 GB segun los metadatos del Hub, lo que refleja el tamano reducido de los pesos y de los ficheros `.npy`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/cnn_from_scratch_mnist-seed_8` | 1.199.882 | no aplica | 0,9912 (test) | MIT | Hugging Face |
| Otras semillas de la misma serie (0-19) | 1.199.882 | no aplica | no disponible en esta ficha | MIT | Hugging Face |
| LeNet-5 clasica | ~60.000 | no aplica | ~0,99 (referencia historica) | no disponible | implementaciones multiples |
| CNN modernas tipo ResNet en MNIST | >100.000 | no aplica | ~0,995-0,999 (referencia) | variable | multiples repositorios |

La comparativa con LeNet y ResNet se incluye solo como referencia de categoria; los datos de rendimiento de esas filas no provienen de la informacion proporcionada en esta busqueda y deben verificarse antes de usarse en produccion. No hay informacion disponible sobre benchmarks de las otras semillas de la serie mas alla de que son ejecuciones identicas salvo por la semilla.

## Limitaciones y advertencias

- Es un modelo especifico de MNIST: solo clasifica digitos manuscritos en 28x28 en escala de grises y normalizacion fija; cualquier otro dominio produce predicciones sin sentido.
- Riesgo de alucinacion en el sentido de asignacion de clase: al ser un clasificador de 10 clases, siempre asigna una de las 10 etiquetas aunque la entrada no sea un digito.
- No es multilingue ni procesa texto: no debe usarse en tareas de NLP.
- Sesgos conocidos: procede de un dataset de digitos manuscritos con distribucion estadounidense de la decada de 1990 aproximadamente; la precision puede degradarse frente a estilos de escritura, grosores o calidades de captura distintos.
- La metrica de 0,9912 es un resultado declarado por el autor y no esta verificado (`verified: false`).
- La reproducibilidad bit a bit solo esta garantizada en el mismo modelo de GPU (RTX 5070 Ti) y con la pila exacta de software indicada; en otros entornos los resultados pueden variar ligeramente.
- La licencia MIT permite uso comercial y modificacion con atribucion; no impone restricciones de uso mas alla del aviso de copyright.
- El repositorio no publica informe de sesgos, evaluacion de robustez frente a ruido o adversariales, ni curvas de calibracion.
- Es un artefacto de investigacion reproducible, no un modelo listo para produccion: no hay versionado semantico de inferencia, ni pruebas de estabilidad a largo plazo, ni soporte de la organizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_8
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Commit del dataset usado: `77f3279092a1c1579b2250db8eafed0ad422088c`
- El repositorio incluye la carpeta `training/` con codigo, configuracion y `uv.lock`, y el fichero `model.py` en `training/models/cnn_from_scratch_mnist/`
- No se han encontrado en la busqueda web enlaces adicionales relevantes (el unico resultado devuelto trata sobre Google Drive y no guarda relacion con el modelo).
