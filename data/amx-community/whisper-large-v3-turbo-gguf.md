# amx-community/whisper-large-v3-turbo-GGUF

## Resumen

Whisper large-v3-turbo (GGUF) es una cuantización Q8_0 del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, publicada por amx-community para su uso con el motor audio.cpp. El modelo original de OpenAI es un transformer encoder-decoder especializado en transcripción de audio multilingüe, y esta versión empaqueta los pesos, el tokenizador y la configuración del modelo en un único fichero GGUF de 934 MB, eliminando la dependencia de ficheros externos en tiempo de ejecución.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de gran calidad en CPU (incluyendo aceleración Intel AMX) y en GPUs de consumo, sin necesidad de infraestructura de inferencia pesada. La cuantización Q8_0 reduce el peso del checkpoint original en F16 manteniendo las matrices grandes en 8 bits y el resto de tensores (convoluciones, normas, biases, embeddings posicionales) en F16.

El modelo cubre 99 idiomas y está pensado para transcripción de audio de formato largo, detección automática de idioma y despliegue en entornos con recursos limitados. Requiere una rama específica (`amx`) del fork de audio.cpp, ya que la versión upstream no soporta checkpoints Whisper estándar bajo la familia `crisperwhisper`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (checkpoint original large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (formato largo mediante ventanas deslizantes) |
| Tipos de cuantizacion | Q8_0 (232 matrices) + F16 (355 tensores) |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero único, 934.337.536 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder entrenado para transcripción y traducción de voz. La variante "turbo" reduce el número de capas del decoder respecto a large-v3, lo que disminuye la latencia de decodificación manteniendo la calidad del encoder. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original de OpenAI y no se reproducen en esta ficha.

La conversión a GGUF se realizó con el conversor `audiocpp_gguf` del fork `amx` de audio.cpp, usando la especificación `crisperwhisper`. El conversor cuantiza 232 matrices grandes a Q8_0 y conserva 355 tensores en F16 (convoluciones, normas, biases y embeddings posicionales). Se incrustan diez ficheros del checkpoint original (tokenizer, config, generation_config, preprocessor_config, etc.) sin modificaciones, de modo que no se necesitan ficheros externos en ejecución. El proceso es reproducible: reconvertir la misma revisión produce ficheros idénticos a partir del offset 5200. El conversor solo lee safetensors y JSON, sin ejecutar código Python del checkpoint.

La innovación técnica principal no está en los pesos sino en el motor: el fork `amx` añade detección automática de idioma (`language=auto`), búsqueda de ventanas de formato largo desde la última palabra conservada, y un encoder de CPU más rápido con flash attention, erf GELU vectorizado y aceleración Intel AMX. El GELU del encoder es una aproximación rápida en CPU y el exacto en CUDA, Metal y otros backends.

## Capacidades

- Transcripción automática de voz (ASR) en 99 idiomas, con detección automática de idioma a partir de los primeros 30 segundos.
- Traducción de voz a texto en inglés desde los idiomas soportados (capacidad inherente de Whisper).
- Procesamiento de audio de formato largo mediante ventanas deslizantes con contexto de la ventana anterior.
- Ejecución en CPU con aceleración Intel AMX, además de backends CUDA y Metal.
- Salida de transcripción a fichero de texto mediante `--text-out`.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio de salida.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa audio de formato largo mediante ventanas de 30 s con contexto de la ventana anterior, lo que permite transcribir reuniones completas en CPU sin GPU dedicada.
- Subtitulado multilingüe: con 99 idiomas y detección automática (`language=auto`), se puede generar subtítulos para contenido audiovisual en cualquier idioma soportado pasando el audio por el modelo y volcando el texto a un fichero SRT.
- Despliegue en servidores sin GPU: la cuantización Q8_0 (934 MB) y el backend CPU con Intel AMX permiten ejecutar el modelo en servidores de propósito general, reduciendo coste de infraestructura frente a alternativas en FP16.
- Transcripción en el borde (edge): el tamaño del fichero y la posibilidad de ejecución en CPU lo hacen adecuado para dispositivos con recursos limitados donde no cabe un modelo en FP16.
- Análisis de llamadas de atención al cliente: transcripción de grabaciones para su posterior procesamiento por un LLM de análisis de sentimiento o extracción de entidades, usando el modelo ASR como primera etapa del pipeline.
- Investigación en ASR multilingüe: el modelo sirve como referencia reproducible (conversión determinista, checksum sha256 publicado) para comparar WER entre motores y cuantizaciones.
- Archivado y búsqueda de audio: transcripción masiva de archivos de audio para indexación y búsqueda textual posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLEURS test (conjuntos completos: ruso `ru_ru`, 775 clips; inglés `en_us`, 647 clips), con idioma pasado explícitamente. WER de corpus con jiwer tras `whisper_normalizer` (BasicTextNormalizer para ruso, EnglishTextNormalizer para inglés). Para ruso, `ё` se pliega a `е` antes de normalizar. "Sin dígitos" elimina los 155 clips rusos cuya referencia contiene un dígito.

| Modelo | ru | ru, sin dígitos | en |
|---|---|---|---|
| Whisper large-v3-turbo q8_0 (este fichero) | 4,42 | 3,55 | 4,34 |
| TheWhisper large-v3-turbo q8_0 | 3,93 | 3,20 | 4,10 |
| GigaAM-v4 RNN-T q8_0 (modelo distinto, CrispASR en CPU) | 3,52 | 2,71 | — |

Sin el plegado de `ё`, el WER en ruso de este fichero es 5,38 (TheWhisper 4,73; GigaAM-v4 4,36).

Bootstrap emparejado sobre clips (2000 remuestreos), diferencia en puntos de WER con IC del 95 %:

- TheWhisper − turbo: ru −0,50 [−0,80, −0,21]; ru sin dígitos −0,35 [−0,67, −0,04]; en −0,24 [−0,51, +0,01].
- turbo − GigaAM-v4: ru +0,90 [+0,50, +1,30]. En ruso, GigaAM-v4 es mejor que este modelo.

Comprobación de motor: el mismo modelo en formato q8_0 de whisper.cpp, ejecutado por CrispASR en CPU, obtiene puntuaciones equivalentes (ru 4,46 frente a 4,42; en 4,39 frente a 4,34).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 934 MB; en GPU se necesita espacio adicional para activaciones y buffers del encoder/decoder. No se dispone de cifra exacta de VRAM pico en la información proporcionada.
- GPU recomendadas: no se especifican en la model card; el motor soporta backends CUDA y Metal además de CPU.
- Cabe en GPU de consumo: sí, por tamaño del fichero (por debajo de 1 GB), aunque no se confirma el pico de VRAM.
- Opciones de despliegue: `audiocpp_cli` del fork `amx` de audio.cpp (rama `amx`, probada en el tag `amx-2026-12-03-17765ca`). No es compatible con la rama `main` upstream de audio.cpp para checkpoints Whisper estándar.
- Latencia y throughput: no disponibles en la información proporcionada. El fork incorpora un encoder de CPU más rápido (flash attention, erf GELU vectorizado, Intel AMX) pero no se publican cifras de latencia.

Comando de ejemplo de la model card:

```bash
audiocpp_cli --task asr --family crisperwhisper \
  --model whisper-large-v3-turbo-q8_0.gguf \
  --backend cpu --threads 8 --language ru \
  --audio speech.wav --text-out transcript.txt
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER ru (FLEURS) | WER en (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Whisper large-v3-turbo q8_0 (este) | no disponible | ventanas de 30 s | 4,42 | 4,34 | MIT | GGUF (audio.cpp) |
| TheWhisper large-v3-turbo q8_0 | no disponible | ventanas de 30 s | 3,93 | 4,10 | no disponible | GGUF |
| GigaAM-v4 RNN-T q8_0 | no disponible | no disponible | 3,52 | — | no disponible | q8_0 (CrispASR) |

TheWhisper obtiene mejor WER que este fichero en ruso (diferencia significativa, IC 95 % sin cruzar cero) y en inglés (diferencia no significativa). GigaAM-v4 es mejor en ruso pero no se reporta resultado en inglés en la información disponible; además es un modelo distinto (RNN-T) ejecutado por otro motor (CrispASR).

## Limitaciones y advertencias

- Requiere el fork `amx` de audio.cpp; la rama `main` upstream no soporta checkpoints Whisper estándar bajo la familia `crisperwhisper` porque su prompt builder antepone tokens de CrisperWhisper que un vocabulario Whisper plano no tiene.
- La especificación de modelo incrustada es la de la familia `crisperwhisper`, por lo que los logs del cargador y los listados de paquetes nombran la familia como "CrisperWhisper 2.0" aunque los pesos son Whisper large-v3-turbo.
- Riesgo de alucinación: inherente a los modelos Whisper en segmentos de silencio o ruido; no se documenta mitigación específica en la información proporcionada.
- Sesgos: no documentados en la model card; el modelo hereda los sesgos del checkpoint original de OpenAI.
- Limitaciones de idioma: aunque se listan 99 idiomas, la calidad varía; los benchmarks publicados solo cubren ruso e inglés.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero conviene verificar la licencia del checkpoint base y del motor audio.cpp por separado.
- En ruso, sin el plegado de `ё`, el WER sube a 5,38, lo que indica sensibilidad al preprocesado de normalización.
- No se publican cifras de latencia ni de VRAM pico, lo que dificulta el dimensionamiento en producción.
- El modelo no es un LLM: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/amx-community/whisper-large-v3-turbo-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Revisión del checkpoint base: `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`
- Fork audio.cpp (rama `amx`): https://github.com/amx-community/audio.cpp
- Tag probado: https://github.com/amx-community/audio.cpp/tree/amx-2026-12-03-17765ca
- audio.cpp upstream: https://github.com/0xShug0/audio.cpp
- CrisperWhisper 2.0 Large: https://huggingface.co/nyralabs/CrisperWhisper2.0_large
- TheWhisper large-v3-turbo GGUF: https://huggingface.co/amx-community/TheWhisper-large-v3-turbo-GGUF
- sha256 del fichero: `434011140e91986a1964ca43bbab8568db40f7d53ffe7928daca94fb651c82b3`
