# Awesome-x/voxira-phaseXII-acoustic

## Resumen

Voxira Phase XII (acoustic) es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario Awesome-x, consistente en un fine-tune de `facebook/wav2vec2-large-xlsr-53` orientado a voz en yoruba, inglés y, de forma destacada, habla con cambio de código (code-switching) yoruba-inglés. El checkpoint contiene pesos acústicos nuevos (a diferencia de la fase XI, que solo modificaba el decodificador) y se distribuye sin modelo de lenguaje: toda la inferencia se realiza con decodificación CTC voraz.

El modelo parte de la arquitectura Wav2Vec2ForCTC, con 315.486.895 parámetros y una cabeza de salida de 47 filas (`[47, 1024]`). Se congelaron el extractor convolucional de características y las 12 capas transformer inferiores; solo se actualizaron las capas superiores y `lm_head`. El entrenamiento consistió en 10 épocas (2.950 pasos) sobre una mezcla de Google FLEURS yoruba (`yo_ng`), FLEURS inglés (`en_us`) y el corpus YECS de code-switching, con un tiempo de pared de 5:47:44 en GPUs de Kaggle.

Su relevancia actual reside en el nicho que cubre: el ASR para lenguas africanas de bajos recursos y para habla mezclada yoruba-inglés es escaso, y este checkpoint documenta de forma transparente su proceso de construcción. No obstante, el propio autor advierte de que es un checkpoint acústico sin evaluación de precisión en held-out, sin KenLM y con limitaciones conocidas en la salida (aparición de `[UNK]`, grafías fonéticas del inglés). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer encoder sobre extractor convolucional de características) |
| Parametros totales | 315.486.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada a 16 kHz mono) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | yoruba (yo), inglés (en); incluye code-switching yoruba-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` derivado de `facebook/wav2vec2-large-xlsr-53`. La arquitectura combina un extractor convolucional de características (congelado) con un encoder transformer de 24 capas, del cual se congelaron las 12 inferiores y el extractor convolucional; solo se entrenaron las capas superiores y la cabeza `lm_head`. La cabeza de salida se expandió de 46 a 47 filas: el script detectó que `pad_id` (46) coincidía con el tamaño de la matriz y añadió una fila, resultando en `lm_head.weight` de forma `[47, 1024]` y `lm_head.bias` de forma `[47]`. `config.json` debe declarar `"vocab_size": 47` para cargar correctamente.

El entrenamiento se realizó durante 10 épocas y 2.950 pasos de optimización, partiendo de los pesos base (no se encontró checkpoint previo del Trainer). Los datos fueron una mezcla de FLEURS yoruba (`yo_ng`), FLEURS inglés (`en_us`) y el corpus YECS de code-switching yoruba-inglés; el autor no documenta horas por fuente ni proporciones de mezcla. La pérdida de validación descendió de 5,21 (paso 500) a 2,46 (paso 2500), con una mejora decreciente por cada 500 pasos (de 1,62 a 0,11), y el entrenamiento terminó por presupuesto fijo de épocas, no por criterio de parada. No se documenta el uso de RLHF, DPO ni decodificación especulativa; el decodificador es CTC voraz (`argmax`) sin KenLM.

## Capacidades

- Reconocimiento automático del habla (ASR) en yoruba, inglés y habla con cambio de código yoruba-inglés.
- Transcripción de audio a 16 kHz mono, con salida en mayúsculas y sin puntuación.
- Manejo de palabras yoruba con marcas tonales en la salida (por ejemplo, `BÁWÒÒNÍ GBOGBO NKAN`).
- Producción de mezcla de tokens yoruba e inglés en una misma transcripción.
- Decodificación CTC voraz (`argmax`) sin modelo de lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio más allá de la transcripción ASR.
- Capacidad multilingüe limitada a los dos idiomas objetivo (yo, en).

## Casos de uso

- Transcripción de reuniones bilingües yoruba-inglés: el modelo puede procesar audio donde los hablantes alternan entre ambos idiomas, gracias a su entrenamiento sobre el corpus YECS de code-switching, aunque la ausencia de LM exige revisión humana de la salida.
- Subtitulado de contenido audiovisual nigeriano: adecuado para material en yoruba o mezcla yoruba-inglés, con la salvedad de que la salida es en mayúsculas y sin puntuación, por lo que requeriría post-procesado para subtítulos finales.
- Investigación en ASR de bajos recursos: sirve como checkpoint acústico de referencia para experimentar con decodificación KenLM y comparar fases (X, XI, XII) del mismo proyecto.
- Prototipado de asistentes de voz para hablantes de yoruba: permite construir pipelines de reconocimiento en entornos de investigación, siempre con revisión humana en acciones sensibles.
- Anotación asistida de corpus de code-switching: el modelo puede generar transcripciones preliminares que un anotador humano corrija, acelerando la creación de datasets YECS.
- Evaluación comparativa de arquitecturas Wav2Vec2 en lenguas africanas: al estar basado en `wav2vec2-large-xlsr-53` con capas congeladas, es útil para estudiar el efecto del fine-tuning parcial en code-switching.
- Docencia y demostraciones de ASR multilingüe: su tamaño (315 M de parámetros) y licencia Apache 2.0 permiten desplegarlo en entornos académicos sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay cifras de precisión en held-out y que las 55 clips reservadas en `AR_Audios` no se han evaluado. Las únicas métricas registradas son las pérdidas de entrenamiento y validación:

| Paso | Pérdida de entrenamiento | Pérdida de validación |
|---|---|---|
| 500 | 11,866803 | 5,210579 |
| 1000 | 8,790150 | 3,593741 |
| 1500 | 6,799892 | 2,816854 |
| 2000 | 6,284078 | 2,569384 |
| 2500 | 5,873839 | 2,456798 |

Las comprobaciones informales de escucha (3 clips, decodificación voraz) muestran salidas con errores y `[UNK]`, por ejemplo `IG IVENI[UNK] BÁWÒÒNÍ GBOGBO NKAN[UNK] WANT TO DO TO HE MARKET TO BIE OM S[UNK]` para la frase «Good evening, báwo ni gbogbo nkan, I want to go to the market to buy some…». No constituyen un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 315 M de parámetros en fp32 se requieren aproximadamente 1,3 GB solo para pesos, más memoria para activaciones y audio de entrada.
- GPU recomendadas: no documentadas por el autor; por tamaño, una GPU consumer con 4-8 GB de VRAM debería ser suficiente en fp32, y menos en fp16.
- Cabe en GPU consumer: previsiblemente sí (gama RTX 3060/4060 o superior), aunque no hay confirmación del autor.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Idiomas | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| Voxira Phase XII (acoustic) | 315.486.895 | audio 16 kHz mono | yo, en (code-switching) | Apache 2.0 | No (sin benchmark held-out) |
| facebook/wav2vec2-large-xlsr-53 | ~315 M | audio 16 kHz mono | 53 idiomas (incluye yo, en) | Apache 2.0 | Sí, en paper original |
| Voxira Phase X | no disponible en la información | audio 16 kHz mono | yo, en | no disponible | No documentada en esta ficha |
| Voxira Phase XI | no disponible en la información | audio 16 kHz mono | yo, en | no disponible | No documentada en esta ficha |

La comparación con alternativas de la misma categoría (ASR para yoruba o code-switching) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay cifras de precisión: no se ha ejecutado una evaluación held-out sobre este checkpoint.
- Aparición de `[UNK]` en la salida voraz; la causa no se ha aislado (hipótesis del autor: caracteres o puntuación fuera del vocabulario mapeados a `[UNK]` durante la tokenización).
- Desajuste entre filas de salida y vocabulario: `lm_head` tiene 47 filas pero `vocab.json` define los ids 0-45 (46 entradas); la fila 46 se decodifica como `<pad>`.
- Grafías fonéticas del inglés: sin LM, las palabras inglesas en habla code-switched se escriben con frecuencia de forma fonética (`ACOUNT BAANC`, `HELTH`, `ORNNOUT`).
- Presupuesto de entrenamiento fijo: se detuvo a las 10 épocas, no por convergencia.
- No evaluado en: telefonía a 8 kHz, ruido de fondo intenso, solapamiento de hablantes, pidgin nigeriano (no es objetivo) ni otras lenguas nigerianas (no son objetivo).
- La entrada debe ser audio mono a 16 kHz.
- Sin puntuación ni mayúsculas/minúsculas: la salida es en mayúsculas y sin puntuación.
- No es un modelo de verificación de hablante: no debe usarse una transcripción como prueba de identidad (KYC).
- Se recomienda revisión humana en acciones legales, médicas y financieras derivadas de una transcripción.
- Licencias de datos: debe comprobarse la licencia de cada fuente de entrenamiento (FLEURS, YECS) para el caso de uso concreto.
- El modelo no incluye LM; el autor indica que el KenLM y la evaluación independiente están pendientes.

## Enlaces

- Hugging Face: https://huggingface.co/Awesome-x/voxira-phaseXII-acoustic
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
