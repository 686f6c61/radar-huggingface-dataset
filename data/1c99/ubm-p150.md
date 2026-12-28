# 1c99/ubm-p150

## Resumen

UBM P150 es un port no oficial del modelo Universal Brain Model (UBM) de Meta, en su version base y limitado a la modalidad EEG, para ejecutarse sobre una unica tarjeta Tenstorrent Blackhole p150a mediante TTNN y tt-metal. El repositorio, publicado por el usuario 1c99 en Hugging Face, no contiene pesos: ofrece el codigo de portabilidad que permite cargar el checkpoint `facebook/universal-brain-base` y transformar ventanas EEG de 64 canales, preprocesadas con el processor de Meta, en los tokens de salida del encoder. La tarea declarada en el pipeline es `feature-extraction`.

El proyecto es relevante porque demuestra la ejecucion de un modelo de neuroIA de gran escala sobre hardware no GPU (aceleradores Tenstorrent) con latencias de milisegundos: entre 2,58 ms y 11,30 ms por ventana de 2 s u 8 s, segun perfil (`accurate` o `fast`) y alcance de la medicion. La arquitectura concreta y el numero de parametros no se detallan en la informacion disponible; la model card solo indica que se trata de un encoder del release base de Meta y que el port cubre exclusivamente el camino EEG.

La licencia es mixta y restrictiva: el codigo del port es Apache-2.0, pero los pesos son propiedad de Meta bajo CC BY-NC 4.0, por lo que el uso comercial queda prohibido. El propio autor etiqueta el modelo como uso exclusivo en investigacion y no dispositivo medico, y excluye explicitamente diagnostico clinico o cualquier decision sobre individuos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder del Universal Brain Model (base) de Meta; arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; ventanas fijas de 2 s y 8 s con 64 canales EEG |
| Tipos de cuantizacion | no disponible; el port se ejecuta frente a referencia fp32 en perfiles `accurate` y `fast` |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | Codigo del port: Apache-2.0. Pesos: CC BY-NC 4.0 (no comercial). Codigo upstream de Meta: MIT |
| Formato de pesos | Checkpoint original de Hugging Face (`facebook/universal-brain-base`, revision `821039809dcd`); los pesos no se incluyen en el repositorio del port |

## Arquitectura y entrenamiento

La model card del port no describe en detalle la arquitectura interna de UBM; se refiere al paper de H. Banville et al., "Universal Brain Model: scaling a single architecture across recording devices" (arXiv:2612.34411), que propone escalar una unica arquitectura a traves de distintos dispositivos de registro neuronal. El release base que se ejecuta aqui corresponde unicamente al camino EEG: el modelo convierte ventanas de 64 canales EEG, preprocesadas por el processor oficial de Meta, en tokens del encoder. No cubre MEG, iEEG, fMRI ni fNIRS, ni otras tallas de modelo.

El port en si es una implementacion en TTNN sobre tt-metal v0.81.0-rc1 (`18b718f8`) que adapta codigo de `tt_med_common/vit.py`, derivado a su vez de `models/experimental/depth_anything_v2/tt/model_def.py` de tt-metal (Apache-2.0, Tenstorrent AI ULC). La model card indica que el checkpoint de Meta fue entrenado sobre un subconjunto de los estudios de preentrenamiento y que se esperan checkpoints actualizados; tambien advierte de que los datos publicos de investigacion usados no son representativos de todas las poblaciones, dispositivos y paradigmas. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset mas alla de las referencias, ni sobre si se aplico RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas a partir de ventanas EEG de 64 canales, en ventanas de 2 s y 8 s, sin canales de padding.
- Generacion de tokens del encoder (representaciones latentes), no decodificacion ni clasificacion de tareas.
- Ejecucion en una unica tarjeta Tenstorrent Blackhole p150a con perfil `accurate` (con resultado de compuerta) y perfil `fast` (sin resultado de compuerta).
- Reutilizacion de la tabla posicional entre ventanas en modo stream, reduciendo el tiempo por ventana.
- Soporte de batch 1 verificado; tamanos de batch superiores a 1 no estan cubiertos por las pruebas de compuerta.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo linguistico.
- No incluye cabeza de tarea (task head): el release de Meta solo entrega el encoder, por lo que no produce predicciones de tarea.

## Casos de uso

- Investigacion en neuroIA con hardware alternativo: ejecutar el encoder UBM base sobre una p150a permite validar pipelines de investigacion sin depender de GPU, gracias a latencias de 2,58-11,30 ms por ventana segun perfil y alcance.
- Extraccion de embeddings EEG para modelos posteriores: el encoder produce tokens por ventana que pueden alimentar clasificadores, decodificadores o estudios de representacion entrenados aparte, dado que el release no incluye task head.
- Procesamiento en streaming de senales EEG: el modo stream mantiene la tabla posicional en la tarjeta entre ventanas, con 3,39 ms (2 s) y 10,25 ms (8 s) por ventana en perfil `accurate`, adecuado para experimentos de analisis casi en tiempo real.
- Validacion de portabilidad de modelos neuroIA en laboratorio: el repositorio incluye pruebas pytest separadas por marcadores (`not device` y `device`) y una comprobacion de precision frente a la referencia fp32 (14 de 14 filas puntuadas en PASS, 1 fila sin datos por ausencia de tarea downstream).
- Reproduccion y auditoria de resultados: el script `dev/fetch_upstream.sh` descarga los pesos desde Meta en una revision fijada y verifica su sha256, lo que facilita entornos de investigacion reproducibles.
- Investigacion sobre datasets publicos de EEG: la comprobacion de precision usa el EEG Motor Movement/Imagery Dataset de PhysioNet (Open Data Commons Attribution License), lo que sirve como base para experimentos comparables.
- Exploracion de inferencia determinista frente a fp32: los perfiles `accurate` y `fast` permiten analizar el compromiso entre velocidad y concordancia numerica en un contexto de investigacion no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. El release no incluye task head, por lo que no hay metricas downstream. Si se publican mediciones de velocidad y de concordancia numerica con la referencia fp32:

| Medicion (p150a, batch 1) | Accurate, 8 s | Accurate, 2 s | Fast, 8 s | Fast, 2 s |
|---|---|---|---|---|
| Extremo a extremo | 11,30 ms | 3,73 ms | 7,16 ms | 3,09 ms |
| Stream | 10,25 ms | 3,39 ms | 6,37 ms | 2,74 ms |
| Solo dispositivo (replay de traza) | 9,74 ms | 3,23 ms | 5,91 ms | 2,58 ms |

Medidas tomadas en un PC con AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5, tt-metal v0.81.0-rc1 (`18b718f8`), el 25 de diciembre de 2026. El preprocesado se ejecuta en el host con el processor de Meta y queda fuera del intervalo medido. En la comprobacion de precision frente a fp32, 14 de 14 filas puntuadas obtienen PASS y 1 fila queda sin datos por no existir tarea downstream.

## Requisitos de hardware

- Hardware objetivo: una unica tarjeta Tenstorrent Blackhole p150a; el port esta disenado y medido para ese dispositivo.
- VRAM estimada: no disponible; no se aplica VRAM de GPU al tratarse de un acelerador Tenstorrent, y el tamano de los pesos no se detalla.
- GPU recomendadas: no disponibles; no se documenta ejecucion en GPUs NVIDIA, AMD u otras.
- Cabe en GPU de consumo: no disponible; el unico backend documentado es TTNN sobre p150a.
- Entorno de despliegue: tt-metal v0.81.0-rc1 (`18b718f8`) compilado en `$HOME/tt-metal`; no hay imagen de contenedor, servidor ni pesos en el repositorio, y `tt serve` / `tt-model serve` no aplican.
- Plataforma de pruebas: AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5.
- Latencia y throughput: 3,09-11,30 ms por ventana extremo a extremo y 2,58-9,74 ms solo en dispositivo, segun perfil y ventana; el throughput no se reporta de forma explicita, pero las latencias implican decenas o centenares de ventanas por segundo en batch 1.
- Restricciones de ejecucion: el perfil y la forma de entrada (batch, canales, muestras) quedan fijados al capturar la traza; por peticion solo varian los valores EEG y las posiciones de canal.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada (ni cifras de parametros, contexto o resultados de UBM frente a alternativas). Tabla comparativa:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| UBM P150 (este port) | no disponible | Ventanas EEG fijas de 2 s y 8 s | Apache-2.0 (codigo del port) + CC BY-NC 4.0 (pesos) | Codigo en GitHub; pesos desde `facebook/universal-brain-base` |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso solo en investigacion. No es dispositivo medico ni sirve para diagnostico o tratamiento; Meta excluye explicitamente el diagnostico clinico, la monitorizacion, cualquier decision sobre un individuo y la inferencia de rasgos, estados mentales o salud.
- Licencia no comercial: los pesos son CC BY-NC 4.0, por lo que cualquier uso comercial esta prohibido. La licencia Apache-2.0 cubre solo el codigo del port.
- Ambito restringido a la modalidad EEG: no cubre MEG, iEEG, fMRI ni fNIRS, ni otras tallas del modelo. Solo se ha verificado 64 canales en ventanas de 8 s y 2 s sin canales de padding.
- Sin task head: el release no puntua ninguna tarea; la comprobacion de precision mide concordancia con la referencia fp32, no calidad de decodificacion.
- Perfil `fast` sin resultado de compuerta y batch superior a 1 no cubierto por las pruebas de compuerta; un ejecucion batched no devuelve los bits de ventana unica.
- El preprocesado se ejecuta en el host con el processor de Meta y queda fuera de las mediciones; no hay contenedor, servidor ni pesos en el repositorio, y `tt serve` y `tt-model serve` no aplican.
- Riesgo de sobreajuste a los datos de evaluacion: la configuracion de preentrenamiento de Meta lista los datasets usados, de modo que las grabaciones de la comprobacion pueden formar parte de los datos de preentrenamiento del modelo.
- El checkpoint base fue entrenado sobre un subconjunto de los estudios de preentrenamiento y Meta anuncia checkpoints actualizados; el port fija la revision `821039809dcd`.
- Sesgos conocidos: Meta advierte de que los datasets publicos de investigacion no son representativos de todas las poblaciones, dispositivos y paradigmas, y que el rendimiento varia ampliamente entre tareas y dispositivos.
- Restricciones de ejecucion: el perfil y la forma de entrada quedan fijados al capturar la traza; solo los valores EEG y las posiciones de canal son dinamicos por peticion.
- El port es no oficial y no cuenta con respaldo de Tenstorrent, Meta ni Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/ubm-p150
- Repositorio GitHub del port: https://github.com/1c99/ubm-p150
- Licencia de pesos y modelo (seccion en el repositorio): https://github.com/1c99/ubm-p150#model-licence-and-weights
- Paper: H. Banville et al., "Universal Brain Model: scaling a single architecture across recording devices", https://arxiv.org/abs/2612.34411
- Pesos base de Meta: https://huggingface.co/facebook/universal-brain-base
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Codigo UBM de Meta (universal-brain): https://github.com/facebookresearch/universal-brain
- Codigo neuroai de Meta: https://github.com/facebookresearch/neuroai
- Torchtitan: https://github.com/pytorch/torchtitan
- Dataset EEG Motor Movement/Imagery (PhysioNet): https://doi.org/10.13026/C28G6P
- Documentacion de compuertas del repositorio: docs/GATES.md (en el repositorio GitHub del port)
- Mediciones de velocidad: packaging/evidence/p150/wavefive-r7-9700x/remeasure-2026-12-25/SPEED.md (en el repositorio GitHub del port)
