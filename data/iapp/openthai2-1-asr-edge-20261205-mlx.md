# iapp/OpenThai2.1-ASR-Edge-20261205-MLX

## Resumen

OpenThai2.1 ASR Edge es un modelo de reconocimiento automatico del habla (ASR) para tailandes, desarrollado por iApp Technology dentro de la iniciativa OpenThai. Con solo 33,1 millones de parametros, esta disenado para inferencia en el borde (edge) con un consumo de memoria y unos requisitos de computo muy reducidos. La arquitectura es FastConformer con dos cabezas de decodificacion: TDT (la precisa) y CTC (la rapida).

Este repositorio concreto (`iapp/OpenThai2.1-ASR-Edge-20261205-MLX`) no contiene un modelo nuevo, sino la conversion de los pesos originales al formato MLX de Apple para ejecutarse sobre la GPU de los Mac con Apple silicon. Segun la model card, un MacBook Pro con M3 Max transcribe una grabacion de 60 minutos en 6,5 segundos con la cabeza TDT (unas 550 veces tiempo real) y en 3,5 segundos con la CTC (unas 1.030 veces), frente a los 20,6 y 14,6 segundos del build ONNX sobre CPU en la misma maquina.

La relevancia actual radica en que demuestra que un ASR especializado de 33 millones de parametros puede alcanzar velocidades muy altas en hardware de consumo Apple sin perder calidad respecto al modelo original: el texto coincide con el de ONNX en las 163 piezas de la grabacion de prueba. Es una pieza util para transcripcion local, privada y de bajo coste en entornos macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabezas TDT y CTC |
| Parametros totales | 33.145.479 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de cualquier duracion mediante troceado en pausas; pieza maxima configurable, por defecto 300 s) |
| Tipos de cuantizacion | no cuantizado; pesos en float32 |
| Idiomas soportados | tailandes (th) |
| Licencia | OpenThai Community License 1.0 |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 133 MB; incluye `frontend.npz` y `config.json` |
| Frecuencia de muestreo de entrada | 16 kHz mono, float32 |
| Tamano del repositorio | 0,1 GB |
| Libreria | mlx (probado con mlx 0.32.5 y parakeet-mlx 0.8.0) |
| Plataforma | macOS con Apple silicon (probado en macOS 26, Python 3.12) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante de Conformer con atencion y convoluciones profundamente separables optimizada para eficiencia, con dos cabezas de salida: TDT (Token-and-Duration Transducer), que modela conjuntamente tokens y duraciones y ofrece mayor precision, y CTC, mas simple y rapida. Esta build MLX no reentrena nada: convierte los pesos `.nemo` originales a arrays MLX en float32. El reparto de trabajo es deliberado: el encoder (casi toda la aritmetica) corre en la GPU via MLX, mientras que la extraccion de caracteristicas de audio y el bucle de decodificacion voraz corren en CPU con NumPy, para evitar el coste de ida y vuelta a la GPU en cada token.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card remite a la tarjeta principal del modelo para esos datos. La innovacion destacable de esta build es la integracion MLX con un tope de 1 GB en la cache de buffers GPU liberados (configurable via `EDGE_MLX_CACHE_GB`); sin ese tope la cache crecia hasta 15 GB a cambio de solo un 2 % mas de velocidad. El troceado de audio largo se hace cortando en pausas y uniendo los textos.

## Capacidades

- Transcripcion de voz a texto en tailandes, con dos modos: cabeza TDT (mas precisa) y cabeza CTC (mas rapida).
- Procesamiento de audio de cualquier duracion y de cualquier formato que ffmpeg pueda leer, mediante troceado automatico en pausas.
- Deteccion de pausas para segmentar grabaciones largas (reuniones, clases, entrevistas).
- Ejecucion local en GPU de Apple silicon, sin dependencia de servicios en la nube.
- API programatica en Python (`EdgeMLX`, `read_audio`, `transcribe_long`) ademas de la CLI `edge_mlx.py`.
- Modo `speed` para medir el rendimiento del propio Mac.
- No soporta tool calling, agentes, vision ni audio de entrada mas alla de la transcripcion; es un modelo ASR puro y monoidioma.

## Casos de uso

- Transcripcion de reuniones en local: una reunion de 60 minutos se transcribe en 6,5 segundos con la cabeza TDT en un M3 Max, sin enviar audio a terceros, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual tailandes: el troceado en pausas y la union de textos permiten procesar videos de cualquier duracion y generar subtitulos con marcas temporales aproximadas por pieza.
- Actas y notas de clase o conferencias: la velocidad de 550 a 1.030 veces tiempo real permite procesar lotes de grabaciones en minutos, util para instituciones educativas.
- Investigacion en procesamiento del habla: el modelo es lo bastante pequeno (133 MB) para reproducir experimentos y comparar cabezas TDT y CTC en un portatil.
- Aplicaciones de accesibilidad en macOS: dictado y transcripcion integrados en herramientas nativas para usuarios de Apple silicon, con inferencia en el dispositivo.
- Preprocesado de corpus para NLP en tailandes: generar transcripciones masivas de audio para entrenar o evaluar otros modelos de lenguaje o de voz.
- Prototipado rapido de productos de voz: la API Python y la CLI facilitan integrar ASR en pipelines locales antes de decidir un despliegue en produccion.

## Benchmarks y rendimiento

Datos medidos por iApp en un MacBook Pro con M3 Max y 48 GB, el 7 de diciembre de 2026, sobre una grabacion tailandesa de 60 minutos (clips FLEURS retenidos unidos de extremo a extremo), cortada en 163 piezas de como maximo 28 segundos. Tiempos del mejor de tres pases.

| Metrica | TDT (precisa) | CTC (rapida) |
|---|---:|---:|
| ONNX Runtime en CPU, 8 hilos | 20,6 s (175x) | 14,6 s (246x) |
| Esta build MLX | 6,5 s (~550x) | 3,5 s (~1.030x) |
| Esta build MLX, piezas de 5 min | 12,4 s | 7,5 s |
| Arranque en frio completo | 6,9 s | 3,9 s |
| TVSpeech (570 clips, 3,75 h) | 21,1 s | 9,5 s |

| Calidad | Esta build | Original NeMo |
|---|---:|---:|
| TVSpeech, tasa de error de caracteres (CER) | 8,08 % | 8,06 % |
| TVSpeech, cabeza CTC | 8,58 % | no disponible |
| Coincidencia de texto en la grabacion de 60 min | 163/163 piezas | referencia |
| Clips identicos en TVSpeech | 431/570 | referencia |

La diferencia de CER entre builds es de +0,02 puntos (intervalo del 95 %: -0,06 a +0,08). Memoria pico: 2,6 GB para la grabacion de 60 minutos.

## Requisitos de hardware

- Plataforma: exclusivamente Macs con Apple silicon (probado en M3 Max con 48 GB y macOS 26).
- Memoria: 2,6 GB en el pico para una grabacion de 60 minutos; el modelo en si ocupa 133 MB en disco y se mantiene en float32.
- GPU: no requiere GPU dedicada; usa la GPU integrada de Apple via MLX. No funciona en CUDA ni en CPU x86 con esta build.
- Cabe en cualquier Mac con Apple silicon razonablemente moderno, aunque las cifras de velocidad citadas corresponden a un M3 Max.
- Despliegue: `parakeet-mlx` (que arrastra mlx, numpy y `hf`), CLI `edge_mlx.py` o API Python. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Dependencia externa: ffmpeg para leer el audio.
- Throughput: aproximadamente 550x tiempo real con TDT y 1.030x con CTC en M3 Max; en maquinas menos potentes cabe esperar cifras menores, no documentadas.
- La cache de buffers GPU esta limitada a 1 GB por defecto; ampliarla con `EDGE_MLX_CACHE_GB` solo aporta alrededor de un 2 % de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1 ASR Edge (MLX) | 33,1 M | Tailandes | Cualquiera (troceado en pausas) | OpenThai Community License 1.0 | Hugging Face, solo Apple silicon |
| OpenThai2.1 ASR Edge (ONNX, original) | 33,1 M | Tailandes | Cualquiera (troceado en pausas) | OpenThai Community License 1.0 | Hugging Face, CPU multiplataforma |
| Whisper (variantes pequenas) | 39 M a 244 M | Multilingue | 30 s por ventana | MIT | Hugging Face, amplia compatibilidad |
| Modelos ASR tailandeses de terceros | no disponible | Tailandes | no disponible | no disponible | no disponible |

La comparacion con Whisper es orientativa por tamano y proposito general; no se dispone de resultados comparativos directos en la informacion proporcionada. Frente al build ONNX del mismo modelo, la build MLX es de dos a cuatro veces mas rapida en el mismo Mac pero queda restringida a Apple silicon.

## Limitaciones y advertencias

- Solo transcribe tailandes; no soporta otros idiomas ni cambio de idioma automatico.
- Solo funciona en Macs con Apple silicon; no hay build para CUDA, ROCm ni CPU x86 en este repositorio.
- Los pesos estan en float32 sin cuantizar; no se ofrecen variantes cuantizadas.
- Las cifras de velocidad y memoria provienen de una unica maquina (M3 Max, 48 GB) y no se han validado en otros equipos.
- Riesgo de errores en palabras ambiguas: en TVSpeech, 139 de 570 clips difieren del original en palabras donde dos opciones estaban casi empatadas, en ambas direcciones.
- La cabeza CTC es menos precisa (8,58 % de CER frente a 8,08 % con TDT); conviene reservarla para escenarios donde prima la velocidad.
- El troceado en pausas puede introducir errores en la union de textos si la deteccion de pausas falla en audio con ruido o musica.
- La licencia OpenThai Community License 1.0 es distinta de las licencias open source estandar; deben revisarse sus terminos antes de un uso comercial.
- No se documentan sesgos especificos ni el dominio de entrenamiento; la model card remite a la tarjeta principal para las limitaciones del modelo base.
- Es un modelo ASR puro: no genera texto libre, no razona y no soporta tool calling ni agentes.

## Enlaces

- Repositorio Hugging Face (build MLX): https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205-MLX
- Modelo original (build ONNX y tarjeta principal): https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- parakeet-mlx (libreria de inferencia): no disponible como enlace directo; se instala con `pip install parakeet-mlx`
- uv (gestor de entornos Python): https://docs.astral.sh/uv/
- Assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
