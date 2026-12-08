# ai-babai/gigaam-multilingual-v2-gguf

## Resumen

GigaAM Multilingual-v2 GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por el usuario ai-babai. El modelo original lo desarrolla el equipo ai-sage y emplea una arquitectura Zapformer (encoder conformer con atención lineal) combinada con una cabeza RNN-T (transducer) para transcripción extremo a extremo. Esta conversión concreta exporta únicamente la cabeza E2E RNN-T y el tokenizador SentencePiece del checkpoint oficial, produciendo texto con mayúsculas y puntuación.

El modelo resuelve la transcripción de voz a texto multilingüe en 21 idiomas, con especial cobertura de lenguas de la esfera rusa y de Asia Central (ruso, kazajo, kirguís, uzbeko, tártaro, bashkir, etc.) además de lenguas europeas como inglés, francés, español, alemán, italiano, neerlandés, portugués y polaco. Su relevancia actual radica en que permite ejecutar ASR de calidad en CPU y hardware de consumo mediante cuantizaciones Q4_K_M y Q8_0, con un tamaño de descarga de entre 466 MB y 833 MB, sin depender de GPUs dedicadas.

Con 776 millones de parámetros, el modelo se posiciona en la gama media de ASR y ofrece un WER de aproximadamente el 4,9 % en FLEURS según la evaluación del autor de la conversión. La licencia MIT facilita su integración en productos comerciales. Esta ficha se centra en la conversión GGUF, no en el modelo original de ai-sage.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder conformer con atención lineal) + cabeza RNN-T (transducer) E2E |
| Parámetros totales | 776.083.099 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de encoder de hasta 25 segundos; segmentación recomendada de hasta 25 s por fragmento de voz |
| Tipos de cuantización | F32, F16, Q8_0, Q4_K_M |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder Zapformer, una variante de conformer con mecanismos de atención lineal, con una cabeza RNN-T para decodificación transducer extremo a extremo. La conversión GGUF mantiene 385 tensores en F32 (convoluciones, sesgos, normalizaciones y los tensores de condicionamiento de idioma) y cuantiza el resto: F16 y Q8_0 almacenan 240 tensores en esos formatos, mientras que Q4_K_M guarda 209 tensores en Q4_K y 31 en Q8_0 (proyecciones de salida de atención y matrices cuyo ancho de fila exige el fallback a Q8_0). El tokenizador es SentencePiece y la cabeza E2E produce texto con mayúsculas y puntuación.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de la conversión documenta el proceso de conversión reproducible (script convert-gigaam-zapformer.py con revisiones fijadas de código y pesos) y la verificación de hashes SHA-256. La innovación destacable de esta conversión es la fidelidad numérica: F32 y F16 coinciden exactamente con la salida de PyTorch en 252/252 transcripciones de prueba, y Q8_0 en 242/252.

## Capacidades

- Transcripción de voz a texto extremo a extremo con salida que incluye mayúsculas y puntuación.
- Reconocimiento multilingüe en 21 idiomas con condicionamiento de idioma opcional mediante hint (`--language`) o modo automático.
- Procesamiento de audio de 16 kHz mono PCM16 WAV; el autor documenta la conversión de otros formatos con FFmpeg.
- Segmentación interna con ventanas de encoder solapadas de hasta 25 segundos sobre audio largo, con unión de tramas para una única decodificación RNN-T.
- Marcas temporales a nivel de trama de token (40 ms).
- No soporta streaming, VAD, traducción, diarización ni salida de identificación de idioma en esta implementación downstream.
- No es un modelo de generación de texto ni de tool calling; es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el motor segmenta audio largo en ventanas de hasta 25 segundos y une las tramas del encoder para una decodificación única, lo que permite transcribir grabaciones completas con puntuación y mayúsculas en una sola pasada.
- Subtitulado offline de vídeo: las marcas temporales a nivel de trama de 40 ms permiten alinear los tokens transcritos con la pista de audio para generar subtítulos sincronizados.
- Atención al cliente con transcripción de llamadas: el soporte de ruso, inglés y lenguas de Asia Central cubre mercados poco atendidos por modelos ASR occidentales, con despliegue en CPU que reduce costes de infraestructura.
- Archivado y búsqueda de contenido audiovisual: la cuantización Q4_K_M (466 MB) permite ejecutar la transcripción en servidores sin GPU, indexando grandes volúmenes de grabaciones para búsqueda por texto.
- Aplicaciones de accesibilidad en tiempo casi real: con ventanas de 25 segundos y decodificación RNN-T, se puede transcribir audio por fragmentos en dispositivos de consumo, aunque sin soporte de streaming nativo.
- Investigación lingüística en lenguas de bajos recursos: la cobertura de bashkir, tártaro, kirguís, tayiko o turcomano facilita la creación de corpus transcritos para idiomas con pocos recursos ASR.
- Integración en pipelines de datos: la CLI transcribe-cli y la API C permiten automatizar la transcripción por lotes con verificación de integridad mediante SHA256SUMS.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión sobre FLEURS (80 clips de test por modo, WER normalizado):

| GGUF | Tamaño (MB) | Coincidencia exacta vs PyTorch | WER FLEURS (auto) | WER FLEURS (hint) |
|---|---:|---:|---:|---:|
| F32 | 3.104,5 | 252/252 | 4,92 % | 4,99 % |
| F16 | 1.558,3 | 252/252 | 4,92 % | 4,99 % |
| Q8_0 | 833,5 | 242/252 | 5,13 % | 4,85 % |
| Q4_K_M | 466,4 | 206/252 | 4,64 % | 4,64 % |

El autor indica que los intervalos de confianza pareados al 95 % para la diferencia de WER de Q4_K_M frente a F32 incluyen el cero en ambos modos, por lo que la pérdida de precisión de la cuantización no es estadísticamente significativa en esa muestra. En macOS 15.8.1 arm64 (M4 Pro), F32 y Q8_0 coincidieron con el texto E2E de PyTorch en 18/18 ejecuciones de la CLI. No se han publicado resultados de benchmarks del modelo original en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; en GPU, el tamaño del archivo determina el consumo (Q4_K_M ~466 MB, Q8_0 ~834 MB, F32 ~3,1 GB), más overhead de activaciones y ventanas de encoder.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre para Q4_K_M; el autor probó en Apple M4 Pro (arm64) y la build documentada desactiva Metal, por lo que la ruta validada es CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) con las cuantizaciones Q4_K_M o Q8_0.
- Opciones de despliegue: transcribe.cpp (build fijada 1219a29 con backend Zapformer y condicionamiento de idioma), CLI transcribe-cli y API C. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta coincidencia de transcripciones y WER, no tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| GigaAM Multilingual-v2 (esta conversión) | 776 M | 21 | MIT | GGUF | ASR E2E RNN-T, foco en lenguas eslavas y de Asia Central |
| Whisper large-v3 (OpenAI) | 1.550 M | ~99 | MIT | safetensors, GGUF, etc. | Mayor cobertura idiomática; requiere más recursos |
| Whisper small (OpenAI) | 244 M | ~99 | MIT | safetensors, GGUF, etc. | Menor tamaño, mayor WER en lenguas de bajos recursos |
| Vosk (modelos pequeños) | variable | variable | Apache 2.0 | propio | Enfoque en despliegue ligero y offline |

No se dispone de comparaciones directas de WER entre GigaAM y Whisper en la información proporcionada; la comparativa se limita a parámetros, idiomas y licencia.

## Limitaciones y advertencias

- El motor downstream solo está probado para transcripción offline de enunciados cortos; para grabaciones largas debe segmentarse en fragmentos de voz de hasta 25 segundos.
- No implementa streaming, VAD, traducción, diarización ni salida de identificación de idioma del modelo original.
- El modo automático de idioma no devuelve etiqueta de idioma; los códigos no soportados son rechazados por el runtime y el valor literal `auto` en la CLI también se rechaza.
- Solo se exporta una cabeza (E2E); otras cabezas del checkpoint original no están disponibles en este GGUF.
- La cuantización Q4_K_M reduce la coincidencia exacta con la referencia (206/252) aunque el WER en la muestra FLEURS no empeora de forma significativa; para máxima fidelidad debe usarse F32 o F16.
- Riesgo de alucinación y errores en audio con ruido, acentos no cubiertos o idiomas fuera de los 21 soportados; no se documentan sesgos específicos en la información disponible.
- La licencia MIT del modelo base permite uso comercial, pero debe conservarse el aviso de licencia y créditos (archivos LICENSE y NOTICE del repositorio).
- La build de transcribe.cpp está fijada a un commit concreto; usar otras versiones puede romper la compatibilidad de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/gigaam-multilingual-v2-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio transcribe.cpp: https://github.com/ai-babai/transcribe.cpp
- Commit de la build fijada: https://github.com/ai-babai/transcribe.cpp/commit/1219a29f22884c530162125e4183fabdaa37c205
- Revisión del checkpoint fuente: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8
