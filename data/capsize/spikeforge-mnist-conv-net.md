# capsize/spikeforge-mnist-conv-net

## Resumen

`capsize/spikeforge-mnist-conv-net` es un checkpoint de red neuronal de impulsos (spiking neural network, SNN) de tipo convolucional, entrenado y verificado por el proyecto SpikeForge como modelo de referencia para clasificacion de digitos manuscritos sobre el dataset MNIST. El modelo se publica con el identificador interno `reference/mnist-conv-net` y se distribuye a traves del hub de SpikeForge, una libreria y ecosistema orientado a redes neuromorficas con interoperabilidad hacia NIR y snnTorch.

No es un modelo de lenguaje ni un sistema generativo: es una red convolucional con neuronas LIF (leaky integrate-and-fire) que procesa entradas en 25 pasos temporales y produce una etiqueta de clase entre diez posibles. Su relevancia practica es servir como referencia reproducible y ligera (el fichero de pesos ocupa 46293 bytes) para validar pipelines de entrenamiento, conversion a formatos neuromorficos y despliegue en hardware de bajo consumo o simuladores.

El modelo se entrenó durante 2 epocas sobre el split completo de entrenamiento de MNIST, con semilla 0 y en CPU, y alcanza un 97,13 % de accuracy sobre las 10000 muestras de test. El autor lo describe explicitamente como una configuracion de referencia con hiperparametros por defecto, no como un intento de alcanzar el estado del arte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos convolucional (conv_net) con neuronas LIF, 25 pasos temporales |
| Parametros totales | No disponible (el fichero de pesos ocupa 46293 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Fichero `.pt` (PyTorch/snnTorch), `mnist-conv-net.pt` |
| Framework | snnTorch |
| Entrada / salida | Imagen MNIST 28x28 en 25 pasos temporales / 10 clases |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La topologia es una red convolucional de impulsos (`conv_net`) implementada con snnTorch sobre PyTorch. Las neuronas son de tipo LIF y la inferencia se despliega en 25 pasos temporales, lo que convierte la clasificacion estatica de imagenes en una tarea de integracion temporal de picos. El modelo se etiqueta como compatible con NIR (Neutral Intermediate Representation), el formato intermedio estandar para intercambio de redes neuromorficas, lo que facilita su exportacion a otros frameworks y a hardware neuromorfico.

El entrenamiento se realizo sobre el split completo de entrenamiento de MNIST durante 2 epocas, con semilla 0 y en CPU. El autor indica que el numero de epocas se redujo porque cada epoca de una red convolucional de impulsos resulta mas costosa que en una red completamente conectada. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de clasificacion. La reproducibilidad esta cubierta mediante el script `scripts/train_reference_models.py --only mnist-conv-net`. El hash SHA-256 de los pesos es `df11d2371992c4c340da758a2dafcc893913e8bb80874e43a4fc47967bcc4bd1`.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) sobre MNIST.
- Procesamiento temporal en 25 pasos con neuronas LIF, apto para simulacion de dinamica de picos.
- Exportacion e interoperabilidad mediante NIR para flujos neuromorficos.
- Integracion con snnTorch y PyTorch para entrenamiento, ajuste fino y evaluacion.
- Inspeccion y gestion mediante la CLI de SpikeForge (`spikeforge-hub inspect`).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, vision general ni capacidades multilingues.

## Casos de uso

- Validacion de pipelines neuromorficos: el modelo sirve como referencia para comprobar que una instalacion de SpikeForge, snnTorch o un exportador NIR produce resultados coherentes con el 97,13 % declarado sobre MNIST.
- Pruebas de conversion a hardware neuromorfico: al ser una red convolucional de impulsos pequena y con pesos de 46293 bytes, es adecuada para ensayar el mapeo a chips neuromorficos o simuladores antes de escalar a redes mayores.
- Docencia e investigacion en SNN: permite estudiar el efecto de los pasos temporales, la dinamica LIF y el coste de entrenamiento en CPU con un caso reproducible y semilla fija.
- Benchmark de infraestructura de inferencia: sirve para medir latencia y consumo de un runtime de impulsos con una carga conocida y comparar configuraciones de despliegue.
- Base para ajuste fino en tareas de vision de baja resolucion: sus capas convolucionales pueden reentrenarse sobre datasets de imagenes en escala de grises de 28x28 con presupuestos de computo muy reducidos.
- Pruebas de regresion en CI: el hash de los pesos y la metrica de referencia permiten detectar cambios no deseados en librerias o entornos de ejecucion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| Clasificacion de imagenes | mnist (ylecun/mnist) | Accuracy | 97,13 % | 10000 (held-out) | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento y la evaluacion se realizaron en CPU, y el fichero de pesos ocupa 46293 bytes, por lo que la inferencia cabe en cualquier equipo convencional.
- VRAM estimada: no disponible; por el tamano del modelo y los 25 pasos temporales, el consumo es minimo y no requiere GPU dedicada.
- GPU recomendadas: no disponible; cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada, y el modelo esta pensado para ejecutarse incluso sin GPU.
- Despliegue: snnTorch/PyTorch, CLI de SpikeForge (`spikeforge-hub inspect reference/mnist-conv-net`) y exportacion a NIR. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, el propio autor indica que se trata de una configuracion de referencia con hiperparametros por defecto y no de un intento de estado del arte en clasificacion de MNIST con redes de impulsos.

| Modelo | Parametros | Contexto | Accuracy MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| capsize/spikeforge-mnist-conv-net | No disponible (pesos de 46293 bytes) | No aplica | 97,13 % (declarado) | BSD-3-Clause | Hub de SpikeForge y Hugging Face |
| Alternativas SNN sobre MNIST | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de referencia: el autor lo describe explicitamente como una configuracion con hiperparametros por defecto, no optimizada para alcanzar el estado del arte.
- Dominio muy restringido: solo clasifica digitos manuscritos MNIST en escala de grises de 28x28; no generaliza a otras tareas de vision sin reentrenamiento.
- Metrica no verificada: el 97,13 % procede del model-index declarado por el autor y figura como no verificado.
- Licencia de los datos de entrenamiento marcada como `unverified-candidate`, lo que introduce una incertidumbre sobre la trazabilidad de los datos mas alla de la atribucion a MNIST (LeCun, Cortes y Burges).
- Sin informacion sobre sesgos, calibracion, robustez frente a ruido o comportamiento fuera de distribucion.
- Sin soporte de cuantizacion documentado ni de despliegue en runtimes de inferencia estandar de LLM.
- El repositorio figura con 0.0 GB y sin descargas ni likes, por lo que no hay evidencia de uso en produccion por terceros.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso, pero debe revisarse la situacion de los datos de entrenamiento antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capsize/spikeforge-mnist-conv-net
- Sitio de SpikeForge: https://spikeforge.net/
- Hub de SpikeForge: https://spikeforge.net/hub/
- Repositorio GitHub de SpikeForge: https://github.com/Capsize-Games/spikeforge
