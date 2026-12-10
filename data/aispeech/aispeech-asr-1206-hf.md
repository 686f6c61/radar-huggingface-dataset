# AISpeech/aispeech-ASR-1206-hf

## Resumen

aispeech-ASR-1206-hf es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por AISpeech, publicado en formato nativo de Transformers bajo la arquitectura Qwen3-ASR. Se trata de un fine-tune de Musci-ASR-qwen-1019, que a su vez deriva de Qwen/Qwen3-ASR-1.7B-hf. El modelo resuelve la transcripcion de audio a texto en ingles con un enfasis claro en la robustez frente a dominios dificiles (conversacional, acentos no nativos, llamadas de ganancias y codigo dictado).

Con 2.038.052.480 parametros (2,04B, segun el conteo del script de evaluacion del Open ASR Leaderboard), el modelo se distribuye en bfloat16 en un unico fichero safetensors de 4,08 GB. Su entrenamiento combina un ajuste supervisado completo (SFT) sobre datos seleccionados con el framework SURE-Tagger y una etapa de aprendizaje por refuerzo con GSPO y recompensas compuestas basadas en WER y en senales adicionales del trabajo READ.

Su relevancia actual radica en que es uno de los pocos modelos ASR abiertos con licencia Apache 2.0 que reporta resultados medidos en el Open ASR Leaderboard con un WER medio de 4,74 % en siete conjuntos publicos, y que ademas incluye evaluacion en VoiceCodeBench para dictado de codigo, un caso de uso poco cubierto por los ASR genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (Transformer encoder-decoder para speech, implementacion nativa en Transformers) |
| Parametros totales | 2.038.052.480 (2,04B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bfloat16; no se documentan versiones cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, fichero unico de 4,08 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, implementada de forma nativa en Transformers a partir de la version 5.26.0, sin necesidad del paquete `qwen-asr` ni de `trust_remote_code=True`. El checkpoint original se entreno en el formato del paquete `qwen-asr` y se convirtio con el script oficial `convert_qwen3_asr_to_hf.py` (commit `2e12b325d5c4532f3ec5b0ec54e1ff0b7e0db397`), el mismo usado para Musci-ASR-qwen-1019-hf. La conversion es sin perdida: los 707 tensores del fichero convertido son identicos bit a bit a los del mapeo del checkpoint fuente, y el `lm_head` se restauro como alias del embedding compartido (`tie_word_embeddings=True`).

El entrenamiento consta de dos etapas sobre Musci-ASR-qwen-1019. La primera es un SFT de parametros completos sobre habla en ingles pseudo-etiquetada, curada mediante el framework de seleccion de datos SURE-Tagger (arXiv:2610.32198), orientado a representaciones estructuradas del habla para evaluacion composicional y seleccion dirigida. La segunda etapa aplica aprendizaje por refuerzo con GSPO y un diseno de recompensa compuesto que combina senales relacionadas con el WER con recompensas adicionales derivadas de READ (arXiv:2606.04680). La decodificacion por defecto usa busqueda por haces con `num_beams=3` y atencion SDPA.

## Capacidades

- Transcripcion de audio a texto en ingles con formato de salida controlado (`return_format="transcription_only"`).
- Fijacion explicita de idioma mediante `apply_transcription_request(language="en")`, sin depender de la deteccion automatica.
- Procesamiento de audio de entrada heterogeneo: el procesador convierte internamente a 16 kHz mono, por lo que acepta WAV estereo a 44,1 kHz sin preprocesado manual.
- Manejo de audio de formato largo mediante chunking (Earnings22 se evalua con 341 chunks que se fusionan en 6 llamadas).
- Reconocimiento robusto en dominios conversacionales (AMI), reuniones con acentos (Earnings22), habla espontanea (GigaSpeech), lectura (VoxPopuli) y discurso de urgencias (URGENT2024).
- Dictado de codigo (VoiceCodeBench), con metrica CTEM del 89,88 % sobre entidades.
- Integracion directa con `transformers` (`Qwen3ASRForConditionalGeneration`, `AutoProcessor`), compatible con endpoints de Hugging Face.
- Soporte de decodificacion rapida en modo greedy (`num_beams=1`) frente al beam search por defecto.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo obtiene 6,43 % de WER en AMI-Cleaned, lo que lo hace adecuado para diarizacion posterior y generacion de resumenes de reuniones tecnicas en ingles.
- Analisis de llamadas de resultados financieros: con 5,16 % de WER en Earnings22 y soporte de chunking con fusion por llamada, permite indexar y buscar en transcripciones de earnings calls.
- Subtitulado y accesibilidad: con 1,76 % de WER en VoxPopuli y 1,67 % en SPGISpeech, es viable para generar subtitulos de contenido leido y discursos con alta fidelidad.
- Dictado de codigo en entornos de desarrollo: el rendimiento en VoiceCodeBench (CTEM 89,88 %) lo habilita para asistentes de voz que insertan identificadores y fragmentos de codigo en editores.
- Moderacion y analisis de contenido multimedia: el throughput de 290 RTFx en H200 permite procesar grandes volumenes de audio en pipelines batch con vLLM-like o HF Jobs.
- Atencion al cliente y centros de contacto: el WER de 8,34 % en URGENT2024 (dominio de emergencias) sugiere robustez ante habla espontanea y ruidosa, util para transcripcion de llamadas y analitica de calidad.
- Investigacion en ASR multilingue o de acentos: el 3,16 % en Voice Arena Monsoon en-IN lo convierte en una referencia para evaluar sesgos de acento en modelos entrenados solo en ingles.

## Benchmarks y rendimiento

Resultados medidos en HF Jobs (H200) con bfloat16, SDPA, `max_new_tokens=512`, `num_beams=3`, `batch_size=64` (16 en VoiceCodeBench) y el normalizador ingles del leaderboard.

| Dataset | WER (%) | RTFx |
|---|---:|---:|
| AMI-Cleaned | 6,43 | 225 |
| Earnings22-Cleaned-AA-chunked | 5,16 | 192 |
| GigaSpeech-Cleaned | 6,65 | 262 |
| SPGISpeech | 1,67 | 318 |
| URGENT2024 | 8,34 | 275 |
| Voice Arena Monsoon en-IN | 3,16 | 224 |
| VoxPopuli-AA-Cleaned | 1,76 | 273 |
| **Media (7 splits publicos)** | **4,74** | **290** |
| VoiceCodeBench | 3,29 | 122 |

VoiceCodeBench CTEM: 89,88 % (1332 / 1482 entidades), con exito de tarea del 61,33 % usando el juez `Qwen/Qwen3.8-27B` BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB en bfloat16 solo para pesos; con activaciones y cache de decodificacion, entre 6 y 8 GB en la practica.
- GPU recomendadas: H200 (referencia de los RTFx publicados), A100 40/80 GB, L40S y RTX 4090 para uso individual.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y previsiblemente en RTX 4070 Ti (12 GB) con margen ajustado; no se documentan pruebas en GPUs de 8 GB.
- Opciones de despliegue: `transformers` >= 5.26.0 con `Qwen3ASRForConditionalGeneration` y `AutoProcessor`; compatible con endpoints de Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: RTFx de 290 en H200 con beam search de 3 haces (media de los siete conjuntos); 122 RTFx en VoiceCodeBench. El RTFx depende de la GPU y solo es comparable con mediciones en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (Open ASR Leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aispeech-ASR-1206-hf | 2,04B | no disponible | 4,74 % | Apache 2.0 | HF, transformers nativo |
| Musci-ASR-qwen-1019 | no disponible | no disponible | no disponible | no disponible | HF (modelo base) |
| Qwen/Qwen3-ASR-1.7B-hf | ~1,7B | no disponible | no disponible | no disponible | HF (modelo upstream) |

No se dispone de resultados de benchmarks de los modelos base y upstream en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible. La comparacion se limita a la relacion de linaje y a la licencia del modelo publicado.

## Limitaciones y advertencias

- Ambito linguistico restringido: solo ingles medido; el autor advierte explicitamente de consultar la seccion de limitaciones antes de usarlo con otros idiomas.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio: aunque no se cuantifica, los WER de 8,34 % en URGENT2024 y 6,65 % en GigaSpeech indican margen de error en habla espontanea.
- El rendimiento en VoiceCodeBench con exito de tarea del 61,33 % implica que, pese al CTEM alto, una parte relevante de tareas de dictado de codigo no se completa correctamente.
- El RTFx publicado depende de la GPU (H200); extrapolar a otras GPUs puede inducir a error.
- `config.json` se publica sin la entrada `auto_map`, por lo que `trust_remote_code=True` falla; es necesario usar la implementacion nativa de Transformers.
- Se requiere Transformers >= 5.26.0; versiones anteriores no incluyen la implementacion nativa de Qwen3-ASR.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni limitaciones adicionales del autor mas alla del alcance linguistico.
- No se documentan sesgos demograficos especificos ni tecnicas de mitigacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AISpeech/aispeech-ASR-1206-hf
- Modelo base: https://huggingface.co/Musci-research/Musci-ASR-qwen-1019
- Modelo base convertido: https://huggingface.co/Musci-research/Musci-ASR-qwen-1019-hf
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Paper SURE-Tagger: https://arxiv.org/abs/2610.32198
- Paper READ: https://arxiv.org/abs/2606.04680
- PR del Open ASR Leaderboard: https://github.com/huggingface/open_asr_leaderboard/pull/326
- Space del leaderboard: https://huggingface.co/spaces/hf-audio/open-asr-leaderboard-transformers
- Manifiestos y evaluacion: hf://buckets/AISpeech/aispeech-asr-eval/AISpeech-aispeech-ASR-1206-hf/
