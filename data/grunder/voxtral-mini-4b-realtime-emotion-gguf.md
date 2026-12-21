# Grunder/voxtral-mini-4b-realtime-emotion-GGUF

## Resumen

Voxtral Mini 4B Realtime Emotion (GGUF) es una cuantizacion en formato GGUF de `Grunder/voxtral-mini-4b-realtime-emotion`, un modelo derivado de `mistralai/Voxtral-Mini-4B-Realtime-2602` de Mistral AI. Combina reconocimiento automatico del habla (ASR) en streaming en tiempo real con clasificacion de emociones vocales y deteccion de 15 clases de reacciones no verbales (como `[groan]`, `[yawn]` u `[other_vocal]`), todo sobre una unica GPU de consumo. El modelo tiene 3.434.118.144 parametros de pesos completos y soporta 13 idiomas.

La relevancia de esta release radica en que permite ejecutar ASR en tiempo real con `llama-server` estandar (a partir de la build `b13548`) mediante la API WebSocket `/v1/realtime` compatible con OpenAI, sin necesidad de forks personalizados de `llama.cpp`. Ademas, incluye cabezas de afecto causales en FP32 (33 MB) que se ejecutan junto al modelo cuantizado para anadir emociones y reacciones en directo a la transcripcion. Es una release de investigacion no comercial, con licencias de componentes especificas que conviene revisar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Voxtral Realtime (audio projector + LLM, derivado de Mistral Voxtral Mini 4B Realtime) |
| Parametros totales | 3.434.118.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (`-c 8192`, aproximadamente 10 min 55 s de stream continuo a 80 ms/token) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (LLM); audio projector en BF16 sin cuantizar |
| Idiomas soportados | en, de, fr, es, pt, ja, ru, zh, it, nl, ar, hi, ko (13 idiomas) |
| Licencia | other (`voxtral-emotion-component-licenses`, con restricciones de fuentes de datos; base Apache-2.0) |
| Formato de pesos | GGUF (LLM cuantizado) + `mmproj` BF16 + safetensors FP32 para las cabezas de afecto |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Voxtral-Mini-4B-Realtime-2602` y anade un modulo de afecto compuesto por dos cabezas causales en FP32 (`reaction_head.safetensors` y `emotion_head.safetensors`, 33 MB en total) con umbrales calibrados en la version `v2.4`. La parte de audio se mantiene sin cuantizar en BF16 (`mmproj-voxtral-mini-4b-realtime-emotion-BF16.gguf`, 1.992 GB) para preservar la fidelidad acustica, mientras que el LLM se cuantiza en tres variantes (Q8_0, Q6_K, Q4_K_M) generadas directamente desde BF16.

El entrenamiento de las cabezas de afecto se realizo sobre la `audio_tower` congelada de Voxtral, con ventanas rodantes de 2,4 segundos y evaluacion en conjunto de test sellado. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, aunque si referencia un documento `docs/TRAINING.md` y restricciones de fuentes en `docs/DATA.md`. Como innovacion tecnica destacable, las cabezas de afecto se ejecutan en paralelo a `llama-server` con suavizado EMA de 2 ventanas y confirmacion de 2 ventanas, y un gate de microfono con hangover de 560 ms.

## Capacidades

- Reconocimiento automatico del habla en streaming en tiempo real via WebSocket `/v1/realtime` (compatible con OpenAI) sobre `llama-server` estandar.
- Transcripcion multilingue en 13 idiomas: en, de, fr, es, pt, ja, ru, zh, it, nl, ar, hi, ko.
- Clasificacion de emociones vocales calibradas (incluida la clase `neutral`) con precision reportada del 82,3% en 8 idiomas.
- Deteccion de 15 clases de reacciones no verbales, con separacion especifica entre `groan` y `yawn` (5,6% y 5,0% de falsos positivos cruzados respectivamente).
- Modo de decodificacion greedy (`--temp 0.0`) que evita alucinaciones en silencio.
- Ejecucion en una unica GPU con `--split-mode none` y cache KV en `f16`.
- Soporte de entrada por microfono en directo o por fichero (`--file`) en los scripts de ejemplo.
- Capacidad conversacional (tag `conversational` en el Hub), aunque el pipeline principal declarado es `automatic-speech-recognition`.

## Casos de uso

- Transcripcion en directo de reuniones y videollamadas: el modelo procesa audio en streaming con ventanas de 80 ms/token y hasta ~10 min 55 s de contexto continuo, lo que permite generar subtitulos en tiempo real en cualquiera de los 13 idiomas soportados.
- Analisis de sentimiento en centros de atencion al cliente: las cabezas de afecto clasifican emociones vocales (con `neutral` como clase dominante en habla leida) y detectan reacciones no verbales, lo que permite enrutar llamadas o priorizar casos con emociones negativas.
- Monitorizacion de salud vocal o bienestar en investigacion: la deteccion de `groan`, `yawn` y otras 15 clases de reacciones no verbales sirve para estudios de fatiga, sueno o malestar en entornos controlados.
- Investigacion en interaccion humano-maquina: el modo `test_streaming_affect.py` permite construir prototipos de agentes conversacionales que reaccionan a emociones del usuario en tiempo real, con suavizado EMA y confirmacion de 2 ventanas para evitar parpadeo.
- Evaluacion de modelos de ASR en entornos ruidosos: los scripts de ejemplo incluyen pruebas E2E con silencio puro, `-55 dBFS`, zumbido de 50 Hz, `-42 dBFS`, ruido ambiental de 25 s y teclado, con 6/6 resultados sin alucinacion, utiles como banco de pruebas.
- Despliegue en estaciones de trabajo con GPU de consumo: al requerir ~6 GB de VRAM en modo ASR puro y ~8 GB con afecto en una RTX 3090, es viable en equipos de investigacion sin infraestructura de datacenter.
- Prototipado de subtitulado multilingue en directo: la paridad 100% identica entre Q8_0, Q6_K y Q4_K_M en los smoke tests permite elegir la cuantizacion segun VRAM disponible sin cambiar el comportamiento observado.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Ambito |
|---|---|---|
| Paridad de cuantizacion GGUF (Q8_0 / Q6_K / Q4_K_M) | 100% salidas identicas en las 3 cuantizaciones; `""` en 10 s de silencio | DE FLEURS, EN LibriSpeech, DE EmoDB, 10 s de silencio |
| Falsas alarmas en habla limpia en 13 idiomas | 0,2% ANY nonverbal FP (1 / 520 clips) | 40 clips no vistos x 13 idiomas |
| Estabilidad de emocion en habla leida neutra | 518 / 520 `neutral` (99,6%), 0 falsos no neutros | Mismos 520 clips limpios en 13 idiomas |
| Emocion vocal multilingue (8 idiomas) | 82,3% de precision emitida con 64,2% de cobertura (71,0% de precision global) | 5.475 clips de hablantes no vistos (`de`: 99,0%, `ja`: 100%, `fr`: 97,8%, `en`: 80,6%) |
| Separacion `groan` vs `yawn` (v2.4) | 5,6% de falsos `[yawn]` en groans (n=395); 5,0% de falsos `[groan]` en yawns (n=179); `groan` P 92,3% / R 66,6%, `yawn` P 95,6% / R 84,4% | Reduccion de 5,8x y 6,7x respecto a version anterior |
| E2E en directo con silencio, ruido de microfono y ambiente | 6 / 6 sin alucinacion en ambos scripts de streaming | Silencio puro, `-55 dBFS`, zumbido 50 Hz, `-42 dBFS`, ambiente 25 s, teclado |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo de ASR y clasificacion de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,0 GB en modo ASR puro con `-c 8192` y cache KV en `f16` usando Q8_0; ~8,0 GB en total si se anaden las cabezas de afecto (audio projector BF16 de ~2,0 GB + LLM cuantizado).
- GPU recomendadas: RTX 3090 (verificada explicitamente en la model card para el modo con afecto); cualquier GPU consumer con >= 8 GB de VRAM deberia ser suficiente en Q8_0, y con >= 6 GB en Q4_K_M o Q6_K para ASR puro.
- Cabe en GPU consumer: si, en RTX 3090 y modelos equivalentes o superiores.
- Opciones de despliegue: `llama-server` estandar (build >= `b13548`) con `--split-mode none`, `--temp 0.0`, `-c 8192`, cache KV `f16` y `--load-mode none`; scripts de ejemplo `examples/test_streaming.py` (ASR puro) y `examples/test_streaming_affect.py` (ASR + afecto, requiere cargar `audio_tower` desde el modelo base de Transformers).
- Latencia y throughput estimados: 80 ms/token en streaming; ~10 min 55 s de stream continuo con `-c 8192`; el projector de audio en BF16 anade ~2,0 GB de VRAM. No se detallan cifras de throughput en tokens/s fuera del regimen de streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxtral Mini 4B Realtime Emotion (GGUF) | 3.434.118.144 | 8192 tokens | ASR streaming + emocion + 15 clases de reacciones | other (componentes, base Apache-2.0) | Hugging Face, GGUF |
| `mistralai/Voxtral-Mini-4B-Realtime-2602` | no disponible en la informacion | no disponible | ASR streaming en tiempo real | no disponible en la informacion | Hugging Face (modelo base) |
| `Grunder/voxtral-mini-4b-realtime-emotion` | 3.434.118.144 | no disponible | Version Transformers del mismo modelo con cabezas de afecto | other | Hugging Face (formato Transformers) |
| Whisper large-v3 (referencia de la categoria ASR) | no disponible en la informacion | no disponible | ASR offline por lotes | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de benchmarks cruzados con alternativas como Whisper en la informacion proporcionada.

## Limitaciones y advertencias

- Es obligatorio pasar `--temp 0.0` al lanzar `llama-server` manualmente; la temperatura por defecto (`0.8`) provoca alucinaciones en silencio.
- El script `examples/test_streaming_affect.py` carga el `audio_tower` de Voxtral desde el modelo base de Transformers, lo que anade ~2,0 GB de VRAM y dependencia de PyTorch; para streaming ASR puro sin PyTorch debe usarse `examples/test_streaming.py` (~6 GB de VRAM).
- Release de investigacion no comercial: se aplican licencias de componentes (`voxtral-emotion-component-licenses`) y restricciones de fuentes de datos (`docs/DATA.md`); la base es Apache-2.0 pero el uso comercial del conjunto requiere revision legal.
- La cobertura de emociones es del 64,2% con precision emitida del 82,3%; el 35,8% restante no emite etiqueta, lo que limita su uso en aplicaciones que requieran cobertura total.
- Riesgo de confusion entre clases acusticamente proximas: `groan` vs `yawn` mantiene un 5,6% y 5,0% de falsos positivos cruzados respectivamente, y el recall de `groan` es del 66,6%.
- La etiqueta `[other_vocal]` es una clase catch-all oculta por defecto; debe habilitarse con `--show-other-vocal` si se necesita visibilidad completa.
- El modelo esta orientado a audio en streaming; no se documentan capacidades de vision, codigo, matematicas ni tool calling en la informacion disponible.
- La licencia `other` con nombre `voxtral-emotion-component-licenses` implica que las condiciones exactas de uso comercial no estan resumidas en la model card y deben consultarse en `LICENSE.md`.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF
- Hugging Face (modelo base en Transformers): https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion
- Coleccion del autor: https://huggingface.co/collections/Grunder/voxtral-mini-4b-realtime-emotion-6b284cd17bdec01078daad42
- Modelo base de Mistral AI: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Guia de uso (docs/USAGE.md): https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF/blob/main/docs/USAGE.md
- Entrenamiento (docs/TRAINING.md): https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF/blob/main/docs/TRAINING.md
- Benchmarks (docs/BENCHMARKS.md): https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF/blob/main/docs/BENCHMARKS.md
- Datos y restricciones (docs/DATA.md): https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF/blob/main/docs/DATA.md
- Licencias de componentes (LICENSE.md): https://huggingface.co/Grunder/voxtral-mini-4b-realtime-emotion-GGUF/blob/main/LICENSE.md
