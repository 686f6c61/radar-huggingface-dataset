# cyttic/exp42-crnn-p0augft-aug-f1k12p-seed43

## Resumen

`exp42-crnn-p0augft-aug-f1k12p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HWR) del tipo CRNN con decodificación CTC, desarrollado por el usuario `cyttic` como parte del proyecto experimental "Pinkas pilot" (exp42). Resuelve el problema concreto de transcribir líneas de manuscrito hebreo del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), un corpus de registros manuscritos históricos.

El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 43, entrenado sobre 374 líneas reales repartidas en 12 páginas adaptadas, con aumento de datos activado en tiempo de entrenamiento. Su interés es acotado: es una pieza de una línea de experimentación interna orientada a mejorar la transcripción de manuscritos históricos, no un modelo de propósito general.

Con 5.329.926 parámetros en los pesos y un repositorio de tamaño prácticamente nulo, está pensado para inferencia ligera en CPU o GPU de gama baja. No se ha publicado información sobre arquitectura detallada, idiomas, benchmarks comparativos ni pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de líneas, no de ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el corpus de entrenamiento es hebreo manuscrito, *Pinkas Dataset*) |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un CRNN con decodificación CTC (Connectionist Temporal Classification), es decir, una pila convolucional que extrae características de la imagen de la línea manuscrita seguida de una parte recurrente que modela la secuencia y una cabeza CTC que produce la transcripción sin necesidad de alineamiento carácter a carácter. La descripción del autor solo indica "crnn CTC reader", sin aportar número de capas, dimensiones ocultas ni detalles del bloque recurrente (LSTM/GRU son las opciones habituales en este tipo, pero no se confirma).

El entrenamiento parte del modelo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se ajusta con semilla 43 sobre 374 líneas reales de 12 páginas adaptadas del corpus Pinkas, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, variante A1, plegado de rotación 1). Las páginas retenidas para validación son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se menciona uso de RLHF, DPO ni otra fase de alineación.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante transcripción CTC.
- Salida de secuencia sin segmentación previa en caracteres, gracias a la decodificación CTC.
- Aumento de datos de rotación integrado en el protocolo de entrenamiento (no en la inferencia).
- Capacidad multilingüe: no disponible; el único dominio documentado es hebreo manuscrito del corpus Pinkas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de pensamiento, visión general, audio): no disponibles; la única modalidad documentada es imagen de línea manuscrita.

## Casos de uso

- Digitalización de libros de registro manuscritos: el modelo transcribe líneas de páginas escaneadas del corpus Pinkas, útil para proyectos de humanidades digitales que necesiten indexar estos materiales sin tecleado manual.
- Preprocesado para búsqueda textual sobre archivos históricos: al convertir imágenes de líneas en cadenas de texto, se pueden construir índices consultables de registros manuscritos.
- Evaluación de técnicas de aumento de datos: el modelo concreto corresponde a una configuración (rotación, plegado A1) y puede emplearse como referencia en experimentos controlados de OCR sobre el mismo conjunto.
- Prototipado de pipelines de OCR especializados en escritura hebraica: la arquitectura CRNN-CTC es ligera y fácilmente encajable en flujos de segmentación de páginas y líneas.
- Investigación académica sobre reconocimiento de escritura histórica: el repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que facilita la reproducibilidad de estudios comparativos.
- Despliegue en entornos con recursos limitados: con poco más de 5 millones de parámetros, puede ejecutarse en CPU o en GPU de consumo para procesar lotes pequeños de imágenes.
- Verificación de páginas concretas de este repositorio: su rendimiento en dev (CER 0.1185, WER 0.3964 sobre 108 líneas en 3 páginas) sirve para decidir si es aceptable en una tarea de transcripción asistida.

## Benchmarks y rendimiento

El autor publica métricas de validación sobre 3 páginas de dev (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1185 | 108 líneas, 3 páginas de dev |
| WER | 0.3964 | 108 líneas, 3 páginas de dev |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K ni equivalentes de OCR de referencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros, la huella en precisión float32 es del orden de decenas de MB (el cálculo es aproximado y no está confirmado por el autor).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU de consumo reciente es suficiente.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; no se indican modelos concretos.
- Opciones de despliegue: no disponibles en la documentación; el formato de pesos es safetensors, lo que exige un entorno de ejecución compatible con PyTorch u otro framework que cargue ese formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0augft-aug-f1k12p-seed43` | 5.329.926 | No aplica (reconocimiento de líneas) | CER 0.1185 / WER 0.3964 en dev | CC-BY-NC-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | No disponible | No aplica | No disponible | No disponible | Hugging Face (modelo base del finetune) |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos ni sesgos de corpus.
- Riesgo de alucinación: aplicable en menor medida que en modelos generativos, pero un CRNN-CTC puede producir transcripciones plausibles e incorrectas en escritura ambigua o degradada; el WER de 0.3964 en dev indica una tasa de error de palabra elevada.
- Limitaciones de contexto o idioma: el modelo está entrenado sobre un corpus muy pequeño (374 líneas reales) y un único dominio (hebreo manuscrito del corpus Pinkas); no hay evidencia de generalización a otros manuscritos, periodos o tipografías.
- Restricciones de licencia: CC-BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia; además, los datos de entrenamiento proceden del *Pinkas Dataset* (CC-BY-4.0), por lo que cualquier redistribución debe respetar ambas condiciones.
- Para producción: el modelo tiene 0 descargas y 0 likes, sin documentación de soporte ni mantenimiento; la información de arquitectura e hiperparámetros es mínima, lo que dificulta integrarlo en sistemas con garantías.
- La métrica dev se ha calculado con "contrast-stretched" y decodificación greedy; no hay evaluación en páginas de test ni mediante decodificación más avanzada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f1k12p-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana), Zenodo 2019, CC-BY-4.0: https://zenodo.org/record/3474807 (identificador no verificado en la información proporcionada)
