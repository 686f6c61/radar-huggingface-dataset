# cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed43

## Resumen

`exp42-crnn-hhdaugft-aug-f0k12p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco de un experimento denominado "exp42" o "Pinkas pilot". No es un modelo de lenguaje generativo: su función es transcribir líneas de texto manuscrito en imágenes, en concreto líneas del corpus histórico Pinkas.

El modelo se obtiene por ajuste fino (*finetune*) a partir del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42`, con semilla 43, sobre 428 líneas reales de 12 páginas de adaptación del corpus Pinkas. Incorpora aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py` (rotación A1, pliegue 0). Cuenta con 5.329.926 parámetros y se distribuye en formato `safetensors` bajo licencia MIT.

Su relevancia es acotada pero concreta: sirve como punto de partida reproducible para transcripción de manuscritos históricos con recursos limitados, y publica métricas de desarrollo (CER 0,1076 y WER 0,3562 sobre 108 líneas de 3 páginas) junto con predicciones y registro de entrenamiento, lo que facilita la reproducción y la comparación con otros experimentos de la misma serie.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es manuscrito histórico del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: capas convolucionales para extraer características visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia y una cabeza de clasificación entrenada con pérdida CTC, que permite alinear secuencia de imagen y transcripción sin segmentación explícita a nivel de carácter.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y aplica ajuste fino con semilla 43 sobre 428 líneas reales procedentes de 12 páginas de adaptación del corpus Pinkas. Se activa aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con rotación A1 en el pliegue 0. Las páginas retenidas como conjunto de evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documentan en la información disponible el número de tokens, la composición completa del dataset ni el uso de RLHF o DPO (no aplicables a un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de líneas, mediante decodificación CTC.
- Transcripción de líneas del corpus histórico Pinkas (documentos manuscritos).
- Evaluación con métricas estándar de OCR: tasa de error de caracteres (CER) y tasa de error de palabras (WER).
- Decodificación voraz (*greedy*) documentada en la evaluación de desarrollo.
- Aumento de datos de entrenamiento (rotación) integrado en el pipeline de entrenamiento.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.
- No dispone de modo de razonamiento (*thinking*), visión general ni audio.

## Casos de uso

- Transcripción de manuscritos históricos: el modelo convierte imágenes de líneas de texto del corpus Pinkas en cadenas de caracteres, lo que permite digitalizar documentos históricos sin transcripción manual línea a línea.
- Investigación en OCR histórico: al publicar CER y WER sobre un conjunto de desarrollo fijo (108 líneas de 3 páginas), sirve como línea base reproducible para comparar variantes de aumento de datos o de arquitectura.
- Evaluación de técnicas de aumento de datos: el experimento compara una configuración con rotación A1 y pliegue 0 frente a su checkpoint de partida, por lo que es útil para medir el efecto del aumento en datos escasos (428 líneas).
- Pipelines de digitalización con recursos limitados: con 5,3 millones de parámetros, el modelo puede ejecutarse en CPU o en GPU de gama baja para procesar lotes de líneas en proyectos de archivo con presupuesto reducido.
- Extracción de texto para búsqueda y anotación: las transcripciones generadas pueden indexarse para búsqueda en colecciones documentales o servir como preanotación para revisión humana.
- Reproducción de experimentos: la inclusión de `results.json`, `dev_predictions.tsv` y el registro de entrenamiento permite auditar el comportamiento del modelo y replicar el ajuste fino con la semilla 43.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz) | CER | 0,1076 |
| Desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz) | WER | 0,3562 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros en `safetensors` (precisión no documentada), la huella es del orden de decenas de megabytes, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de PyTorch es suficiente, e incluso CPU es viable para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.), dado el tamaño reducido.
- Opciones de despliegue: no documentadas en la información disponible; al ser un modelo PyTorch en `safetensors`, el despliegue habitual sería mediante PyTorch o un runtime de inferencia compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma serie ni referencias externas con métricas equiparables. El único punto de comparación documentado es el checkpoint de partida `cyttic/optionb-crnn-hhdonly-aug-s42`, del que este modelo es un ajuste fino, pero no se ofrecen sus métricas en la información disponible.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 428 líneas de 12 páginas del corpus Pinkas; no hay evidencia de generalización a otros manuscritos, idiomas o estilos de escritura.
- Riesgo de sobreajuste: el conjunto de entrenamiento es pequeño y el ajuste fino parte de un checkpoint previo; las métricas de desarrollo (CER 0,1076, WER 0,3562) no garantizan el mismo rendimiento en páginas no vistas fuera de la partición documentada.
- Idiomas no documentados: la model card no declara idiomas soportados, por lo que no debe asumirse cobertura multilingüe.
- Licencia MIT: permisiva para uso comercial, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), por lo que el uso de datos derivados debe respetar la atribución de esa licencia.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni cuantizadas documentadas, lo que limita el despliegue en entornos sin PyTorch.
- Sin pipeline declarado en el Hub: el campo `pipeline` no está disponible, por lo que la integración requiere cargar el modelo manualmente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed43
- Checkpoint de partida: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — referencia citada en la model card; no se proporciona URL directa en la información disponible.
