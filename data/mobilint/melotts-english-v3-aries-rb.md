# mobilint/MeloTTS-English-v3-aries-rb

## Resumen

MeloTTS-English-v3-aries-rb es una version compilada y cuantizada del modelo text-to-speech MeloTTS English v3 de MyShell.ai, publicada por mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo entrenado desde cero, sino de un paquete de despliegue: los grafos de sintesis estan compilados para la NPU y se incluyen en formato propietario MXQ junto con un BERT cuantizado restringido a las capas del encoder que intervienen en la sintesis de voz.

El modelo resuelve la inferencia TTS en ingles en hardware de borde de Mobilint, manteniendo la fidelidad del modelo original: la evaluacion publicada sobre FLEURS en us-places-es (348 muestras, metrica WER con Whisper) reporta 0.0284 en NPU frente a 0.0283 en punto flotante, es decir, una retencion del 99.55%. Es relevante para desarrolladores que integran sintesis de voz en dispositivos con NPU aries-rb y necesitan un runtime verificado con licencia MIT y trazabilidad de pesos (SHA-256 por fichero).

El repositorio ocupa 1.3 GB e incluye los componentes `bert`, `trn0` y `trn1`, un checkpoint y la configuracion de runtime. La cuantizacion es mayoritariamente de 8 bits en pesos y activaciones, con sobrescrituras a 16 bits en determinadas capas del componente `trn1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer generativo de texto: es un pipeline TTS (MeloTTS) con encoder BERT y grafos de sintesis; no disponible la arquitectura interna detallada del upstream |
| Parametros totales | No disponible (repo de 1.3 GB; `trn1.mxq` 710.759.365 bytes, `bert.mxq` 76.384.722 bytes, `trn0.mxq` 30.909.409 bytes, `bert/model.safetensors` 95.349.264 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MixQ propietario: pesos de 8 bits con activaciones de 8 y 16 bits; sobrescrituras por capa (`activation16Bits` en 8 capas de `trn0`; `activation16Bits` en 913 capas, `weight16Bits` en 199 capas y `weight8Bits` en 5 capas de `trn1`) |
| Idiomas soportados | Ingles (EN_NEWEST); el resto no disponible |
| Licencia | MIT (MeloTTS); BERT incluido bajo Apache 2.0 |
| Formato de pesos | MXQ (formato propietario de mobilint) + `bert/model.safetensors` + `checkpoint.pth` |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo: este repositorio es una compilacion cuantizada del checkpoint `myshell-ai/MeloTTS-English-v3@f7c4a35392c0e9be24a755f1edb4c3f63040f759` (variante `baseline`, run `20261221T083021Z-a46dc2f4`). El pipeline combina un componente BERT (compilado como `bert.mxq`, esquema de inferencia `all`, solo las capas del encoder usadas para sintesis) y dos componentes de sintesis, `trn0` y `trn1`, ambos con esquema de inferencia `single`.

La cuantizacion aplicada por proyeccion es homogenea en pesos de 8 bits: query/key/value con activaciones de 8 bits; output, ffn.up, ffn.gate y ffn.down con activaciones de 16 bits; head y router con activaciones de 8 bits. `trn0` aplica `activation16Bits` en 8 capas y `trn1` en 913 capas, ademas de `weight16Bits` en 199 capas. La calibracion se realizo con el conjunto `mobilint/fleurs_tts-train-en_us-sentences-1476_CalibrationDataset`. No hay informacion sobre el numero de tokens, composicion del dataset ni si el modelo upstream uso RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto, generando ficheros WAV.
- Soporte del idioma ingles en la variante `EN_NEWEST` del runtime.
- Ejecucion sobre el acelerador NPU aries-rb de mobilint, con nucleo objetivo `0:0`.
- Inferencia no-batch (`baseline`) en los componentes `trn0` y `trn1`.
- Empaquetado reproducible con manifiesto de runtime (`HF_RUNTIME_MANIFEST.json`) y hashes SHA-256 por fichero.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio de entrada ni agentes.

## Casos de uso

- Sintesis de voz en dispositivos de borde con NPU aries-rb: el paquete esta compilado para esa NPU y carga sin convertir pesos, lo que evita recompilaciones en produccion.
- Generacion de avisos y prompts hablados en kioscos o paneles: con 348 muestras de FLEURS se mide un WER de 0.0284 en NPU, adecuado para mensajes cortos de atencion al publico.
- Integracion en aplicaciones locales sin conectividad: el runtime `melotts-mblt` funciona con `local_files_only=True` tras la descarga del bundle.
- Audiolibros o narraciones por lotes en ingles: el modelo sintetiza texto a WAV mediante `tts_to_file`, con la advertencia de que este release es no-batch (`single`) y procesa una peticion cada vez.
- Evaluacion comparativa de cuantizacion: permite medir la retencion NPU frente a float (99.55% en el WER evaluado) para decidir si el compromiso de 8 bits es aceptable en un pipeline propio.
- Verificacion de cadena de suministro: los hashes SHA-256 de cada artefacto y el manifiesto permiten auditar que los pesos desplegados coinciden con la compilacion publicada.
- Prototipado de asistentes voz-en-ingles en hardware movil de Mobilint: el BERT incluido es solo el encoder de sintesis, por lo que debe anadirse por separado el modulo de reconocimiento o generacion de texto que corresponda.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| fleurs_tts | `fleurs_tts/fleurs-tts-whisper-wer@2` | `fleurs_tts/test/en_us-sentences-348` | 348 | WER | 0.0284 | 0.0283 | 99.55% |

No hay mas resultados de benchmarks publicados en la informacion disponible. La metrica se mide con Whisper sobre el audio sintetizado y la comparacion se hace contra el modelo en punto flotante evaluado en el mismo conjunto y protocolo.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb, nucleo configurado `0:0`. No es un modelo para GPU convencional.
- El repositorio ocupa 1.3 GB; los artefactos compilados son `trn1.mxq` (710.8 MB), `bert.mxq` (76.4 MB) y `trn0.mxq` (30.9 MB), mas `bert/model.safetensors` (95.3 MB).
- No hay datos de VRAM ni de huella de memoria en NPU en la informacion disponible.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.), ni con A100 ni H100.
- Despliegue mediante el paquete `melotts-mblt` (version evaluada `0.1.0`): `pip install melotts-mblt`, `melotts-mblt download` y la API `TTS(language="EN_NEWEST", ...)`.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican, son runtimes de modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/MeloTTS-English-v3-aries-rb | TTS en ingles compilado para NPU aries-rb | No disponible | No disponible | WER 0.0284 en FLEURS (348 muestras) | MIT + Apache 2.0 (BERT) | Hugging Face, 94 descargas, 0 likes |
| myshell-ai/MeloTTS-English-v3 | TTS en ingles upstream (punto flotante) | No disponible | No disponible | WER 0.0283 en el mismo conjunto | MIT | Hugging Face |
| Otros TTS open source en ingles (p. ej. Piper, Coqui XTTS) | TTS | No disponible en la informacion proporcionada | No disponible | No disponible | Variable | No disponible |

La unica comparacion con datos verificados en la informacion disponible es con el modelo upstream, que sirve de referencia float de la evaluacion. No se han aportado cifras de otros modelos TTS comparables.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona sobre NPU aries-rb; no es ejecutable en GPU o CPU sin recompilar el modelo.
- Solo ingles (`EN_NEWEST`); no hay soporte multilingue documentado.
- Es un modelo de sintesis, no de texto: no tiene capacidades de razonamiento, tool calling ni agentes pese a estar en un ecosistema de LLM.
- El BERT incluido contiene unicamente las capas del encoder usadas para sintesis; no esta completo para otras tareas.
- La evaluacion se limita a 348 muestras de FLEURS en ingles (us) y a una metrica WER calculada con Whisper; no hay medidas de naturalidad subjetiva (MOS) ni de latencia.
- Riesgo de pronunciacion incorrecta de nombres propios, siglas y texto fuera del dominio de entrenamiento; el WER de 0.0284 indica errores residuales en sintesis.
- Licencia MIT para MeloTTS y Apache 2.0 para BERT; el repositorio no concede derechos adicionales a los del upstream.
- El repositorio tiene 94 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes conocidas.
- La cuantizacion a 8 bits con sobrescrituras a 16 bits conviene verificarse en el dominio propio antes de produccion, aunque la retencion publicada es del 99.55%.
- La inferencia es `single` (no batch) en `trn0` y `trn1`: hay que serializar las peticiones o replicar instancias para escalar.
- No hay informacion sobre sesgos de voz, acentos cubiertos ni contenido sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/MeloTTS-English-v3-aries-rb
- Modelo base: https://huggingface.co/myshell-ai/MeloTTS-English-v3
- Repositorio upstream MeloTTS: https://github.com/myshell-ai/MeloTTS
- Licencia MIT de MeloTTS (pin): https://github.com/myshell-ai/MeloTTS/blob/209145371cff8fc3bd60d7be902ea69cbdb7965a/LICENSE
- Licencia BERT base uncased (Apache 2.0): https://huggingface.co/google-bert/bert-base-uncased/blob/86b5e0934494bd15c9632b12f734a8a67f723594/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/fleurs_tts-train-en_us-sentences-1476_CalibrationDataset/tree/2df2d97239bbc4a2e1def016bf8c8c1d58af3e57
- Dataset de evaluacion: https://huggingface.co/datasets/mobilint/fleurs_tts-test-en_us-sentences-348_EvaluationDataset/tree/02a26ed277461fb9b0ea03d0c58ee9d02aa81f4a
