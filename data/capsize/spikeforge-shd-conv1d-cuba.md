# capsize/spikeforge-shd-conv1d-cuba

## Resumen

`capsize/spikeforge-shd-conv1d-cuba` es un checkpoint de red neuronal de impulsos (spiking neural network, SNN) de referencia publicado por Capsize dentro del ecosistema SpikeForge. Se trata de un modelo pequeno (132 988 bytes de pesos) entrenado sobre el dataset Spiking Heidelberg Digits (SHD), una tarea de clasificacion de digitos hablados codificados como trenes de impulsos, y no un modelo de lenguaje generativo.

El modelo implementa una topologia `conv1d_cuba` con neuronas CubaLIF (variante con dinamica sinaptica) y funcion surrogate ATan, entrenada con snnTorch durante 35 epocas y 40 pasos temporales sobre 140 canales cocleares agrupados. Alcanza un 68,11 % de accuracy en los 2264 ejemplos de test del split SHD.

Su relevancia es practica para investigadores en computacion neuromorfica: sirve como referencia reproducible y verificable (hash SHA-256 publicado, script de entrenamiento incluido) para comparar arquitecturas SNN y flujos de exportacion a NIR antes de desplegar en hardware neuromorfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN convolutional 1D con neuronas CubaLIF (dinamica sinaptica) y surrogate ATan |
| Parametros totales | no disponible (pesos de 132 988 bytes; recuento de parametros no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion, no de secuencia generativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificacion de digitos hablados, no multilingue) |
| Licencia | BSD-3-Clause (pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | PyTorch (`shd-conv1d-cuba.pt`) |

## Arquitectura y entrenamiento

La topologia es `conv1d_cuba (sidecar spec)`, una red de impulsos con capa convolucional unidimensional seguida de neuronas CubaLIF, que incorporan dinamica sinaptica ademas de la dinamica de membrana. El entrenamiento se realizo con snnTorch y funcion surrogate ATan para la propagacion del gradiente a traves de la no linealidad de disparo.

Segun la model card, el modelo se entreno sobre el split completo de SHD (8156 ejemplos de entrenamiento, 2264 de test) durante 35 epocas, con 40 pasos temporales y 140 canales cocleares agrupados, semilla 0, en una NVIDIA GeForce RTX 5080. La evaluacion sobre los 2264 ejemplos held-out tardo 167,6 s. La reproduccion se documenta con el comando `python scripts/train_zoo_models.py --only shd --publish`. No se detallan en la informacion disponible datos sobre regularizacion, optimizador, tasa de aprendizaje ni composicion exacta del preprocesado mas alla de los canales cocleares.

## Capacidades

- Clasificacion de secuencias de impulsos sobre el dataset SHD (digitos hablados codificados como spikes).
- Inferencia con 40 pasos temporales y 140 canales de entrada.
- Exportacion/importacion en formato NIR (Neural Intermediate Representation) segun las etiquetas del repositorio.
- Integracion con el flujo SpikeForge (`spikeforge-hub inspect`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No dispone de modo thinking, agentes ni capacidades multilingues.
- No es un modelo de proposito general: su unica tarea documentada es la clasificacion SHD.

## Casos de uso

- Investigacion en SNN: servir como baseline reproducible para comparar arquitecturas convolucionales de impulsos sobre SHD, gracias a la publicacion del hash SHA-256 y del script de entrenamiento.
- Validacion de pipelines SpikeForge: comprobar que el flujo de inspeccion (`spikeforge-hub inspect reference/shd-conv1d-cuba`) y la carga de pesos `.pt` funcionan correctamente antes de entrenar modelos propios.
- Pruebas de exportacion a NIR: usar el checkpoint como entrada para verificar conversiones a representaciones intermedias orientadas a hardware neuromorfico.
- Prototipado de reconocimiento de voz basado en eventos: emplear el modelo como punto de partida para tareas de clasificacion de audio codificado en spikes en entornos de bajo consumo.
- Docencia y formacion: ejemplo compacto (menos de 133 KB de pesos) para explicar el entrenamiento de SNN con snnTorch y funciones surrogate.
- Benchmarking de hardware neuromorfico: medir latencia y consumo de una red de 40 pasos temporales en plataformas de simulacion o chips neuromorficos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Dataset | Metrica | Valor | Muestras | Verificado |
|---|---|---|---|---|
| SHD | Accuracy | 68,11 % | 2264 (held-out) | No |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan 132 988 bytes, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el autor entreno en una NVIDIA GeForce RTX 5080.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual y tambien en CPU.
- Opciones de despliegue: snnTorch/PyTorch, SpikeForge (`spikeforge-hub`), exportacion NIR; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: la evaluacion completa de 2264 muestras tardo 167,6 s en la RTX 5080 del autor (aproximadamente 74 ms por muestra, calculo derivado); no se publican cifras de throughput en produccion.

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos comparables con especificaciones detalladas. Como referencia de categoria, el propio dataset SHD se asocia habitualmente a arquitecturas SNN como LSNN o redes recurrentes de impulsos, pero no se dispone de datos de parametros, contexto ni licencia de esos modelos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Accuracy SHD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| capsize/spikeforge-shd-conv1d-cuba | no disponible (132 988 bytes de pesos) | no aplica | 68,11 % | BSD-3-Clause | Hugging Face |
| Alternativas SNN sobre SHD | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (clasificacion SHD); no es util para generacion de texto ni para tareas fuera del dominio de digitos hablados en spikes.
- El resultado de 68,11 % esta marcado como no verificado en el model-index; procede del propio autor.
- No se documentan sesgos, pero el dataset SHD tiene un vocabulario y condiciones de grabacion acotados, lo que limita la generalizacion.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de sobreajuste al split y de mala generalizacion fuera de la distribucion de SHD.
- Licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; los datos de entrenamiento son CC-BY-4.0 y requieren atribucion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se publican detalles de cuantizacion ni de despliegue en hardware neuromorfico real, solo en simulacion con snnTorch.

## Enlaces

- Hugging Face: https://huggingface.co/capsize/spikeforge-shd-conv1d-cuba
- SpikeForge: https://spikeforge.net/
- SpikeForge model hub: https://spikeforge.net/hub/
- GitHub de SpikeForge: https://github.com/Capsize-Games/spikeforge
- Paper del dataset SHD: Cramer, B., Stradmann, Y., Schemmel, J., Zenke, F., "The Heidelberg Spiking Data Sets for the Systematic Evaluation of Spiking Neural Networks", IEEE TNNLS 33, 2744-2757 (2022), doi:10.1109/TNNLS.2020.3044364
