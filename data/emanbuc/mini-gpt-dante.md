# emanbuc/mini-gpt-dante

## Resumen

mini-gpt-dante es un modelo de lenguaje de la familia GPT, a nivel de caracteres, entrenado sobre el texto de la *Divina Commedia* por el autor emanbuc. Se distribuye en dos configuraciones de la misma arquitectura decoder-only: una reducida de aproximadamente 10,8 millones de parámetros y una completa de aproximadamente 71 millones, ambas con una ventana de contexto de 256 caracteres y un vocabulario de 83 caracteres.

Su finalidad es exclusivamente didáctica: forma parte del curso "Capire i Transformer: come un'IA impara a scrivere, da Shakespeare a Dante" y sirve para mostrar cómo un transformer aprende la estructura formal de una lengua a partir de ejemplos. No está pensado para generar texto útil ni para tareas de producción.

El repositorio incluye tres archivos de pesos: dos con los pesos del mejor punto de validación (reducida y completa con parada temprana) y un tercero con los pesos finales de la versión completa sin parada temprana, incluido deliberadamente como ejemplo de sobreajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), a nivel de caracteres |
| Parametros totales | Aproximadamente 10,8 millones (reducida) / aproximadamente 71 millones (completa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | Italiano (texto de la *Divina Commedia*) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint con pesos, configuración, vocabulario e historial de entrenamiento) |

Especificaciones adicionales de las dos configuraciones:

| Parametro | Reducida | Completa |
|---|---|---|
| Dimensión de embedding | 384 | 768 |
| Cabezas de atención | 6 | 12 |
| Bloques | 6 | 10 |
| Dropout | 0,2 | 0,1 |
| Tamaño de archivo | Aproximadamente 44 MB | Aproximadamente 285 MB |
| Vocabulario | 83 caracteres | 83 caracteres |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de tipo GPT, con tokenización a nivel de carácter (83 símbolos). El modelo reducido tiene 6 bloques, dimensión de embedding 384 y 6 cabezas de atención; el completo tiene 10 bloques, dimensión 768 y 12 cabezas. El código de definición del modelo está en `codice/mini_gpt.py` del repositorio del curso.

Datos de entrenamiento: la *Divina Commedia* en la edición del Proyecto Gutenberg (ebook n. 1012, dominio público), aproximadamente 560.000 caracteres sin cabecera ni licencia de Gutenberg, divididos en 90 % entrenamiento y 10 % validación. El entrenamiento se realizó en Google Colab con GPU L4, batch de 64 y optimizador AdamW (tasa de aprendizaje 0,001 para la reducida y 0,0004 para la completa). La pérdida es la entropía cruzada media por carácter, medida cada 250 pasos, con valor inicial aproximado de 4,6. No se documenta uso de RLHF ni DPO.

Resultados de entrenamiento:

| Archivo | GPU | Pasos | Duración | Mejor paso | Pérdida de validación mejor | Pérdida de validación final |
|---|---|---|---|---|---|---|
| mini-gpt-dante-ridotta.pt | L4 | 2.000 | 5 min | 1.250 | 1,34 | 1,38 |
| mini-gpt-dante-completa.pt | L4 | 2.000 (parada temprana) | 21 min | 1.000 | 1,42 | 2,11 |
| mini-gpt-dante-completa_overfitting.pt | L4 | 5.000 | 51 min | 1.000 | 1,42 | 3,36 |

## Capacidades

- Generación de texto a nivel de carácter en italiano, imitando la forma métrica y tipográfica de la *Divina Commedia* (tercetos, sangrías, longitud de verso).
- Reproducción de palabras y fórmulas frecuentes del poema.
- Aprendizaje de la estructura formal de una lengua a partir de ejemplos, con fines demostrativos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento ni de capacidades de visión o audio.
- Capacidad multilingüe limitada al italiano del corpus; el vocabulario de 83 caracteres está restringido al conjunto de caracteres presentes en el texto.

## Casos de uso

- Docencia de transformers: el modelo permite mostrar en clase cómo un decoder-only aprende la estructura de un texto carácter a carácter, con la evolución de la pérdida y los textos generados durante el entrenamiento guardados en el propio checkpoint.
- Demostración de sobreajuste: comparar `mini-gpt-dante-completa.pt` con `mini-gpt-dante-completa_overfitting.pt` ilustra cómo un modelo con más parámetros de los necesarios memoriza el corpus de entrenamiento y empeora la pérdida de validación (de 1,42 a 3,36).
- Ejercicios de tokenización a nivel de carácter: el vocabulario de 83 caracteres y el `TokenizerCaratteri` incluido permiten trabajar conceptos de tokenización sin dependencias externas.
- Prácticas de generación con temperatura: el código `genera(...)` permite explorar el efecto de la temperatura y del muestreo sobre textos que reproducen la forma de tercetos.
- Estudio de escalado de parámetros con corpus fijos: las dos configuraciones (10,8 M y 71 M de parámetros) sobre el mismo corpus permiten comparar pérdidas de validación (1,34 frente a 1,42 en el mejor punto).
- Laboratorio introductorio de PyTorch: el checkpoint incluye configuración, vocabulario, historial de pérdida y muestras, lo que facilita ejercicios de carga de pesos y de inspección de un modelo entrenado sin infraestructura compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la pérdida de entropía cruzada por carácter en validación: 1,34 (reducida, mejor punto), 1,42 (completa, mejor punto) y 3,36 (completa sin parada temprana, paso 5.000).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; los archivos pesan aproximadamente 44 MB (reducida) y 285 MB (completa), por lo que caben con holgura en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB de VRAM; el entrenamiento se realizó en GPU NVIDIA L4.
- Cabe en GPU de consumo: sí, en cualquier modelo actual (por ejemplo, RTX 3060, RTX 4090), y también en CPU.
- Opciones de despliegue: carga directa en PyTorch con `torch.load(..., weights_only=False)` y el módulo `mini_gpt.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de seguridad: el checkpoint debe cargarse con `weights_only=False` porque contiene objetos adicionales además de los pesos; el autor recomienda descargarlo únicamente desde el repositorio oficial.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna, el propio repositorio compara sus dos configuraciones:

| Modelo | Parámetros | Contexto | Pérdida de validación (mejor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mini-gpt-dante-ridotta | Aproximadamente 10,8 M | 256 caracteres | 1,34 | Apache 2.0 | Hugging Face |
| mini-gpt-dante-completa | Aproximadamente 71 M | 256 caracteres | 1,42 | Apache 2.0 | Hugging Face |
| mini-gpt-dante-completa_overfitting | Aproximadamente 71 M | 256 caracteres | 1,42 (final 3,36) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Aprende la forma de la *Commedia* (tercetos, sangrías, longitud de verso, palabras y fórmulas frecuentes), no el significado: los versos generados normalmente carecen de sentido.
- No produce rimas: la rima vincula caracteres distantes, fuera del alcance de un modelo tan pequeño entrenado con poco texto.
- Con poco texto tiende a memorizar; la versión completa mucho más que la reducida, y algunos versos pueden estar copiados del original, especialmente con `mini-gpt-dante-completa_overfitting.pt`.
- El autor indica explícitamente que no es adecuado para usos distintos de la didáctica.
- Ventana de contexto de solo 256 caracteres, insuficiente para tareas de generación coherente a largo plazo.
- Vocabulario restringido a 83 caracteres del corpus; no cubre otros alfabetos ni caracteres fuera del texto.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de texto formalmente plausible y semánticamente vacío.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, aunque el propio autor desaconseja cualquier uso fuera de la docencia.
- El checkpoint requiere `weights_only=False` al cargarse, lo que implica un riesgo de seguridad si se descarga de fuentes no oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emanbuc/mini-gpt-dante
- Repositorio del curso: https://github.com/emanbuc/capire-i-transformer
- Código del modelo: https://github.com/emanbuc/capire-i-transformer/blob/main/codice/mini_gpt.py
- Notebook de entrenamiento: https://github.com/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb
- Notebook del modelo preentrenado en Colab: https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L12-modello-pre-addestrato.ipynb
- Texto fuente (*Divina Commedia*, Proyecto Gutenberg, ebook n. 1012): https://www.gutenberg.org/ebooks/1012
