# cyttic/exp42-crnn-p3augft-aug-unlabself-f2k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-unlabself-f2k3p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR de línea) desarrollado por el usuario `cyttic`, especializado en el dataset histórico Pinkas (registros manuscritos en hebreo). Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC que ha sido afinada a partir de un modelo previo de la misma serie (`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44`) sobre 83 líneas reales de tres páginas de adaptación y 121 líneas de otras páginas etiquetadas por el modelo de tres páginas, sin transcripciones reales.

El modelo se enmarca en el proyecto "Pinkas pilot (exp42)", run `both_f2_s44`, e incorpora aumentación de datos en entrenamiento (rotación con pliegue 2 de la configuración A1). Con aproximadamente 5,33 millones de parámetros, es un modelo compacto orientado a transcripción de manuscritos históricos, no a tareas generales de lenguaje. Su relevancia radica en su especialización: obtiene un CER de 0,1429 y un WER de 0,4642 en un conjunto de desarrollo de tres páginas (108 líneas, con contraste realzado y decodificación voraz).

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin idiomas declarados ni pipeline asignado. Su interés es principalmente el de un checkpoint experimental dentro de una campaña de investigación sobre OCR histórico, no el de un modelo listo para producción general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con salida CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre el dataset Pinkas, manuscrito histórico en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificación CTC, típica de los sistemas de reconocimiento de texto en imágenes: una pila convolucional extrae características espaciales de la imagen de línea manuscrita y una capa recurrente modela la secuencia antes de la salida CTC. Con 5.329.926 parámetros totales, el modelo es muy compacto y adecuado para inferencia en CPU o en GPU de consumo.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44` (seed 44) y se afina sobre 83 líneas reales de tres páginas de adaptación junto con 121 líneas de otras páginas cuyas etiquetas fueron generadas por el modelo de tres páginas, sin usar transcripciones. El entrenamiento incluye aumentación de datos implementada en `exp42_pinkas/pinkas_augment.py`, concretamente rotación con "fold 2" de la configuración A1. Las páginas retenidas (held-out) son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imágenes de líneas manuscritas (OCR de línea) mediante decodificación CTC.
- Transcripción de manuscritos históricos pertenecientes al dataset Pinkas.
- Procesamiento de dos o tres páginas de adaptación y páginas adicionales etiquetadas de forma automática por el modelo previo.
- Aumentación de datos en entrenamiento (rotación) para mejorar la robustez frente a variaciones de alineación.
- Capacidad multilingüe: no disponible; no se declaran idiomas en los metadatos.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible; no son capacidades de este tipo de modelo.
- Modo de pensamiento (etiquetas think): no disponible.
- Visión general, audio, generación de texto libre o código: no disponible.

## Casos de uso

- Digitalización de registros históricos del dataset Pinkas: el modelo transcribe líneas manuscritas de páginas escaneadas, lo que permite convertir libros de registro histórico en texto consultable; su especialización en Pinkas lo hace adecuado para lotes de ese corpus concreto.
- Investigación en reconocimiento de escritura manuscrita histórica: con un CER de 0,1429 en el conjunto de desarrollo, sirve como línea base experimental para comparar aumentación de datos, fine-tuning y modelos previos de la serie exp42.
- Etiquetado automático de páginas adicionales: aunque el modelo previo se usó para generar etiquetas de 121 líneas, este checkpoint puede emplearse en ciclos de autoentrenamiento o pseudoetiquetado para ampliar el corpus etiquetado sin transcripciones manuales.
- Validación de pipelines de OCR en entornos con recursos limitados: con 5,33 millones de parámetros, cabe en una GPU de consumo o en CPU para pruebas de extremo a extremo de decodificación CTC sobre líneas de texto.
- Punto de partida para adaptación a nuevas páginas: las páginas retenidas y la configuración de aumentación descrita permiten evaluar la generalización a páginas no vistas y reafinar el modelo con nuevas muestras.
- Evaluación comparativa de checkpoints: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y comparar el rendimiento frente a otros seeds o variantes (como `p3pre`, `p3augft`).

## Benchmarks y rendimiento

Resultados disponibles en la model card (conjunto de desarrollo de 3 páginas, 108 líneas, contraste realzado, decodificación voraz):

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas, 108 lineas) | 0.1429 |
| WER (dev, 3 paginas, 108 lineas) | 0.4642 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5.329.926 parámetros y pesos en safetensors, la inferencia cabe holgadamente en cualquier GPU de consumo; no docker se dispone de medidas reales de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería bastar, incluidas RTX 4090, RTX 3060 o incluso CPU.
- Cabe en consumer GPU: sí, por tamaño de parámetros (5,33 M); no hay datos específicos de consumo de memoria.
- Opciones de despliegue: no se especifican en la model card; el formato safetensors es compatible con frameworks de inferencia estándar de PyTorch, pero no consta configuración para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-unlabself-f2k3p-seed44 | 5.329.926 | no disponible | CER 0.1429 / WER 0.4642 (dev, 108 líneas) | MIT | Hugging Face (0 descargas) |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| Modelo de tres páginas de exp42 (citado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (OCR manuscrito histórico) más allá del modelo base declarado.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado sobre el dataset Pinkas (manuscritos históricos en hebreo) y no se han documentado análisis de sesgo.
- Riesgo de alucinación: la decodificación CTC puede producir transcripciones incorrectas, con un WER de 0,4642 en el conjunto de desarrollo, lo que implica que casi la mitad de las palabras no coinciden exactamente; no es apto para transcripción sin revisión humana.
- Limitación de idioma y dominio: no se declaran idiomas soportados y el modelo está especializado en Pinkas; su rendimiento fuera de ese corpus no está documentado.
- Licencia: MIT, permisiva y compatible con uso comercial, aunque el modelo se distribuye sin garantías.
- Caveat de producción: el modelo se entrenó con etiquetas generadas por otro modelo (121 líneas sin transcripciones reales), lo que puede propagar errores del modelo previo. El conjunto de desarrollo usa contraste realzado y decodificación voraz, por lo que los resultados no reflejan necesariamente condiciones de producción sin preprocesado.
- Metadatos incompletos: 0 descargas, 0 likes, sin pipeline asignado ni idiomas declarados; el repositorio tiene tamaño de 0.0 GB, lo que sugiere pesos y artefactos de pequeño tamaño pero sin garantía de verificación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlabself-f2k3p-seed44
- Modelo base citado: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k-seed44` (no se proporciona URL directa en la información disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible
- Archivos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento; código de aumentación citado como `exp42_pinkas/pinkas_augment.py` (no se proporciona URL directa)
