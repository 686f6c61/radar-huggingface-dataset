# EddaBusiness/edda-speech-business-is-1

## Resumen

Edda Speech Business IS-1 es un modelo de reconocimiento automático del habla (ASR) especializado en islandés conversacional y en conversaciones bilingües islandés-inglés. Lo desarrolla Edda (withedda.com) mediante un ajuste fino (fine-tune) del modelo `openai/whisper-large-v3-turbo` de OpenAI, que cuenta con aproximadamente 809 millones de parámetros y 4 capas de decoder. El objetivo es transcribir reuniones técnicas y financieras celebradas en islandés, incluyendo casos en los que los hablantes intercalan términos técnicos en inglés o cambian de idioma a mitad de frase.

El modelo aborda un problema concreto: los modelos Whisper genéricos rinden mal en islandés conversacional y en situaciones de code-switching. Según la model card, el WER en el corpus conversacional Spjallrómur baja del 58,0 % (modelo base) al 35,1 % con este ajuste, y en un conjunto sintético de code-switching islandés-inglés el WER pasa del 56,4 % al 27,7 %, con una mejora notable en la recuperación de tokens en inglés (del 21,5 % al 76,5 %).

Es relevante para equipos que necesiten transcripción local de reuniones en islandés sin depender de servicios en la nube, ya que se distribuye en varios formatos (safetensors FP16, CTranslate2 int8/float16 y MLX fp16) que cubren desde CPU hasta Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, 4 capas de decoder) |
| Parametros totales | 808.878.080 (~809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | FP16 (safetensors), CTranslate2 int8, CTranslate2 float16, MLX fp16 |
| Idiomas soportados | islandés (is), inglés (en); soporte de code-switching is-en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (587 tensores FP16), CTranslate2 (int8 y float16), MLX (fp16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `openai/whisper-large-v3-turbo`, una arquitectura encoder-decoder de tipo Transformer con decoder reducido a 4 capas. Se distribuye como pesos FP16 autónomos en Hugging Face (587 tensores, sin claves de envoltorio PEFT), junto con exportaciones a CTranslate2 (int8 de 776 MiB y float16 de 1,5 GiB) y a MLX fp16 (1,5 GiB) para Apple Silicon.

El ajuste fino se realizó exclusivamente con audio de corpus públicos: Spjallrómur, RÚV, Samrómur, Alþingi y Raddrómur, además de `distil-whisper/earnings22` para el inglés de negocios. Para el code-switching se construyeron ejemplos sintéticos empalmando segmentos islandeses con segmentos ingleses de Earnings-22 (60 % patrón IS→EN→IS, 40 % IS→EN o EN→IS, con crossfades de 15 ms y duración máxima de 28 s), generados después de la división train/validation. La model card indica que las llamadas privadas se usaron solo para evaluación local, no para entrenamiento. No se detalla en la información disponible el número exacto de tokens de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en islandés conversacional (reuniones, llamadas, conversaciones informales).
- Transcripción de inglés de negocios (llamadas de resultados tipo Earnings-22).
- Manejo de code-switching islandés-inglés dentro de una misma frase o turno.
- Reconocimiento de términos técnicos y préstamos del inglés en discurso islandés.
- Salida con marcas de tiempo y `alignment_heads` preservados en la exportación MLX.
- Despliegue local en CPU, GPU y Apple Silicon mediante faster-whisper, CTranslate2, MLX y transformers.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones técnicas en islandés: el modelo está ajustado sobre Spjallrómur y corpus parlamentario, por lo que gestiona vocabulario técnico y cambios al inglés típicos de equipos de ingeniería.
- Actas de reuniones financieras bilingües: el ajuste sobre Earnings-22 permite transcribir llamadas de resultados con terminología financiera en inglés manteniendo el islandés en las intervenciones locales.
- Subtitulado local de contenido audiovisual islandés: la exportación CTranslate2 int8 (776 MiB) permite ejecutar la transcripción en CPU de servidor sin GPU dedicada.
- Transcripción en portátiles Apple Silicon: la exportación MLX fp16 (1,5 GiB) está pensada para ejecutarse en hardware Apple con memoria unificada.
- Análisis de discurso parlamentario: el corpus Alþingi forma parte del entrenamiento y el WER baja del 40,9 % al 20,1 % en ese dominio.
- Pipelines de post-procesado de llamadas de atención al cliente: la salida de faster-whisper puede alimentar sistemas de resumen o búsqueda sobre transcripciones, con la ventaja de que todo el procesamiento es local.
- Investigación en ASR de lenguas de bajos recursos: sirve como punto de partida para experimentos de code-switching y ajuste fino sobre whisper-large-v3-turbo.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base (stock Turbo) con Edda Speech Business IS-1 bajo idéntico bucle de evaluación en PyTorch y decodificación greedy:

| Cohorte de validación | Fuente y split | Muestras | Stock Turbo | Edda IS-1 | Cambio (pp) |
|---|---|---:|---:|---:|---:|
| Spjallrómur (is conversacional) | `DavidErikMollberg/spjallromur` (default/validation) | 64 clips | 58,0 % WER (86,2 % orto) | 35,1 % WER (35,5 % orto) | −22,9 (−50,7 orto) |
| Alþingi (is parlamentario hablado) | `DavidErikMollberg/althingi_asr` (default/validation, filtrado) | 64 clips | 40,9 % WER | 20,1 % WER | −20,8 |
| Samrómur (is leído) | `DavidErikMollberg/samromur_asr` (default/validation) | 64 clips | 14,8 % WER | 14,2 % WER | −0,6 |
| Earnings-22 (inglés de negocios) | `distil-whisper/earnings22` (chunked/test, 11 llamadas reservadas) | 64 clips | 17,3 % WER | 10,9 % WER | −6,4 |
| Code-switch sintético (IS + EN) | Empalmes de validación IS + Earnings-22 | 48 clips | 56,4 % WER / 21,5 % recall EN | 27,7 % WER / 76,5 % recall EN | −28,7 / +55,0 |

Nota de la model card: el split de Earnings-22 procede de `chunked/test` tanto en entrenamiento como en validación, por lo que el 10,9 % no es comparable directamente con los leaderboards zero-shot de Earnings-22. El conjunto de code-switching es sintético, no habla bilingüe grabada de forma orgánica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GiB en FP16 (safetensors o CTranslate2 float16); unos 776 MiB en CTranslate2 int8.
- GPU recomendadas: cualquier GPU con al menos 2-3 GiB de VRAM libre para FP16; tarjetas como RTX 3060, RTX 4090, A100 o H100 sobran para este tamaño. Para int8 basta con CPU moderna.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GiB o más; también en CPU y en Apple Silicon con memoria unificada.
- Opciones de despliegue: `transformers`/PyTorch (safetensors), `faster-whisper` con CTranslate2 (CPU y GPU), `mlx-whisper` en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edda Speech Business IS-1 | ~809 M | is, en (code-switching) | 30 s por ventana (Whisper) | CC BY-SA 4.0 | Hugging Face, CTranslate2, MLX |
| openai/whisper-large-v3-turbo | ~809 M | multilingüe (~99 idiomas) | 30 s por ventana | MIT (según el modelo base) | Hugging Face, múltiples runtimes |
| openai/whisper-large-v3 | ~1,55 B | multilingüe (~99 idiomas) | 30 s por ventana | MIT (según el modelo base) | Hugging Face, múltiples runtimes |
| Modelos ASR específicos de islandés (p. ej. ajustes sobre Samrómur) | variable | is | variable | variable | Hugging Face |

La ventaja de Edda IS-1 frente al Whisper base es el rendimiento en islandés conversacional y code-switching; su desventaja es que pierde cobertura multilingüe amplia y su licencia CC BY-SA 4.0 impone obligaciones de compartir bajo la misma licencia.

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: el uso comercial está permitido, pero las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser problemático para productos propietarios.
- El modelo está especializado en islandés e inglés; no se garantiza un rendimiento aceptable en otros idiomas.
- Los resultados de code-switching se midieron sobre empalmes sintéticos, no sobre habla bilingüe real; el rendimiento en conversaciones orgánicas puede diferir.
- El benchmark de Earnings-22 usa datos de `chunked/test` en entrenamiento y validación, por lo que no es comparable con evaluaciones zero-shot publicadas.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio o audio de baja calidad; conviene filtrar por confianza.
- No se documentan sesgos específicos ni evaluaciones de robustez ante acentos o ruido en la información disponible.
- El WER en islandés conversacional (35,1 %) sigue siendo alto en términos absolutos para producción sin revisión humana.
- No hay datos publicados de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EddaBusiness/edda-speech-business-is-1
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (referenciado en los tags, arXiv:2203.15591): https://arxiv.org/abs/2203.15591
- Sitio de Edda: https://withedda.com
- Dataset Spjallrómur: https://huggingface.co/datasets/DavidErikMollberg/spjallromur
- Dataset Alþingi ASR: https://huggingface.co/datasets/DavidErikMollberg/althingi_asr
- Dataset Samrómur ASR: https://huggingface.co/datasets/DavidErikMollberg/samromur_asr
- Dataset RÚV ASR: https://huggingface.co/datasets/DavidErikMollberg/ruv_asr
- Dataset Málrómur ASR: https://huggingface.co/datasets/DavidErikMollberg/malromur_asr
- Dataset Raddrómur ASR: https://huggingface.co/datasets/language-and-voice-lab/raddromur_asr
- Dataset Earnings-22: https://huggingface.co/datasets/distil-whisper/earnings22
