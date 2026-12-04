# buddhist-nlp/mmbert-tibetan-wylie-base

## Resumen

mmBERT-Tibetan-Wylie-base es un encoder de tipo ModernBERT desarrollado por buddhist-nlp, derivado de jhu-clsp/mmBERT-base mediante preentrenamiento continuado de tipo masked language modeling sobre 2.400 millones de tokens de tibetano clásico en transliteración Wylie (EWTS). El modelo resuelve un problema concreto: la mayoría de corpus budistas tibetanos digitalizados están en Wylie o en variantes codificadas (ACIP, Terdzö), y los tokenizadores multilingües convencionales fragmentan el tibetano Unicode en caracteres sueltos, lo que degrada cualquier tarea de etiquetado a nivel de sílaba.

Con 307,8 millones de parámetros totales (de los cuales 136 millones corresponden al checkpoint de entrenamiento con vocabulario recortado) y una ventana de contexto de 8.192 tokens, el modelo se posiciona como backbone encoder para segmentación de palabras, POS tagging, reconocimiento de entidades nombradas y clasificación de textos canónicos. La relevancia actual radica en que demuestra que un encoder de 136M puede igualar o superar a un decoder de 9B en tareas de etiquetado lingüístico tibetano, con un coste de inferencia tres órdenes de magnitud menor.

La licencia MIT y la compatibilidad con la librería transformers sin tokenizador personalizado facilitan su integración en pipelines existentes. El modelo no incluye cabezas de tarea afinadas: es exclusivamente un backbone que requiere fine-tuning para cualquier aplicación downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (RoPE, atención local/global alternada) |
| Parametros totales | 307.786.240 (release con vocabulario completo); 136M en el checkpoint de entrenamiento con vocabulario recortado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors fp32/bf16, admite cuantización estándar con herramientas de transformers) |
| Idiomas soportados | bo (tibetano clásico en transliteración Wylie) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | fill-mask |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repo | 1,3 GB |
| Vocabulario efectivo en entrenamiento | 37.976 tokens (reintegrados en el vocabulario completo de mmBERT en el release) |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-base, un encoder ModernBERT que sustituye la atención absoluta por RoPE y alterna capas de atención local y global para extender el contexto hasta 8.192 tokens con coste cuadrático reducido. Sobre esa base se realizó un preentrenamiento continuado de masked language modeling con enmascaramiento de sílaba completa: el 15% de las sílabas se enmascaran y se predicen todos sus tokens (80% con etiqueta mask, 10% aleatorio, 10% sin cambios), lo que evita el sesgo de predecir fragmentos de sílaba.

Los datos suman 2,41 mil millones de tokens: 1,84B procedentes de un corpus monolingüe tibetano convertido de Unicode a Wylie y 0,58B de los textos tibetanos de DharmaNexus (Kangyur, Tengyur, rNying ma rgyud 'bum, colecciones gsung 'bum, Rin chen gter mdzod). La normalización convierte `_` en espacio, colapsa espacios en blanco y elimina marcadores de página ACIP (`@…`) y tramos no tibetanos, pero conserva variantes de codificación como la coma ACIP o los dos puntos Terdzö como shad, y grafías `tz`/`tsh`. El entrenamiento consistió en 4 pasadas, 36.796 pasos, secuencias de 1.024 tokens con 256 secuencias por paso (262k tokens por paso), AdamW con β 0,9/0,98, LR pico 2e-4, 1.000 pasos de warm-up, decaimiento lineal, bf16 y FlashAttention 2, ejecutado en 2× NVIDIA RTX PRO 6000 Blackwell durante unas 9,5 horas.

Una innovación destacable es la gestión del vocabulario: durante el entrenamiento se restringió a los 37.976 tokens presentes en el corpus, y en el release las filas entrenadas se recolocaron en el vocabulario completo de mmBERT, de modo que el tokenizador estándar funciona sin cambios. Los tokens que nunca aparecen en Wylie conservan sus embeddings originales y reciben un sesgo de salida fuertemente negativo para que la cabeza MLM no los prediga; sobre texto tibetano, el modelo liberado produce exactamente los mismos logits que el checkpoint recortado.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) sobre texto tibetano en Wylie, con enmascaramiento a nivel de sílaba completa.
- Extracción de representaciones contextuales para tareas de etiquetado a nivel de sílaba: segmentación de palabras, POS tagging (15 clases en el ejemplo publicado), partículas afijas y detección de límites de oración.
- Clasificación de documentos y reconocimiento de entidades nombradas tras fine-tuning.
- Procesamiento de contexto largo (8.192 tokens), adecuado para pasajes extensos de literatura canónica.
- Manejo de variantes de codificación presentes en los corpus (shad como coma ACIP o dos puntos Terdzö, grafías `tz`/`tsh`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No soporta visión ni audio.
- Capacidad multilingüe limitada al tibetano clásico; el vocabulario mmBERT subyacente es multilingüe, pero el ajuste se realizó solo sobre tibetano.

## Casos de uso

- Segmentación y POS tagging de corpus canónicos: fine-tuning de una cabeza de etiquetado sobre las representaciones del encoder para procesar grandes volúmenes de Kangyur y Tengyur; el ejemplo publicado alcanza F1 de palabra 0,913 y F1 de POS 0,847 con solo 4.800 oraciones de entrenamiento.
- Indexación y búsqueda en bibliotecas budistas digitales: generar embeddings contextuales de pasajes en Wylie para búsqueda semántica y recuperación de citas paralelas entre ediciones, aprovechando el contexto de 8.192 tokens para abarcar secciones completas.
- Reconocimiento de entidades nombradas en textos históricos: identificar nombres de maestros, linajes, lugares y títulos de obras tras fine-tuning con un esquema de etiquetas adaptado al dominio.
- Clasificación temática de textos tibetanos: categorizar fragmentos por género literario, escuela o periodo mediante una cabeza de clasificación sobre el token de pooling.
- Normalización y análisis de corpus ACIP/Terdzö: el modelo ha visto las variantes de codificación de estas fuentes, por lo que puede usarse para detectar y unificar grafías divergentes en proyectos de edición digital.
- Etiquetado eficiente en producción: con 136M parámetros y un throughput de 500 entradas en ~0,2 s en una GPU, es viable procesar corpus de millones de sílabas en horas, algo inviable con decoders de 9B en el mismo presupuesto.
- Anotación asistida para humanistas: preetiquetar corpus con el tagger afinado y revisar manualmente, reduciendo el coste de creación de gold standards en proyectos de filología tibetana.

## Benchmarks y rendimiento

El autor publica la pérdida de masked LM en una porción reservada de 2M tokens del corpus: 1,053 (perplejidad 2,87), frente a ~3,5 (perplejidad ~33) de mmBERT-base antes del entrenamiento. El propio autor advierte que la porción reservada proviene de las mismas colecciones que los datos de entrenamiento, con muchas ediciones paralelas, por lo que la cifra es optimista para textos no vistos.

Evaluación downstream de un tagger afinado (segmentación, 15 clases POS, partículas afijas, puntuación y límites de oración; ~4,8k oraciones, 2 épocas) sobre 100 ítems reservados con etiquetas de Gemini:

| Modelo | Word F1 | POS F1 | Affix F1 | Sentence-break F1 |
|---|---|---|---|---|
| Tagger sobre este modelo (136M, vocabulario recortado) | 0,913 | 0,847 | 0,880 | 0,848 |
| Decoder de 9B (Qwen3.5-9B) afinado con las mismas etiquetas | 0,897 | 0,849 | 0,867 | 0,851 |
| botok (segmentador basado en diccionario) | 0,784 | – | 0,727 | – |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que es esperable en un encoder de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,6 GB en fp16/bf16 para los 307,8M parámetros del release completo; ~1,3 GB en fp32. El checkpoint recortado de 136M requiere ~0,3 GB en bf16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para inferencia; para fine-tuning se recomienda una RTX 4090, A100 o H100 según el tamaño de lote y la longitud de secuencia (8.192 tokens con lotes grandes puede requerir 24-40 GB).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline fill-mask o AutoModel), vLLM no aplica (no es generativo), TGI no aplica; para servir embeddings o logits puede usarse un servidor FastAPI con transformers o ONNX Runtime tras exportación.
- Latencia y throughput: el autor reporta 500 entradas procesadas en ~0,2 s en una GPU para el tagger afinado, lo que equivale a ~2.500 entradas/s en ese hardware no especificado.
- Entrenamiento original: 2× NVIDIA RTX PRO 6000 Blackwell durante ~9,5 h con FlashAttention 2 y bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmBERT-Tibetan-Wylie-base | 307,8M (136M efectivos) | 8.192 | Encoder MLM para tibetano Wylie | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | ~307M | 8.192 | Encoder multilingüe general | no disponible en la información | Hugging Face |
| Qwen3.5-9B (afinado) | 9B | no disponible | Decoder generativo, etiquetado tras fine-tuning | no disponible en la información | Hugging Face |
| botok | no aplica (basado en diccionario) | no aplica | Segmentación tibetana | no disponible en la información | repositorio público |

Frente a mmBERT-base, este modelo mejora la perplejidad de 33 a 2,87 en tibetano Wylie a coste de especialización. Frente al decoder de 9B, obtiene F1 comparable en POS y ligeramente superior en palabra y afijos con un 1,5% de los parámetros. Frente a botok, supera claramente en segmentación y afijos, con la ventaja adicional de ofrecer POS y límites de oración.

## Limitaciones y advertencias

- Solo acepta entrada en Wylie: el tibetano Unicode se fragmenta en caracteres individuales con este tokenizador y no fue entrenado con él; es obligatorio convertir con EWTS (por ejemplo, pyewts) antes de la inferencia.
- Una sílaba puede ocupar más de un token (`stsal` = `▁s` + `tsal`), por lo que un único mask predice un token, no necesariamente una sílaba completa; para etiquetado hay que asignar la etiqueta al primer o último token de cada sílaba.
- Los datos son abrumadoramente literatura budista (traducciones canónicas y obras de autores tibetanos); el tibetano moderno está infrarrepresentado, lo que sesga las representaciones hacia el registro clásico.
- La perplejidad publicada es optimista: la porción reservada comparte colecciones y ediciones paralelas con el entrenamiento.
- El modelo no incluye cabezas de tarea: cualquier uso distinto de fill-mask requiere fine-tuning.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto libre), pero sí puede producir predicciones de máscara plausibles pero incorrectas en contextos poco representados.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, aunque el autor no publica una declaración explícita sobre datos de terceros (DharmaNexus) que pudiera afectar a la redistribución del corpus, no del modelo.
- Sin datos publicados sobre sesgos de género, escuela o periodo en las representaciones; conviene auditar antes de usar en clasificación sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/buddhist-nlp/mmbert-tibetan-wylie-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- DharmaNexus: https://dharmamitra.org
- Convertidor EWTS pyewts: no disponible como enlace en la información proporcionada
- Paper de ModernBERT: no disponible en la información proporcionada
- Repositorio de botok: no disponible en la información proporcionada
