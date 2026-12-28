# eyupcanakman/cifar-resnets

## Resumen

`eyupcanakman/cifar-resnets` es un repositorio con cuatro clasificadores de imagen pequenos basados en ResNet, desarrollados como proyecto de aprendizaje por Eyup Can Akman. Cada red tiene aproximadamente 1,2 millones de pesos y esta entrenada para clasificar las 10 categorias de CIFAR-10 o las 100 categorias de CIFAR-100, aceptando exclusivamente imagenes RGB de 32x32 pixeles.

El repositorio incluye cuatro ficheros de pesos en formato safetensors: uno para CIFAR-10 (`cifar10_resnet.safetensors`, 24 epocas) y tres para CIFAR-100 con distintas estrategias de aumento de datos y regularizacion (`cifar100_ra250.safetensors`, 250 epocas; `cifar100_ra.safetensors`, 125 epocas; y `cifar100_mixup.safetensors`, 125 epocas). La evaluacion utiliza test-time augmentation sumando los logits de varias vistas de la misma imagen (la original, su reflejo horizontal y desplazamientos).

Es relevante como ejemplo educativo y reproducible de entrenamiento de CNN pequenas en CIFAR, con codigo abierto (MIT) y pesos publicados en safetensors, pero no es un modelo de proposito general ni compite con modelos modernos de vision de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (CNN con conexiones residuales), bloques `ResNet([1, 2, 2], 32, kernel="3,3,3/5")` |
| Parametros totales | Aproximadamente 1,2 millones de pesos por fichero |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada fija de 32x32x3) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin versiones cuantizadas publicadas) |
| Idiomas soportados | Ingles (etiquetas de idioma del repo: en; el modelo procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca `safetensors`, ejecutable con PyTorch) |

## Arquitectura y entrenamiento

La red es una ResNet pequena definida en `train_resnet.py` del repositorio de codigo. Los bloques residuales suman la entrada a su salida; la configuracion indicada en el README es `ResNet([1, 2, 2], 32, kernel="3,3,3/5", n_classes=10)` para CIFAR-10 (100 clases para los ficheros de CIFAR-100). El total ronda los 1,2 millones de parametros.

El entrenamiento se realizo sobre CIFAR-10 y CIFAR-100 (Alex Krizhevsky, con Vinod Nair y Geoffrey Hinton). El fichero de CIFAR-10 corresponde a una de tres ejecuciones que solo difieren en la semilla; la media de las tres es 0,9310 de accuracy de test. Los modelos de CIFAR-100 emplean combinaciones de mixup (mezcla de dos imagenes) y TrivialAugment (una edicion aleatoria por imagen): `cifar100_ra250` y `cifar100_ra` usaron mixup y TrivialAugment, mientras que `cifar100_mixup` solo uso mixup. **No se retuvo conjunto de validacion**: los ajustes y el numero de vistas se eligieron con las mismas 10.000 imagenes de test, por lo que las cifras deben leerse como algo optimistas.

La inferencia con multiples vistas suma los logits antes de aplicar argmax: dos vistas (original y reflejo horizontal) para CIFAR-10, y cuatro o seis vistas para los ficheros de CIFAR-100. El codigo y los experimentos se realizaron con Claude Code bajo la direccion de Eyup Can Akman.

## Capacidades

- Clasificacion de imagenes RGB de 32x32 en las 10 clases de CIFAR-10 (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck).
- Clasificacion de imagenes RGB de 32x32 en las 100 clases finas de CIFAR-100.
- Test-time augmentation integrada: suma de logits de la imagen y su reflejo horizontal (2 vistas), o de 4 y 6 vistas mediante la funcion `accuracy(model, X, y, "cpu", views=6)`.
- Entrada esperada: tensor float de forma `(N, 3, 32, 32)` con valores en [0, 1], sin normalizacion adicional.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imagen puro.
- No es un modelo multimodal ni de lenguaje: no genera texto ni procesa instrucciones.
- No hay modo thinking ni capacidades de audio.

## Casos de uso

- Clasificacion de miniaturas CIFAR-10 en pipelines de investigacion: util para reproducir experimentos de regularizacion, semillas y aumento de datos en un entorno de bajo coste computacional (el autor re-evaluo los pesos en CPU).
- Prototipado de test-time augmentation: el modelo sirve como caso de estudio para implementar suma de logits sobre vistas (original, reflejo, desplazamientos) y medir la mejora frente a una sola vista (por ejemplo, 0,9221 a 0,9299 en CIFAR-10).
- Docencia y formacion en aprendizaje profundo: red ResNet de ~1,2M de parametros con codigo fuente y pesos reproducibles, adecuada para explicar bloques residuales, mixup y TrivialAugment.
- Baseline de referencia en experimentos CIFAR-100: los tres ficheros permiten comparar el efecto de mixup solo (0,7195 con 1 vista) frente a mixup + TrivialAugment (0,7409 y 0,7482 con 1 vista).
- Pruebas de integracion de `safetensors` y `huggingface_hub` en flujos PyTorch: el snippet de carga oficial muestra la descarga de un fichero y la reconstruccion del modelo con `load_state_dict`.
- Evaluacion de generalizacion fuera de distribucion: el autor reporta 0,8480 con 2 vistas en CIFAR-10.1 (2.000 imagenes recolectadas posteriormente), util como metrica de degradacion en datos nuevos.
- Inferencia en CPU sin GPU: al tener ~1,2M de parametros, el modelo puede ejecutarse en portatiles o entornos sin acelerador para procesar lotes de imagenes de 32x32.

## Benchmarks y rendimiento

Resultados reportados en la model card (accuracy en los 10.000 imagenes de test de CIFAR, re-evaluados en CPU):

| Fichero | Tarea | Epocas | Vistas | Accuracy (multi-vista) | Accuracy (1 vista) |
|---|---|---:|---:|---:|---:|
| `cifar10_resnet.safetensors` | CIFAR-10 | 24 | 2 | 0,9299 | 0,9221 |
| `cifar100_ra250.safetensors` | CIFAR-100 | 250 | 6 | 0,7632 | 0,7482 |
| `cifar100_ra.safetensors` | CIFAR-100 | 125 | 4 | 0,7599 | 0,7409 |
| `cifar100_mixup.safetensors` | CIFAR-100 | 125 | 4 | 0,7421 | 0,7195 |

Datos adicionales: la media de tres ejecuciones de CIFAR-10 (solo semilla distinta) es 0,9310; en CIFAR-10.1 el fichero de CIFAR-10 obtiene 0,8480 con 2 vistas. No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de MB para los pesos en float32 (~1,2M parametros, menos de 10 MB) mas el coste de las activaciones, muy bajo incluso con lotes grandes.
- GPU recomendadas: no es necesario acelerador; funciona en CPU. En GPU, cualquier tarjeta consumer moderna (por ejemplo, RTX 4090, RTX 3060) es sobrada; A100 o H100 no aportan ventaja practica.
- Cabe en GPU consumer y en portatiles sin GPU dedicada; el autor verifico la evaluacion en CPU sobre las 10.000 imagenes de test.
- Opciones de despliegue: PyTorch con `safetensors` y `huggingface_hub` (flujo oficial del README). No se proporcionan configuraciones para vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo de lenguaje ni publica formato GGUF.
- Latencia y throughput: no disponibles cuantitativamente en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eyupcanakman/cifar-resnets` | ~1,2M | Imagen 32x32x3 | 0,9299 (2 vistas) | MIT | Hugging Face + GitHub |
| ResNet-20 clasica (literatura CIFAR) | ~0,27M | Imagen 32x32x3 | No disponible en la informacion | No disponible | Implementaciones publicas multiples |
| ResNet-44 clasica (literatura CIFAR) | ~0,66M | Imagen 32x32x3 | No disponible en la informacion | No disponible | Implementaciones publicas multiples |

No se conocen modelos directamente comparables en cuanto a pesos publicados y licencia MIT en la informacion disponible; las cifras de la literatura para ResNet-20 y ResNet-44 no se proporcionan aqui y no se han inventado.

## Limitaciones y advertencias

- No se retuvo conjunto de validacion: los hiperparametros y el numero de vistas se escogieron sobre las mismas 10.000 imagenes de test, por lo que las accuracy reportadas son algo optimistas.
- Entrada rigida de 32x32 pixeles RGB con valores en [0, 1]; el autor no ha probado el modelo con imagenes de otra resolucion ni dominio.
- El modelo solo distingue las clases de CIFAR-10 o CIFAR-100; no ofrece deteccion, segmentacion ni etiquetas fuera de ese conjunto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de aprendizaje personal, sin soporte ni mantenimiento garantizados.
- Tamano del repositorio reportado como 0.0 GB, coherente con pesos muy pequenos; no hay versiones cuantizadas, ONNX ni TFLite.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con confianza alta en imagenes fuera de distribucion; no hay calibracion publicada.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion de copyright; aun asi, los datos CIFAR-10/CIFAR-100 tienen su propia pagina de origen y condiciones.
- La evaluacion depende de la funcion `accuracy` y de la definicion `ResNet` del repositorio `ai-ml-lab/cifar/train_resnet.py`; sin ese codigo los pesos no se pueden cargar directamente con la API estandar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/eyupcanakman/cifar-resnets
- Articulo tecnico del autor: https://lab.eyupcanakman.com/cifar/
- Codigo fuente: https://github.com/eyupcanakman/ai-ml-lab/tree/main/cifar
- Datos CIFAR-10 y CIFAR-100: https://www.cs.toronto.edu/~kriz/cifar.html
