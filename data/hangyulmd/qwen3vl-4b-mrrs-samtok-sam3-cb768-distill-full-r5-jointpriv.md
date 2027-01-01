# hangyulmd/qwen3vl-4b-mrrs-samtok-sam3-cb768-distill-full-r5-jointpriv

## Resumen
`hangyulmd/qwen3vl-4b-mrrs-samtok-sam3-cb768-distill-full-r5-jointpriv` es una adaptación de tipo *fine-tuning* de Qwen3-VL-4B-Instruct (autor: hangyulmd) orientada a segmentación referida de múltiples rondas (*multi-round referring segmentation*, MRRS). Incorpora un esquema de "mask words" generados por un tokenizador de máscaras en dos códigos con códigos de libro de 768 entradas, derivado de SAM3, de modo que la salida textual del modelo codifica máscaras segmentadas por referencias del usuario.

Una particularidad técnica es que un único conjunto de pesos sirve para dos vistas: la vista *student*, con la imagen sin anotaciones, y la vista *teacher*, con las máscaras *ground truth* superpuestas en rojo al 20 % y cajas delimitadoras. La vista *teacher* es privilegiada y solo sirve para análisis. El modelo pesa 4.442.380.288 parámetros (4,44 mil millones) y su repo ocupa 17,0 GB en formato safetensors. Supone un caso relevante de destilación de conocimiento privilegiado aplicada a tareas de visión-lenguaje con salida estructurada (máscaras), donde el modelo base generalista gana capacidad específica de segmentación referida sin perder la interfaz conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal visión-lenguaje), fine-tuning con tokenizador de máscaras SAM3 |
| Parámetros totales | 4.442.380.288 (4,44 B) |
| Parámetros activos | No disponible (no es MoE declarado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información del repo; al ser pesos safetensors, se pueden aplicar esquemas estándar de cuantización (int8, int4) con las herramientas habituales, aunque el autor no lo documenta |
| Idiomas soportados | No disponibles (hereda los del modelo base; el repo no documenta) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tarea | Segmentación referida multi-ronda (MRRS) |
| Tag del pipeline | No disponible |

## Arquitectura y entrenamiento
El modelo mantiene la arquitectura Qwen3-VL (transformer multimodal con visión-lenguaje propio) del checkpoint base Qwen3-VL-4B-Instruct y añade un esquema de salida discreto basado en *mask words*: un tokenizador de máscaras inspirado en SAM3 que codifica cada máscara con dos códigos extraídos de un codebook de 768 entradas (`768 x 2`). Por tanto, la máscara no se predice como mapa de píxeles, sino como secuencia de códigos en el texto generado, lo que exige decodificarla con el tokenizador correspondiente.

El entrenamiento emplea conocimiento privilegiado en dos vistas: vista *student* (imagen cruda) y vista *teacher* (imagen con las máscaras *ground truth* superpuestas al 20 % en rojo más cajas). La pérdida combina entropía cruzada sobre la vista cruda, entropía cruzada sobre la vista con superposición y una divergencia KL entre la salida de la vista superpuesta (stop-gradient) y la vista cruda, restringida a los tokens de respuesta: `loss = CE(raw) + CE(overlay) + KL(sg(overlay) || raw)`. Se entrenó durante 3 épocas sobre el split de entrenamiento de SegLLM MR-RefCOCO/+/g (incluyendo ejemplos *hard*) y MR-LVIS, excluyendo las imágenes de validación de MR-LVIS.

## Capacidades
- Segmentación referida de múltiples rondas (MRRS): a partir de referencias en lenguaje natural y del historial de máscaras, genera sucesivas máscaras codificadas como *mask words*.
- Integración con referencias sobre imagen: acepta imagen y texto, y responde con la máscara en el *codebook* 768x2.
- Doble vista de inferencia: la misma carga de pesos produce salida en modo *student* (crudo, normal) y *teacher* (con superposición), útil para diagnósticos y análisis de errores.
- Razonamiento multimodal conversacional: hereda las capacidades de Qwen3-VL-4B-Instruct (comprensión visual, VQA, funciones de alto nivel del modelo base aunque no desglosadas aquí).
- Soporte multilingüe: no documentado de forma específica en el repo; dependiente del modelo base.
- Compatible con tool calling / function calling: no documentado en el repo; el modelo base Qwen3-VL-4B-Instruct lo soporta, pero la presente adaptación no garantiza esas capacidades intactas.

## Casos de uso
- Análisis interactivo de imágenes en bucle con referencias sucesivas ("ahora el objeto de la izquierda", "el que estaba detrás"), manteniendo máscaras anteriores: la tarea MRRS del modelo está entrenada específicamente con historial de máscaras *ground truth*.
- Comprobación automática de pipelines de segmentación referida: usar la vista *teacher* del modelo para obtener salidas con superposición de referencia y comparar con la vista *student* para cuantificar degradación por la falta de anotaciones, aprovechando que un mismo checkpoint ofrece ambas vistas.
- Investigación en destilación de conocimiento privilegiado: la pérdida KL entre vista cruda y superpuesta permite estudiar el impacto del conocimiento privilegiado en tareas visuales con salida discreta.
- Asistente de anotación en producción: usar las máscaras generadas por el modelo como sugerencias automáticas para bases de datos de segmentación referida, validando en un paso posterior con herramientas SAM3 o similar.
- Aplicaciones de control por lenguaje sobre imagen en escenarios multipaso (robótica, edición interactiva de imagen, selección iterativa de regiones) donde se necesita una máscara estimada a partir de referencia conversacional.
- Generación de datos sintéticos de entrenamiento: muestrear referencias múltiples y obtener máscaras codificadas para construir pares imagen-máscara sin necesidad de anotación humana, siempre con cribado manual por los sesgos del *codebook*.

## Benchmarks y rendimiento
Los resultados que publica el autor son sobre validación de los datasets de MRRS, con gIoU medio sobre las rondas 1-5 con historial de máscaras *ground truth*. La métrica MRRS es la media sobre los 15 splits dataset x round. El autor advierte que, para MR-RefCOCOg, se conservan todas las conversaciones de validación, de modo que esa columna no es directamente comparable con números publicados.

| Vista | MR-RefCOCO | MR-RefCOCO+ | MR-RefCOCOg | MRRS (gIoU) | Round 0 |
|---|---|---|---|---|---|
| Student (imagen cruda) | 84,53 | 82,98 | 80,77 | 82,76 | 78,51 |
| Teacher (superposición) | 85,41 | 84,74 | 82,15 | 84,10 | 81,60 |
| Baseline sin teacher (no incluido en este repo) | 83,54 | 81,74 | 79,52 | 81,60 | 77,13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: en torno a 9–10 GB de pesos (4,44 B × 2 bytes) más el *overhead* de activaciones y del procesador de imagen de Qwen3-VL; presupuesto práctico de 12–16 GB para una inferencia fluida.
- VRAM estimada en cuantización int8: ~4,5–5 GB de pesos + activaciones; en int4: ~2,5–3 GB de pesos + activaciones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para despliegue en producción con batching; RTX 4090 (24 GB) y RTX 4080 (16 GB) para inferencia con holgura en bf16.
- Cabe en GPU de consumo: sí; RTX 3090/4090 (24 GB) en bf16, y GPUs de 8–12 GB aplicando cuantización int8/int4 (siempre que el *runtime* soporte la cuantización multimodal de Qwen3-VL).
- Opciones de despliegue: el autor no documenta un *runtime* concreto; se han de usar las herramientas compatibles con Qwen3-VL safetensors (transformers, vLLM si soporta la versión del modelo), y para GGUF/llama.cpp ha de convertirse y adaptarse el tratamiento de los *mask words*.
- Latencia y throughput: no disponibles en la información del repo; el checkpoint es un fine-tuning del Qwen3-VL-4B, por lo que el coste computacional debería ser similar, sin cifras publicadas por el autor.
- Advertencia de despliegue: para decodificar las máscaras es necesario cargar el tokenizador de máscaras SAM3 (*codebook* 768 x 2) correspondiente; sin él, el modelo devuelve códigos que no son interpretables como imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MRRS gIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hangyulmd/qwen3vl-4b-mrrs-samtok-sam3-cb768-distill-full-r5-jointpriv | 4,44 B | No disponible | 82,76 (student), 84,10 (teacher) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3-VL-4B-Instruct (base) | ~4,4 B | No disponible | No disponible en MRRS (no especializado) | Apache-2.0 | Hugging Face (Qwen) |
| Baseline "plain" del autor (no en este repo) | No disponible | No disponible | 81,60 | No disponible | No disponible |
| SegLLM MR-RefCOCO/+/g splits (referencia de datos) | — | — | — | — | dataset/benchmark público |

Nota: el modelo base Qwen3-VL-4B-Instruct es generalista y no está preparado para salida en *mask words*; la comparativa directa en MRRS solo es posible con los baselines del propio autor, que no están en este repo. Otras alternativas especializadas en segmentación referida (p. ej. enfoques tipo LISA/SegGPT) no se proporcionan en la información disponible.

## Limitaciones y advertencias
- La decodificación de las máscaras requiere el tokenizador de máscaras SAM3 con *codebook* 768 x 2; sin él, la salida no es utilizable como máscara.
- La vista *teacher* es privilegiada: en inferencia real (sin *ground truth*) no se puede invocar en producción; solo es útil para análisis y comparativas.
- Riesgo de alucinación de máscaras cuando la referencia no es localizable o es ambigua, especialmente en imágenes fuera del dominio de COCO/LVIS.
- Validación de MR-RefCOCOg no directamente comparable con números publicados: el autor conserva todas las conversaciones de validación; no usar como comparativa directa frente a publicaciones.
- Licencia Apache-2.0: permite uso comercial con las obligaciones típicas de atribución y aviso; conviene revisar la licencia del modelo base Qwen3-VL-4B y del tokenizador SAM3, ya que pueden imponer condiciones adicionales.
- Idiomas soportados no documentados en el repo; la cobertura multilingüe depende del modelo base y no está garantizada tras el fine-tuning.
- Sin métricas de robustez ni de calibración publicadas; sin información sobre sesgos demográficos ni de género.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la ficha: no hay evidencia de uso en producción ni de validación independiente.
- El entrenamiento utilizó 3 épocas sobre conjuntos específicos (MR-RefCOCO/+/g + MR-LVIS): el comportamiento fuera de esa distribución (dominios médicos, satélite, vídeo, etc.) no está caracterizado.

## Enlaces
- Hugging Face: https://huggingface.co/hangyulmd/qwen3vl-4b-mrrs-samtok-sam3-cb768-distill-full-r5-jointpriv
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
