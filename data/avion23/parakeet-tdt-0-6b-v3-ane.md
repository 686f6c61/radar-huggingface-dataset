# avion23/parakeet-tdt-0.6b-v3-ane

## Resumen

Parakeet TDT 0.6B v3 (ANE canonicalized) es una variante de los pesos de `nvidia/parakeet-tdt-0.6b-v3`, un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por NVIDIA. Esta version, publicada por el usuario `avion23`, no reentrena el modelo: aplica una serie de transformaciones exactas de simetria y calibrado (canonicalizacion) sobre los pesos en FP32 para que puedan compilarse y ejecutarse de forma eficiente en el Apple Neural Engine (ANE) y en CoreML. El modelo base se obtuvo a partir de los pesos SafeTensors de `mlx-community/parakeet-tdt-0.6b-v3`.

La arquitectura es un FastConformer con decodificador TDT (Token-and-Duration Transducer) y 627.052.166 parametros totales. Soporta 25 idiomas europeos (entre ellos espanol, ingles, aleman, frances, italiano, portugues, neerlandes, polaco, ruso, ucraniano y la mayoria de lenguas eslavas, balticas y nordicas). La licencia es CC-BY-4.0, lo que permite uso comercial con atribucion.

La relevancia de esta ficha radica en que demuestra un caso practico de despliegue de ASR de alta calidad en hardware de consumo Apple (M-series) con latencias del orden de milisegundos y un consumo de memoria muy bajo (RSS en torno a 188 MB en la variante CoreML q8), manteniendo una equivalencia funcional casi exacta con la referencia FP32. Es un ejemplo util de ingenieria de pesos orientada a aceleradores fijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | FP32 (pesos publicados); INT8 (q8) para despliegue en ANE/CoreML; FP16 en el datapath del ANE |
| Idiomas soportados | en, de, es, fr, it, pt, nl, pl, ru, uk, cs, sk, sl, hr, bg, ro, hu, el, lt, lv, et, fi, sv, da, mt (25 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP32); exportable a CoreML y MLX |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante eficiente del Conformer que reduce el coste computacional mediante subsampling y atencion con pooling. Incorpora atencion multi-cabeza con posiciones relativas (RelPosMHA) en 24 capas, convoluciones depthwise con GLU y capas feed-forward. El decodificador es un TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones, lo que permite decodificacion no autorregresiva por pasos y buena eficiencia en streaming. El modelo no ha sido reentrenado en esta variante: los pesos son los de NVIDIA, solo transformados.

El trabajo de `avion23` consiste en una canonicalizacion de pesos documentada en `patch_manifest.json`, con cinco transformaciones que preservan la funcion matematica en FP32: centrado del nullspace residual (123 tensores), balanceo del gauge conv-BN (10 tensores en 5 capas), balanceo de gauges en la atencion multi-cabeza (168 tensores en 24 capas), balanceo del gauge ReLU en la red joint (5 tensores) y clipping de filas para q8 en 2 tensores. El objetivo es corregir desequilibrios de escala que, al compilar a INT8 o al ejecutar en el acumulador de punto fijo Q16.16 del ANE, provocarian saturacion a infinito o errores de cuantizacion superiores al 4 % de L2 relativo por fila. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 25 idiomas europeos, con salida de transcripcion textual.
- Decodificacion TDT con prediccion conjunta de tokens y duraciones, adecuada para streaming y para audio de duracion variable.
- Ejecucion en Apple Neural Engine mediante CoreML, con todas las operaciones mapeadas al ANE en la variante CoreML q8 (2089/2089 operaciones segun la model card).
- Ejecucion en MLX (variante `mlx-community`) para hardware Apple.
- Soporte de audio con ruido y reverberacion: la suite de calidad incluye condiciones de +12 dB de ruido y 450 ms de reverberacion.
- Deteccion de habla no verbal: la model card reporta 0 alucinaciones en disparadores acusticos no verbales con VAD en tiempo de ejecucion.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio mas alla del ASR.
- Capacidades multilingues limitadas a los 25 idiomas listados; no se documenta cambio de idioma dinamico ni deteccion automatica de idioma.

## Casos de uso

- Dictado por voz en macOS/iOS: el modelo esta preparado para `ane-dictate`, una herramienta de dictado que aprovecha el ANE. Su latencia de 22 ms para 5,63 s de audio (RTF 0,0039) lo hace adecuado para dictado en tiempo real en un Mac con chip M-series.
- Transcripcion de reuniones y notas de voz: con una ventana de audio no especificada pero con buen rendimiento en clips largos (17,93 s en 67,3 ms), puede integrarse en pipelines de transcripcion por lotes en local sin depender de la nube.
- Subtitulado y transcripcion de contenido multimedia en 25 idiomas europeos: util para plataformas que necesitan ASR multilingue con licencia permisiva (CC-BY-4.0) y despliegue en hardware Apple.
- Asistentes de voz embebidos en aplicaciones de escritorio: el bajo consumo de memoria (RSS 188 MB en CoreML q8) permite mantener el modelo cargado en segundo plano en equipos con 8-16 GB de RAM.
- Procesamiento de audio con ruido y reverberacion: la suite de calidad reporta 1,39 % de WER normalizado en condiciones que incluyen +12 dB de ruido y 450 ms de reverberacion, lo que lo hace apto para grabaciones de campo o llamadas.
- Investigacion en eficiencia de acceleradores: el `patch_manifest.json` y las transformaciones documentadas sirven como referencia para estudiar cuantizacion INT8 y compilacion a ANE en modelos de voz.
- Filtrado de audio no verbal y VAD: la ausencia de alucinaciones en disparadores no verbales con VAD lo hace util para sistemas que deben distinguir habla de ruido en entornos domoticos.

## Benchmarks y rendimiento

Los datos disponibles en la model card son los siguientes (M4 Max, mediana en caliente de 5 ejecuciones):

| Metrica | parakeet-ane (q8) | parakeet-coreml (q8) |
|---|---|---|
| Latencia short_en (5,63 s) | 22,00 ms (RTF 0,0039) | 21,90 ms (RTF 0,0039) |
| Latencia long_en (17,93 s) | 67,30 ms (RTF 0,0038) | 66,40 ms (RTF 0,0037) |
| RSS | 1413 MB | 188 MB |
| Carga en caliente | no disponible | 173 ms |
| Pico de memoria | no disponible | 178 MB |
| WER bruto (suite 646 palabras) | 2,17 % | 2,17 % |
| WER normalizado | 1,39 % | 1,39 % |
| Alucinaciones no verbales | 0 | 0 |
| WER streaming en vivo (CoreML q8) | no disponible | 2,48 % bruto / 1,55 % normalizado |

Equivalencia con la referencia FP32 (ParakeetMLX): similitud coseno en `enc_proj` de 0,999944, maximo `|Δlogit|` de 4,593e-2 y coincidencia exacta en 12/12 clips de LibriSpeech (0 diferencias de palabra). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada: la variante CoreML q8 requiere un pico de 178 MB y un RSS de 188 MB; la variante ANE q8 requiere un RSS de aproximadamente 1413-1416 MB. Los pesos FP32 en safetensors ocupan 2,5 GB en disco.
- GPU recomendadas: Apple Silicon con Neural Engine (M1, M2, M3, M4 y variantes Max/Pro). La model card verifica explicitamente M4 Max (`h16g`) y referencia M2 (`h14g`) para la caracterizacion del datapath.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M-series; no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Opciones de despliegue: CoreML (via `ane-dictate` y `scripts/export_coreml.py`), MLX (variante `mlx-community`), y ejecucion en ANE mediante MIL. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: 22 ms para 5,63 s de audio y 67,3 ms para 17,93 s (RTF en torno a 0,0038-0,0039) en M4 Max con q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-ane (esta ficha) | 627 M | no disponible | 25 | CC-BY-4.0 | ANE, CoreML, MLX |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | no disponible | 25 | CC-BY-4.0 | GPU NVIDIA, NeMo |
| mlx-community/parakeet-tdt-0.6b-v3 | 627 M | no disponible | 25 | CC-BY-4.0 | MLX (Apple Silicon) |
| Whisper large-v3 (referencia) | no disponible en la informacion | no disponible | multilingue | licencia MIT (segun conocimiento general, no verificado aqui) | CPU/GPU, multiples runtimes |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de benchmarks de modelos alternativos. No se dispone de datos comparativos de WER frente a Whisper u otros modelos ASR en la informacion disponible.

## Limitaciones y advertencias

- El modelo es exclusivamente ASR: no genera texto libre, no razona, no hace codigo ni matematicas, y no soporta tool calling ni agentes.
- La canonicalizacion de pesos preserva la funcion FP32, pero la ejecucion en ANE requiere normalizacion de pico en LayerNorm (`sum(x^2) < 32,768`) y proteccion selectiva en FP16 para capas de rango extremo como `L0.att_out`, gestionadas en tiempo de compilacion; un mal uso del grafo puede degradar la precision.
- El acumulador Q16.16 del ANE se satura a ±Inf si la suma parcial supera 32.768,0; los pesos canonicalizados reducen este riesgo, pero no lo eliminan para todas las entradas posibles.
- La variante ANE q8 consume aproximadamente 1,4 GB de RSS, muy superior a la variante CoreML q8 (188 MB); en equipos con poca memoria conviene elegir CoreML.
- El rendimiento se ha verificado en M4 Max y caracterizado en M2; no hay datos para otros chips Apple ni para hardware no Apple.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero exige mantener los avisos de copyright y atribuir a NVIDIA y al autor de la canonicalizacion.
- No se documentan sesgos especificos ni tasas de alucinacion en habla real mas alla de la suite de 646 palabras; el WER en acentos no cubiertos por la suite puede ser superior.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria independiente.
- No se dispone de informacion sobre el dataset de entrenamiento original, por lo que no se puede evaluar la cobertura de dominios (medico, legal, acentos regionales).

## Enlaces

- Hugging Face: https://huggingface.co/avion23/parakeet-tdt-0.6b-v3-ane
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante MLX: https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v3
- Repositorio `ane-dictate`: https://github.com/avion23/ane-dictate
- Caracterizacion del Apple Neural Engine: https://github.com/123-code/Apple-Neural-Engine
