# mmalicki/kanade-global-bfcc

## Resumen

Kanade global bfcc es un modelo estudiante de 47.936 parametros desarrollado por mmalicki que predice el vector de condicionamiento bruto de 128 dimensiones del modelo de voz Kanade 25 Hz Clean a partir de caracteristicas de audio Opus. El problema que resuelve es sustituir al teacher (Kanade con su backbone SSL y attentive statistics pooling) por una red convolucional muy ligera que no depende de TinyASR y que puede ejecutarse como paso previo a un decodificador FiLM de 128 canales.

Es relevante porque demuestra que con menos de 50.000 parametros se puede aproximar el espacio de embeddings globales de un sistema de sintesis de voz, con un coseno centrado de 0,8707 y un RMSE de 0,1030 en el conjunto de test, lo que abre la puerta a inferencia en CPU o dispositivos con recursos muy limitados. La ficha se publica sin licencia declarada y sin idiomas especificados, por lo que su uso en produccion requiere cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: tres convoluciones temporales con activacion SiLU, pooling estadistico enmascarado (media y desviacion tipica), LayerNorm y proyeccion lineal |
| Parametros totales | 47.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa features de Opus a 100 Hz; la ventana depende de la configuracion del extractor) |
| Tipos de cuantizacion | no disponible (el author solo distribuye pesos en float32/PyTorch) |
| Idiomas soportados | no disponibles (el autor evalua con LibriTTS-R en ingles y un diagnostico en polaco) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`); exportacion a `voice.bin` para uso con `voice.js` |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional pequena: tres convoluciones temporales con activacion SiLU seguidas de un pooling que calcula media y desviacion tipica enmascaradas sobre la secuencia, una capa LayerNorm y una proyeccion lineal final que produce el vector de 128 dimensiones. La salida es el vector de condicionamiento global crudo del teacher Kanade, sin normalizacion L2. El teacher no se ejecuta en inferencia: se usa solo durante el entrenamiento y se define como un pooling global de las capas SSL 1 a 4 con attentive statistics pooling.

El entrenamiento se realiza con `fitvoice.py` sobre CUDA usando el dataset LibriTTS-R Kanade FARGAN, con una uttancia por hablante: 2.299 hablantes de entrenamiento, 73 de desarrollo y 72 de test. El checkpoint elegido minimiza el RMSE de desarrollo a lo largo de 4.000 pasos. La evaluacion incluye una linea base ridge por canales (medias y desviaciones tipicas) y una metrica de coseno centrado que resta solo el centroide de entrenamiento. Cabe destacar que el coseno crudo ya alcanza 0,9853 con una prediccion de media constante, por lo que las metricas de coseno centrado son mas informativas.

## Capacidades

- Prediccion de embeddings globales de voz de 128 dimensiones a partir de features de Opus a 100 Hz (20 valores por frame).
- Extraccion de caracteristicas en dos modos: estudiante (`extract_voice.py`) y teacher (`--teacher`, que descarga Kanade y su modelo SSL).
- Integracion directa con decodificadores FiLM de 128 canales (`full128`), sin necesidad de normalizacion L2.
- Uso en JavaScript mediante `voice.js`, que acepta bytes de `voice.bin` y devuelve una funcion sobre features Opus aplanadas.
- Preprocesado de audio fijado por el autor: mono a 16 kHz con PCM redondeado tras multiplicar las muestras normalizadas por 16.384.
- Capacidad de recuperacion por clip: la prueba de vecino mas proximo centrado empareja 70 de 72 clips de test con su propio vector teacher entre 2.444 entradas.
- No es un modelo generativo: no produce texto, codigo ni audio; es un extractor de caracteristicas.

## Casos de uso

- Clonacion de voz condicionada por un vector global: el modelo genera el embedding de 128 dimensiones que consume un decodificador FiLM para condicionar la sintetizacion, con un coste de computo minimo.
- Extraccion en tiempo real en CPU: con 47.936 parametros y tres convoluciones temporales, el modelo puede ejecutarse en entornos sin GPU para alimentar un decoder en streaming.
- Integracion en front-end web o aplicaciones de escritorio: la variante `voice.js` sobre `voice.bin` permite consumir features Opus directamente desde JavaScript sin dependencias nativas.
- Sustitucion de un teacher pesado en pipelines de TTS: evita descargar Kanade y su modelo SSL en inferencia, reduciendo despliegue y memoria.
- Preprocesado por lotes de datasets de voz: la salida cruda de 128 floats permite indexar y agrupar uttiencias por similitud de timbre global.
- Diagnostico de calidad de embeddings: las utilidades `checkpl.py`, `evalvoice.py`, `Voice_AB`, `Voice_ABC` y `Voice_MC_AB` permiten comparar embeddings originales y estimados en clips sinteticos con la misma secuencia de tokens y decoder.
- Sistema de retrieval de locutores en entornos muy restrictivos: con 47.936 parametros y una salida de 128 floats, es viable almacenar y comparar embeddings de miles de uttiencias en memoria reducida.

## Benchmarks y rendimiento

Datos de evaluacion publicados en la model card (conjunto de test, 72 hablantes):

| Metodo de test | Coseno centrado | RMSE | FiLM MAE |
|---|---:|---:|---:|
| Media de entrenamiento | indefinido | 0,2082 | 0,4000 |
| Ridge | 0,7665 | 0,1339 | 0,1426 |
| CNN (este modelo) | 0,8707 | 0,1030 | 0,1039 |

Datos adicionales de la model card:

- Coseno crudo con prediccion de media constante: 0,9853 (metrica poco discriminante).
- Vecino mas proximo centrado: 70/72 clips de test emparejados con su propio vector teacher sobre 2.444 entradas (medida de recuperacion por clip).
- Coseno centrado promedio en los diez primeros clips de Polish MC Speech (un solo hablante): 0,6453.
- La FiLM MAE usa una secuencia de tokens fija y mide diferencias estandarizadas respecto al condicionamiento del teacher.

## Requisitos de hardware

- Inferencia en CPU viable: 47.936 parametros y tres convoluciones temporales implican un coste de computo muy bajo.
- VRAM estimada: no disponible; con 47.936 parametros en float32 el peso ronda 0,19 MB, por lo que cabe en cualquier GPU consumer o integrada.
- GPUs recomendadas: no aplica para inferencia (cualquier CPU, GPU consumer o incluso dispositivo movil es suficiente). Para reentrenar, el autor indica `python fitvoice.py` en CUDA.
- Cabe en consumer GPU: si, sin requisito practico de VRAM; el limite lo pone el decodificador FiLM de 128 canales que se use aguas abajo, no este modelo.
- Opciones de despliegue: PyTorch nativo (`voice.py` + `extract_voice.py`), script JS (`voice.js` sobre `voice.bin`) y ejecucion offline via utilidades `checkvoice.cjs` para validacion.
- Latencia y throughput: no disponible. La model card no publica tiempos de inferencia ni throughput.
- Dependencias de entorno declaradas: PyTorch 2.8 en Linux, git, curl, compilador de C, make y el binario de features de Opus 1.6.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|
| Kanade global bfcc (este modelo) | 47.936 | no disponible | Coseno centrado 0,8707; RMSE 0,1030 en test | no disponible | Hugging Face, 0 descargas |
| Teacher Kanade 25 Hz Clean (SSL + attentive pooling) | no disponible | no disponible | Referencia de admision (se usa como ground truth) | no disponible | Hugging Face (`frothywater/kanade-25hz-clean`) |
| Ridge baseline (linea base del propio autor) | no disponible | no disponible | Coseno centrado 0,7665; RMSE 0,1339 | no disponible | Reproducible con los scripts del repo |
| Media de entrenamiento (baseline trivial) | 0 | no disponible | Coseno centrado indefinido; RMSE 0,2082; FiLM MAE 0,4000 | no disponible | Reproducible con los scripts del repo |

No se han localizado comparativas frente a otros extractores de embeddings de voz externos en la informacion disponible.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no hay permiso de uso comercial por defecto; es un bloqueo duro para produccion.
- Idiomas no declarados: la evaluacion se hace sobre LibriTTS-R (ingles) y un diagnostico acotado en polaco; no hay evidencia de cobertura multilingue ni de generalizacion fuera de esos datos.
- Identificacion entre uttiencias distinta: el resultado 70/72 mide recuperacion del mismo clip; la model card indica explicitamente que la identificacion entre uttiencias distintas y la calidad real de clonacion de voz no estan verificadas.
- Rendimiento fuera de dominio: el coseno centrado cae a 0,6453 en el diagnostico polaco (un solo hablante), por lo que la degradacion con dominios o locutores distintos es relevante.
- Riesgo de la metrica de coseno: con prediccion de media constante el coseno crudo ya es 0,9853; las evaluaciones deben hacerse siempre con coseno centrado o metricas equivalentes.
- No es un modelo generativo: cualquier expectativa de sintetizar audio, texto o codigo esta fuera de su alcance; solo produce un vector de 128 floats.
- Dependencia de preprocesado especifica: el modelo asume audio mono a 16 kHz y PCM redondeado tras multiplicar por 16.384; desviarse de este pipeline altera las features de Opus y, por tanto, el embedding.
- Reproducibilidad de evaluacion: `evalvoice.py` requiere el decodificador `full128` y ejemplos de `mmalicki/kanade-fargan-film-128-pca64` en una revision concreta (`95c5b9ae2be0e1933e7dee28269a22c110cc3c8c`), lo que ata la evaluacion a un artefacto externo fijado.
- Repo de 0,0 GB y 0 descargas: el artefacto se publico el 29 de diciembre de 2026 sin validacion de la comunidad; faltan datos de cuantizacion y empaquetado listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/kanade-global-bfcc
- Teacher Kanade 25 Hz Clean: https://huggingface.co/frothywater/kanade-25hz-clean
- Dataset LibriTTS-R Kanade FARGAN: https://huggingface.co/datasets/mmalicki/libritts-r-kanade-fargan
- Decodificador FiLM de referencia: https://huggingface.co/mmalicki/kanade-fargan-film-128-pca64
- Revision fijada del decodificador: 95c5b9ae2be0e1933e7dee28269a22c110cc3c8c
