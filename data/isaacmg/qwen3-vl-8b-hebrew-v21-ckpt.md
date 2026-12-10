# isaacmg/qwen3-vl-8b-hebrew-v21-ckpt

## Resumen

Qwen3-VL-8B Hebrew v21 es un adaptador LoRA (QLoRA) sobre el modelo vision-lenguaje Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario isaacmg dentro de una serie de fine-tunes orientados a la transcripción automática de manuscritos hebreos, arameos y judeoárabes, con especial foco en los materiales de la Guenizá de El Cairo. El objetivo del proyecto es resolver la lectura automática (HTR/OCR) de documentos históricos manuscritos que los sistemas OCR convencionales no consiguen transcribir con fiabilidad, incluyendo texto hebreo cuadrado, cursivo y judeoárabe en escritura hebrea.

La versión v21 concreta es, según la propia model card, un descarte conservado únicamente como evidencia: se entrenó sin imágenes por un fallo en el despachador de batches de Accelerate, que truncó el tensor `pixel_values` de [25728, 1536] a [1, 1536]. El modelo resultante aprendió solo sobre texto, con una loss de entrenamiento de 3,20 en el step 10 (frente a 0,51 de v20a) y una loss de evaluación que subió de 0,673 a 0,764. No debe usarse en producción ni reanudarse desde él; la versión de referencia del proyecto es v21b (step 1200).

El adaptador se publica con licencia Apache 2.0, formato safetensors y un tamaño de repositorio de 2,2 GB, e incluye checkpoints por step como commits independientes. La relevancia de la ficha es doble: documenta un caso real de fallo silencioso en el pipeline de entrenamiento multimodal y sirve de referencia para entender las recetas QLoRA aplicadas a modelos vision-lenguaje de 8B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (r16, alpha 16) sobre transformer vision-lenguaje Qwen3-VL-8B-Instruct; LoRA en el modelo de lenguaje y en cada bloque de la torre de visión; merger congelado |
| Parametros totales | No disponible (el adaptador ocupa 2,2 GB en el repositorio; el modelo base Qwen3-VL-8B-Instruct tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento QLoRA (4 bits); evaluación mediante conversión a 8 bits en MLX; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | Hebreo (he), arameo (arc), judeoárabe (jrb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); checkpoints por step como commits, con `last-checkpoint/` que incluye estado del optimizador |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto para generar respuestas de imagen-a-texto. El fine-tune emplea QLoRA con rango 16 y alpha 16 sobre el modelo de lenguaje y sobre todos los bloques de la torre de visión, manteniendo congelado el merger salvo en brazos experimentales concretos (v19b y v20b entrenaron el merger con LoRA r16; v19c lo entrenó a peso completo). La receta base usa batch 1 × 8, AdamW de 8 bits, learning rate 5e-5 con decaimiento coseno, un presupuesto de imagen de 6,5 a 7 megapíxeles y evaluación/guardado cada 100 steps, sobre GPUs A100 en Colab.

Los datos de entrenamiento proceden de cuatro fuentes: `genizah_ktiv_v3` (60.001 filas, 3.700 páginas de 1.588 manuscritos, 2,2 millones de letras), `synthetic_hebrew_v3`, `genizah_clean_v2` y `talmud_finetune_v2`, complementados con las transcripciones del proyecto KTIV de la Biblioteca Nacional de Israel y ediciones publicadas del Princeton Geniza Project. La innovación de esta versión fue la incorporación de seis familias de tareas de grounding directo (locate_word, read_box_word, line_index, line_of_phrase, grounded_detect y grounded_crop), que elevan el grounding al 20 % de la mezcla en diez familias, con el dataset servido en streaming por split de tarea. Precisamente ese streaming, combinado con el despachador por defecto de Accelerate, provocó el corte de los tensores de imagen y el fallo descrito. La corrección posterior (`dispatch_batches: False` más una comprobación de formas y de loss sobre el dataloader preparado antes del step 1) se incorporó a todos los notebooks posteriores.

## Capacidades

- Transcripción de texto manuscrito hebreo (HTR) y OCR sobre imágenes de documentos históricos, con soporte para hebreo cuadrado y cursivo.
- Lectura de judeoárabe en grafía hebrea y de arameo talmúdico.
- Grounding visual: localización de palabras, lectura de regiones delimitadas por cajas, indexación de líneas y detección de regiones con caja antes que texto.
- Manejo de documentos de dos columnas (33 de las 140 páginas del benchmark religioso son a dos columnas).
- Conversación multimodal imagen-texto en formato image-text-to-text.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (razonamiento, código, matemáticas, tool calling), aunque el fine-tune está orientado a transcripción y no se documentan evaluaciones de esas capacidades en esta versión.
- En esta versión concreta, las capacidades visuales no son fiables: el modelo se entrenó sin imágenes y la propia model card lo desaconseja.

## Casos de uso

- Digitalización de archivos de la Guenizá de El Cairo: el modelo está entrenado sobre transcripciones KTIV y ediciones del Princeton Geniza Project, por lo que se usaría para convertir imágenes de fragmentos en texto alineado con la edición de referencia; en producción debe emplearse v21b, no v21.
- Investigación en historia judía medieval: transcripción asistida de documentos judeoárabes (82 de los 131 fragmentos del benchmark PGP) para su posterior indexación y búsqueda en corpus.
- Análisis de manuscritos talmúdicos: lectura de páginas religiosas con estructura de dos columnas, donde la evaluación se hace sobre 140 páginas reservadas de KTIV.
- Grounding y anotación de regiones: localización de palabras y líneas sobre la imagen para generar cajas delimitadoras que alimenten visores de documentos o pipelines de anotación.
- Generación de datos sintéticos de entrenamiento: el pipeline incluye `synthetic_hebrew_v3`, útil como referencia para construir renders de texto hebreo con fines de aumento de datos.
- Estudio de fallos en entrenamiento multimodal: el repositorio documenta el postmortem del truncamiento de batches y sirve como caso de estudio reproducible para ingenieros que trabajan con Accelerate y datasets en streaming.
- Construcción de un motor de búsqueda sobre corpus históricos: combinado con cairogenizah.ai, la transcripción permite búsqueda de texto completo sobre manuscritos previamente no indexados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para esta versión. La model card indica explícitamente que no hay resultados de benchmark y que el step 700 (`636da9c1ad881a17389ca9ec901963f5e06101cf`) existe solo para el postmortem. Los datos comparativos de la serie, medidos como CER mediano sobre salidas sustantivas, son los siguientes:

| Version | CER religioso | CER PGP | Estado |
|---|---:|---:|---|
| v19a | 0,216 | 0,196 | Antiguo flagship, superado |
| v19b | 0,234 | 0,186 | Control, no adoptado |
| v19c | 0,225 | 0,189 | No adoptado |
| v20a | 0,184 | 0,183 | Superado |
| v21 | No disponible | No disponible | Descarte: entrenado sin imágenes |
| v21b | 0,165 | 0,177 | Flagship / modelo de referencia |
| v22a | 0,186 | 0,164 | Piloto: mejor en documental, regresión en religioso |
| Kraken (mejor configuración) | 0,30 | 0,25 | Baseline clásico |
| Qwen3-VL-8B sin fine-tune | No disponible | Transcripción sustantiva en 2 % de páginas (F1 0,01) | Baseline |

## Requisitos de hardware

- El adaptador pesa 2,2 GB, pero requiere cargar el modelo base Qwen3-VL-8B-Instruct para la inferencia.
- VRAM estimada: en bfloat16, el modelo base de 8B necesita aproximadamente 16 GB solo para pesos, más el coste de activaciones y del presupuesto de imagen de 6,5 a 7 MP, lo que en la práctica exige GPUs de 24 GB o más; con cuantización de 8 bits (MLX) se reduce a unos 8-9 GB de pesos.
- GPU recomendadas: A100 (usadas en el entrenamiento), H100 para mayor throughput; en consumer, RTX 4090 (24 GB) es la opción realista en bfloat16, y RTX 3090 (24 GB) con cuantización.
- Cabe en GPU consumer de 24 GB con cuantización; en GPUs de 16 GB solo con cuantizaciones agresivas y reduciendo el presupuesto de imagen.
- Opciones de despliegue: transformers con PEFT (receta documentada en la model card), conversión a 8 bits con MLX para Apple Silicon; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER religioso / PGP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B Hebrew v21 (esta ficha) | 8B (base) + LoRA r16 | No disponible | No disponible / No disponible | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B Hebrew v21b | 8B (base) + LoRA r16 | No disponible | 0,165 / 0,177 | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B Hebrew v22a | 8B (base) + LoRA r16 | No disponible | 0,186 / 0,164 | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | No disponible | Sin transcripción sustantiva en el 98 % de páginas PGP | Apache 2.0 | Hugging Face |
| Kraken (OCR clásico) | No aplica | No aplica | 0,30 / 0,25 | No disponible | Open source |

## Limitaciones y advertencias

- Versión descartada: la model card indica explícitamente que es scrap, que no debe usarse y que no debe reanudarse el entrenamiento desde ella. La versión de referencia es v21b step 1200.
- Entrenada sin imágenes por un fallo de despachador de batches: el tensor `pixel_values` se truncó de [25728, 1536] a [1, 1536], de modo que las capacidades visuales no son fiables.
- Loss de evaluación en aumento (de 0,673 a 0,764) respecto al warm start, señal de sobreajuste o de degradación respecto a v20a.
- Riesgo de alucinación en transcripciones: los propios benchmarks de la serie miden CER, lo que implica errores de carácter incluso en las mejores versiones; en esta versión no hay medición.
- Sesgos y cobertura limitada: el entrenamiento se centra en manuscritos hebreos, arameos y judeoárabes de colecciones concretas (KTIV, PGP), por lo que la generalización a otras tradiciones caligráficas no está evaluada.
- Dependencia del modelo base: hereda las limitaciones y sesgos de Qwen3-VL-8B-Instruct, no documentadas en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de ediciones y colecciones de terceros cuya licencia debe verificarse por separado.
- No hay datos publicados de latencia, throughput ni longitud de contexto para esta versión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Versión de referencia v21b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21b-ckpt
- Versión v22a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v22a-ckpt
- Versión v20a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20a-ckpt
- Versión v19a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19a-ckpt
- Repositorio de código y harness de evaluación: https://github.com/AIStream-Peelout/historical-document-analysis
- Artículo con el análisis formal del proyecto: https://medium.com/deep-data-science/transcribing-the-cairo-genizah-with-multi-modal-ai-ad4cd9cbe980
- Buscador del corpus transcrito: https://cairogenizah.ai
- Dataset genizah_ktiv_v3: https://huggingface.co/datasets/isaacmg/genizah_ktiv_v3
- Dataset synthetic_hebrew_v3: https://huggingface.co/datasets/isaacmg/synthetic_hebrew_v3
- Dataset genizah_clean_v2: https://huggingface.co/datasets/isaacmg/genizah_clean_v2
- Dataset talmud_finetune_v2: https://huggingface.co/datasets/isaacmg/talmud_finetune_v2
