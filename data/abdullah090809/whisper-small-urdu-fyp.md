# abdullah090809/whisper-small-urdu-fyp

## Resumen

whisper-small-urdu-fyp es un ajuste fino del modelo openai/whisper-small realizado por el autor abdullah090809 como proyecto de fin de grado (FYP). El objetivo es la transcripción automática de voz en urdu (código de idioma `ur`) usando el alfabeto nativo, partiendo de la arquitectura transformer encoder-decoder de Whisper en su variante "small". El modelo resuelve el problema de la baja calidad de transcripción del Whisper original en urdu, donde el modelo base sin ajuste obtiene tasas de error de palabra (WER) cercanas al 43-48 % en los conjuntos de evaluación empleados.

El ajuste se ha realizado exclusivamente sobre datos de voz leída: Common Voice 19.0 (8,09 horas de entrenamiento) y FLEURS (6,98 horas), sumando aproximadamente 15 horas de audio en urdu. La selección del checkpoint se hizo por WER normalizado macro sobre los conjuntos de validación, sin usar los conjuntos de test para entrenamiento ni para parada temprana. El resultado reportado por el autor es un WER normalizado medio del 29,5 % en los conjuntos de test de Common Voice y FLEURS, frente al 43,7 % del Whisper Small zero-shot.

Es relevante ahora porque demuestra que un ajuste fino acotado (unas 15 horas de audio, 2292 pasos, learning rate 1e-5) sobre un modelo base pequeño de 242 millones de parámetros puede reducir el WER en urdu en más de 14 puntos absolutos respecto al modelo original, con un coste computacional modesto y licencia Apache-2.0. No obstante, el propio autor advierte que no reclama superioridad frente a otros sistemas de ASR en urdu más allá de la tabla medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s; clips > 30 s excluidos en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | Apache-2.0 (sujeta además a las licencias de los datasets: CC0-1.0 para Common Voice, CC-BY-4.0 para FLEURS) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con 12 capas en encoder y 12 en decoder, atención multi-cabeza estándar y procesamiento de audio a 16 kHz mono. Whisper opera sobre ventanas de 30 segundos y genera texto de forma autorregresiva, con tokens especiales para idioma y tarea. El ajuste fino no introduce cambios arquitectónicos: se reutiliza la misma topología y se adaptan los pesos al dominio del urdu.

El entrenamiento se realizó en una sola etapa (Strategy B) combinando Common Voice 19.0 y FLEURS. La mezcla de fuentes fue de 7.065 clips (8,09 h) de Common Voice con peso 0,519 y 2.103 clips (6,98 h) de FLEURS con peso 0,481, con 8 épocas efectivas por fuente y 64,73 h y 55,8 h vistas respectivamente. Hiperparámetros: learning rate 1e-5, warm-up de 400 pasos, 2.292 pasos totales, batch por dispositivo 16 con acumulación 2 (efectivo 32), precisión bf16, optimizador AdamW, scheduler lineal y semilla 42. Se aplicaron filtros de sanidad de transcripción/duración y guardas de fuga por hash de audio y transcripción. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Transcripción automática de voz en urdu con salida en alfabeto nativo (`language=ur`, `task=transcribe`).
- Reconocimiento de voz sobre audio de 16 kHz mono, con clips de hasta 30 segundos.
- Decodificación greedy con idioma y tarea fijados; no se documenta modo de traducción a inglés.
- No se documenta soporte de tool calling ni function calling (no aplica a un modelo ASR).
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad monolingüe: solo urdu según la etiqueta de idioma del modelo.
- No se documentan capacidades de visión, audio más allá de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en urdu: el modelo convierte audio de voz leída en texto en alfabeto nativo, adecuado para documentación interna siempre que la calidad del audio sea buena y el habla no sea muy coloquial.
- Subtitulado de vídeos y pódcasts en urdu: con clips segmentados por debajo de 30 segundos, el modelo puede generar transcripciones para postproducción; su tamaño de 242 M parámetros permite ejecución en CPU o GPU modesta.
- Archivado y búsqueda de contenido audiovisual: transcripción previa de grabaciones para indexar y hacer búsqueda por texto en repositorios de audio en urdu.
- Generación de datasets etiquetados: uso del modelo como anotador automático de audio en urdu para preetiquetar corpus que luego se revisan manualmente, dado su WER normalizado del 29,5 % en los test reportados.
- Prototipos de accesibilidad: dictado y transcripción en aplicaciones para personas con dificultades de escritura en urdu, desplegando el modelo con llama.cpp o un servidor de inferencia ligero.
- Investigación en ASR de bajos recursos: punto de partida reproducible (semilla 42, hiperparámetros documentados, manifiesto de dataset) para experimentar con ajustes finos sobre urdu y comparar metodologías.
- Evaluación comparativa de pipelines ASR: referencia de ajuste fino de Whisper small para urdu con métricas WER/CER normalizadas y crudas documentadas.

## Benchmarks y rendimiento

Resultados reportados por el autor (decodificación greedy, `language=ur`, `task=transcribe`, WER/CER micro-promediados; *norm* = normalización Unicode NFC, variantes de letras árabe→urdu, dígitos, diacríticos y puntuación eliminados):

| Modelo | CV WER (norm) % | CV WER (raw) % | CV CER (norm) % | FLEURS WER (norm) % | FLEURS WER (raw) % | FLEURS CER (norm) % | WER medio (norm) % |
|---|---:|---:|---:|---:|---:|---:|---:|
| OpenAI Whisper Small (zero-shot) | 43,8 | 48,4 | 19,6 | 43,5 | 49,3 | 18,8 | 43,7 |
| whisper-small-ur-v2 (modelo previo) | 195,7 | 197,8 | 157,2 | 41,0 | 46,7 | 17,8 | 118,4 |
| Stage 1: CV + FLEURS (este modelo) | 29,5 | 34,1 | 11,2 | 29,5 | 33,2 | 10,7 | 29,5 |
| abdullah090809/whisper-small-urdu (baseline extra) | 26,7 | 31,2 | 10,3 | 24,9 | 31,4 | 9,1 | 25,8 |

Advertencia del autor: el WER en distintos conjuntos de test no es directamente comparable entre sí; los clips de Jalandhary son un hold-out agrupado por hash del mismo corpus (in-domain), no un benchmark independiente. El baseline extra `abdullah090809/whisper-small-urdu` obtiene mejores cifras que este modelo en la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 M parámetros, en fp16 el modelo ocupa aproximadamente 0,5 GB de pesos, más memoria para activaciones y buffers de audio.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer como RTX 3060/4060 o superior es suficiente para inferencia en fp16 o bf16.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: no documentadas en la model card; al ser un modelo Whisper en safetensors es compatible con las librerías habituales de transformers y con pipelines de ASR de Whisper (vLLM, llama.cpp u Ollama no están confirmados para este checkpoint).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | WER medio (norm) % | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-urdu-fyp (este modelo) | 241,7 M | audio 30 s | 29,5 | Apache-2.0 | Hugging Face |
| openai/whisper-small (zero-shot) | ~244 M | audio 30 s | 43,7 | Apache-2.0 (MIT en el repo original de OpenAI) | Hugging Face / OpenAI |
| abdullah090809/whisper-small-urdu | no disponible | audio 30 s | 25,8 | no disponible | Hugging Face |
| whisper-small-ur-v2 | no disponible | audio 30 s | 118,4 | no disponible | Hugging Face |

Los datos de la comparativa proceden de la tabla de evaluación del propio autor; no se dispone de información independiente sobre los modelos alternativos.

## Limitaciones y advertencias

- Los datos de entrenamiento son mayoritariamente voz leída (Common Voice, FLEURS); el habla conversacional, con ruido o con cambio de código puede degradar mucho el rendimiento.
- No se evaluó ningún benchmark conversacional independiente salvo los listados en la tabla.
- Los hablantes de Common Voice son voluntarios y el equilibrio de acentos y género no está controlado; FLEURS aporta solo unos 2.000 clips de entrenamiento.
- El corpus Jalandhary carece de metadatos de hablante y de procedencia verificada; sus transcripciones solo se filtraron heurísticamente.
- El autor no reclama que el modelo supere a otros sistemas de ASR en urdu; solo se miden los resultados de la tabla, y un baseline del mismo autor obtiene mejores cifras.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio o audio de baja calidad.
- Restricciones de licencia: el modelo es Apache-2.0, pero las licencias y términos de los datasets (CC0-1.0 para Common Voice, CC-BY-4.0 para FLEURS) también aplican al uso y redistribución del modelo.
- Solo soporta urdu; no se documenta traducción ni otros idiomas.
- Solo 2 descargas y 0 likes en el momento de la consulta: modelo de investigación con validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah090809/whisper-small-urdu-fyp
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset Common Voice 19.0 (fsicoli/common_voice_19_0): https://huggingface.co/datasets/fsicoli/common_voice_19_0
- Dataset FLEURS (google/fleurs): https://huggingface.co/datasets/google/fleurs
- Baseline extra del autor (abdullah090809/whisper-small-urdu): https://huggingface.co/abdullah090809/whisper-small-urdu
