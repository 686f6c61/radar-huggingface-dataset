# cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed43

## Resumen

`cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed43` es un modelo de reconocimiento de texto manuscrito (handwritten text recognition, HTR) basado en vision transformer (ViT) con cabecera CTC, desarrollado por el usuario `cyttic` dentro de una línea experimental denominada "Pinkas pilot (exp42)". Se trata de un ajuste fino (fine-tune) del checkpoint `cyttic/optionb-hhdonly-ctc-s42` con semilla 43, entrenado sobre 564 líneas reales procedentes de 18 páginas de adaptación del dataset Pinkas.

El modelo resuelve la transcripción automática de líneas de manuscrito histórico hebreo (el corpus Pinkas recoge registros comunitarios judíos). Su relevancia es acotada pero concreta: es un experimento reproducible y documentado públicamente —incluye `results.json`, predicciones de desarrollo en TSV y el log de entrenamiento— orientado a medir el efecto de la adaptación de dominio con pocas páginas sobre un lector CTC preentrenado.

Con 87.279.756 parámetros y un repositorio de 0,3 GB en formato safetensors, se trata de un modelo de tamaño medio (del orden de un ViT-Base) pensado para investigación en HTR y no para despliegue comercial, dado que su licencia es CC BY-NC-SA 4.0. No se dispone de información sobre longitud de contexto, idiomas declarados en el Hub ni pipeline asignado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con cabecera de decodificación CTC ("vit CTC reader") |
| Parámetros totales | 87.279.756 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a secuencia; no se especifica longitud máxima de secuencia de salida) |
| Tipos de cuantización | No disponible (repositorio solo con safetensors; no se publican versiones GGUF/INT8) |
| Idiomas soportados | No disponible en el Hub; el entrenamiento se realiza sobre manuscrito hebreo del dataset Pinkas |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | Safetensors (`model.safetensors`), junto con `results.json`, `dev_predictions.tsv` y el log de entrenamiento |

## Arquitectura y entrenamiento

El modelo sigue el esquema de un "lector CTC" basado en ViT: la imagen de la línea manuscrita se procesa mediante un vision transformer y la secuencia de tokens resultante se decodifica con Connectionist Temporal Classification, lo que permite alinear imagen y transcripción sin segmentación a nivel de carácter. El sufijo `hhdft` del identificador apunta a una etapa de ajuste fino en la línea experimental del autor, pero no se proporcionan detalles del pipeline exacto (resolución de entrada, política de aumentos, tasa de aprendizaje) más allá de la información de la model card.

El entrenamiento parte del checkpoint `cyttic/optionb-hhdonly-ctc-s42` y se ajusta con la semilla 43 sobre 564 líneas reales extraídas de 18 páginas de adaptación del corpus Pinkas. La evaluación se realiza con decodificación greedy sobre 3 páginas de desarrollo (108 líneas) con contraste estirado, obteniendo CER 0,3667 y WER 0,8681. Los datos proceden de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en una tarea de transcripción supervisada.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) línea a línea mediante decodificación CTC.
- Transcripción de manuscrito histórico en escritura hebrea correspondiente al corpus Pinkas.
- Procesamiento de imágenes de línea con preprocesado de contraste (la evaluación se hizo con "contrast-stretched").
- Adaptación de dominio con conjuntos pequeños de páginas anotadas (18 páginas en este experimento).
- Reproducibilidad experimental: publicación de predicciones de desarrollo y log de entrenamiento.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, tool calling, agentes, visión general, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Digitalización de archivos comunitarios judíos históricos: el modelo transcribe líneas de libros de registro (pinkasim) y puede integrarse en un pipeline de OCR/HTR por lotes para acelerar la catalogación de fondos no digitalizados.
- Investigación en HTR de escritura hebrea: sirve como punto de partida reproducible (semilla y configuración documentadas) para comparar estrategias de adaptación de dominio con pocas páginas etiquetadas.
- Evaluación de técnicas de adaptación con datos escasos: el experimento demuestra el flujo "preentrenamiento + fine-tune con 18 páginas"; es útil como referencia metodológica para proyectos con presupuesto de anotación limitado.
- Anotación asistida (human-in-the-loop): las transcripciones pueden prellenar herramientas de etiquetado para que un paleógrafo corrija, reduciendo el coste de anotación frente a la transcripción manual.
- Búsqueda y recuperación sobre fondos manuscritos: una vez transcritas las líneas, el texto resultante alimenta índices de búsqueda para historiadores y archiveros.
- Docencia y formación en humanidades digitales: el repositorio incluye resultados y predicciones que permiten reproducir el experimento en un curso o taller de HTR.
- Línea base para modelos más grandes: al ser un ViT-Base CTC de ~87 M de parámetros, puede servir como referencia de bajo coste computacional frente a modelos de mayor tamaño en tareas de transcripción.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (character error rate) | 0,3667 |
| WER (word error rate) | 0,8681 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia en el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB solo para pesos (87,3 M de parámetros × 4 bytes), más activaciones; en la práctica cabe en cualquier GPU con 2-4 GB de VRAM.
- En FP16/BF16: pesos de aproximadamente 0,17 GB; holgadamente dentro de GPUs de consumo.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es suficiente; para procesamiento por lotes de muchas páginas, A100/H100 no son necesarias pero aumentan el throughput.
- Cabe en GPU de consumo y también en CPU para inferencia puntual, dado el tamaño reducido del modelo.
- Opciones de despliegue: no se documentan; al publicarse solo safetensors con arquitectura ViT+CTC, el despliegue requeriría cargar los pesos con PyTorch/Transformers o un script propio. No hay versiones GGUF, Ollama ni vLLM publicadas.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed43` | 87,3 M | No disponible | CER 0,3667 / WER 0,8681 (dev, 108 líneas) | CC BY-NC-SA 4.0 | Hugging Face (público) |
| `cyttic/optionb-hhdonly-ctc-s42` (checkpoint base) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (referenciado como origen del fine-tune) |
| Otros modelos HTR de manuscrito hebreo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia; no es apta para productos comerciales sin permiso del autor.
- El error de palabra (WER 0,8681) es muy alto; el modelo produce transcripciones con errores frecuentes y requiere revisión humana en cualquier uso real.
- Evaluación sobre solo 3 páginas de desarrollo (108 líneas): la varianza de las métricas es alta y no hay garantía de generalización a otros manuscritos, escribas o dominios.
- Entrenado con 564 líneas de 18 páginas: conjunto de adaptación muy pequeño, con riesgo de sobreajuste a esas páginas.
- Dependencia de preprocesado específico (contraste estirado): el rendimiento puede degradarse con imágenes sin ese tratamiento.
- No se declaran idiomas en el Hub; el alcance lingüístico real es el del corpus Pinkas (hebreo manuscrito histórico).
- Riesgo de sesgo hacia la escritura, el estilo y la época representados en el corpus de entrenamiento.
- El pipeline no está asignado en el Hub, por lo que la carga mediante `pipeline()` de Transformers puede no funcionar sin configuración personalizada.
- Sin datos de cuantización ni versiones optimizadas: el despliegue en producción requeriría trabajo adicional de empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b4-hhdft-pinkasadapt-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-hhdonly-ctc-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible
- Paper, blog, repositorio o demo adicionales: no disponibles
