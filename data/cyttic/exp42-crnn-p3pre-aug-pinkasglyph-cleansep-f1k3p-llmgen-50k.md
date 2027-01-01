# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) histórico basado en una red convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. No es un modelo de lenguaje generativo pese a la etiqueta "llmgen" en el nombre del conjunto sintético de entrenamiento: su propósito es leer líneas de texto manuscrito hebreo procedente del corpus Pinkas.

El modelo se ha entrenado desde cero con semilla 42 sobre un conjunto sintético denominado `cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k`, con aumento de datos activado en tiempo de entrenamiento (rotaciones y transformaciones del módulo `pinkas_augment.py`). Los datos de evaluación provienen de páginas reservadas (*held-out*) del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0).

Su relevancia es acotada: se trata de un experimento de investigación recién publicado (creado y actualizado el 1 de enero de 2027, sin descargas ni likes) orientado a medir el impacto de la aumentación y del preentrenamiento sintético en la lectura de manuscritos hebreos. El checkpoint declara 5.329.926 parámetros y una licencia MIT permisiva, lo que facilita su reutilización experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (unico formato publicado: safetensors) |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (convolutional recurrent neural network) con salida CTC, el esquema clásico para reconocimiento de líneas de texto en imagen: una pila convolucional extrae características visuales de la imagen de la línea y una capa recurrente modela la secuencia antes de la decodificación CTC, que permite alinear la predicción con la transcripción sin segmentación explícita a nivel de carácter.

El entrenamiento parte de inicialización aleatoria (*pretrain from scratch*, sin pesos preexistentes) con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k`, de 50.000 ejemplos según la nomenclatura. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `pinkas_augment.py`. La configuración del *run* es `sep_f1_pre_s42`, con pliegue de rotación A1. Las páginas retenidas para evaluación son pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. Sobre un conjunto de desarrollo de 3 páginas y 108 líneas, con estirado de contraste y decodificación voraz (*greedy*), se reporta CER 0.2403 y WER 0.7418. No se documenta el número exacto de tokens/pasos ni el uso de RLHF, DPO u otras etapas de ajuste.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de línea mediante decodificación CTC.
- Decodificación voraz (*greedy*) de secuencias de caracteres directamente desde la imagen.
- Tolerancia a rotaciones y perturbaciones leves gracias al aumento de datos de entrenamiento.
- Entrenamiento y evaluación exclusivamente sobre el dominio del Pinkas Dataset (libros de registro manuscritos).
- No soporta tool calling ni function calling.
- No incorpora agentes, razonamiento multi-paso ni modo de razonamiento.
- No es un modelo generativo de texto; no dispone de capacidad conversacional.
- No dispone de capacidades de visión general (solo lectura de líneas de texto).
- Capacidad multilingüe: no disponible; la evidencia disponible apunta a hebreo manuscrito exclusivamente.

## Casos de uso

- Transcripción asistida de libros de registro manuscritos hebreos: el modelo convierte imágenes de líneas del Pinkas en secuencias de texto, útil para digitalizar fondos judiciales históricos con revisión humana posterior.
- Investigación en OCR histórico: sirve como línea base reproducible (semilla, particiones y conjunto sintético documentados) para medir el efecto de la aumentación y del preentrenamiento sintético frente a entrenamiento desde cero.
- Generación de datos de entrenamiento ampliados: usar el modelo para preetiquetar líneas y filtrar candidatos antes de revisión manual en nuevos corpus manuscritos.
- Búsqueda sobre archivos históricos: indexar las transcripciones y aplicar búsqueda por palabras clave en corpus hebreos donde no existe OCR funcional.
- Evaluación de robustez a rotaciones: validar el comportamiento bajo el pliegue de rotación A1 y páginas retenidas para estudiar la sensibilidad del modelo a la inclinación del manuscrito.
- Estudio de métricas por línea: el archivo `dev_predictions.tsv` y `results.json` permiten analizar errores de sustitución, inserción y borrado en 108 líneas de desarrollo.
- Prototipado académico con licencia permisiva: la licencia MIT y un único archivo safetensors de 5,3 M de parámetros facilitan su carga en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son las métricas de desarrollo en 3 páginas (108 líneas), con estirado de contraste y decodificación greedy:

| Conjunto | Lineas | CER | WER | Decodificacion |
|---|---|---|---|---|
| Dev (3 paginas) | 108 | 0.2403 | 0.7418 | Greedy, contraste estirado |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni son aplicables a un modelo OCR.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; con 5.329.926 parámetros en safetensors el peso en precisión nativa es de aproximadamente 21 MB en fp32 (unos 10,7 MB en fp16/bf16), de modo que un despliegue de inferencia cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU NVIDIA desde una GTX 16xx o RTX 3050 en adelante resulta suficiente. Para procesamiento por lotes de páginas completas se recomienda una RTX 3060/4060 o superior.
- GPU consumer: sí, cabe en cualquier GPU consumer con al menos 2 GB de VRAM libres; también es viable en CPU.
- Opciones de despliegue: no documentadas. Al publicarse solo el archivo `model.safetensors` y el código de augmentación, la carga requerirá reconstruir la definición de la CRNN en el framework original (no se especifica cuál en la información disponible). No hay conversiones a GGUF ni integración con Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Datos publicados |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k | CRNN + CTC | 5.329.926 | no disponible | MIT | CER 0.2403 / WER 0.7418 en dev (3 paginas) |
| Alternativas en OCR historico hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos OCR multiscript (p. ej. TrOCR, Kraken) | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible |

No se ha encontrado en la información proporcionada ningún modelo comparable con datos verificables para establecer una comparativa numérica.

## Limitaciones y advertencias

- El WER de 0.7418 sobre el conjunto de desarrollo es elevado: el modelo no es apto para transcripción automática sin revisión humana.
- Las métricas proceden de tan solo 3 páginas y 108 líneas, lo que limita la generalización de los resultados.
- El modelo está entrenado sobre un dominio muy restringido (líneas manuscritas del Pinkas Dataset) y no se ha evaluado en otros corpus, escrituras ni lenguas.
- Riesgo de sobreajuste al conjunto sintético `heb-pinkasglyph-cleansep-f1k3p-llmgen-50k`; no se documenta validación cruzada fuera de las páginas retenidas indicadas.
- La model card no describe el framework de entrenamiento ni la firma de entrada esperada, lo que dificulta la reproducción sin inspeccionar el checkpoint.
- No se documentan sesgos, pero al entrenarse con un porcentaje alto de datos sintéticos existe riesgo de heredar las suposiciones de la generación sintética.
- Licencia MIT: permite uso comercial y modificación sin restricciones, aunque el Pinkas Dataset original se distribuye bajo CC-BY-4.0, por lo que la atribución a Rabaev, Kurar Barakat y El-Sana debe mantenerse para los datos derivados.
- El repositorio tiene tamaño 0.0 GB según el Hub y no declara pipeline ni idiomas, lo que sugiere que la carga automática mediante `transformers` no está soportada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f1k3p-llmgen-50k
- Conjunto sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-cleansep-f1k3p-llmgen-50k (referenciado en la model card)
- Pinkas Dataset (Zenodo 2019, CC-BY-4.0, Rabaev, Kurar Barakat y El-Sana): no se proporciona el identificador DOI en la información disponible
- Repositorios de código, paper o demo: no disponibles en la información proporcionada
