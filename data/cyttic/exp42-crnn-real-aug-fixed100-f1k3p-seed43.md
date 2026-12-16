# cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed43

## Resumen

`exp42-crnn-real-aug-fixed100-f1k3p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco de su proyecto "Pinkas pilot" (experimento 42). No es un modelo de lenguaje: se trata de un lector de líneas de texto entrenado específicamente sobre manuscritos históricos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019), un corpus de registros comunitarios judíos en hebreo.

El modelo se ha afinado desde cero ("finetune from scratch") con semilla 43 sobre 83 líneas reales de 3 páginas de adaptación, aplicando aumento de datos en tiempo de entrenamiento (rotación A1, pliegue 1). El entrenamiento siguió un calendario fijo de 100 épocas, sin selección de modelo basada en el conjunto de desarrollo. Con 5.329.926 parámetros totales, es un modelo muy compacto orientado a la transcripción de líneas manuscritas, no a tareas generativas.

Su relevancia es limitada y experimental: las métricas publicadas por el autor sobre las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) son CER 0.4220 y WER 0.9114, lo que indica un rendimiento bajo para producción y lo sitúa como un checkpoint de investigación dentro de una serie de experimentos de OCR histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no seq2seq con ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del dataset Pinkas, presumiblemente hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN típica para reconocimiento de texto en imagen: capas convolucionales que extraen características visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida CTC (Connectionist Temporal Classification) que permite alinear secuencias de caracteres sin segmentación previa. El autor lo describe explícitamente como un "crnn CTC reader".

El entrenamiento parte de cero con semilla 43 sobre 83 líneas reales extraídas de 3 páginas de adaptación del dataset Pinkas. Se aplicó aumento de datos en tiempo de entrenamiento (rotación A1, pliegue 1, según `exp42_pinkas/pinkas_augment.py`), y se fijó un calendario de 100 épocas con el modelo final como resultado, sin selección guiada por el conjunto de desarrollo ("the dev pages chose nothing"). Las páginas retenidas para evaluación fueron pinkas:Page 130_2, 115_1, 121_2, 130_1, 107_1 y 122_1. No se documenta el número de tokens de entrenamiento (no aplica en OCR) ni el uso de RLHF o DPO, que no son relevantes para esta tarea.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en imagen mediante decodificación CTC.
- Transcripción a nivel de carácter y palabra (se reportan CER y WER).
- Entrenado sobre manuscritos históricos del dataset Pinkas; no se documentan capacidades multilingües.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento ("thinking mode"), audio ni otras modalidades.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir líneas de manuscritos del corpus Pinkas, aunque su CER de 0.4220 sobre desarrollo lo hace apto solo como línea base o para experimentación, no para transcripción final sin revisión humana.
- Investigación en OCR histórico: sirve como punto de partida reproducible (semilla 43, calendario fijo de 100 épocas) para comparar estrategias de aumento de datos como la rotación A1.
- Fine-tuning sobre nuevos corpus manuscritos: al ser un CRNN compacto de 5,3 M de parámetros, puede reentrenarse desde cero o adaptarse a otros registros históricos con recursos limitados.
- Evaluación de pipelines CTC: útil para probar decodificación greedy, estirado de contraste y métricas CER/WER en conjuntos pequeños de páginas.
- Prototipado en entornos con poca GPU: su tamaño reducido permite entrenar e inferir en GPU de consumo, lo que facilita iteraciones rápidas en laboratorios.
- Generación de líneas base para comparativas: los ficheros `dev_predictions.tsv` y `results.json` permiten reproducir y contrastar resultados frente a otros experimentos de la serie exp42.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.4220 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.9114 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (por ejemplo, sobre el conjunto de test completo del dataset Pinkas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: no se documentan (no hay pipeline declarado en el Hub); al ser un CRNN CTC con pesos safetensors, requeriría cargar la arquitectura desde el código del autor, no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-fixed100-f1k3p-seed43 | 5.329.926 | no aplica (OCR por lineas) | CER 0.4220 / WER 0.9114 en dev | MIT | Hugging Face (0 descargas) |
| Otros modelos CRNN CTC de OCR historico | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos OCR generales (p. ej. TrOCR, Kraken) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Rendimiento bajo: CER 0.4220 y WER 0.9114 sobre desarrollo indican que más del 40 % de caracteres y más del 90 % de palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Entrenamiento muy limitado: solo 83 líneas reales de 3 páginas de adaptación, lo que favorece el sobreajuste y limita la generalización a otras páginas o manos.
- Evaluación reducida: las métricas provienen de 3 páginas y 108 líneas con contraste estirado y decodificación greedy; no hay resultados sobre el conjunto de test completo.
- Sin selección de modelo: el calendario fijo de 100 épocas sin criterio de desarrollo implica que el checkpoint final puede no ser el óptimo.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus histórico específico (Pinkas), el modelo puede estar sesgado hacia ese estilo de escritura y soporte.
- Idioma: la model card no declara idiomas soportados; el corpus Pinkas es de manuscritos hebreos, pero no se confirma explícitamente.
- Licencia MIT: permite uso comercial, pero la ausencia de código de inferencia y de pipeline declarado dificulta su integración directa.
- Riesgo de alucinación en OCR: la decodificación CTC puede producir inserciones o sustituciones de caracteres en zonas de baja calidad; no hay mecanismo de confianza documentado.
- Repositorio sin uso: 0 descargas y 0 likes en el Hub, sin pipeline declarado; es un artefacto de investigación, no un modelo mantenido.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f1k3p-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
- Repositorio o paper del proyecto exp42: no disponible.
