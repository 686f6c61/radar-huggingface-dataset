# mahammedismail160/amharic-gec-mt5-small

## Resumen

`mahammedismail160/amharic-gec-mt5-small` es un modelo de corrección gramatical y ortográfica (GEC, *Grammatical Error Correction*) para amhárico, obtenido mediante ajuste fino (*fine-tuning*) de `google/mt5-small` (300.176.768 parámetros). Lo publica el usuario `mahammedismail160` bajo licencia MIT y está orientado a una tarea concreta: reescribir frases en amhárico con ruido (errores de homófonos, erratas de teclado, letras omitidas o duplicadas, palabras partidas o unidas, puntuación y sufijos) y devolver la versión corregida.

El modelo se entrenó con aproximadamente 900.000 pares sintéticos (ruidoso, limpio) generados a partir de unas 450.000 frases limpias procedentes de BBC/VOA/DW Amhárico, ENA, Fana, Wikipedia en amhárico, MasakhaNEWS y XL-Sum. Es relevante porque el amhárico (escritura etíope, *fidel*) tiene muy pocos recursos de PLN y una ortografía con numerosos homófonos que complican la corrección automática; este modelo ofrece una solución práctica y ligera (familia mT5-small) para normalizar texto antes de otras tareas de PLN o para asistir en la edición.

Al ser un modelo seq2seq de 300 M de parámetros, puede ejecutarse en hardware modesto y en cuantización de 8 o 4 bits, lo que lo hace apto para prototipos y despliegues con recursos limitados. Su contexto es el de mT5-small (no declarado explícitamente en la información disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5-small, seq2seq) |
| Parametros totales | 300.176.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de mT5-small; no declarada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | amhárico (`am`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/mt5-small`, un transformer encoder-decoder multilingüe de la familia T5 con vocabulario SentencePiece compartido. Sobre esa base se realizó un ajuste fino supervisado para la tarea de corrección: la entrada es una frase con errores y la salida es la frase corregida. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación; el entrenamiento parece ser puramente supervisado sobre pares sintéticos.

Los datos de entrenamiento consisten en ~900.000 pares (ruidoso, limpio) construidos a partir de ~450.000 frases limpias de fuentes como BBC/VOA/DW Amhárico, ENA, Fana, Wikipedia en amhárico, MasakhaNEWS y XL-Sum. Los tipos de error inyectados incluyen homófonos (ሀ/ሐ/ኀ, ሰ/ሠ, አ/ዐ, ጸ/ፀ), errores de orden vocálico, erratas de teclado, letras eliminadas, duplicadas o intercambiadas, palabras partidas o fusionadas, puntuación y errores de sufijo. No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Corrección gramatical y ortográfica en amhárico: reescritura de frases con errores hacia su forma correcta.
- Corrección de homófonos propios del *fidel* amhárico (ሀ/ሐ/ኀ, ሰ/ሠ, አ/ዐ, ጸ/ፀ).
- Corrección de erratas de teclado, letras omitidas, duplicadas o intercambiadas.
- Normalización de palabras partidas o fusionadas y de puntuación.
- Corrección de errores de sufijo.
- Generación de texto seq2seq (pipeline `text-generation` en el Hub, aunque la tarea real es corrección).
- Soporte de decodificación con búsqueda por haz (*beam search*, `num_beams=4` en el ejemplo del autor).
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Normalización previa a pipelines de PLN: antes de aplicar análisis morfológico, NER o traducción automática sobre texto amhárico escrito por usuarios, el modelo corrige erratas y homófonos, reduciendo el ruido de entrada.
- Asistencia a la edición de contenidos: redacción de noticias o artículos en amhárico donde el editor quiere una pasada automática de corrección ortográfica y gramatical antes de la revisión humana.
- Procesamiento de comentarios y redes sociales: los textos de usuarios contienen erratas de teclado y palabras partidas; el modelo los reescribe a una forma canónica que facilita su análisis posterior.
- Limpieza de corpus para entrenamiento: al generar datos sintéticos o al recolectar texto web en amhárico, el modelo puede usarse para corregir muestras ruidosas y mejorar la calidad del corpus.
- Sistemas de atención al cliente en amhárico: normalización de las consultas de los usuarios antes de pasarlas a un clasificador de intenciones o a un sistema de respuestas, mejorando la precisión al eliminar errores ortográficos.
- Herramientas educativas de idioma: corrección de ejercicios escritos en amhárico para estudiantes, señalando de forma implícita (mediante la reescritura) los errores más frecuentes.
- Preprocesado para OCR: textos obtenidos por reconocimiento óptico en amhárico suelen tener errores de caracteres; el modelo puede actuar como post-corrector antes de indexar o almacenar el texto.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test sintético retenido:

| Metrica | Valor |
|---|---|
| exact_match | 0.566 |
| cer_input | 0.0233 |
| cer_output | 0.009 |
| error_reduction | 0.6129 |
| wer_output | 0.0434 |
| chrf++ | 96.0747 |
| precision | 0.8956 |
| recall | 0.7159 |
| f0.5 | 0.8528 |
| false_alarm_rate | 0.0847 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; los datos anteriores corresponden únicamente a la tarea de corrección sobre test sintético.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,2 GB solo para pesos (300 M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, ~2-3 GB.
- En fp16/bf16: ~0,6 GB de pesos; ~1,5-2 GB de VRAM total.
- En cuantización de 8 bits: ~0,3 GB de pesos; en 4 bits: ~0,15-0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU para lotes pequeños.
- Cabe holgadamente en GPU consumer de gama baja (incluso 4-6 GB de VRAM) y en Apple Silicon.
- Opciones de despliegue: `transformers` (PyTorch, ejemplo oficial del autor), exportación a ONNX; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI en la información disponible (al ser un seq2seq mT5, llama.cpp/Ollama no son la vía natural).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mahammedismail160/amharic-gec-mt5-small` | 300 M | no disponible | Corrección GEC amhárico | MIT | Hugging Face (43 descargas) |
| `google/mt5-small` (base) | 300 M | 512 tokens (típico de mT5) | Generación multilingüe | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 580 M | 512 tokens (típico de mT5) | Generación multilingüe | Apache 2.0 | Hugging Face |
| `google/mt5-large` | 1,2 B | 512 tokens (típico de mT5) | Generación multilingüe | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos específicos de corrección GEC en amhárico en la información proporcionada. Frente a los mT5 base, este modelo está especializado en la tarea de corrección y ofrece métricas publicadas en test sintético; los mT5 originales no están ajustados para GEC.

## Limitaciones y advertencias

- Entrenado exclusivamente con pares sintéticos: el rendimiento sobre errores reales de usuarios (no inyectados artificialmente) puede diferir del reportado en test sintético.
- `exact_match` de 0.566 y `recall` de 0.7159 indican que una fracción significativa de errores no se corrige; el `false_alarm_rate` de 0.0847 implica que en algunos casos se introducen cambios innecesarios.
- Solo soporta amhárico (`am`); no está validado para otros idiomas.
- Longitud de contexto no documentada explícitamente; al heredar mT5-small, las frases largas pueden truncarse o degradar la corrección.
- Riesgo de alucinación: al ser un modelo generativo seq2seq, puede reescribir contenido más allá de la corrección (cambios de estilo o de contenido) en entradas muy ruidosas.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de las fuentes de datos de entrenamiento (BBC/VOA/DW, Wikipedia, MasakhaNEWS, XL-Sum) por si afectan a la redistribución de datos derivados.
- Modelo con muy pocas descargas (43) y sin validación comunitaria extensa; no hay evidencia de uso en producción.
- No se documenta cuantización oficial ni formatos GGUF/ONNX publicados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/mahammedismail160/amharic-gec-mt5-small
- Código del proyecto: https://github.com/Mohammed-App-creater/amharic-gec
- Modelo base: https://huggingface.co/google/mt5-small
