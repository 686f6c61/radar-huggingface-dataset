# archivartaunik/small_be_asr

## Resumen

`small_be_asr` (etiqueta del repositorio `archivartaunik/small_be_asr`) es un modelo de reconocimiento automático del habla (ASR) en streaming, orientado a dispositivos, desarrollado por el usuario `archivartaunik` sobre la librería `tinyasr`. Emplea una arquitectura Zipformer2 con decodificador RNN-T, con 63 millones de parámetros y un formato de pesos propio cuantizado en int4/int8 (`TZF3`) que ocupa aproximadamente 38,3 MB. Está pensado para ejecutarse en navegador (extensión de Chrome), Android y otros entornos con recursos limitados.

El modelo deriva de un checkpoint base `en-ru-uk.tzf` y se ha ajustado finamente para cubrir bielorruso (`be`), ruso (`ru`) e inglés (`en`), con especial énfasis en bielorruso. El repositorio publica dos checkpoints: la rama `main`, trilingüe, y la rama `be-plus-v1`, especializada solo en bielorruso. La relevancia actual radica en que ofrece ASR causal en streaming con un tamaño muy reducido y métricas de WER razonables en bielorruso, un idioma con escasa cobertura en modelos ASR comerciales.

La licencia es CC BY-NC-ND 4.0, lo que restringe el uso comercial y la creación de obras derivadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 con decodificador RNN-T (causal en streaming) |
| Parámetros totales | 63 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | `chunk=16`, `left_context=128` (frames de streaming) |
| Tipos de cuantización | int4 / int8 (formato `TZF3`, QAT) |
| Idiomas soportados | bielorruso (`be`), ruso (`ru`), inglés (`en`) |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | `.tzf` (TZF3) y `.tzf.gz`; VAD en `.onnx` |

## Arquitectura y entrenamiento

El modelo es un Zipformer2 con decodificador RNN-T y modo causal de streaming (`chunk=16`, `left_context=128`), con 63 M de parámetros. Se inicializa desde el checkpoint `en-ru-uk.tzf` y se le añade un vocabulario SentencePiece BPE de 1024 tokens para bielorruso en la ranura 2 (`lang.2 = "be"`, con caracteres propios `ўЎіІ`).

El entrenamiento se divide en tres etapas. La etapa 1 (`runs/main/`) entrenó 6 épocas (32 184 pasos) sobre Common Voice 22.0 en bielorruso (468,87 h) en Modal H100, con `lr=1e-4`, destilación de conocimiento (`kd=0.3`) y cuantización consciente del entrenamiento (`qat=1`). La etapa 2 (`runs/fleurs_v1/`, publicada en `main`) aplicó un parche quirúrgico al joiner para inglés y un ajuste multilingüe de 5 148 pasos (épocas 1 a 11) sobre `train_mix.jsonl` (40,32 h: FLEURS `be_by`/`en_us`/`ru_ru` más 18 h de replay de CV22 `be`), con destilación de conocimiento en el encoder por idioma. La etapa 3 (`runs/be_plus_v1/`, rama `be-plus-v1`) realizó un ajuste exclusivo en bielorruso (`--lang be`) de 6 épocas y 4 854 pasos desde `ckpt_ep8.pt`.

## Capacidades

- Reconocimiento automático del habla en streaming causal y en modo de contexto completo.
- Soporte multilingüe para bielorruso, ruso e inglés, con conmutación de idioma en la rama `main`.
- Salida con marcas de fin de enunciado (`eou_head`) preservadas byte a byte.
- Detección de actividad de voz (VAD) mediante Silero VAD incluido en el repositorio (`silero_vad.onnx`).
- Ejecución en dispositivo con cuantización int4/int8 (QAT) y paridad cercana a fp32 (diferencias de 0,00 % en `be`, 0,28 % en `en` y 0,19 % en `ru` sobre 50 clips de FLEURS por idioma).
- Integración prevista en extensión de Chrome (BeVoice) y teclado Android (IME).
- No se mencionan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado por voz en navegador: la extensión de Chrome BeVoice puede transcribir en tiempo real gracias al streaming causal (`chunk=16`, `left_context=128`) y al tamaño reducido de 38,3 MB, que permite descargar el modelo en OPFS.
- Teclado de voz en Android: el modelo se integra como IME con el archivo `model.tzf` en `android/app/src/main/assets/`, adecuado por su baja huella de memoria y su cuantización int4/int8.
- Transcripción de audio en bielorruso de dominio general: la rama `be-plus-v1` obtiene WER normalizado de 6,47 % en `be_corpus` y 8,37 % en FLEURS `be_by`, útil para audiolibros, Wikipedia y habla general.
- Subtitulado o transcripción de reuniones multilingües be/ru/en: la rama `main` permite cambiar de idioma en un mismo modelo compacto, con WER de 10,26 % en FLEURS `ru_ru` y 8,64 % en FLEURS `be_by`.
- Procesamiento en el borde sin conexión: al no requerir GPU ni servicios en la nube, encaja en dispositivos con poca memoria para aplicaciones de accesibilidad o grabación de notas.
- Filtrado previo con VAD: el Silero VAD incluido permite segmentar audio antes de la inferencia, reduciendo el consumo en entornos móviles.
- Evaluación e investigación en ASR de bajos recursos: el repositorio incluye scripts de entrenamiento, evaluación y benchmarks (`tinyasr_bench/`, `RESULTS_FLEURS.md`) para reproducir y comparar resultados en bielorruso.

## Benchmarks y rendimiento

WER normalizado (WER bruto entre paréntesis) medido con `tinyasr_runner` para la rama `main` (`runs/fleurs_v1/model_ep8.tzf`):

| Split | `full_b4` | `full_b1` | `stream_b1` |
|---|---:|---:|---:|
| CV22 `be` `test` (15 880 clips) | 4,53 % (6,39 %) | 4,75 % (7,65 %) | 7,11 % (15,85 %) |
| FLEURS `be_by` `test` (967 clips) | 8,64 % (15,61 %) | 9,18 % (17,37 %) | 11,74 % (21,48 %) |
| FLEURS `en_us` `test` (647 clips) | 32,50 % (37,79 %) | 22,72 % (29,67 %) | 22,71 % (31,40 %) |
| FLEURS `ru_ru` `test` (775 clips) | 10,26 % (16,52 %) | 11,01 % (18,21 %) | 14,68 % (23,98 %) |
| CV22 `en` `test` (300 clips) | 43,17 % (45,97 %) | 38,01 % (41,91 %) | 37,59 % (44,94 %) |
| CV22 `ru` `test` (300 clips) | 13,84 % (21,25 %) | 14,63 % (22,64 %) | 20,04 % (32,04 %) |
| `be_corpus` `test` (3 179 clips) | 8,03 % (22,67 %) | 8,78 % (24,57 %) | 12,11 % (31,77 %) |

Rama `be-plus-v1` (solo bielorruso):

| Split | `full_b4` | `full_b1` | `stream_b1` |
|---|---:|---:|---:|
| FLEURS `be_by` | 8,37 % | 9,01 % | 11,46 % |
| `be_corpus` | 6,47 % | 8,31 % | 10,14 % |
| CV22 `be` | 4,53 % | 5,39 % | 7,19 % |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 38,3 MB (int4/int8) más el VAD de 2,2 MB, por lo que cabe en cualquier dispositivo con decenas de MB de memoria.
- GPU recomendadas: el modelo está diseñado para ejecución en CPU y dispositivos móviles; no se especifican GPU concretas. El entrenamiento se realizó en Modal H100.
- Cabe en GPU de consumo: sí, con enorme margen; también en CPU, navegador y Android.
- Opciones de despliegue: librería `tinyasr` (repositorio `dkaraush/tinyasr`), extensión de Chrome, IME de Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado comparativas con modelos externos en la información disponible. El propio repositorio compara internamente la rama `main` con `be-plus-v1` y con la etapa previa (`runs/main/model_ep6.tzf`, línea base solo CV22 `be`), con WER en FLEURS `be_by` de 11,31 % frente a 8,64 % de `main`.

| Modelo | Parámetros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| `small_be_asr` (`main`) | 63 M | `chunk=16`, `left_context=128` | be, ru, en | CC BY-NC-ND 4.0 |
| `small_be_asr` (`be-plus-v1`) | 63 M | `chunk=16`, `left_context=128` | be | CC BY-NC-ND 4.0 |
| `en-ru-uk.tzf` (base upstream) | no disponible | `chunk=16`, `left_context=128` | en, ru, uk | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohíbe el uso comercial y la distribución de obras derivadas; cualquier aplicación comercial requiere autorización expresa del autor.
- Rendimiento desigual por idioma: el WER en inglés es alto (32,50 % en FLEURS `en_us` y 43,17 % en CV22 `en` en modo `full_b4`), por lo que no es adecuado como ASR principal en inglés.
- El modo streaming degrada la precisión frente al modo de contexto completo (por ejemplo, CV22 `be` pasa de 4,53 % a 7,11 %).
- La rama `be-plus-v1` no fue evaluada en inglés ni en ruso; no debe asumirse su funcionamiento en esos idiomas.
- Riesgo de alucinación y errores en audio ruidoso o con acentos no representados en los datos de entrenamiento (Common Voice y FLEURS).
- Formato de pesos propietario (`TZF3`) y dependencia de la librería `tinyasr`; no hay conversión publicada a GGUF ni a safetensors.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto incipiente sin validación comunitaria amplia.
- No se documentan sesgos específicos ni datos demográficos del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/archivartaunik/small_be_asr
- Rama `be-plus-v1`: https://huggingface.co/archivartaunik/small_be_asr/tree/be-plus-v1
- Resultados `be-plus-v1`: https://huggingface.co/archivartaunik/small_be_asr/blob/be-plus-v1/RESULTS_BE_PLUS.md
- Librería `tinyasr`: https://github.com/dkaraush/tinyasr
