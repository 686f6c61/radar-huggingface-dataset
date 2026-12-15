# AInelo/xls-r-300m-fongbe-tonal-int8

## Resumen

xls-r-300m-fongbe-tonal-int8 es un modelo de reconocimiento automático del habla (ASR) para fongbe (fon, fɔ̀ngbè), la lengua más hablada de Benín, desarrollado por AInelo a partir de facebook/wav2vec2-xls-r-300m. Su rasgo diferencial es que transcribe el tono de cada sílaba, algo crítico en una lengua tonal, y lo hace con un sistema completo de 372 MB (modelo acústico int8 de 356 MB más un modelo de lenguaje KenLM de 16 MB) que funciona en un solo hilo de CPU, sin GPU ni conexión a internet.

El modelo se construyó para el reto de Zindi «Frugal Tonal ASR for Fongbe» (diciembre de 2026), con datos de J'aime Ma Langue (MTDI, ASIN, IIDiA, Benín). El reto imponía restricciones duras de inferencia: un hilo de CPU, factor de tiempo real ≤ 1, RAM ≤ 2 GB, tamaño total ≤ 1000 MB incluyendo el modelo de lenguaje y funcionamiento offline. El entrenamiento se realizó en GPUs gratuitas de Kaggle (2 × T4).

La relevancia actual reside en su enfoque "frugal": demuestra que es posible desplegar ASR tonal de calidad (9,0 % de error a nivel de sílaba con tonos en la clasificación pública) en hardware muy limitado, lo que abre la puerta a aplicaciones reales en contextos con infraestructura escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (XLS-R) con cabeza CTC, 24 capas |
| Parametros totales | 315.477.670 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | int8 dinamica (ONNX); pesos fp32 en safetensors |
| Idiomas soportados | fongbe (fon) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (fp32), ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2ForCTC estándar de 24 capas y 315,5 M de parámetros, derivado de facebook/wav2vec2-xls-r-300m, con 38 tokens de salida: letras del fongbe, dígitos de tono 1–5, espacio entre sílabas y "|" entre palabras. La salida del modelo acústico son caracteres; el decodificado con modelo de lenguaje (beam search sobre un KenLM de 5-gramas de sílabas con tonos) produce el texto final.

Los datos de entrenamiento provienen exclusivamente del conjunto del reto (JaimeMaLangue/JML-Hackathon-fon-asr-data), con 134 horas de grabaciones de J'aime Ma Langue. El entrenamiento se hizo con CTC sobre objetivos construidos con el silabificador oficial del reto (syllabify.py), en 2 × T4 de Kaggle. No se menciona RLHF ni DPO, al tratarse de un modelo ASR. La innovación técnica destacable es la cuantización dinámica int8 en ONNX combinada con un KenLM de sílabas tonales de 16 MB, que permite inferencia en CPU con un factor de tiempo real de 0,56 y un pico de memoria de 1,5 GB.

## Capacidades

- Reconocimiento automático del habla para fongbe con transcripción del tono de cada sílaba (tonos 1–5: alto, bajo, ascendente, descendente, medio).
- Salida en dos formatos: texto legible con acentos tonales y formato de sílabas del reto (dígito de tono tras cada sílaba).
- Decodificado greedy (solo modelo acústico, que predice límites de palabra) y decodificado con beam search + KenLM (que no restaura límites de palabra).
- Funcionamiento offline en CPU de un solo hilo con ONNX Runtime.
- No dispone de tool calling, function calling, capacidades de agente ni multimodalidad (es un modelo ASR puro).
- Capacidad multilingüe: no disponible; solo fongbe.

## Casos de uso

- Transcripción de audio en zonas rurales de Benín: el modelo funciona en un solo hilo de CPU con 1,5 GB de RAM y sin internet, lo que permite desplegarlo en equipos modestos para transcribir grabaciones de campo o consultas comunitarias.
- Documentación de lenguas tonales: investigadores pueden transcribir corpus orales de fongbe preservando los tonos, algo que los sistemas ASR genéricos no capturan, usando los pesos fp32 con Transformers para fine-tuning posterior.
- Subtitulado y accesibilidad: generar transcripciones con tonos para contenidos en fongbe en radios comunitarias o vídeos educativos, con un factor de tiempo real de 0,56 que permite procesar audio más rápido que en tiempo real.
- Asistentes de voz offline: integrar el modelo en dispositivos sin conexión para consultas habladas en fongbe, gracias a su tamaño de 372 MB y su pico de memoria de 1,5 GB.
- Evaluación lingüística y educativa: convertir grabaciones de estudiantes o hablantes en formato de sílabas con tonos para análisis fonético o corrección de pronunciación.
- Procesamiento por lotes en servidores modestos: transcribir grandes volúmenes de audio en CPU sin GPU, usando el script transcribe.py con opciones de hilos y beam configurables.
- Investigación en ASR de bajos recursos: servir como punto de partida (fine-tuning con CTC) para otras lenguas tonales africanas con datos limitados.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de error de sílaba con tonos (WER) | 9,03 % | Clasificación pública de Zindi, int8 + LM |
| Tasa de error de sílaba con tonos (WER) | 9,89 % | Validación held-out (14 hablantes + 2 libros de la Biblia), int8 + LM |
| Tasa de error de sílaba con tonos (WER) | 12,10 % | Validación held-out, int8, greedy sin LM |

Datos declarados por el autor del modelo (no verificados). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el modelo fp32 de 315,5 M de parámetros requiere aproximadamente 1,3 GB de VRAM (no especificado por el autor).
- GPU recomendadas: no especificadas; el entrenamiento se realizó en 2 × T4.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 2 GB de VRAM para fp32; el modo int8 está orientado a CPU.
- Opciones de despliegue: ONNX Runtime (modelo int8), Transformers con Wav2Vec2ForCTC (fp32), script standalone transcribe.py con pyctcdecode 0.5.0 y kenlm.
- Latencia y throughput: 0,56 s de cómputo por segundo de audio (RTF 0,56) en 1 hilo de CPU; pico de memoria de 1,5 GB; tamaño total del sistema 372 MB (356 MB modelo int8 + 16 MB LM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xls-r-300m-fongbe-tonal-int8 | 315,5 M | no disponible | 9,03 % error de sílaba con tonos (Zindi público) | cc-by-sa-4.0 | Hugging Face, demo online |
| facebook/wav2vec2-xls-r-300m | 315,5 M | no disponible | no disponible para fongbe tonal | cc-by-nc-4.0 (según modelo base) | Hugging Face |
| Otros modelos ASR para fongbe | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas específicas para fongbe tonal no está disponible en la información proporcionada. El modelo base facebook/wav2vec2-xls-r-300m es el punto de partida declarado, pero no se han encontrado datos de rendimiento comparables para fongbe en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento se limita a 134 h de un único corpus (J'aime Ma Langue), lo que puede reducir la generalización a otras variedades o dominios.
- Riesgo de alucinación: propio de modelos CTC con LM; el decodificado con beam search puede introducir palabras o sílabas plausibles no presentes en el audio.
- Limitaciones de contexto o idioma: solo fongbe; no soporta otros idiomas. La ventana de entrada de audio no está especificada.
- Restricciones de licencia: cc-by-sa-4.0 exige atribución y compartir derivados bajo la misma licencia; revisar compatibilidad para uso comercial.
- Caveats para producción: el LM no restaura límites de palabra (una sílaba por token en la salida con LM); el modelo acústico greedy sí los predice. Los resultados de benchmarks son declarados por el autor y no están verificados. El modelo base facebook/wav2vec2-xls-r-300m tiene licencia cc-by-nc-4.0, lo que puede afectar a derivados.

## Enlaces

- Hugging Face: https://huggingface.co/AInelo/xls-r-300m-fongbe-tonal-int8
- Demo online: https://totonlionel.com/asr-fongbe/
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset: https://huggingface.co/datasets/JaimeMaLangue/JML-Hackathon-fon-asr-data
