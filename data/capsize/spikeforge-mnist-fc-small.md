# capsize/spikeforge-mnist-fc-small

## Resumen

`capsize/spikeforge-mnist-fc-small` es un checkpoint de red neuronal de impulsos (SNN, *spiking neural network*) de referencia para clasificacion de digitos manuscritos del dataset MNIST. Lo publica el proyecto SpikeForge (Capsize Games) dentro de su hub de modelos, y se entrena con la libreria `snntorch` sobre PyTorch, con exportacion en formato NIR (Neuromorphic Intermediate Representation) para su despliegue en hardware neuromorfico.

Se trata de un modelo pequeno y de proposito generalista para validacion de pipelines: topologia totalmente conectada (`fc_small`), 3 epocas de entrenamiento sobre el split completo de MNIST, 25 pasos temporales y semilla 0, entrenado en CPU. El fichero de pesos ocupa 109.117 bytes (aproximadamente 106,6 KiB), lo que lo situa en el rango de modelos de presupuesto muy reducido, orientados a dispositivos de borde (*edge*) y a la experimentacion con codificacion temporal de impulsos.

Su relevancia radica en que sirve como referencia reproducible y verificable (SHA-256 publicado) para comparar implementaciones de SNN frente a alternativas de redes densas clasicas, y como punto de partida para flujos de trabajo neuromorficos que requieren modelos de muy bajo consumo. No es un modelo de lenguaje: no genera texto ni soporta instrucciones; su unica tarea es clasificacion de imagenes de 28x28 pixeles en 10 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN) totalmente conectada, topologia `fc_small`, 25 pasos temporales |
| Parametros totales | No disponible (el fichero de pesos ocupa 109.117 bytes; el numero exacto de parametros no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.pt` (PyTorch / snntorch), con soporte de exportacion a NIR (Neuromorphic Intermediate Representation) |
| Framework | `snntorch` sobre PyTorch; libreria de carga `spikeforge` |
| Tamano del repositorio | 0.0 GB (fichero de pesos de 109.117 bytes) |
| SHA-256 de pesos | `f9564c1957a3b8fd5c3b139ffce410ef9ee7abdab86c8d406290d1c1deb90db7` |
| Dataset de entrenamiento | `ylecun/mnist` (split completo de entrenamiento) |
| Licencia de los datos de entrenamiento | `unverified-candidate` |

## Arquitectura y entrenamiento

El modelo es una SNN de tipo *feedforward* totalmente conectada, implementada con `snntorch` y ejecutada durante 25 pasos temporales por inferencia. La informacion se codifica en el dominio temporal mediante trenes de impulsos, lo que permite ejecutar la red sobre hardware neuromorfico o simuladores de impulsos. La topologia `fc_small` corresponde al preset completamente conectado mas pequeno del proyecto, pensado para presupuestos de computo de borde.

El entrenamiento se realizo sobre el split completo de entrenamiento de MNIST durante 3 epocas, con semilla 0 y en CPU, usando hiperparametros estandar de referencia. El autor indica explicitamente que no se trata de un intento ajustado para alcanzar el estado del arte, sino de una configuracion de referencia reproducible mediante el script `scripts/train_reference_models.py --only mnist-fc-small`. No se documentan datos sobre el algoritmo de entrenamiento (por ejemplo, retropropagacion a traves del tiempo con funcion de supervivencia), la composicion exacta del dataset ni tecnicas de regularizacion. La exportacion a NIR sugiere compatibilidad con el ecosistema neuromorfico, aunque no se detallan los backends de hardware soportados.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (MNIST, 10 clases, imagenes de 28x28 pixeles).
- Inferencia con codificacion temporal de impulsos a lo largo de 25 pasos temporales.
- Exportacion a NIR (Neuromorphic Intermediate Representation) para despliegue en hardware neuromorfico.
- Carga e inspeccion mediante la CLI de `spikeforge-hub`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de digitos en dispositivos de borde: el modelo cabe en 109.117 bytes de pesos y puede ejecutarse en microcontroladores o sensores con presupuesto de memoria muy reducido para tareas de reconocimiento de formularios o lecturas de digitos manuscritos.
- Validacion de pipelines neuromorficos: sirve como referencia reproducible (SHA-256 publicado) para verificar que una cadena de compilacion o un backend de hardware neuromorfico produce las salidas esperadas antes de desplegar modelos mayores.
- Benchmarking de simuladores SNN: al ser una configuracion de referencia con hiperparametros estandar, permite comparar el rendimiento y la latencia de distintos simuladores de impulsos (snntorch, NIR, backends de hardware) sobre una carga controlada.
- Prototipado academico y docencia: ejemplo minimo y reproducible de entrenamiento de una SNN con `snntorch`, util para ilustrar codificacion temporal, 25 pasos de simulacion y evaluacion sobre MNIST.
- Pruebas de integracion en CI: el modelo y su script de entrenamiento permiten comprobar de forma automatizada que las dependencias de `spikeforge` y `snntorch` funcionan correctamente en un entorno dado.
- Investigacion sobre eficiencia energetica: al ser una SNN de bajo presupuesto, puede emplearse como linea base para medir consumo y latencia frente a redes densas equivalentes en tareas de vision de baja resolucion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| Clasificacion de imagenes | MNIST (`ylecun/mnist`) | Accuracy | 92,16 % | 10.000 (held-out) | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109.117 bytes de pesos, el modelo es compatible con ejecucion en CPU y en dispositivos de muy baja memoria.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en CPU, por lo que no se requiere GPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (y tambien en CPU), dado el tamano reducido de los pesos.
- Opciones de despliegue: libreria `spikeforge` y `spikeforge-hub` (CLI `spikeforge-hub inspect reference/mnist-fc-small`), `snntorch` sobre PyTorch y exportacion a NIR para backends neuromorficos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, la accuracy de 92,16 % sobre MNIST es inferior a la de redes convolucionales densas clasicas (habitualmente por encima del 99 %), lo que es coherente con el caracter de configuracion de referencia sin ajuste del autor; no se dispone de cifras de SNN comparables en la informacion suministrada.

## Limitaciones y advertencias

- El autor declara explicitamente que no es un intento ajustado para alcanzar el estado del arte: la accuracy de 92,16 % es una linea base de referencia con hiperparametros estandar.
- El resultado de 92,16 % figura como no verificado (`verified: false`) en el `model-index`.
- La licencia de los datos de entrenamiento se marca como `unverified-candidate`, lo que introduce una incertidumbre sobre los terminos de uso de los datos subyacentes.
- Modelo especializado exclusivamente en MNIST: no generaliza a otras tareas de vision, no procesa texto y no admite instrucciones.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma, al no ser un modelo de lenguaje.
- No se documentan requisitos de version de `snntorch`, PyTorch ni `spikeforge`, lo que puede afectar a la reproducibilidad en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/capsize/spikeforge-mnist-fc-small
- Sitio del proyecto SpikeForge: https://spikeforge.net/
- Hub de modelos SpikeForge: https://spikeforge.net/hub/
- Repositorio GitHub: https://github.com/Capsize-Games/spikeforge
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
