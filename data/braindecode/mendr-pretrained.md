# braindecode/mendr-pretrained

## Resumen

MENDR (Manifold-Embedded Neural Data Representations) es un modelo fundacional preentrenado para decodificacion de senales EEG, desarrollado por Matthew Chen y colaboradores (grupo de May Dongmei Wang, con participacion de investigadores asociados a BrainDecode). El checkpoint publicado en `braindecode/mendr-pretrained` es un espejo del checkpoint original alojado en `MatthewChen37/MENDR-Manifold-Embedded-Neural-Data-Representations`, pensado para su integracion en la libreria `spd_learn` mediante la clase `MENDR` y el metodo `load_pretrained_encoder`.

El modelo aborda un problema clasico en interfaces cerebro-computador: la heterogeneidad de montajes de electrodos entre registros y sujetos. Para ello combina geometria riemanniana sobre matrices de covarianza (matrices simetricas definidas positivas, SPD) con un codificador neuronal entrenado sobre el corpus TUH EEG, de forma que las representaciones sean agnosticas al canal. El checkpoint ocupa 4,84 MB, lo que indica un encoder compacto orientado a extraccion de caracteristicas y clasificacion posterior con cabezales especificos de tarea.

Su relevancia ahora radica en que se publica como modelo fundacional abierto (MIT) con un articulo aceptado en NeurIPS 2026, lo que facilita reutilizar un encoder preentrenado en lugar de entrenar desde cero en cada dataset EEG, donde los datos etiquetados suelen ser escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder neuronal con representaciones embebidas en variedad riemanniana (matrices SPD) |
| Parametros totales | No disponible (checkpoint de 4,84 MB en `pretrained.pth`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la API de ejemplo usa ventanas de `n_times=1000` muestras a `sfreq=250` Hz (4 s) y 22 canales |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (senales EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pretrained.pth`) |

## Arquitectura y entrenamiento

MENDR es un codificador para senales EEG que proyecta la informacion de los canales en un espacio de matrices simetricas definidas positivas y aplica capas adaptadas a geometria riemanniana, en lugar de operar unicamente sobre la serie temporal en el dominio euclideo. Esta formulacion permite que el encoder sea agnostico al numero y disposicion de electrodos: la API de ejemplo instancia el modelo con `n_chans=22`, pero la arquitectura esta disenada para aceptar montajes variables, lo que explica el enfasis del titulo en "channel-agnostic EEG foundation modeling".

El preentrenamiento se realizo sobre TUH EEG (Temple University Hospital EEG Corpus), un corpus clinico de gran volumen con registros de multiples montajes. No se dispone en la informacion proporcionada del numero exacto de tokens ni del detalle de regimenes de entrenamiento (autosupervisado, RLHF o DPO no aplican en este dominio; no disponible). La verificacion de conversion del checkpoint con `neuraltrain` reporta 99 de 107 claves emparejadas; las 8 claves faltantes corresponden a la cabeza de clasificacion y a buffers no preentrenados (`filter_bank.window`, `filter_bank.n_`, `classifier.0/1/4.weight` y `.bias`), y las dos claves inesperadas son `filter_bank.window` y `filter_bank.n_`.

## Capacidades

- Extraccion de representaciones (embeddings) de senales EEG multicanal mediante el encoder preentrenado.
- Agnostica al canal: tolera configuraciones variables de electrodos, incluida la API con `n_chans=22` en el ejemplo oficial.
- Clasificacion posterior de tareas neurologicas mediante cabezales especificos que el usuario debe entrenar (la cabeza original no esta incluida en el checkpoint).
- Uso como inicializacion de modelos supervisados en datasets EEG pequenos.
- Integracion con `spd_learn` (`spd_learn.models.MENDR` y `load_pretrained_encoder`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; no es un modelo de lenguaje.

## Casos de uso

- Clasificacion de patologias epilepticas: se carga el encoder preentrenado sobre TUH EEG y se entrena un cabezal de clasificacion sobre un dataset hospitalario concreto; el preentrenamiento aporta representaciones que en EEG clinico rara vez pueden aprenderse por falta de etiquetas.
- Deteccion de eventos en BCI: aplicacion a tareas de imaginería motora o potenciales evocados entrenando un clasificador sobre los embeddings de ventanas de 1000 muestras a 250 Hz.
- Transferencia entre centros: al ser agnostico al canal, permite reutilizar el encoder en hospitales con montajes distintos (por ejemplo, 16, 32 o 64 electrodos) sin reentrenar desde cero.
- Investigacion de neuro marcadores: uso de los embeddings como entrada para analisis de interpretabilidad o agrupacion no supervisada de registros.
- Prototipado rapido de pipelines EEG: el checkpoint de 4,84 MB permite iterar en CPU o GPU de consumo sin recursos de entrenamiento masivos.
- Validacion de pipelines con `spd_learn`: el modelo se puede usar como referencia para testear implementaciones de capas SPD dentro de la libreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el checkpoint pesa 4,84 MB, por lo que la inferencia es viable incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 2060 o superior) es mas que suficiente; tambien funciona en CPU para ventanas de 1000 muestras y 22 canales.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: carga directa con PyTorch y `spd_learn` (`MENDR` + `load_pretrained_encoder`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MENDR (este) | Encoder EEG fundacional con geometria riemanniana | No disponible (checkpoint 4,84 MB) | Ventana de 1000 muestras a 250 Hz en el ejemplo | MIT | Hugging Face + GitHub original |
| BioSerenity/LaBraM | Transformer EEG fundacional | No disponible en esta ficha | No disponible | No disponible | No disponible |
| Otros encoders EEG en BrainDecode | Encoders especificos por tarea | No disponible | No disponible | MIT segun BrainDecode | No disponible |

## Limitaciones y advertencias

- El checkpoint contiene solo el encoder; la cabeza de clasificacion no esta incluida y debe entrenarse para cada tarea.
- El preentrenamiento se realizo sobre TUH EEG, por lo que puede existir sesgo hacia distribuciones de senal clinicas de ese corpus.
- No es un modelo de lenguaje: no genera texto ni responde instrucciones; cualquier uso fuera de EEG supone un error de aplicacion.
- La compatibilidad de montajes es un diseno del modelo, pero no se han publicado metricas de rendimiento por numero de canales en la informacion disponible.
- Los datos de benchmark y la ficha no detallan el regimen de entrenamiento ni el numero de tokens vistos, lo que limita evaluar su generalizacion.
- Licencia MIT: permite uso comercial sin restricciones adicionales, con atribucion segun los terminos de MIT.
- El repositorio se ha actualizado el mismo dia de su creacion y presenta 0 descargas y 0 likes, por lo que no hay evidencia de comunidad ni de validacion externa todavia.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/mendr-pretrained
- Checkpoint original en HF: https://huggingface.co/MatthewChen37/MENDR-Manifold-Embedded-Neural-Data-Representations/blob/main/pretrained.pth
- Repositorio GitHub original: https://github.com/MatthewChen37/MENDR-Manifold-Embedded-Neural-Data-Representations
- Articulo arXiv: https://arxiv.org/abs/2508.04956
- Pull request en `spd_learn`: `spdlearn/spd_learn#119`
