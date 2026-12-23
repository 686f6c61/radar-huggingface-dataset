# abdulquayummahi/csc4233-g05-sentnob

## Resumen
`abdulquayummahi/csc4233-g05-sentnob` es un modelo de clasificación de sentimiento en bengala (bn) obtenido mediante ajuste fino de BanglaBERT sobre el corpus SentNoB (Islam et al., 2021). Clasifica comentarios ruidosos de redes sociales en tres etiquetas: neutral (0), positivo (1) y negativo (2). Lo desarrolla el autor `abdulquayummahi` como proyecto de estudiante de la asignatura CSC 4233 de procesamiento de lenguaje natural.

El modelo parte del checkpoint `csebuetnlp/banglabert`, un transformer de tipo codificador con 110.619.651 parámetros. El repositorio pesa 0,4 GB y se distribuye en formato safetensors para la librería `transformers`, con pipeline `text-classification`. Su relevancia es limitada y académica: no es un modelo de propósito general, sino un artefacto reproducible de una asignatura que ilustra el ajuste fino sobre datos sociales ruidosos en un idioma de bajos recursos.

No hay información sobre licencia ni sobre benchmarking frente a otros sistemas de análisis de sentimiento en bengala. El autor reporta Macro-F1 de 0,746 en validación y 0,725 en test, lo que sitúa el modelo por encima de una línea base TF-IDF + SVM (0,682 en el mismo conjunto de test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (base BanglaBERT, tipo ELECTRA) |
| Parametros totales | 110.619.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima usada en entrenamiento: 96 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bengala (bn) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de BanglaBERT, codificador transformer basado en ELECTRA según las etiquetas del repositorio, con 110,6 millones de parámetros. Se ajustó para clasificación de secuencias en tres clases sobre el split de entrenamiento oficial de SentNoB, eliminando etiquetas conflictivas y duplicados exactos: el conjunto pasó de 12.575 a 11.117 comentarios. Los splits de validación (1.567 comentarios) y test (1.586 comentarios) no se modificaron.

La configuración de entrenamiento es AdamW con tasa de aprendizaje 3e-5, 10 % de warm-up, tamaño de lote 32, 3 épocas, weight decay 0,01, longitud máxima 96 y semilla 42. La función de pérdida fue entropía cruzada ponderada por clase. Solo se reporta una ejecución (semilla 42). El autor recomienda aplicar la normalización oficial con `normalizer` de `csebuetnlp` antes de la inferencia.

## Capacidades
- Clasificación de texto en bengala con tres etiquetas: neutral (0), positivo (1) y negativo (2).
- Diseñado para entrada ruidosa de redes sociales (comentarios informales).
- Inferencia directa con el pipeline `text-classification` de `transformers`.
- Uso del normalizador oficial de `csebuetnlp` para preprocesar texto bengalí.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Un solo idioma: bengala (bn).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso
- Análisis de sentimiento en comentarios de redes sociales en bengala: el modelo clasifica mensajes ruidosos en neutral/positivo/negativo, apropiado porque fue entrenado específicamente sobre el corpus SentNoB de este dominio.
- Monitorización de reputación de marca en bengala: procesar comentarios públicos y agregar proporciones de sentimiento por periodos, usando la salida de tres clases como señal de tendencia.
- Investigación académica en PLN para bengalí: servir como referencia reproducible (semilla y configuración documentadas) en experimentos sobre modelos de bajos recursos.
- Detección de foco de quejas en atención al cliente: prefiltrar tickets o mensajes de clientes en bengala para priorizar los negativos antes del escalado humano.
- Anotación asistida y control de calidad de datasets: usar el modelo para preetiquetar comentarios y que revisores humanos corrijan, aprovechando el formato `transformers` y la compatibilidad con endpoints.
- Docencia y demostración práctica: ejemplo de ajuste fino de BanglaBERT sobre un corpus etiquetado con métricas de validación y test claramente registradas.
- Análisis de opinión en encuestas abiertas en bengala: clasificar respuestas textuales libre ante preguntas sobre productos o servicios, siempre con la salvedad de que el modelo fue entrenado para texto de redes sociales.

## Benchmarks y rendimiento

| Split | Comentarios | Macro-F1 |
|---|---|---|
| Validación | 1.567 | 0,746 |
| Test | 1.586 | 0,725 |
| Línea base TF-IDF + SVM lineal (test) | 1.586 | 0,682 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica además que el recall de la clase neutral en validación es 0,57.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,45 GB para los pesos, más el overhead de memoria y activaciones; el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre para inferencia en fp32; también funciona en CPU con latencias bajas para este tamaño.
- Cabe en GPUs de consumo: sí (GTX/TX/RTX con 2 GB o más); también en entornos sin GPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline), Infraestructura de Inference Endpoints de Hugging Face (etiqueta `endpoints_compatible`), exportación a ONNX u otros formatos compatibles con `transformers`; no se ha documentado soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modelo es pequeño (110M parámetros) y la longitud máxima usada en entrenamiento es de 96 tokens, lo que sugiere inferencia rápida, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abdulquayummahi/csc4233-g05-sentnob` | 110,6 M | no disponible (entrenado con 96 tokens máx.) | Clasificación de sentimiento, bn | no disponible | Hugging Face |
| `csebuetnlp/banglabert` (modelo base) | 110,6 M (según checkpoint utilizado como base) | no disponible | Codificador de lenguaje, bn | no disponible | Hugging Face |
| Línea base TF-IDF + SVM (del propio autor) | no aplica | no aplica | Sentimiento, bn (SentNoB) | no disponible | Reportada en la model card |

No disponible para otros modelos comparables de clasificación de sentimiento en bengala con datos publicados en la información disponible.

## Limitaciones y advertencias
- Fuga de datos: aproximadamente el 23 % de los comentarios del test oficial también aparecen en el conjunto de entrenamiento, por lo que las métricas pueden ser optimistas frente a comentarios nuevos.
- La clase neutral es la más difícil: recall de 0,57 en validación.
- No se evaluó bengalí romanizado ni código mezclado (code-mixed), habituales en redes sociales, por lo que su rendimiento en esos registros es desconocido.
- Entrenado con una única ejecución (semilla 42): no se reporta media ni desviación de múltiples semillas.
- Licencia no disponible: el autor remite a los términos de BanglaBERT y de SentNoB antes de reutilizar el modelo; no hay una licencia propia declarada, lo que impide confirmar usos comerciales.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de clasificación y sesgos heredados de los datos de entrenamiento de SentNoB y de BanglaBERT.
- Proyecto académico de una asignatura con 0 descargas y 0 likes: sin mantenimiento ni soporte garantizados.
- Longitud máxima de entrenamiento de 96 tokens: entradas más largas requerirán truncamiento y pueden degradar la precisión.
- Requiere preprocesamiento con `normalizer` de `csebuetnlp`; obviarlo puede alterar los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abdulquayummahi/csc4233-g05-sentnob
- Modelo base BanglaBERT: https://huggingface.co/csebuetnlp/banglabert
- Librería `normalizer`: https://github.com/csebuetnlp/normalizer (incluida en la model card como `git+https://github.com/csebuetnlp/normalizer`)
- Corpus SentNoB (Islam et al., 2021): referencia citada en la model card sin enlace directo proporcionado.
