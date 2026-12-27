# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, Handwritten Text Recognition) desarrollado por el usuario `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas al estilo PyLaia, entrenada desde cero para transcribir líneas de texto manuscrito.

El modelo forma parte de un estudio de curva de aprendizaje (*learning curve*) sobre el conjunto de datos HHD (split Option-B, `cyttic/hhd-optionb-split`) y se ha entrenado con 1000 líneas de texto procedentes de 74 escritores, con un esquema fijo de 70 épocas y aumento de datos activado. Con 5.329.926 parámetros, es un modelo ligero cuyo propósito es evaluar el comportamiento del reconocedor en escenarios de datos limitados.

Aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no dispone de etiquetas de idioma ni *pipeline* declaradas, el modelo es reproducible y sus resultados están documentados (CER 0,1073 y WER 0,4367 sobre 955 líneas de test).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de líneas de texto, secuencia de entrada variable) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CRNN habitual en reconocimiento de escritura manuscrita: una pila de 5 bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguida de una BiLSTM de 3 capas que modela el contexto secuencial y una cabeza de clasificación CTC para alinear las etiquetas sin segmentación a nivel de carácter. La implementación sigue el estilo de PyLaia.

El entrenamiento se realizó desde cero sobre el split Option-B del corpus HHD (`cyttic/hhd-optionb-split`), usando 1000 líneas de texto de 74 escritores seleccionados mediante subconjuntos anidados (`SUBSET_SEED 42`). Se aplicó un esquema fijo de 70 épocas con el modelo final, sin utilizar los escritores de *dev*. Se activó aumento de datos implementado en `exp42_pinkas/pinkas_augment.py`. No se indica uso de RLHF, DPO ni técnicas de ajuste específicas, al no ser aplicables a un modelo de esta familia.

## Capacidades

- Reconocimiento y transcripción de líneas de texto manuscrito (HTR) a texto plano.
- Decodificación CTC en modo *greedy* sobre imágenes de entrada con contraste estirado (*contrast-stretched input*).
- Robusteza a variabilidad de escritura mediante aumento de datos durante el entrenamiento.
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso, visión general (fuera del HTR) ni otras capacidades distintas de la transcripción de manuscritos.
- Capacidades multilingües: no disponible (no hay etiqueta de idioma declarada).
- No dispone de modo de razonamiento ni etiquetas tipo *think*.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo puede transcribir líneas de documentos escaneados de escritores concretos, siendo adecuado por su entrenamiento específico con 74 escritores del corpus HHD.
- Extracción de texto en formularios y registros: permite convertir campos manuscritos en texto estructurado con un modelo de solo 5,3 M de parámetros, apto para procesamiento por lotes.
- *Benchmarking* de curvas de aprendizaje en HTR: los resultados documentados (CER 0,1073, WER 0,4367) sirven como referencia para experimentos con pocos datos.
- Investigación en aumento de datos: el modelo documenta el uso de `pinkas_augment.py`, sirviendo como base para comparar estrategias de *augmentation* en condiciones de datos limitados.
- Despliegue en entornos con restricciones de cómputo: el tamaño reducido permite ejecutar la inferencia en CPU y en GPUs de gama baja.
- Reproducción de experimentos HTR: el repositorio incluye `results.json`, `test_predictions.tsv` y los *logs* de entrenamiento, lo que facilita validar experimentos de la comunidad.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto de evaluación | Modo de decodificación |
|---|---|---|---|
| CER | 0,1073 | Test HHD Option-B (955 líneas) | greedy, entrada con contraste estirado |
| WER | 0,4367 | Test HHD Option-B (955 líneas) | greedy, entrada con contraste estirado |

No se han publicado resultados frente a modelos similares (por ejemplo, otros CRNN de PyLaia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en `float32` para un modelo de 5,3 M de parámetros; con activaciones de entrada de líneas de texto, la huella es mínima.
- GPUs recomendadas: cualquier GPU consumer (GTX 1060 o superior, RTX 3090/4090) es más que suficiente; también GPU de datacenter (A100, H100) si se busca paralelizar lotes grandes.
- Cabe en GPU consumer: sí, sobradamente, incluso en CPU moderna.
- Opciones de despliegue: `safetensors` puede cargarse con `transformers` o PyTorch; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un CRNN validado con CTC).
- Latencia y *throughput*: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | CER (HHD Option-B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s43 | CRNN + BiLSTM3 + CTC | 5,3 M | no aplica (entrada por línea) | 0,1073 (955 líneas) | MIT | Hugging Face |
| Otros modelos HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información adicional sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a 74 escritores del corpus HHD; la generalización a escritores nuevos no está evaluada.
- Riesgo de alucinación: aunque CTC es determinista, el modelo puede producir transcripciones erróneas o inventar caracteres en regiones de baja confianza.
- Limitación de datos: 1000 líneas de entrenamiento implican una cobertura léxica y estilística reducida; es esperable un mayor WER (0,4367) en textos fuera de dominio.
- Idiomas: no disponible; no se documenta soporte multilingüe.
- Restricciones de licencia: licencia MIT; uso comercial permitido sin restricciones significativas, manteniendo el texto de atribución.
- *Caveats* de producción: los resultados reportados emplean entrada con contraste estirado y decodificación *greedy*; otros preprocesados o decodificadores pueden degradar las métricas. El repositorio no incluye un *pipeline* declarado en el Hub ni etiquetas de idioma, lo que puede dificultar su descubrimiento automático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-fixed70-s43
- Corpus HHD Option-B: https://huggingface.co/cyttic/hhd-optionb-split (referenciado en la model card)
