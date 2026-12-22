# capsize/spikeforge-mnist-fc-legacy

## Resumen

`capsize/spikeforge-mnist-fc-legacy` es un checkpoint de red neuronal de impulsos (SNN, *spiking neural network*) de referencia publicado por el proyecto SpikeForge, desarrollado por Capsize. Se trata de un modelo de clasificacion de imagenes entrenado sobre el conjunto MNIST de digitos manuscritos, con una topologia fully connected denominada `fc_legacy` y entrenado con el framework `snntorch` sobre PyTorch.

El modelo resuelve la tarea de clasificacion de imagenes de 28x28 pixeles en 10 clases (digitos 0-9) mediante una red de impulsos con 25 pasos temporales. Su relevancia no radica en el rendimiento (94,29% de exactitud en el conjunto de test de 10.000 muestras), sino en su valor como referencia reproducible y verificable para validar flujos de trabajo neuromorficos, exportacion a NIR y conversiones entre frameworks SNN.

El checkpoint ocupa 414.351 bytes (unos 0,4 MB) y se distribuye bajo licencia BSD-3-Clause. Es una configuracion de referencia con hiperparametros estandar, no un intento de alcanzar el estado del arte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (SNN) fully connected, topologia `fc_legacy` |
| Parametros totales | no disponible (pesos en fichero de 414.351 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (`mnist-fc-legacy.pt`); compatible con NIR y snntorch |

## Arquitectura y entrenamiento

El modelo es una red neuronal de impulsos de topologia fully connected (`fc_legacy`) implementada con `snntorch` sobre PyTorch. La inferencia se ejecuta durante 25 pasos temporales (time steps), lo que implica una dinamica temporal de 25 iteraciones por muestra. El checkpoint es exportable al formato NIR (Neuromorphic Intermediate Representation), lo que facilita su portabilidad a plataformas neuromorficas y a otros simuladores SNN.

El entrenamiento se realizo sobre el conjunto de entrenamiento completo de MNIST durante 3 epocas, con semilla 0 y en CPU. No se menciona el uso de tecnicas de ajuste fino por refuerzo, destilacion ni aumentacion de datos. El autor indica explicitamente que se trata de una configuracion de referencia con hiperparametros estandar, reproducible mediante el script `scripts/train_reference_models.py --only mnist-fc-legacy`. La licencia de los datos de entrenamiento figura como `unverified-candidate`.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (MNIST, 28x28, 10 clases).
- Inferencia con dinamica temporal de 25 pasos sobre arquitectura de impulsos.
- Exportacion e interoperabilidad mediante NIR (Neuromorphic Intermediate Representation).
- Compatibilidad con el ecosistema `snntorch` y PyTorch.
- Inspeccion y gestion mediante las herramientas `spikeforge` y `spikeforge-hub`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Validacion de pipelines neuromorficos: sirve como checkpoint de referencia para comprobar que una instalacion de `spikeforge` o `snntorch` produce las puntuaciones esperadas (94,29% en MNIST) antes de entrenar modelos propios.
- Pruebas de exportacion a NIR: al ser un modelo pequeno y bien documentado, es adecuado para verificar la conversion de pesos PyTorch a NIR y su carga en simuladores neuromorficos o hardware de impulsos.
- Docencia e investigacion en SNN: permite ilustrar el entrenamiento de una red de impulsos fully connected con 25 time steps y comparar su comportamiento frente a redes artificiales clasicas.
- Benchmark de infraestructura de inferencia: con 414 KB de pesos, se usa para medir latencia, throughput y consumo en CPU, GPU o plataformas neuromorficas sin que el tamano del modelo sea un cuello de botella.
- Integracion en aplicaciones de reconocimiento de digitos: puede emplearse como clasificador base en demos de digitalizacion de formularios o lectura de codigos postales manuscritos, siempre que la precision del 94,29% sea suficiente.
- Reproducibilidad de experimentos: el hash SHA-256 y la configuracion documentada permiten auditar resultados y comparar variantes de entrenamiento (epocas, time steps, semilla) contra esta linea base.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|---|
| image-classification | mnist (ylecun/mnist) | accuracy | 94,29% | 10000 (held-out) | No (declarado por el autor) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (414.351 bytes); el consumo real depende del framework y del lote, pero es despreciable en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU; el entrenamiento de referencia se realizo en CPU. Cualquier GPU (incluso integrada) es suficiente.
- Cabe en cualquier GPU consumer y en CPU sin restricciones practicas de memoria.
- Opciones de despliegue: `snntorch` sobre PyTorch, exportacion a NIR para simuladores neuromorficos, y las herramientas `spikeforge` / `spikeforge-hub` (`pip install spikeforge spikeforge-hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| capsize/spikeforge-mnist-fc-legacy | SNN fully connected | no disponible (414 KB) | no aplica | 94,29% (held-out) | BSD-3-Clause | Hugging Face |
| Modelos SNN de referencia en snntorch | SNN (MLP/CNN) | no disponible | no aplica | no disponible en la informacion | no disponible | Repositorios snntorch |
| Redes fully connected clasicas para MNIST | ANN | no disponible | no aplica | no disponible en la informacion | no disponible | Multiples |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo esta restringido a clasificacion de digitos MNIST; no generaliza a otras tareas ni a imagenes fuera de esa distribucion.
- La exactitud del 94,29% es inferior a la de redes convolucionales clasicas en MNIST (habitualmente por encima del 99%); es una configuracion de referencia, no ajustada.
- El resultado no esta verificado por un tercero (`verified: false`); es un dato declarado por el autor.
- La licencia de los datos de entrenamiento figura como `unverified-candidate`, lo que introduce una incertidumbre sobre la trazabilidad de los datos.
- Aunque la licencia del checkpoint es BSD-3-Clause (permisiva para uso comercial), la incertidumbre sobre la licencia de los datos debe evaluarse antes de un despliegue en produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni capacidades multilingues.
- La arquitectura de impulsos requiere frameworks especificos (`snntorch`, NIR); no es directamente desplegable en stacks de inferencia convencionales como vLLM u Ollama.
- El repositorio tiene 0 descargas y 0 likes, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/capsize/spikeforge-mnist-fc-legacy
- SpikeForge (web): https://spikeforge.net/
- SpikeForge (model hub): https://spikeforge.net/hub/
- SpikeForge (GitHub): https://github.com/Capsize-Games/spikeforge
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
