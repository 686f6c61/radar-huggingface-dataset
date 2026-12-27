# he-is-me/iris-live-tracking

## Resumen

Iris live tracking es un repositorio de pesos publicado por el usuario he-is-me que contiene una red neuronal pequena destinada al seguimiento en tiempo real de la voz del cantante y de la melodia principal en canciones completas. El modelo se ha desarrollado para el proyecto Iris (Project-Iris), una herramienta de audio de codigo abierto, y se entrena mediante el script `tools/tune/train.py` incluido en dicho proyecto.

La red se ha entrenado de forma destilada a partir de las predicciones de RMVPE, un estimador de pitch ampliamente utilizado, sobre fragmentos de canciones del dataset FMA CC BY. El repositorio incluye `tune.pt` (los pesos de la red), `last.pt` (checkpoint para continuar el entrenamiento) y `metrics.jsonl` (registro de perdidas y pruebas).

El interes practico radica en que se trata de un modelo extremadamente ligero (repositorio de 0,1 GB) orientado a inferencia en tiempo real, lo que permite integrarlo en herramientas de correccion de tono, karaoke o analisis musical sin requerir GPU de gama alta. Al no existir model card con especificaciones formales, la mayoria de datos tecnicos debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal pequena; tipo exacto no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo orientado a audio por tramas, no a texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible (modelo de audio, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), segun los ficheros `tune.pt` y `last.pt` |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que se trata de "a small network" (una red pequena) que sigue al cantante y a la melodia principal a lo largo de canciones completas. No se especifican el tipo de bloques (convolucionales, recurrentes, transformer o hibridos), el numero de capas ni las dimensiones internas.

El entrenamiento se realizo mediante destilacion: la red aprende a partir de lo que RMVPE (estimador de pitch basado en redes y presentado en el paper arXiv:2306.15412) predice sobre fragmentos de canciones del dataset FMA CC BY. El conjunto de canciones no se distribuye en el repositorio. El repositorio proporciona `metrics.jsonl` con la evolucion de la perdida y resultados de pruebas, asi como `last.pt` para reanudar el entrenamiento. No consta informacion sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Seguimiento de la voz del cantante (pitch vocal) en canciones completas.
- Seguimiento de la melodia principal (linea melodica predominante) de forma simultanea a la voz.
- Funcionamiento en tiempo real ("live tracking").
- Integracion con el proyecto Iris a traves de su pipeline de entrenamiento (`tools/tune/train.py`).
- No se ha documentado soporte de tool calling, agentes, razonamiento multiturno ni capacidades linguisticas o multimodales de texto.
- No se ha documentado modo de razonamiento ni funciones de vision o audio generativo.

## Casos de uso

- Correccion de tono en tiempo real: la red puede seguir el pitch vocal mientras el usuario canta y alimentar un corrector de afinacion que actue en un DAW o en una aplicacion web, gracias a su baja huella de recursos.
- Karaoke o visualizacion de melodia: la deteccion de la linea melodica principal permite resaltar la nota que debe cantar el usuario y compararla con la voz detectada.
- Analisis musical automatizado: procesar grabaciones completas para extraer contornos de voz y melodia con un modelo ligero, util en estudios musicologicos o en catalogacion de canciones.
- Practicas de canto con retroalimentacion: una app movil o de escritorio puede evaluar la afinacion del usuario frente a la melodia original usando `tune.pt` en CPU o GPU integrada.
- Transcripcion asistida de voz cantada: generar una linea de pitch como paso previo a la transcripcion a MIDI o a partitura.
- Herramientas de produccion en el navegador: por el tamano reducido del repositorio (0,1 GB), es viable desplegar la red en entornos con memoria limitada o en procesos de audio de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene `metrics.jsonl`, pero sus valores concretos no se han facilitado, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) se espera un consumo muy bajo, inferior a 1 GB en los pesos, adecuado para GPU consumer e incluso CPU.
- GPU recomendadas: no disponible; por su ligereza, cualquier GPU consumer reciente (por ejemplo, series RTX) deberia ser mas que suficiente, pero no se han publicado requisitos oficiales.
- Cabe en GPU consumer: si, segun el tamano declarado del repositorio, aunque no hay confirmacion del autor.
- Opciones de despliegue: inferencia en PyTorch (motor del proyecto Iris). No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI (son motores orientados a modelos de lenguaje y no aplican a esta red de audio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris live tracking | Seguimiento de voz y melodia en audio | no disponible (red pequena) | no aplica | no disponible | Hugging Face (`he-is-me/iris-live-tracking`) |
| RMVPE | Estimador de pitch (referencia de destilacion) | no disponible en la informacion | no aplica | no disponible en la informacion | Paper arXiv:2306.15412 |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es muy escueta y no documenta la arquitectura, los parametros ni el rendimiento numerico, lo que dificulta una evaluacion rigurosa.
- No se especifica la licencia del modelo; el uso comercial no puede asumirse sin consultar al autor, especialmente teniendo en cuenta que el entrenamiento parte de datos de FMA CC BY y de predicciones de RMVPE.
- Al estar entrenado por destilacion a partir de RMVPE en fragmentos de canciones, su precision fuera de la distribucion (generos no representados en FMA, instrumentacion atipica) no esta documentada.
- El repositorio no incluye las canciones de entrenamiento ni el dataset completo, por lo que la reproducibilidad depende de reconstruir el dataset FMA CC BY.
- Riesgo de errores de seguimiento en pasajes polifonicos o con mezclas vocales densas: no hay datos publicados sobre tasas de error.
- No es un modelo de lenguaje: no ofrece capacidades de generacion de texto, codigo ni razonamiento, y no debe compararse con LLM.
- No se ha verificado el estado de mantenimiento del proyecto Iris ni la compatibilidad a largo plazo de los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/he-is-me/iris-live-tracking
- Proyecto Iris: https://github.com/Jajuan-Rogers/Project-Iris
- Paper de RMVPE: https://arxiv.org/abs/2306.15412
- Dataset FMA CC BY en Hugging Face: https://huggingface.co/datasets/Lucasgitguy-co/FMA-CC-BY-Text-to-Music
