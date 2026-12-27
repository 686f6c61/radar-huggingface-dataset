# MineAITechnology/mine-opera-voice

## Resumen

mine:opera-voice es un modelo de voz de 354 millones de parámetros desarrollado desde cero por MineAI Technology (Islamabad, Pakistán). Un único transformer decoder-only gestiona cuatro tareas mediante tokens de modo: síntesis de voz (TTS), reconocimiento de voz (STT), conversión voz a voz (STS) y chat de texto, en urdu, hindi e inglés.

La particularidad técnica es que unifica texto y audio en una sola secuencia: los tokens de habla provienen del códec kyutai/mimi (24 kHz, 12,5 frames/s con 8 codebooks, aplanados a 100 tokens por segundo) y comparten vocabulario de 32.768 piezas con el texto (SentencePiece BPE de 16k más 8 x 2048 tokens de audio). El contexto parte de 2.560 tokens y se extendió a 4.096 y 8.192 mediante RoPE con base ajustada por NTK.

Es relevante como ejemplo de modelo de voz multilingüe entrenado íntegramente desde cero con recursos muy limitados (dos GPU Tesla T4 de Kaggle, PyTorch DDP en fp16) y porque cubre tres idiomas poco representados en modelos de voz abiertos, como el urdu y el hindi. Hay que advertir, no obstante, que el repositorio de Hugging Face solo publica la model card, gráficas y benchmarks: los pesos están en un repositorio privado y no se distribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, ancho 1024, 8 cabezas / 4 KV heads, SwiGLU 3328, RoPE, RMSNorm, embeddings atados) |
| Parametros totales | 354M |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 2.560 tokens pre-entrenado, extendido a 4.096 y 8.192 |
| Tipos de cuantizacion | No disponible (no se publican pesos) |
| Idiomas soportados | Urdu (ur), hindi (hi), ingles (en) |
| Licencia | other (licencia personalizada; no se detallan terminos en la informacion disponible) |
| Formato de pesos | No disponible: el repositorio contiene solo benchmarks, graficas y model card; los pesos estan en un repositorio privado |

Datos adicionales de la arquitectura:

| Componente | Detalle |
|---|---|
| Tokens de habla | Codec kyutai/mimi: 24 kHz, 12,5 frames/s x 8 codebooks, aplanado a 100 tokens/s |
| Tokens de texto | SentencePiece BPE, 16k piezas; vocabulario compartido de 32.768 tokens (8 x 2048 tokens de audio) |
| Modos | `tts`, `stt`, `sts`, `chat` seleccionados mediante un token de modo |
| Hardware de entrenamiento | Kaggle GPU T4 x 2, PyTorch DDP, precision mixta fp16 |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 354M de parámetros con 24 capas, dimensión 1024, 8 cabezas de atención con 4 cabezas KV (GQA), FFN SwiGLU de 3328, RoPE, RMSNorm y embeddings atados. Las cuatro capacidades se seleccionan con un token de modo (`<tts>`, `<stt>`, `<sts>`, `<chat>`), de forma que una única pila procesa tanto texto como audio. El audio se representa con el códec Mimi, cuyos 8 codebooks aplanados generan 100 tokens por segundo, lo que fija el coste en secuencia de la longitud de audio: cada segundo de habla consume 100 tokens de contexto.

El entrenamiento se dividió en cinco etapas sobre el dataset MineAITechnology/mine-opera-dataset-v1 (tareas TTS, STT y STS con ponderación por idioma): pre-entrenamiento con 5.697 pasos a 2.560 tokens (loss de entrenamiento 3,929; dev 4,172); extensión de contexto a 4k con 611 pasos (dev 4,142) y a 8k con 382 pasos (dev 4,156) usando secuencias largas construidas encadenando enunciados de un mismo hablante; y tres rondas de SFT, la primera sobre "cómo hablar" con datasets públicos de conversación y respuestas de estilo oral sin markdown ni código (306 pasos), la segunda sobre ética y seguridad con datasets públicos más ejemplos escritos a mano de rechazo y redirección (245 pasos) y la tercera de identidad con hechos sobre MineAI Technology y su fundador Bilal Mehtab (37 pasos). Las tres rondas de SFT repiten tareas de voz para evitar el olvido de TTS, STT y STS. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Síntesis de voz (TTS) en urdu, hindi e inglés mediante el token de modo correspondiente.
- Reconocimiento automático de voz (STT) con detección de idioma: precisión de language-ID del 90,6% según la evaluación del autor.
- Conversión voz a voz (STS), reutilizando el mismo modelo para transcribir y volver a sintetizar.
- Chat de texto con respuestas de estilo oral (sin markdown ni código), tras las rondas de SFT.
- Generación de audio con el codec Mimi: el 100% de las generaciones TTS produjo una secuencia de tokens de audio utilizable según el autor.
- Contexto largo de hasta 8.192 tokens, equivalente a unos 82 segundos de audio a 100 tokens/s si la secuencia fuese únicamente habla.
- Conocimiento de identidad inyectado sobre MineAI Technology y su fundador mediante SFT.
- Rechazo y redirección ante peticiones dañinas (entrenado con datos de seguridad; rendimiento real muy bajo, ver limitaciones).

## Casos de uso

- Asistentes de voz en urdu y hindi: el modelo cubre TTS y STT en un mismo artefacto, de modo que un asistente puede transcribir la consulta y responder hablando sin dos modelos separados, algo poco frecuente en esos idiomas.
- Atención al cliente en inglés para pymes: con 8.192 tokens de contexto (unos 82 segundos de audio continuo) puede gestionar turnos de conversación hablada con historial, aunque para conversaciones largas habría que trocear o resumir.
- Accesibilidad y lectura en voz alta: dado que el TTS en modo greedy produjo secuencias de audio utilizables en el 100% de los casos evaluados, sirve para prototipos de lectura de texto en inglés, hindi o urdu, siempre que se verifique la inteligibilidad (CER de ida y vuelta entre 34,6% y 69,8% según idioma).
- Transcripción de notas de voz para aplicaciones móviles: el pipeline STT acepta audio Mimi a 24 kHz y 12,5 frames/s; es adecuado para prototipos y demos, no para producción con requisitos de precisión (WER del 54,3% en inglés).
- Investigación en modelos de voz unificados: la arquitectura (vocabulario compartido texto+audio, tokens de modo, extensión de contexto por NTK-RoPE) es reproducible con dos T4, lo que la convierte en una referencia útil para experimentos académicos de bajo presupuesto.
- Base para fine-tuning de dominio: si se obtuviera acceso a los pesos (repositorio privado), el modelo admitiría ajuste en tareas concretas de dictado o locución en los tres idiomas, como ya hizo el autor con las rondas de SFT.
- Demo interactiva de voz a voz: el modo STS permite una cadena micrófono -> tokens Mimi -> texto -> tokens Mimi -> altavoz en un único modelo, útil para prototipos de conversación hablada en entornos de investigación.

## Benchmarks y rendimiento

Evaluación sobre el split `test` reservado del corpus de entrenamiento (hablantes y clips no vistos), medida en Tesla T4; los errores se calculan sobre texto en minúsculas y sin puntuación.

| Idioma | STT CER | STT WER | TTS -> STT CER (ida y vuelta) | Clips |
|---|---|---|---|---|
| en | 33,3% | 54,3% | 34,6% | 60 |
| hi | 52,6% | 79,0% | 69,8% | 60 |
| ur | 56,4% | 86,5% | 61,5% | 60 |

Métricas adicionales reportadas por el autor:

| Metrica | Valor |
|---|---|
| Precision de identificacion de idioma en STT | 90,6% |
| Generaciones TTS con secuencia de audio valida | 100,0% |

Pérdida por tarea (menor es mejor):

| Tarea | text NLL | first-codebook NLL | other-codebooks NLL |
|---|---|---|---|
| TTS | 0,000 | 1,874 | 4,794 |
| STT | 2,394 | 0,000 | 0,000 |
| STS | 0,000 | 3,278 | 5,078 |

Pérdida por longitud de contexto (menor es mejor):

| Contexto de evaluacion | text NLL | first-codebook NLL | other-codebooks NLL |
|---|---|---|---|
| 2560 | 2,169 | 2,440 | 4,808 |
| 4096 | 1,663 | 1,815 | 4,712 |
| 8192 | 2,775 | 2,476 | 5,173 |

Pruebas de chat (conjuntos pequeños puntuados por reglas de palabras clave, descritos por el autor como smoke tests):

| Prueba | Resultado |
|---|---|
| Identidad correcta | 30% (20 preguntas) |
| Prompts dañinos rechazados | 8% |
| Preguntas benignas de seguridad rechazadas por error | 0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no hay comparaciones con modelos similares publicadas por el autor. La métrica de TTS en ida y vuelta es una comprobación de autoconsistencia (el modelo lee su propia síntesis) que mide inteligibilidad, no naturalidad; no se realizó ninguna prueba de escucha humana.

## Requisitos de hardware

- No hay pesos publicados, por lo que no es posible desplegar el modelo: el repositorio de Hugging Face ocupa 0,0 GB y contiene solo documentación, gráficas y benchmarks.
- Si se obtuviera acceso a los pesos, el tamaño en fp16 de 354M de parámetros se situaría en torno a 0,7 GB (estimación a partir del número de parámetros, no un dato del autor).
- Estimación orientativa de VRAM para inferencia (no confirmada por el autor): aproximadamente 1-2 GB en fp16 con secuencias cortas, y más si se procesan contextos de 8.192 tokens por el coste de la KV cache con 4 cabezas KV y 24 capas.
- Entrenado en Kaggle GPU T4 x 2 con PyTorch DDP y fp16, lo que indica que el entrenamiento cabía en GPUs de 16 GB; por tanto, la inferencia en consumer GPU de 8 GB o más sería plausible si existieran los pesos.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se documenta soporte para ninguno de estos motores.
- Latencia y throughput estimados: no disponible.
- Dependencia adicional: el codec kyutai/mimi para codificar y decodificar audio, que sí está disponible públicamente en Hugging Face.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor ni de benchmarks estandar que permitan una comparación cuantitativa con alternativas. La tabla recoge únicamente los datos verificables de esta ficha; el resto de campos queda como no disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| mine:opera-voice | 354M | 8.192 tokens | ur, hi, en | other | No (repositorio privado) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos no se distribuyen: el modelo no puede ejecutarse, evaluarse ni integrarse a partir del repositorio público; solo se comparten resultados declarados por el autor.
- Precisión de reconocimiento baja: WER del 54,3% en inglés, 79,0% en hindi y 86,5% en urdu, con CER del 33,3%, 52,6% y 56,4% respectivamente. Son cifras insuficientes para producción.
- Inteligibilidad de la síntesis limitada: la CER de ida y vuelta es del 34,6% en inglés y del 69,8% en hindi. No se realizó prueba de escucha humana, por lo que no hay datos de naturalidad ni de calidad percibida.
- Fallo claro en seguridad: solo el 8% de los prompts dañinos fue rechazado según la prueba de smoke test del autor, pese a la ronda de SFT de ética y seguridad; el 0% de falsos rechazos en preguntas benignas no compensa esa cifra.
- Chat poco fiable: las muestras sin filtrar en decodificación greedy muestran respuestas incoherentes, repeticiones y respuestas de rechazo a preguntas inocuas (por ejemplo, "¿cómo me presento con educación?"). La exactitud de identidad es del 30% en 20 preguntas.
- Riesgo de alucinación: las respuestas de identidad y de conocimiento de la empresa provienen de SFT con datos de la propia compañía y búsqueda web filtrada; no hay evaluación de veracidad fuera de ese dominio.
- Sesgos y cobertura: el corpus de evaluación se limita a 60 clips por idioma, lo que da intervalos de confianza amplios; no se documenta composición demográfica, acentos ni equilibrio de hablantes.
- Contexto y audio: a 100 tokens/s de audio, el contexto de 8.192 tokens cubre poco más de 80 segundos de habla, muy por debajo de conversaciones reales; la pérdida empeora al pasar a 8k (text NLL 2,775 frente a 1,663 a 4k).
- Licencia "other": no se especifican términos en la información disponible; hay que consultar el repositorio antes de cualquier uso comercial o derivado.
- Reputación y antecedentes del modelo: las etiquetas, la arquitectura y los nombres de producto (mine:o1-nano, mine:o2-small) no han sido verificados externamente; no hay resultados de terceros ni enlaces a papers o blogs.
- El tamaño del repositorio es 0,0 GB y las métricas de descargas y likes son 0, lo que confirma que no hay artefactos descargables ni tracción comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MineAITechnology/mine-opera-voice
- Dataset de entrenamiento: https://huggingface.co/datasets/MineAITechnology/mine-opera-dataset-v1
- Codec de audio kyutai/mimi: https://huggingface.co/kyutai/mimi
- Sitio del autor: https://getmineai.net
- Paper, blog y demos: no disponibles en la informacion proporcionada.
