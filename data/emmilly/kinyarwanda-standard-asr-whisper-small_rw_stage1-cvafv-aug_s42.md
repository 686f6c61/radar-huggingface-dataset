# emmilly/kinyarwanda-standard-asr-whisper-small_rw_stage1-cvafv-aug_s42

## Resumen

El modelo `emmilly/kinyarwanda-standard-asr-whisper-small_rw_stage1-cvafv-aug_s42` es un ajuste fino de `openai/whisper-small` (revision `973afd2496`) especializado en reconocimiento automatico del habla (ASR) para kinyarwanda estandar, es decir, habla leida y espontanea de hablantes sin alteraciones del habla. Lo desarrolla el usuario emmilly y se publica bajo licencia CC-BY-4.0. Su proposito principal es servir como base de la etapa 1 para los modelos CDLI de habla con discapacidad (impaired speech), que se ajustan posteriormente sobre habla no estandar; por tanto, este checkpoint no ha sido entrenado con habla con discapacidad.

Tecnicamente es un transformer encoder-decoder de tipo Whisper con 241.734.912 parametros totales, derivado del checkpoint `whisper-small` de OpenAI. Se ha entrenado sobre una mezcla natural de Common Voice Scripted Speech 27.0 (kinyarwanda) y AfriVoice Kinyarwanda v0.2, con un total de 1.136.719 clips y unas 3.491 horas de audio, incorporando aumentado de datos sintetico sobre los clips de entrenamiento (velocidad, tono, reverberacion, ruido, banda telefonica, etc.).

Su relevancia actual reside en dos factores: por un lado, ofrece una mejora sustancial frente al modelo base sin ajustar (WER de 0,300 frente a 0,973 en el test de Common Voice) y frente al modelo de referencia CDLI estandar (0,715); por otro, su diseno como etapa 1 lo convierte en el punto de partida previsto para pipelines de ASR inclusivo en kinyarwanda. Incluye ademas una version cuantizada Q4_K para whisper.cpp, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por clip (ventana nativa de Whisper); clips de entrenamiento de 0,5 a 30 s |
| Tipos de cuantizacion | Q4_K (GGML, generada desde F16 para whisper.cpp v1.9.5); pesos originales en safetensors (fp32/bf16 en entrenamiento) |
| Idiomas soportados | kinyarwanda (rw); se decodifica con el token de swahili (`language="sw"`) por convencion CDLI |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (transformers); GGUF/GGML Q4_K en `ggml/` |
| Modelo base | openai/whisper-small (revision `973afd2496`) |
| Tamano del repositorio | 1,1 GB |
| Dataset de entrenamiento | ElizabethMwangi/kinyarwanda_afrivoice_all_domains_v0.2 + Common Voice Scripted Speech 27.0 (kinyarwanda) |
| Descargas / likes | 54 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper estandar: un encoder de audio que procesa espectrogramas log-mel y un decoder autorregresivo que genera tokens de texto, con atencion cruzada entre ambos. Se parte del checkpoint `whisper-small` de OpenAI y se ajusta de extremo a extremo con pesos en fp32 y computo en bf16, durante un maximo de 30.000 pasos (parada en el paso 30.000, con 1,689 epocas planificadas), batch efectivo de 64 y tasa de aprendizaje de 1e-5. El mejor checkpoint se selecciona por WER medio por enunciado sobre 500 clips de Common Voice dev y 500 de validacion de AfriVoice (paso 28.000).

Los datos de entrenamiento combinan Common Voice (668.964 clips, 938,3 horas, subconjunto `validated_minus_devtest` con maximo de 2.000 clips por hablante y exclusion de hablantes y frases de dev/test) y AfriVoice (467.755 clips, 2.553,0 horas, todos los shards de train). Se eliminan los clips cuyo texto normalizado coincide con alguna transcripcion de evaluacion. La innovacion principal es el pipeline de aumentado de datos sintetico aplicado solo a clips de entrenamiento: aproximadamente el 30 % de los clips quedan limpios, y el resto recibe combinaciones de velocidad (0,9-1,1), tempo (0,8-1,25), pitch (-3,0 a 3,0 semitonos), reverberacion sintetica con RT60 de 0,2-0,9 s, ruido blanco/rosa/marron o babble a 0-20 dB, banda telefonica con mu-law, ganancia (-6 a 6 dB), clipping ligero y relleno de bordes de 0-1 s. Ademas se aplica SpecAugment con probabilidad 0,05 para mascaras de tiempo y de frecuencia. La decodificacion recomendada es greedy (`num_beams=1`) con `language="sw"`.

## Capacidades

- Reconocimiento automatico del habla en kinyarwanda estandar (habla leida y espontanea de hablantes sin alteraciones).
- Transcripcion robusta frente a ruido blanco, rosa y marron, reverberacion, cambios de velocidad, cambios de tono, banda telefonica y niveles bajos de senal.
- Normalizacion de texto segun la convencion CDLI (regla del apostrofo en kinyarwanda + `BasicTextNormalizer`).
- Capacidad residual de reconocimiento en ingles (WER de 0,712 en el test CDLI en ingles), aunque degradada respecto al modelo base.
- No soporta tool calling ni function calling: es un modelo puramente ASR.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni de audio mas alla de la transcripcion de voz.
- Capacidad multilingue limitada al kinyarwanda como idioma objetivo y al ingles como residuo del preentrenamiento.

## Casos de uso

- Transcripcion de audio de dominio publico en kinyarwanda: el modelo puede convertir grabaciones de radio, television o actos institucionales en texto con un WER de 0,300 en Common Voice test y 0,092 en AfriVoice test, adecuado para generar subtitulos y archivos buscables.
- Base para el desarrollo de ASR inclusivo: al ser la etapa 1 de los modelos CDLI de habla con discapacidad, sirve como punto de partida para ajustes posteriores sobre habla no estandar, reduciendo el coste de entrenamiento y mejorando la convergencia.
- Atencion al cliente por voz en kinyarwanda: con clips de hasta 30 segundos y robustez frente a banda telefonica (WER de 0,319 en cv-test con filtro telefonico), puede integrarse en sistemas IVR para transcribir consultas y enrutarlas.
- Generacion de actas y notas de reunion: la ventana de 30 segundos y la tolerancia a reverberacion pequena (WER de 0,382 en cv-test) permiten transcribir reuniones en salas con acustica moderada.
- Investigacion linguistica y creacion de corpus: permite alinear audio y texto a gran escala en kinyarwanda para estudios foneticos, lexicos o de variacion dialectal.
- Despliegue en dispositivos con recursos limitados: la version Q4_K para whisper.cpp v1.9.5 permite ejecutar la transcripcion en CPU y en hardware de gama baja, habilitando aplicaciones offline en zonas con conectividad limitada.
- Preprocesamiento de pipelines de datos: transcripcion masiva de archivos de audio para alimentar sistemas de recuperacion de informacion, resumen o traduccion automatica en kinyarwanda.

## Benchmarks y rendimiento

Resultados de WER por enunciado (limitado a 1), con texto normalizado segun las model cards CDLI. `cdli-std` es `cdli/whisper-small_finetuned_rwandan_kinyarwanda_standard_speech_v1.0`; `openai-zero-shot` es el modelo base sin ajustar; `nb16-noaug` es una variante sin aumentado.

| test_set | this-model | cdli-std | openai-zero-shot | nb16-noaug |
|---|---|---|---|---|
| cv-test | 0,300 | 0,715 | 0,973 | 0,288 |
| afv-test | 0,092 | 0,296 | 0,970 | 0,089 |
| cdli-rw-test | 0,481 | 0,697 | 0,983 | 0,474 |
| cdli-en-test | 0,712 | 0,659 | 0,518 | 0,658 |

Intervalos de confianza al 95 % (remuestreo por hablantes; AfriVoice sin identificadores de hablante, remuestreo por clips):

| test_set | modo | WER | ci_low | ci_high | remuestreo | grupos | n |
|---|---|---|---|---|---|---|---|
| cv-test | verbatim | 0,300 | 0,284 | 0,316 | hablantes | 347 | 3000 |
| afv-test | verbatim | 0,092 | 0,089 | 0,097 | clips | 3000 | 3000 |
| cdli-rw-test | verbatim | 0,481 | 0,398 | 0,577 | hablantes | 9 | 1169 |
| cdli-en-test | verbatim | 0,712 | 0,646 | 0,778 | hablantes | 9 | 1115 |
| cdli-en-test | clean | 0,665 | 0,603 | 0,731 | hablantes | 9 | 1115 |

Robustez frente a degradaciones sinteticas fijas (WER por enunciado):

| condicion | test_set | this-model | cdli-std | nb16-noaug |
|---|---|---|---|---|
| clean | cv-test | 0,274 | 0,694 | 0,270 |
| clean | afv-test | 0,089 | 0,293 | 0,083 |
| noise_white_20db | cv-test | 0,335 | 0,748 | 0,337 |
| noise_white_20db | afv-test | 0,107 | 0,360 | 0,105 |
| noise_white_10db | cv-test | 0,422 | 0,810 | 0,427 |
| noise_white_10db | afv-test | 0,143 | 0,495 | 0,176 |
| noise_pink_10db | cv-test | 0,364 | 0,781 | 0,388 |
| noise_pink_10db | afv-test | 0,120 | 0,411 | 0,130 |
| noise_pink_5db | cv-test | 0,423 | 0,823 | 0,449 |
| noise_pink_5db | afv-test | 0,147 | 0,509 | 0,187 |
| noise_brown_5db | cv-test | 0,279 | 0,697 | 0,263 |
| noise_brown_5db | afv-test | 0,092 | 0,293 | 0,086 |
| reverb_small | cv-test | 0,382 | 0,789 | 0,406 |
| reverb_small | afv-test | 0,109 | 0,394 | 0,121 |
| reverb_large | cv-test | 0,539 | 0,918 | 0,683 |
| reverb_large | afv-test | 0,173 | 0,607 | 0,271 |
| fast_1.25 | cv-test | 0,506 | 0,923 | 0,815 |
| fast_1.25 | afv-test | 0,147 | 0,663 | 0,355 |
| slow_0.8 | cv-test | 0,416 | 0,882 | 0,641 |
| slow_0.8 | afv-test | 0,147 | 0,554 | 0,231 |
| pitch_up_3 | cv-test | 0,445 | 0,909 | 0,726 |
| pitch_up_3 | afv-test | 0,126 | 0,579 | 0,269 |
| pitch_down_3 | cv-test | 0,511 | 0,943 | 0,809 |
| pitch_down_3 | afv-test | 0,147 | 0,685 | 0,401 |
| phone_band | cv-test | 0,319 | 0,737 | 0,312 |
| phone_band | afv-test | 0,092 | 0,320 | 0,090 |
| edge_pad_1s | cv-test | 0,275 | 0,692 | 0,259 |
| edge_pad_1s | afv-test | 0,093 | 0,293 | 0,084 |
| quiet_-12db | cv-test | 0,275 | 0,697 | 0,277 |
| quiet_-12db | afv-test | 0,088 | 0,292 | 0,084 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,5 GB para los pesos (241,7 M de parametros), mas overhead de activaciones y espectrogramas; en la practica, menos de 2 GB en la mayoria de configuraciones.
- La version Q4_K para whisper.cpp reduce el peso a aproximadamente 0,2-0,25 GB, permitiendo ejecucion en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU consumer de gama baja (GTX 1650, RTX 3050) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), whisper.cpp v1.9.5 con el archivo Q4_K incluido en `ggml/`, y potencialmente otros runners compatibles con GGML; no se documenta soporte especifico para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER cv-test | WER afv-test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| este modelo | 241,7 M | 30 s de audio | 0,300 | 0,092 | CC-BY-4.0 | Hugging Face, pesos safetensors + Q4_K |
| cdli/whisper-small_finetuned_rwandan_kinyarwanda_standard_speech_v1.0 | ~241,7 M (whisper-small) | 30 s de audio | 0,715 | 0,296 | no disponible en la informacion | Hugging Face (CDLI) |
| openai/whisper-small (zero-shot) | 241,7 M | 30 s de audio | 0,973 | 0,970 | MIT (modelo base) | Hugging Face |
| nb16-noaug (variante sin aumentado del mismo autor) | 241,7 M | 30 s de audio | 0,288 | 0,089 | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- El modelo no ha sido entrenado con habla con discapacidad; su uso previsto como etapa 1 implica que el rendimiento sobre habla no estandar es limitado (WER de 0,481 en cdli-rw-test).
- Riesgo de alucinacion en pasajes de silencio, ruido extremo o audio musical; conviene aplicar umbrales de confianza y deteccion de voz antes de la transcripcion.
- El WER en ingles es alto (0,712) y empeora respecto al modelo base (0,518), por lo que no debe usarse como ASR en ingles.
- La decodificacion debe hacerse con `language="sw"` y greedy (`num_beams=1`); usar otro idioma o beam search puede degradar los resultados de forma significativa.
- Ventana maxima de 30 segundos por clip; audios mas largos requieren segmentacion previa con deteccion de actividad vocal.
- Sesgos potenciales derivados de la composicion del corpus: Common Voice y AfriVoice pueden sobrerrepresentar ciertos acentos, registros y condiciones de grabacion; el rendimiento en dominios no cubiertos (conversacion telefonica real, dialectos minoritarios) no esta medido.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero los datos de Common Voice (CC0-1.0) y AfriVoice (CC-BY-4.0) imponen obligaciones de atribucion adicionales que deben respetarse.
- Los conjuntos de test CDLI estan bajo los terminos de CDLI y son de acceso restringido; las metricas publicadas no incluyen audio ni transcripciones.
- El modelo tiene muy pocas descargas (54) y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emmilly/kinyarwanda-standard-asr-whisper-small_rw_stage1-cvafv-aug_s42
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset AfriVoice Kinyarwanda (DigitalUmuganda): https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Kinyarwanda
- Dataset utilizado (ElizabethMwangi): https://huggingface.co/datasets/ElizabethMwangi/kinyarwanda_afrivoice_all_domains_v0.2
- Common Voice Scripted Speech 27.0 (kinyarwanda): dataset `cmu5k4i0f00p2mi0771dl1mg8` / `common-voice-scripted-speech-27-0-kinyar-825dfb6a` en Mozilla Data Collective
- Modelo de referencia CDLI: `cdli/whisper-small_finetuned_rwandan_kinyarwanda_standard_speech_v1.0`
- Repositorio whisper.cpp (v1.9.5, commit `0c7be69637`): https://github.com/ggerganov/whisper.cpp
