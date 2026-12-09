# MubitLabs/Mubit-Whisper-Large-v3-Turbo-AntiHallucination

## Resumen

Mubit-Whisper-Large-v3-Turbo-AntiHallucination es un checkpoint de reconocimiento automatico del habla (ASR) de 809 millones de parametros publicado por MubitLabs, construido como ajuste fino de `openai/whisper-large-v3-turbo`. Su proposito concreto es eliminar las alucinaciones fantasma que Whisper produce sobre silencios y ruido no vocal, un problema conocido en produccion que genera transcripciones inventadas cuando el audio no contiene habla.

El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper y no introduce adaptadores, ficheros de modelado personalizados ni hooks en tiempo de ejecucion: es un checkpoint autonomo compatible con `transformers`. Segun la model card, sobre 60 clips disjuntos de silencio y ruido reduce la tasa de alucinacion del 100,0 % al 0,0 % mientras conserva el WER en ingles en el 3,98 % y mantiene el error macro en espanol, frances y mandarin dentro de +0,10 %.

Es relevante para cualquier pipeline de transcripcion en produccion que reciba audio con pausas, musica, ruido ambiental o llamadas vacias, donde el modelo base tiende a emitir texto inventado. La licencia Apache 2.0 y el formato safetensors facilitan su adopcion comercial sin friccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder transformer (seq2seq) |
| Parametros totales | 808.878.080 (809M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | checkpoint FP16 (ejecutable en FP16 o BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | en, es, fr, zh (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1,62 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`: un encoder transformer que procesa espectrogramas mel de 30 segundos y un decoder transformer autorregresivo que genera tokens de transcripcion, con 809M de parametros totales. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se empleo RLHF o DPO; la model card unicamente cita `google/fleurs` como dataset de evaluacion, no necesariamente de entrenamiento.

La innovacion tecnica declarada es el comportamiento anti-alucinacion sobre audio no vocal. El uso previsto requiere pasar `begin_suppress_tokens=[]` a `model.generate(...)` para permitir que Whisper emita `<|endoftext|>` de forma inmediata en silencio y ruido, combinado con decodificacion greedy (`do_sample=False`). La evaluacion cubre 8 perfiles de ruido y silencio: `pure_silence`, `white_noise`, `pink_noise`, `brown_noise`, `mains_hum_60_120hz`, `fan_hvac`, `impulse_clicks` y `bandpass_telephone_static`.

## Capacidades

- Transcripcion de voz multilingue en ingles, espanol, frances y mandarin.
- Supresion de alucinaciones en silencio y ruido no vocal (8 perfiles evaluados).
- Compatibilidad drop-in con `transformers` mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- `trust_remote_code=False`: no requiere codigo remoto ni ficheros de modelado personalizados.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de traduccion, diarizacion, timestamps por palabra ni tool calling.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo evita inventar frases durante pausas largas, silencios de participantes o tramos de ruido de fondo, algo critico cuando se generan actas automaticas a partir de audio real.
- Atencion al cliente con grabaciones telefonicas: el perfil `bandpass_telephone_static` esta evaluado explicitamente, por lo que es adecuado para audio de centralita con ruido de linea y silencios entre turnos.
- Subtitulado y postproduccion: al no emitir texto sobre musica o ambiente sin voz, reduce la necesidad de post-edicion manual de subtitulos falsos.
- Pipelines de voz a texto en produccion con vLLM o TGI: el checkpoint safetensors FP16 de 1,62 GB se sirve sin adaptadores y con `dtype=torch.bfloat16` y `device_map="auto"`.
- Deteccion de segmentos vacios en grabaciones largas: util para filtrar automaticamente tramos sin habla antes de enviarlos a un modelo mayor o a un LLM posterior.
- Transcripcion multilingue en entornos con cuatro idiomas (en, es, fr, zh): permite un unico modelo para equipos internacionales con WER de 3,98 % (en), 3,26 % (es), 5,62 % (fr) y CER de 10,34 % (zh) sobre FLEURS.
- Procesamiento por lotes de audio de campo (entrevistas, grabaciones ambientales) donde el ruido de ventilacion (`fan_hvac`) o zumbidos de red (`mains_hum_60_120hz`) provocan alucinaciones en el modelo base.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy (`do_sample=False`), `begin_suppress_tokens=[]`, 60 clips disjuntos no vocales y 24 enunciados por idioma en `google/fleurs` test.

| Benchmark | Metrica | n | Base whisper-v3-turbo | Fine-tune sin proteccion | Este modelo | Delta vs. base |
|---|---|---:|---:|---:|---:|---:|
| No vocal (8 perfiles) | Tasa de alucinacion | 60 | 100,0 % | 0,0 % | 0,0 % | -100,0 pp |
| FLEURS en_us | WER | 24 | 3,98 % | 96,22 % | 3,98 % | +0,00 % |
| FLEURS es_419 | WER | 24 | 3,26 % | 96,74 % | 3,26 % | +0,00 % |
| FLEURS fr_fr | WER | 24 | 5,45 % | 97,10 % | 5,62 % | +0,17 % |
| FLEURS cmn_hans_cn | CER | 24 | 10,23 % | 99,32 % | 10,34 % | +0,11 % |
| Macro no ingles (es/fr/zh) | Error macro | 72 | 6,31 % | 97,72 % | 6,41 % | +0,10 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7-2 GB en FP16/BF16 para el checkpoint de 1,62 GB, mas memoria para el encoder y el decoder en inferencia.
- Cabe en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- GPU de datacenter (A100, H100) no necesarias para inferencia individual; utiles para servir en lote con alto throughput.
- Despliegue via `transformers` (referencia en la model card), vLLM, TGI o endpoints compatibles; no se documentan ficheros GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Anti-alucinacion |
|---|---|---|---|---|---|
| Mubit-Whisper-Large-v3-Turbo-AntiHallucination | 809M | 30 s | en, es, fr, zh | Apache 2.0 | Si (0,0 % en 60 clips) |
| openai/whisper-large-v3-turbo | 809M | 30 s | multilingue | Apache 2.0 | No (100,0 % en 60 clips) |
| openai/whisper-large-v3 | 1550M | 30 s | multilingue | Apache 2.0 | No documentado |

## Limitaciones y advertencias

- La evaluacion anti-alucinacion se limita a 60 clips y 8 perfiles de ruido; no cubre todos los tipos de audio no vocal posibles.
- El WER/CER se mide sobre 24 enunciados por idioma en FLEURS, una muestra pequena que puede no representar dominios como acentos, jerga o audio telefonico real.
- El modelo solo declara soporte para en, es, fr y zh; el resto de idiomas de Whisper no esta garantizado.
- Requiere pasar `begin_suppress_tokens=[]` de forma explicita para obtener el comportamiento anti-alucinacion; con la configuracion por defecto puede no reproducirse.
- Riesgo de alucinacion sobre habla real con ruido intenso o audio muy degradado no cuantificado en la model card.
- No se documentan sesgos especificos ni evaluaciones de equidad por acento o genero.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de OpenAI.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Whisper-Large-v3-Turbo-AntiHallucination
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
