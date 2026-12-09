# isaacmg/qwen3-vl-8b-hebrew-v22a-ckpt

## Resumen

Qwen3-VL-8B Hebrew v22a es un adaptador LoRA (QLoRA) sobre el modelo vision-lenguaje Qwen/Qwen3-VL-8B-Instruct, desarrollado por el autor isaacmg dentro de la serie de fine-tunes dedicada a la transcripción automática de manuscritos de la Guenizá de El Cairo. El modelo resuelve dos tareas concretas sobre documentos históricos: el reconocimiento de texto manuscrito (HTR/OCR) en hebreo, arameo y judeoárabe, y el grounding visual, es decir, la localización de líneas de texto dentro de la imagen de la página.

Esta versión v22a es un piloto, no promovida como modelo de referencia de la serie. Su predecesor, v21b en el paso 1200, sigue siendo el flagship. La v22a incorpora datos de ediciones documentales del Princeton Geniza Project, grounding documental y QA extractiva, con lo que mejora la lectura de documentos documentales (CER 0.164 frente a 0.177) a costa de un retroceso en páginas religiosas (CER 0.186 frente a 0.165).

El adaptador se entrena sobre un modelo base de 8.000 millones de parámetros con arquitectura transformer multimodal, y se distribuye como pesos PEFT en safetensors con un tamaño de repositorio de 4,0 GB. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL) con adaptador LoRA/QLoRA r16, alfa 16, sobre el modelo de lenguaje y cada bloque del vision tower; merger congelado |
| Parametros totales | 8.000 millones (modelo base Qwen3-VL-8B-Instruct); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento (AdamW-8bit); evaluado mediante conversion a 8-bit MLX; no se documentan otras cuantizaciones publicadas |
| Idiomas soportados | he (hebreo), arc (arameo), jrb (judeoarabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 y alfa 16 aplicado sobre Qwen3-VL-8B-Instruct. Los adaptadores cubren el modelo de lenguaje y cada bloque del vision tower, mientras que el merger se mantiene congelado. El entrenamiento se realizó con batch 1 x 8, optimizador AdamW de 8 bits, tasa de aprendizaje 5e-5 con decaimiento coseno y un presupuesto de imagen de 6,5 a 7 megapíxeles, con evaluación y guardado cada 100 pasos. Se ejecutó en GPUs A100 de Colab durante los días 25 y 26 de septiembre de 2026, con pasos de 100 a 1300 (la sesión alcanzó el límite de 24 horas en torno al paso 1340), partiendo de un warm start en v21b paso 1200.

El conjunto de datos es isaacmg/genizah_v22_pilot, una mezcla en formato map-style con cada imagen de página almacenada una sola vez: 8.000 filas de entrenamiento, 188 de validación sobre páginas disjuntas y 4.598 imágenes. La composición es transcripción KTIV v4 (0,30), ediciones PGP con saltos de línea (0,25), grounding KTIV v4 (0,15), grounding documental (0,10, con cajas de tinta de Kraken sobre líneas donde Kraken y v21b coinciden, usando el texto de v21b como pseudoetiqueta) y QA extractiva de PGP (0,20, unas 900 filas únicas con 1,8 pasadas). No se emplearon datos sintéticos ni repetición de Talmud. La pérdida de evaluación bajó de 0,738 a 0,638 en el paso 1000 y a 0,635 en el 1300.

## Capacidades

- Transcripción de texto manuscrito (HTR) y OCR sobre imágenes de documentos históricos en hebreo, arameo y judeoárabe.
- Lectura de manuscritos literarios y religiosos (páginas de Talmud de la colección KTIV de la Biblioteca Nacional de Israel).
- Lectura de documentos documentales de la Guenizá de El Cairo, incluidas las ediciones del Princeton Geniza Project.
- Grounding visual: localización de líneas de texto dentro de la imagen, con cajas delimitadoras sobre líneas concretas.
- Visual question answering sobre imágenes de manuscritos.
- QA extractiva sobre documentos: el modelo produce una respuesta con formato parseable, aunque la recuperación del fragmento exacto es limitada (17 % de span exacto en la evaluación).
- Capacidad de abstención en preguntas sin respuesta en el documento (1 de 8 casos correctos en la evaluación).
- Conversación multimodal image-text-to-text.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de fondos documentales: procesar lotes de fotografías de documentos de la Guenizá y obtener transcripciones con un CER mediano de 0,164, adecuado para generar índices de búsqueda sobre corpus no transcritos.
- Investigación histórica asistida: transcribir fragmentos documentales judeoárabes (F1 de 0,885 en la evaluación PGP) para facilitar la lectura a investigadores que no dominan la grafía original.
- Anotación de líneas para pipelines de HTR: usar el grounding documental para localizar líneas sobre la imagen (91 % de acierto en la línea correcta, IoU mediano de 0,62) y alimentar después un motor de OCR especializado o un sistema de segmentación.
- Enriquecimiento de catálogos de archivo: generar descripciones y transcripciones preliminares de manuscritos hebreos y arameos para metadatos de bibliotecas digitales.
- Extracción de información de documentos: plantear preguntas extractivas sobre el contenido de un fragmento, aceptando que el formato de respuesta es fiable pero la recuperación exacta del span es todavía baja (17 %), por lo que conviene usar el modelo como proponente y validar con revisión humana.
- Creación de corpus de entrenamiento: emplear las transcripciones y las cajas generadas como pseudoetiquetas para ampliar conjuntos de datos de HTR en lenguas semíticas, tal como se hizo en la propia serie.
- Prototipado de asistentes de archivo: integrar el adaptador en una interfaz conversacional multimodal para consultas sobre imágenes de manuscritos, con supervisión humana dado el estado piloto del modelo.

## Benchmarks y rendimiento

Datos publicados en la model card. CER* es la tasa de error de caracteres mediana sobre salidas sustantivas; PGP corresponde a 131 fragmentos documentales reservados (82 en judeoárabe) y religious a 140 páginas de Talmud reservadas (33 a dos columnas).

| Benchmark | v22a paso 1300 | v21b paso 1200 (parent) |
|---|---|---|
| PGP CER* / F1 / sustantivo | 0,164 / 0,889 / 100 % | 0,177 / 0,880 / 99 % |
| PGP F1 judeoárabe | 0,885 | 0,872 |
| Religious CER* / F1 / readOK | 0,186 / 0,860 / 0,683 | 0,165 / 0,869 / 0,692 |
| Religious CER* a dos columnas | 0,221 | no disponible |
| Grounding documental (filas piloto reservadas) | línea correcta 91 %, IoU mediano 0,62, CER de lectura de caja 0,04 | no disponible |
| QA extractiva (37 filas reservadas) | formato parseable siempre, línea correcta 24 %, span exacto 17 %, abstención correcta 1/8 | no disponible |
| Pérdida de evaluación | 0,635 (paso 1300); 0,638 (paso 1000); 0,738 inicial | no disponible |

Baselines citados en la misma model card: la mejor configuración de Kraken lee páginas religiosas con CER 0,30 y PGP con 0,25; el Qwen3-VL-8B original produce una transcripción sustantiva en el 2 % de las páginas PGP (F1 0,01).

## Requisitos de hardware

- El adaptador LoRA ocupa 4,0 GB en el repositorio; la inferencia requiere cargar además el modelo base Qwen3-VL-8B-Instruct.
- VRAM estimada para el modelo base en precisión BF16: en torno a 16 GB solo para pesos, más overhead de activaciones y del procesador de visión con presupuesto de imagen de 6,5 a 7 MP; en cuantización de 8 bits, aproximadamente 8-9 GB de pesos.
- GPU recomendadas: A100 (usada en el entrenamiento) o H100 para lotes grandes y evaluación sistemática; RTX 4090 (24 GB) es viable para inferencia en BF16 o 8 bits con una imagen por vez.
- En GPU de consumo: cabe en RTX 4090 y, con cuantización de 8 bits, en tarjetas de 12-16 GB como RTX 4080 o 4070 Ti, con margen limitado por el procesamiento de imágenes de alta resolución.
- Opciones de despliegue: la evaluación se hizo con conversión a 8-bit MLX (entorno Apple Silicon); al ser un adaptador PEFT sobre un modelo estándar de Hugging Face, es desplegable con vLLM, TGI o transformers cargando el adaptador, y convertible a GGUF para llama.cpp/Ollama si se fusionan los pesos.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación de evaluación se hizo a temperatura 0,1 con una sola pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B Hebrew v22a (este) | 8B + LoRA r16 | no disponible | PGP CER 0,164; religious CER 0,186; grounding documental 91 % línea correcta | Apache 2.0 | Hugging Face (piloto, 20 descargas) |
| Qwen3-VL-8B Hebrew v21b | 8B + LoRA r16 | no disponible | PGP CER 0,177; religious CER 0,165 | Apache 2.0 | Hugging Face (flagship de la serie) |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | Transcripción sustantiva en 2 % de páginas PGP (F1 0,01) | Apache 2.0 | Hugging Face |
| Kraken (mejor configuración citada) | no aplica (modelo OCR especializado) | no aplica | Religious CER 0,30; PGP CER 0,25 | no disponible | no disponible |

## Limitaciones y advertencias

- Estado piloto: el autor indica explícitamente que la versión no está promovida; el modelo de referencia de la serie es v21b paso 1200.
- Regresión en páginas religiosas: el CER sube de 0,165 a 0,186 y el readOK baja de 0,692 a 0,683 respecto del padre; el CER a dos columnas alcanza 0,221.
- La QA extractiva no está aprendida: aunque el formato siempre parsea, la línea correcta se identifica solo en el 24 % de los casos y el span exacto en el 17 %; la abstención correcta es de 1 sobre 8.
- El grounding documental se evaluó sobre filas piloto reservadas y emplea pseudoetiquetas generadas por Kraken y v21b, lo que puede propagar errores de esos sistemas.
- Sesgos conocidos: no documentados en la información disponible; el corpus se limita a manuscritos de la Guenizá y a la colección KTIV, por lo que la generalización a otras tradiciones caligráficas no está evaluada.
- Riesgo de alucinación: la model card reporta ausencia de bucles y páginas alucinadas en PGP para el paso 1300, pero no se aportan garantías fuera de ese conjunto.
- Idiomas limitados a he, arc y jrb; no se documenta comportamiento en otras lenguas.
- Longitud de contexto no especificada; el presupuesto de imagen es de 6,5 a 7 MP, lo que condiciona la resolución de entrada.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones del modelo base Qwen3-VL-8B-Instruct; conviene revisar la licencia del base y citar la procedencia de los datos KTIV y PGP.
- Las diferencias de página entre versiones están dentro del ruido de decodificación según el autor; las afirmaciones se basan en medianas, no en casos individuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v22a-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/isaacmg/genizah_v22_pilot
- Versión predecesora (flagship): https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21b-ckpt
- Versión anterior v21: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21-ckpt
- Versión v20a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20a-ckpt
- Versión v20b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20b-ckpt
- Versión v19a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19a-ckpt
- Versión v19b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19b-ckpt
- Versión v19c: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19c-ckpt
- Repositorio del proyecto: https://github.com/AIStream-Peelout/historical-document-analysis
- Análisis formal y write-up del proyecto: https://medium.com/deep-data-science/transcribing-the-cairo-genizah-with-multi-modal-ai-ad4cd9cbe980
- Corpus transcrito consultable: https://cairogenizah.ai
