# dheeyantra/pravega-streaming-asr-v1

## Resumen

Pravega Streaming ASR v1 es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por DheeYantra Research Labs. Se trata de un transductor Zipformer de 298 millones de parámetros entrenado con icefall, diseñado para transcribir audio en tiempo real en bloques de 320 ms mientras la persona habla, y que también puede decodificar grabaciones completas con contexto completo para obtener mayor precisión.

Su rasgo diferencial es el enfoque "Indic-first": cubre 32 idiomas, 18 de ellos indios (assamés, bengalí, guyaratí, hindi, canarés, cachemir, konkani, maithili, malabar, manipuri, maratí, nepalí, odia, panyabí, sánscrito, tamil, telugu y urdu), más 14 idiomas adicionales como inglés, alemán, francés, español, portugués, italiano, ruso, japonés, chino, árabe, malayo, tailandés, indonesio y vietnamita. Cada idioma se escribe en su propio alfabeto (devanagari para hindi, latino para inglés, etc.), lo que facilita su uso en aplicaciones reales multilingües.

El modelo se distribuye con un paquete PyTorch autocontenido y una demo web, sin necesidad de instalar k2, icefall, KenLM ni Kaldi. Incluye modelos de lenguaje n-gram (5-gram) por idioma fusionados en la búsqueda por haces, que reducen los errores en un 10 % en modo contexto completo y un 12 % en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (end-to-end, entrenado con icefall) |
| Parametros totales | 297.621.798 (~298M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming en bloques de 320 ms con 1,28 s de contexto izquierdo; decodificación full-context sobre audio completo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 32: as, bn, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, ta, te, ur, en, de, fr, es, pt, it, ru, ja, zh, ar, ms, th, id, vi |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo PyTorch; tamaño del repo 8,5 GB, incluye 6,8 GB de modelos de lenguaje n-gram) |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer end-to-end entrenado con icefall (el framework de k2-fsa). El transductor combina un codificador acústico, un predictor y una red conjunta, lo que permite decodificación incremental en streaming sin necesidad de un modelo de alineamiento separado. El modo streaming procesa fragmentos de 320 ms con 1,28 s de contexto izquierdo, mientras que el modo full-context decodifica el audio completo con atención completa para maximizar la precisión.

El entrenamiento se realizó con datos multilingües que cubren 32 idiomas; la model card no detalla el número total de horas de entrenamiento ni la composición exacta del dataset. Como innovación destacable, el paquete incluye modelos de lenguaje n-gram de 5-gram por idioma (construidos a partir de texto web público y filtrados contra todas las referencias de test) que se fusionan en la búsqueda por haces con 4 hipótesis. Estos modelos reducen el CER en un 10 % en modo full-context y un 12 % en streaming, y siguen siendo viables en tiempo real. El modelo no realiza detección automática de idioma: el idioma debe pasarse explícitamente en la llamada.

## Capacidades

- Reconocimiento automático del habla multilingüe en 32 idiomas, con 18 idiomas indios.
- Decodificación en streaming en tiempo real (bloques de 320 ms) y decodificación full-context sobre audio completo.
- Salida en el alfabeto correcto por idioma (devanagari para hindi, latino para inglés, etc.), incluyendo soporte para habla con mezcla de códigos (code-mixed).
- Búsqueda por haces con modelos de lenguaje n-gram por idioma, con opción de decodificación greedy para menor latencia.
- API Python (`Recognizer`) con modos `transcribe` y `stream`, y demo web con micrófono en vivo, grabación y subida de ficheros.
- Entrada de audio mono a 16 kHz en float32; acepta fragmentos de cualquier tamaño en modo streaming.
- No incluye detección de idioma, tool calling, visión, audio generativo ni capacidades de razonamiento textual: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción en vivo de reuniones y llamadas: el modo streaming entrega transcripciones parciales cada 320 ms, adecuado para subtitulado en directo y actas automáticas en entornos multilingües.
- Atención al cliente en centros de contacto indios: cubre 18 idiomas indios con salida en el alfabeto nativo, lo que permite transcribir llamadas en hindi, tamil, bengalí o telugu sin modelos separados por idioma.
- Subtitulado y doblaje de vídeo: el modo full-context ofrece la máxima precisión para transcripciones offline de grabaciones, con CER pooled del 10,2 % en el conjunto de test de 596 horas.
- Asistentes de voz y comandos por voz en dispositivos: con 298M de parámetros y ~55 ms de cómputo por bloque de 320 ms en una RTX 4090, el modelo cabe en despliegues con GPU de gama media y permite interacción en tiempo real.
- Documentación clínica y legal dictada: la combinación de full-context y modelos de lenguaje n-gram reduce errores en dictados largos, útil para transcribir informes en inglés, español, francés o alemán.
- Accesibilidad y subtitulado educativo: la demo web con micrófono en vivo y subida de ficheros permite integrar transcripción en plataformas de formación sin infraestructura adicional de Kaldi/KenLM.
- Análisis de contenido audiovisual multilingüe: el soporte de 32 idiomas con un único conjunto de pesos simplifica pipelines de indexación y búsqueda sobre archivos de audio en distintos idiomas.

## Benchmarks y rendimiento

CER (%) pooled sobre 596 horas / 347k enunciados de test (todos los conjuntos held-out):

| Modo | Full-context | Streaming |
|---|---|---|
| Greedy | 11,4 | 13,9 |
| Beam + LM | 10,2 | 12,2 |

FLEURS (test), CER (%) en modo full-context y streaming con beam + LM:

| Idioma | Full, beam + LM | Streaming, beam + LM |
|---|---|---|
| as | 7,5 | 8,8 |
| bn | 6,4 | 7,4 |
| gu | 6,7 | 7,8 |
| hi | 7,0 | 8,0 |
| kn | 7,0 | 7,9 |
| ml | 6,4 | 7,0 |
| mr | 7,5 | 8,6 |
| ne | 9,3 | 10,8 |
| or | 7,2 | 8,4 |
| pa | 8,4 | 10,2 |
| ta | 11,0 | 12,0 |
| te | 9,2 | 10,1 |
| ur | 7,6 | 8,6 |
| en | 10,9 | 14,4 |
| de | 5,8 | 7,8 |
| fr | 8,9 | 11,4 |
| es | 4,7 | 6,3 |
| pt | 5,8 | 7,2 |
| it | 4,2 | 5,0 |
| ru | 8,7 | 9,7 |
| ar | 15,4 | 17,0 |
| ms | 5,2 | 8,0 |
| id | 6,3 | 9,6 |
| th | 13,3 | 17,3 |
| vi | 11,5 | 15,5 |
| ja | 15,8 | 20,0 |
| zh | 25,4 | 26,9 |

Otros benchmarks (full / streaming), greedy → beam + LM:

| Conjunto de test | CER (%) | WER (%) |
|---|---|---|
| LibriSpeech test-clean (en) | 3,3 / 4,1 → 2,6 / 3,2 | 8,7 / 10,5 → 6,8 / 8,0 |
| LibriSpeech test-other (en) | 7,6 / 9,8 → 6,5 / 8,2 | 16,7 / 20,6 → 13,8 / 17,0 |
| AISHELL-1 test (zh) | 13,7 / 14,7 → 12,4 / 13,1 | no disponible |
| MLS test (es / it / pt), full-context | 3,1 / 3,4 / 4,8 | no disponible |

No se han publicado en la información disponible comparativas directas con otros modelos ASR concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica cifra exacta; con 298M de parámetros en float32 serían ~1,2 GB de pesos, más overhead de activaciones y los modelos de lenguaje n-gram (50–400 MB por idioma cargado). El repo completo ocupa 8,5 GB por los 6,8 GB de n-gram.
- GPU recomendadas: el autor reporta ~700× tiempo real en batch y ~55 ms de cómputo por bloque de 320 ms en una RTX 4090 para un stream en vivo. No se detallan otras GPU.
- Cabe en GPU de consumo: sí, el modelo está pensado para ejecutarse en una RTX 4090; también admite `--device cpu` en la demo, aunque la latencia en CPU no se especifica.
- Opciones de despliegue: paquete PyTorch propio (`pravega_asr`) con API `Recognizer`, demo web en `demo/server.py` (puerto 7860), decodificación greedy o beam + LM, y descarga selectiva de idiomas vía `snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR de este tipo).
- Latencia y throughput: ~55 ms de cómputo por bloque de 320 ms en RTX 4090 para streaming; ~700× tiempo real en batch.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos ASR alternativos (por ejemplo, Whisper, MMS o SeamlessM4T). Los datos disponibles se limitan a los resultados propios del modelo en FLEURS, LibriSpeech, AISHELL-1 y MLS recogidos en la sección de benchmarks.

| Modelo | Parametros | Contexto | Streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pravega Streaming ASR v1 | ~298M | bloques de 320 ms / full-context | Sí | CC-BY-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No realiza detección de idioma: el llamante debe indicar el código de idioma; una elección incorrecta degrada la transcripción.
- El rendimiento varía mucho por idioma: en FLEURS, el CER en chino (25,4 % full-context con beam + LM) y japonés (15,8 %) es notablemente peor que en español (4,7 %) o italiano (4,2 %).
- El modo streaming es menos preciso que el full-context (12,2 % frente a 10,2 % pooled); para grabaciones offline conviene usar full-context.
- Los modelos de lenguaje n-gram añaden 6,8 GB al repo y deben descargarse por idioma; sin el fichero `lm/<lang>` correspondiente, la búsqueda por haces funciona sin LM para ese idioma.
- Riesgo de alucinación y errores en audio ruidoso, con acentos marcados o con mezcla de códigos no contemplada; no se documentan sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se indican restricciones adicionales.
- El modelo es exclusivamente ASR: no genera texto libre, no hace razonamiento ni tool calling.
- No se especifican requisitos mínimos de VRAM ni latencias en CPU, lo que dificulta planificar despliegues sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/dheeyantra/pravega-streaming-asr-v1
- icefall (framework de entrenamiento): https://github.com/k2-fsa/icefall
- k2-fsa (proyecto base): https://github.com/k2-fsa
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios propios ni demos online.
