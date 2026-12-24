# cyttic/exp42-crnn-p3augft-aug-pinkasadapt

## Resumen

`cyttic/exp42-crnn-p3augft-aug-pinkasadapt` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR de escritura manuscrita histórica) basado en una arquitectura CRNN (red convolucional recurrente) con decodificación CTC. Lo desarrolla el usuario `cyttic` y forma parte de la serie de experimentos `exp42`, en concreto la ejecución `crnn_p3augft_aug_s42`. El modelo se ha ajustado (fine-tuning) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` con semilla 42 sobre 564 líneas reales del corpus Pinkas de 18 páginas adaptadas.

El problema que resuelve es la transcripción de líneas de manuscritos históricos del corpus Pinkas (documentos de la comunidad judía, según el Zenodo de Rabaev, Kurar Barakat y El-Sana, 2019). Es relevante para proyectos de digitalización de archivos históricos que necesitan un lector CTC entrenado y adaptable a un dominio muy concreto. El modelo tiene 5.329.926 parámetros totales según los metadatos del Hub, y se distribuye en formato safetensors con licencia CC-BY-NC-SA-4.0.

Los datos publicados por el autor reportan, sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy), un CER de 0,0925 y un WER de 0,3210.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen por linea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabeza de decodificación CTC, es decir, un extractor convolucional de características seguido de una componente recurrente que produce la secuencia de caracteres sin segmentación explícita. El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k` (ya especializado en glifos Pinkas) y se ajusta con 564 líneas reales del corpus Pinkas de 18 páginas adaptadas, con semilla 42.

El ajuste incorpora aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. El autor documenta la evaluación sobre 3 páginas de desarrollo (108 líneas) con contraste estirado y decodificación greedy, obteniendo CER 0,0925 y WER 0,3210. No se especifican en la información disponible el número de tokens o imágenes de entrenamiento total ni detalles de la composición completa del dataset.

## Capacidades

- Reconocimiento de texto manuscrito de líneas de manuscritos históricos del corpus Pinkas.
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC greedy.
- Adaptación a dominio específico entrenada sobre 564 líneas reales de 18 páginas.
- Robustez a variaciones mediante aumento de datos en entrenamiento (`pinkas_augment.py`).
- Generación de predicciones por línea, con resultados registrados en `dev_predictions.tsv`.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni razonamiento multi-paso.

## Casos de uso

- Digitalización de archivos históricos: transcribir líneas de manuscritos Pinkas a texto plano para poblar bases de datos de archivo. Es adecuado porque está ajustado específicamente al dominio Pinkas y reporta CER 0,0925 en desarrollo.
- Investigación en paleografía y humanidades digitales: generar transcripciones iniciales revisables por expertos, reduciendo el trabajo manual en corpus de manuscritos judíos históricos.
- Pipelinas OCR locales: integrar el modelo en un flujo de segmentación de línea (detección de líneas + reconocimiento CRNN) para procesar digitalizaciones de bibliotecas.
- Evaluación de técnicas de aumento de datos: el modelo es un artefacto de experimento (`exp42`) útil para comparar con `crnn_p3pre_aug_pinkasglyph_llmgen_50k` y medir la ganancia del ajuste.
- Entrenamiento de lectores de línea reutilizables: servir como punto de partida (fine-tuning) para otras colecciones con el mismo estilo caligráfico.
- Prototipos de transcripción asistida en proyectos de acceso abierto: con 5,3 millones de parámetros, el modelo es ligero y puede desplegarse en equipos modestos para pruebas de concepto, siempre respetando la licencia no comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (dev, 3 páginas, 108 líneas, contraste estirado, greedy):

| Metrica | Valor |
|---|---|
| CER | 0,0925 |
| WER | 0,3210 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,3 millones de parámetros los pesos ocupan apenas decenas de megabytes en precisión completa, por lo que cabe en CPU y GPUs de gama baja.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque el autor no especifica una GPU concreta.
- Opciones de despliegue: no documentadas por el autor; al ser un CRNN con safetensors, requiere cargar los pesos con su librería de entrenamiento (no disponible). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (estas herramientas no son aplicables a un modelo CRNN/CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-pinkasadapt | 5.329.926 | no aplica | CER 0,0925 / WER 0,3210 (dev) | CC-BY-NC-SA-4.0 | Hugging Face |
| exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k (modelo base) | no disponible en la informacion | no aplica | no disponible | no disponible (mismo autor) | Hugging Face (referenciado en la model card) |
| Otros sistemas OCR historico (p. ej. Kraken, Transkribus) | no disponible | no aplica | no disponible | diversa | no disponible |

No se dispone de datos comparativos de rendimiento con modelos de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el dominio Pinkas; su rendimiento fuera de esa colección o de ese estilo caligráfico no está documentado.
- La evaluación se hizo sobre solo 3 páginas (108 líneas) de desarrollo, lo que limita la fiabilidad de las métricas reportadas.
- Los resultados se obtuvieron con contraste estirado y decodificación greedy; otros preprocesados o decodificadores pueden cambiar el rendimiento.
- No se especifican sesgos, idioma exacto de salida ni composición del vocabulario, por lo que no puede garantizarse la corrección lingüística.
- Riesgo de alucinación y errores de transcripción: con WER 0,3210, aproximadamente una cuarta parte de las palabras pueden contener errores, lo que exige revisión humana.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y compartir igual (share-alike), lo que condiciona cualquier uso en productos de pago.
- El repositorio tiene 0 descargas y 0 likes, y el componente de pipeline no está definido: es un artefacto experimental sin integraciones de despliegue documentadas.
- Los datos fuente del dataset Pinkas citados (Rabaev et al., Zenodo 2019) tienen licencia CC-BY-4.0, independiente de la licencia del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-pinkasadapt
- Modelo base referenciado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Conjunto de datos citado: "The Pinkas Dataset", Rabaev, Kurar Barakat, El-Sana, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
- Artículos, blogs, repositorios o demos adicionales: no disponibles.
