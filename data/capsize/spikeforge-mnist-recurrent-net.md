# capsize/spikeforge-mnist-recurrent-net

## Resumen

`capsize/spikeforge-mnist-recurrent-net` es un checkpoint de red neuronal de impulsos (SNN, *spiking neural network*) de referencia para clasificacion de digitos manuscritos del conjunto MNIST. Lo publica el proyecto SpikeForge (Capsize Games) como modelo de referencia dentro de su ecosistema de entrenamiento y despliegue de SNN, con pesos en formato PyTorch (`.pt`, 229 645 bytes) y libreria `spikeforge` basada en `snntorch`.

La arquitectura es una red recurrente de neuronas LIF (*leaky integrate-and-fire*) con una arista de retroalimentacion retardada un paso, entrenada durante 3 epocas y 25 pasos temporales sobre el split completo de entrenamiento de MNIST en CPU. Alcanza un 92,46 % de exactitud sobre las 10 000 muestras de test. No es un modelo de lenguaje ni un modelo fundacional: es un ejemplo reproducible y de bajo coste pensado para validar pipelines neuromorficos, exportacion a NIR (*Neuromorphic Intermediate Representation*) y comparaciones de referencia, no para competir con el estado del arte en vision.

Su relevancia radica en que sirve como punto de partida verificable (hash SHA-256 publicado, script de reproduccion incluido) para desarrolladores que quieran integrar SNN en flujos de trabajo neuromorficos o comparar topologias recurrentes frente a otras configuraciones del mismo framework.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN) recurrente, neuronas LIF con retroalimentacion retardada un paso |
| Parametros totales | no disponible (pesos de 229 645 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; 25 pasos temporales de simulacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (`.pt`), archivo `mnist-recurrent-net.pt` |

## Arquitectura y entrenamiento

El modelo es una SNN recurrente construida con `snntorch` bajo el framework SpikeForge. La topologia `recurrent_net` emplea neuronas LIF con una conexion de retroalimentacion retardada un paso temporal, lo que introduce memoria de corto plazo en la dinamica de la red. La inferencia se simula durante 25 pasos temporales por muestra.

El entrenamiento se realizo sobre el split completo de entrenamiento de MNIST (Yann LeCun, Corinna Cortes y Christopher J. C. Burges), durante 3 epocas, con semilla 0 y en CPU. El autor lo describe explicitamente como una configuracion de referencia con hiperparametros estandar, no como un intento ajustado de alcanzar el estado del arte. La reproduccion es directa mediante `python scripts/train_reference_models.py --only mnist-recurrent-net`. El checkpoint incluye hash SHA-256 (`764dc7332dc4ccf82dc37cbe2f8e3445b91f1b9b1854fd76dc88ffe18d36ce1e`) para verificar integridad. La etiqueta `nir` sugiere compatibilidad con el formato Neuromorphic Intermediate Representation para despliegue en hardware neuromorfico, aunque la model card no detalla el proceso de exportacion.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, MNIST).
- Procesamiento temporal mediante simulacion de 25 pasos de tiempo con neuronas LIF.
- Memoria recurrente de corto plazo gracias a la arista de retroalimentacion retardada.
- Compatibilidad declarada con el ecosistema SpikeForge (`spikeforge`, `spikeforge-hub`) y con `snntorch`.
- Etiquetado como compatible con NIR para representacion intermedia neuromorfica.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un clasificador de vision de dominio especifico.

## Casos de uso

- Validacion de pipelines neuromorficos: usar el checkpoint como referencia conocida (92,46 % en MNIST) para comprobar que una instalacion de SpikeForge, `snntorch` o un exportador NIR produce resultados coherentes antes de entrenar modelos propios.
- Pruebas de integracion en CI: el modelo pesa 229 KB y se ejecuta en CPU, por lo que puede incluirse en tests automatizados que verifiquen la carga de pesos, la simulacion temporal y la exactitud esperada sin coste de GPU.
- Comparacion de topologias SNN: servir de linea base recurrente frente a configuraciones feedforward u otras variantes del mismo framework para estudiar el efecto de la retroalimentacion en la precision.
- Docencia e investigacion en computacion neuromorfica: ejemplo reproducible y de bajo coste para ilustrar neuronas LIF, codificacion temporal y entrenamiento por retropropagacion en el tiempo en SNN.
- Prototipado de clasificacion de digitos en entornos de borde: al ser un modelo pequeno y compatible con NIR, puede emplearse como punto de partida para experimentos de despliegue en hardware neuromorfico o microcontroladores.
- Benchmark de infraestructura: medir latencia y throughput de simulacion de SNN en distintas plataformas (CPU, GPU, simuladores neuromorficos) con una carga de trabajo fija y bien caracterizada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| Clasificacion de imagenes | MNIST (`ylecun/mnist`) | Accuracy | 92,46 % | 10 000 (held-out) | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la practica; el checkpoint ocupa 229 645 bytes y el autor indica entrenamiento en CPU. La inferencia cabe en cualquier equipo convencional.
- GPU recomendadas: no disponibles; no se requiere GPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) seria mas que suficiente si se desea acelerar la simulacion.
- Cabe en GPU consumer: si, en cualquier modelo, e incluso en CPU.
- Opciones de despliegue: `spikeforge` y `spikeforge-hub` (segun la model card: `pip install spikeforge spikeforge-hub` y `spikeforge-hub inspect reference/mnist-recurrent-net`); `snntorch`/PyTorch para carga directa del `.pt`; exportacion a NIR para simuladores neuromorficos (no se detalla el procedimiento).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la informacion disponible. Como referencia contextual, el propio autor indica que se trata de una configuracion estandar y no de un intento de alcanzar el estado del arte en MNIST; no se dispone de cifras de modelos alternativos en la informacion proporcionada para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo clasifica digitos manuscritos de MNIST; no generaliza a otras tareas de vision ni a otros dominios.
- Precision moderada: 92,46 % en MNIST queda lejos del estado del arte en clasificacion de digitos; el autor lo declara explicitamente como referencia no ajustada.
- Resultado no verificado: la metrica del `model-index` tiene `verified: false` y procede del propio autor.
- Licencia de los datos de entrenamiento marcada como `unverified-candidate` en la model card, lo que conviene revisar antes de un uso comercial.
- Licencia de los pesos BSD-3-Clause: permite uso comercial con atribucion y sin endoso, pero debe conservarse el aviso de copyright.
- Sin informacion sobre sesgos, robustez ante ruido o dominios fuera de distribucion.
- Sin soporte linguistico ni de texto: no es adecuado para tareas de NLP, agentes o generacion.
- El repo figura con 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de adopcion ni mantenimiento comunitario.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX, etc.), lo que limita el despliegue fuera del ecosistema PyTorch/SpikeForge.

## Enlaces

- Hugging Face: https://huggingface.co/capsize/spikeforge-mnist-recurrent-net
- SpikeForge (web): https://spikeforge.net/
- SpikeForge (model hub): https://spikeforge.net/hub/
- SpikeForge (GitHub): https://github.com/Capsize-Games/spikeforge
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
