# abidlabs/cifar100-1min-speedrun

## Resumen

`abidlabs/cifar100-1min-speedrun` es un modelo de clasificacion de imagenes de tipo ResNet, denominado `CifarResNet`, entrenado desde cero sobre el conjunto de datos CIFAR-100 durante un presupuesto estricto de 60 segundos de tiempo real de entrenamiento en una unica GPU Nvidia T4. Lo publica el usuario abidlabs dentro de la iniciativa ml-intern de Hugging Face, orientada a experimentos reproducibles y de bajo coste.

El modelo resuelve la tarea de clasificacion de imagenes en 100 clases con imagenes de 32x32 pixeles. Su interes no reside en el rendimiento absoluto, sino en su caracter de referencia reproducible: documenta la receta completa (arquitectura, optimizador, planificador de tasa de aprendizaje basado en tiempo real, precision fp16 y tamano de lote) y permite comparar intentos de mejora bajo la misma restriccion temporal.

Con 2.800.804 parametros y una precision top-1 del 28,90 por ciento en el conjunto de test de CIFAR-100, se trata de una linea base experimental y no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CifarResNet (CNN residual): stem 3x3 conv de 64 canales, 3 etapas de 2 bloques residuales (64, 128 y 256 canales, strides 1/2/2), global average pooling y cabeza lineal de 100 clases |
| Parametros totales | 2.800.804 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 32x32x3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision sin componente textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` en `model.pt`, acompanado de `config.json` y `train.py` |

## Arquitectura y entrenamiento

`CifarResNet` es una red neuronal convolucional residual disenada especificamente para imagenes de 32x32. El stem aplica una convolucion 3x3 con 64 canales y a continuacion se encadenan tres etapas de dos bloques residuales cada una, con 64, 128 y 256 canales y strides 1, 2 y 2 respectivamente. La salida pasa por un global average pooling y una capa lineal de 100 unidades, una por clase de CIFAR-100.

El entrenamiento se realizo desde cero sobre `torchvision.datasets.CIFAR100` con normalizacion por canal y aumento de datos consistente en recorte aleatorio de 32 pixeles con padding 4 y volteo horizontal. Se uso SGD con momento 0.9, Nesterov, weight decay 5e-4 y label smoothing 0.1. El planificador de tasa de aprendizaje parte de 0.4, aplica un calentamiento lineal del 5 por ciento y decae de forma coseno hasta cero, pero esta gobernado por el tiempo real transcurrido, de modo que la tasa llega a cero exactamente al agotar el presupuesto de 60 segundos. La precision fue fp16 con autocast y un tamano de lote de 512 con 4 workers de carga de datos.

En la ejecucion publicada se completaron 430 pasos del optimizador, procesando 220.160 muestras, equivalentes a 4,40 epocas, con un rendimiento de 3.662 muestras por segundo. El tiempo real de entrenamiento fue de 60,13 segundos sobre una Nvidia T4 small de 16 GB. La evaluacion se realizo despues de detener el reloj de entrenamiento y no computa dentro del minuto.

## Capacidades

- Clasificacion de imagenes en 100 clases de CIFAR-100 (entrada de 32x32 pixeles y 3 canales).
- Inferencia en precision fp16 con autocast.
- Reproducibilidad completa: el repositorio incluye el script `train.py` y el `config.json` con la arquitectura y las constantes de normalizacion.
- Capacidad de reentrenamiento rapido bajo presupuesto temporal fijo, util como banco de pruebas de recetas de entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento extendido, vision de alta resolucion ni procesamiento de audio.

## Casos de uso

- Banco de pruebas de recetas de entrenamiento: sirve para comparar tecnicas de optimizacion, aumento de datos o inicializacion bajo una restriccion identica de 60 segundos en T4, ya que la receta y el script estan publicados integramente.
- Docencia y formacion en aprendizaje profundo: permite mostrar de forma practica el efecto de un planificador de tasa de aprendizaje guiado por tiempo real y el uso de label smoothing y Nesterov en un entrenamiento corto.
- Validacion de pipelines de entrenamiento distribuido o en la nube: al estar acotado a un minuto y a una GPU T4 small, es adecuado para comprobar que un entorno de ejecucion, el cargador de datos y el registro de metricas funcionan correctamente antes de lanzar experimentos mayores.
- Referencia de linea base en investigacion de eficiencia computacional: cualquier propuesta de mejora del rendimiento por segundo de entrenamiento puede medirse contra el 28,90 por ciento top-1 publicado.
- Clasificacion de imagenes de baja resolucion en entornos embebidos: con 2,8 millones de parametros, el modelo cabe con holgura en dispositivos con recursos limitados, aunque su precision es insuficiente para la mayoria de aplicaciones reales.
- Generacion de conjuntos de pseudoetiquetas para preentrenamiento o destilacion: su salida puede utilizarse como senal aproximada en etapas iniciales de un pipeline mayor, siempre que se asuma su baja precision.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision top-1 en test (CIFAR-100) | 28,90 % |
| Entropia cruzada en test | 2,8056 |
| Tiempo real de entrenamiento | 60,13 s (presupuesto 60 s) |
| Pasos del optimizador | 430 |
| Muestras procesadas | 220.160 (4,40 epocas) |
| Rendimiento de entrenamiento | 3.662 muestras/s |
| Hardware de entrenamiento | Nvidia T4 small (16 GB) |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16, dado que el modelo tiene 2,8 millones de parametros y procesa imagenes de 32x32; el peso de los parametros en fp16 ronda los 5,6 MB.
- GPU recomendadas: cualquier GPU con soporte de fp16 es suficiente; el entrenamiento de referencia se ejecuto en una Nvidia T4 small de 16 GB. Para inferencia son validas GPUs consumer como GTX 1650, RTX 3060 o RTX 4090, e incluso CPU.
- Cabe en GPU consumer: si, sin ninguna restriccion practica de memoria.
- Opciones de despliegue: al estar los pesos en formato `state_dict` de PyTorch, la via directa es cargarlos con `torch.load` y la definicion de `CifarResNet` incluida en `train.py`. No se proporcionan pesos en GGUF, ONNX ni otros formatos, por lo que no hay soporte directo documentado en llama.cpp, Ollama, vLLM ni TGI, herramientas ademas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponible para inferencia; el unico dato publicado es el rendimiento de entrenamiento de 3.662 muestras por segundo en T4 small.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el modelo se situa en el mismo espacio que otras CNN pequenas entrenadas sobre CIFAR-100 (ResNet-18, ResNet-20 para CIFAR, VGG reducidas), pero no se dispone de datos verificados de esos modelos en la informacion proporcionada para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abidlabs/cifar100-1min-speedrun | 2.800.804 | no aplica (imagen 32x32) | 28,90 % top-1 en CIFAR-100 | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precision muy baja: el 28,90 por ciento top-1 en CIFAR-100 esta lejos de ser util para aplicaciones reales; es una linea base de speedrun, no un clasificador desplegable.
- Entrenamiento truncado: solo se completaron 4,40 epocas, por lo que el modelo esta claramente infraentrenado.
- Sesgos conocidos: no se han documentado sesgos especificos, pero al entrenarse solo con CIFAR-100 hereda la distribucion, las clases y las limitaciones de ese conjunto, con imagenes de 32x32 y categorias fijas.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de predicciones erroneas con alta confianza en clases ambiguas o en imagenes fuera de la distribucion de CIFAR-100.
- Limitaciones de entrada: solo acepta imagenes de 32x32x3 con las constantes de normalizacion indicadas en `config.json`; no hay soporte para resoluciones mayores ni para texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveats para produccion: los pesos se distribuyen como `state_dict` de PyTorch, sin formato estandar de inferencia ni tokenizador o preprocesador empaquetado; es necesario reconstruir la arquitectura desde `train.py` y aplicar manualmente la normalizacion. El repositorio figura con 0 descargas y 0 likes, y no se ha validado su uso fuera del experimento original.
- Ausencia de documentacion sobre cuantizacion, latencia de inferencia y evaluacion en dominios distintos de CIFAR-100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abidlabs/cifar100-1min-speedrun
- Panel de metricas del experimento: https://huggingface.co/spaces/abidlabs/cifar100-1min-speedrun-trackio
- Iniciativa ml-intern de Hugging Face: https://hf.co/chat?mode=ml-intern
- Conjunto de datos CIFAR-100 (referenciado en la receta): https://www.cs.toronto.edu/~kriz/cifar.html
