# iapp/OpenThai2.1-ASR-Offline-20261212

## Resumen

OpenThai2.1 ASR Offline es un modelo de reconocimiento automático del habla (ASR) especializado en tailandés, desarrollado por iApp Technology. Se trata de un ajuste fino de OpenAI Whisper large-v3-turbo, con 808,9 millones de parámetros totales, orientado a la transcripción de audio grabado: reuniones, clases, vídeos y notas de voz. El modelo también transcribe inglés y, en el caso del tailandés, escribe las palabras de origen inglés con caracteres latinos.

El modelo aborda un problema concreto del ecosistema tailandés: la disponibilidad de sistemas ASR precisos y con licencia abierta para audio no conversacional en condiciones variadas (micrófonos cercanos y lejanos, dialectos como el isan, dominios como televisión o reuniones). Según las mediciones del autor, OpenThai2.1 ASR Offline obtiene el mejor promedio (11,89 % CER) en las seis pruebas públicas del Thai ASR Leaderboard, por delante de alternativas como Genius-Tree Pruksa, VISAI OpenSpeech o Pathumma ASR RNNT.

La relevancia actual radica en su equilibrio entre tamaño (809 M), velocidad (hasta 115-173 veces tiempo real en una H100 con decodificación greedy) y calidad, junto con una licencia comunitaria que permite uso comercial gratuito a organizaciones por debajo de un umbral de ingresos. El repositorio ocupa 9,7 GB y se distribuye en formato safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), ajuste fino |
| Parametros totales | 808.878.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 30 segundos por ventana; audio largo mediante segmentación por pausas con `transcribe.py` |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | openai/whisper-large-v3-turbo |
| Tamano del repositorio | 9,7 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de Whisper large-v3-turbo, una arquitectura transformer encoder-decoder con atención completa diseñada para ASR multilingüe. Sobre esa base, iApp Technology ha realizado un ajuste fino orientado al tailandés y al inglés, manteniendo la interfaz estándar de transformers y el pipeline `automatic-speech-recognition`. El modelo procesa clips de hasta 30 segundos; para grabaciones más largas se proporciona el script `transcribe.py`, que corta el audio en pausas y une el texto resultante.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que los datos de entrenamiento incluyen los splits de entrenamiento de FLEURS, GigaSpeech 2, LOTUSDIS (reuniones) y el conjunto de datos isan. El entrenamiento se realizó en GPUs NVIDIA H100 proporcionadas por Siam AI Corporation. No se menciona el uso de RLHF o DPO, lo que es coherente con un modelo ASR. Como innovación práctica, la configuración de generación almacenada en `generation_config.json` aplica por defecto `num_beams=5` y `no_repeat_ngram_size=16`, ajustes que reducen las repeticiones en audio poco claro.

## Capacidades

- Transcripción de voz a texto en tailandés e inglés.
- Escritura de palabras inglesas con caracteres latinos dentro de transcripciones en tailandés.
- Procesamiento de audio grabado de distintos dominios: reuniones, clases, vídeos, notas de voz.
- Manejo de audio largo mediante segmentación por pausas con el script `transcribe.py`.
- Ejecución en GPU NVIDIA, Apple silicon y CPU.
- Decodificación con beam search (por defecto, 5 beams) o greedy para mayor velocidad.
- Ajuste de idioma explícito mediante `generate_kwargs={"language": "th", "task": "transcribe"}` o la opción `--language en` del script.
- No se documentan capacidades de tool calling, agentes, visión ni audio en tiempo real.

## Casos de uso

- Transcripción de reuniones corporativas: el modelo está evaluado específicamente en conjuntos de reuniones con micrófonos cercanos (13,20 % CER) y lejanos (43,75 % CER), por lo que es adecuado para actas automáticas cuando los micrófonos están próximos a los hablantes.
- Subtitulado de vídeos y clases grabadas: con `transcribe.py` se pueden procesar ficheros mp3 o wav largos cortando por pausas, lo que encaja en pipelines de generación de subtítulos para contenido educativo o divulgativo en tailandés.
- Notas de voz a texto: el modelo transcribe clips de hasta 30 segundos directamente con el pipeline de transformers, útil para aplicaciones de mensajería o productividad personal.
- Investigación lingüística en tailandés e isan: el modelo obtiene 2,52 % CER en el conjunto isan, lo que lo hace útil para estudios de dialectología o para construir corpus transcritos de variedades regionales.
- Digitalización de archivos audiovisuales: emisoras o archivos públicos pueden transcribir material en tailandés con una licencia que permite uso institucional gratuito para organismos públicos y sin ánimo de lucro.
- Procesamiento por lotes en servidores: con 115-173 veces tiempo real en una H100 en modo greedy, es viable transcribir grandes volúmenes de audio en infraestructura con GPU.
- Transcripción bilingüe tailandés-inglés: útil en entornos académicos o empresariales donde se mezclan ambos idiomas, ya que el modelo soporta explícitamente los dos.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, %), menor es mejor, sobre seis conjuntos de prueba del Thai ASR Leaderboard público. Las filas marcadas con * son mediciones propias del autor; el resto proceden del leaderboard (10 de diciembre de 2026). En negrita, el mejor valor de cada columna.

| Modelo | Tamano | FLEURS | Isan | TVSpeech | GigaSpeech 2 | Reuniones, micros cercanos | Reuniones, micros lejanos | Seis conjuntos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **OpenThai2.1 ASR Offline** * | 809M | 5,67 | **2,52** | 5,70 | 9,74 | **13,20** | 43,75 | **11,89** |
| **OpenThai2.1 ASR Offline**, greedy * | 809M | 6,10 | 2,56 | 5,77 | 9,81 | 13,52 | 43,99 | 12,07 |
| Genius-Tree Pruksa | 618M | 5,86 | 3,58 | 7,01 | 10,66 | 14,24 | **41,14** | 12,51 |
| Genius-Tree Pruksa 2.0 * | 618M | **5,38** | 4,30 | 6,86 | 10,74 | 14,76 | 42,02 | 12,77 |
| Paxa PoopeyASR | 50,5M | 7,27 | 5,49 | 5,28 | 10,29 | 16,58 | 45,45 | 13,54 |
| VISAI OpenSpeech | 337M | 6,62 | 4,79 | **4,67** | **9,51** | 19,88 | 43,14 | 13,75 |
| Pathumma ASR RNNT 0,6B | 0,6B | 5,72 | 7,34 | 6,00 | 11,27 | 18,77 | 48,12 | 14,82 |

Velocidad medida por el autor:

| Maquina | Ajustes almacenados (beam 5) | Greedy |
|---|---:|---:|
| Una NVIDIA H100 | 27-51 veces tiempo real | 115-173 veces |
| MacBook Pro (M3 Max) | 12 veces | 50 veces |
| 8 hilos de CPU (Xeon 8468) | 1,2 veces | 3,7 veces |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; con 808,9 millones de parámetros en safetensors, la inferencia en precisión completa requiere del orden de varios GB, y menos con cuantización (no documentada).
- GPU recomendadas: NVIDIA H100 (medida por el autor), Apple silicon (M3 Max medido), CPU de 8 hilos (Xeon 8468 medido).
- Cabe en GPU de consumo: no se confirma en la información proporcionada; el tamaño de 809 M sugiere que es viable en GPUs consumer con memoria suficiente, pero no hay medición oficial.
- Opciones de despliegue: pipeline de transformers, script `transcribe.py` incluido en el repositorio, descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27-51× tiempo real en H100 con beam 5 y 115-173× en greedy; 12× y 50× respectivamente en M3 Max; 1,2× y 3,7× en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER seis conjuntos | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| OpenThai2.1 ASR Offline | 809M | Clips de 30 s; audio largo por segmentacion | 11,89 | OpenThai Community License 1.1 | Hugging Face |
| Genius-Tree Pruksa | 618M | No disponible | 12,51 | No disponible | Hugging Face |
| VISAI OpenSpeech | 337M | No disponible | 13,75 | No disponible | Hugging Face |
| Pathumma ASR RNNT 0,6B | 0,6B | No disponible | 14,82 | No disponible | Hugging Face |

OpenThai2.1 ASR Offline lidera el promedio de seis conjuntos y destaca en isan y reuniones con micrófonos cercanos, aunque Genius-Tree Pruksa le supera en reuniones con micrófonos lejanos (41,14 frente a 43,75) y VISAI OpenSpeech en TVSpeech y GigaSpeech 2.

## Limitaciones y advertencias

- Micrófonos lejanos (3 a 10 m): el texto se lee bien pero a menudo es incorrecto; el CER en reuniones con micrófonos lejanos sube al 43,75 %.
- Sesgo de familiaridad con los test: los datos de entrenamiento incluyen los splits de entrenamiento de FLEURS, GigaSpeech 2, LOTUSDIS y el conjunto isan, por lo que se esperan más errores en grabaciones distintas a esas distribuciones.
- Números: en clases y habla leída se escriben como dígitos; en conversación, mayoritariamente como palabras.
- Repeticiones: en audio poco claro el modelo puede repetir una frase; los ajustes almacenados (`num_beams=5`, `no_repeat_ngram_size=16`) mitigan la mayor parte.
- Licencia: uso comercial gratuito solo si el grupo factura 10 millones de USD anuales o menos (para organismos públicos, instituciones y sin ánimo de lucro se computa el presupuesto anual); organizaciones mayores necesitan licencia Enterprise.
- Obligaciones de licencia: mantener los avisos, indicar los cambios y compartir bajo la misma licencia. iApp no reclama derechos sobre las transcripciones.
- Idiomas: solo tailandés e inglés; no se documentan otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni streaming en tiempo real.
- Riesgo de alucinación: no evaluado explícitamente en la model card, aunque las repeticiones en audio poco claro son un fenómeno relacionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212
- Thai ASR Leaderboard: https://thai-asr-leaderboard.visai.ai
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia (LICENSE en el repositorio): https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212/blob/main/LICENSE
- Avisos de terceros (NOTICE en el repositorio): https://huggingface.co/iapp/OpenThai2.1-ASR-Offline-20261212/blob/main/NOTICE
- Contacto para licencia Enterprise: sale@iapp.co.th
- ffmpeg: https://ffmpeg.org
