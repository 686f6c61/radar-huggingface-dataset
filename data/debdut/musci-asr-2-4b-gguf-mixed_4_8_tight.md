# debdut/musci-asr-2.4b-gguf-mixed_4_8_tight

## Resumen

Musci-ASR-2.4B (GGUF `mixed_4_8_tight`) es una conversion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla Musci-research/Musci-ASR-2.4B, publicada por el usuario debdut. Se trata de un modelo de 2.4 mil millones de parametros orientado a transcripcion de audio en ingles, con soporte de marcas de tiempo (timestamps) y un frontend compatible con el banco de filtros mel de 128 bins de Whisper.

La relevancia de esta variante concreta radica en su cuantizacion mixta: combina tensores en Q8_0 y Q4_0 (junto con pesos F32 y F16) para reducir el tamano del fichero a aproximadamente 1.63 GB, lo que facilita su despliegue en entornos con memoria limitada. El modelo base emplea una arquitectura propia denominada `musci` (no estandar en las herramientas GGUF actuales) y un tokenizador Qwen3 GPT-2.

La ficha se centra en esta conversion GGUF; los datos de entrenamiento y arquitectura interna del modelo base no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `musci` (arquitectura propia del modelo base; no es un transformer estandar de llama.cpp) |
| Parametros totales | 2.4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: Q8_0 + Q4_0 (`mixed_4_8_tight`), con tensores F32 y F16 |
| Idiomas soportados | Ingles (`en`, alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`musci-asr-2.4b-mixed_4_8_tight.gguf`, 1629.39 MB, 840 tensores: 442 F32, 362 Q4_0, 33 Q8_0, 3 F16) |

## Arquitectura y entrenamiento

El modelo base es Musci-research/Musci-ASR-2.4B, un sistema de reconocimiento automatico del habla con arquitectura `musci`. La conversion GGUF preserva metadatos y componentes del frontend original: el banco de filtros mel de 128 bins de Whisper (`frontend.mel_filterbank`, `frontend.window`), el vocabulario del tokenizador Qwen3 GPT-2, los parametros `n_window=50` y `n_window_infer=800`, y la capacidad `stt.capability.timestamps` para marcas de tiempo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion mixta `mixed_4_8_tight` asigna Q8_0 a 33 tensores y Q4_0 a 362, manteniendo 442 tensores en F32 y 3 en F16, lo que reduce el peso total a 1629.39 MB.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles.
- Generacion de marcas de tiempo (timestamps) mediante `stt.capability.timestamps`.
- Procesamiento de audio con frontend compatible con Whisper (128 bins mel).
- Tokenizacion basada en Qwen3 GPT-2.
- Soporte de ventanas de audio configurables (`n_window=50`, `n_window_infer=800`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles: el modelo puede convertir audio en texto con marcas de tiempo, util para actas y subtitulado; su tamano de 1.63 GB permite ejecutarlo en portatiles con memoria moderada.
- Subtitulado automatico de videos: las marcas de tiempo nativas facilitan la generacion de subtitulos sincronizados sin postprocesado adicional.
- Procesamiento por lotes de archivos de audio: la cuantizacion Q4_0/Q8_0 reduce el consumo de memoria, permitiendo procesar varios audios en paralelo en una GPU consumer.
- Integracion en pipelines de transcripcion local: el formato GGUF y el metadato `general.architecture = "musci"` permiten cargarlo con la libreria `gguf` de Python para inspeccion y despliegue.
- Prototipado de asistentes de voz en ingles: el modelo puede servir como componente ASR en un pipeline de voz a texto sobre hardware modesto.
- Evaluacion y benchmarking de cuantizaciones: el fichero incluye metricas de referencia (WER 7.05%, CER 3.17%) que permiten comparar el impacto de la cuantizacion mixta frente al modelo base.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de un benchmark equivalente en MLX con la misma cuantizacion `mixed_4_8_tight` sobre `eval_data/manifest.json` (ingles):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 0.27 s |
| Peak Metal (memoria) | 2064.9 MB |
| RTFx | 19.3x |
| WER global | 7.05% |
| CER global | 3.17% |
| WER (en) | 7.1% |
| CER (en) | 3.2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es de ASR y no de texto generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en el benchmark MLX (Peak Metal 2064.9 MB); el fichero GGUF ocupa 1629.39 MB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el benchmark de referencia se ejecuto en Apple Silicon (Metal).
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas (por ejemplo, RTX 3050, RTX 4060, GTX 1660).
- Opciones de despliegue: la libreria `gguf` de Python permite inspeccionar el fichero; sin embargo, se advierte que `/tmp/bench_gguf` no soporta aun la arquitectura `musci`, por lo que las herramientas GGUF estandar (llama.cpp, Ollama) pueden no ser compatibles directamente.
- Latencia y throughput: RTFx de 19.3x en el benchmark MLX de referencia; no se dispone de datos de latencia en GPU NVIDIA.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo comparte categoria (ASR en ingles, ~2.4B) con modelos como Whisper large-v3, pero no hay datos de benchmark comparativos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Musci-ASR-2.4B (GGUF mixed_4_8_tight) | 2.4B | no disponible | Apache 2.0 | GGUF (este repo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- La arquitectura `musci` no esta soportada por `/tmp/bench_gguf` ni, presumiblemente, por las herramientas GGUF estandar; la compatibilidad con llama.cpp, Ollama o vLLM no esta garantizada.
- El modelo es de ASR; no debe esperarse generacion de texto libre, razonamiento ni tool calling.
- Riesgo de alucinacion en transcripciones con audio ruidoso o acentos no representados en el entrenamiento (no se documenta la composicion del dataset).
- La cuantizacion Q4_0 puede degradar la precision frente al modelo base en condiciones acusticas dificiles; el WER de referencia (7.05%) corresponde a la cuantizacion mixta, no al modelo original.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base Musci-research/Musci-ASR-2.4B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/musci-asr-2.4b-gguf-mixed_4_8_tight
- Modelo base: https://huggingface.co/Musci-research/Musci-ASR-2.4B
