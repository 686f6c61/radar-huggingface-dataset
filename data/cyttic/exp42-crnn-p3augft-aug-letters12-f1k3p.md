# cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p

## Resumen

`exp42-crnn-p3augft-aug-letters12-f1k3p` es un modelo OCR especializado de tipo CRNN (red neuronal convolucional recurrente) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco del proyecto experimental exp42 («Pinkas pilot»). El modelo se ha obtenido mediante fine-tuning de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` sobre 83 líneas reales del corpus Pinkas, procedente de tres páginas de adaptación, con aumento de datos activado durante el entrenamiento.

Su propósito es el reconocimiento de texto manuscrito hebreo histórico (manuscritos Pinkas), un dominio de nicho con fuerte variabilidad paleográfica donde los OCR genéricos rinden mal. Con 5.329.926 parámetros, es un modelo muy ligero que puede ejecutarse en CPU o en GPU de gama baja.

La relevancia actual reside en que se publica con pesos en safetensors, licencia MIT, métricas de desarrollo explícitas (CER 0,1432 y WER 0,4680 sobre 108 líneas de tres páginas) y artefactos reproducibles (log de entrenamiento, predicciones de dev), lo que facilita la evaluación rápida del pipeline para proyectos de digitalización de patrimonio documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR de líneas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrenado sobre texto manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica: un extractor convolucional procesa la imagen de línea de texto, seguido de capas recurrentes que modelan la secuencia y una salida CTC para alinear caracteres sin segmentación explícita. El checkpoint tiene 5,33 millones de parámetros, coherente con un lector OCR especializado y no con un modelo de lenguaje.

El entrenamiento es un fine-tuning del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k` (run `ceil_f1_s42`, semilla 42) sobre 83 líneas reales de tres páginas de adaptación del corpus Pinkas, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). El aumento incluye plegado por rotación A1. Las páginas de retención (*held-out*) son `pinkas:Page 130_2`, `Page 115_1`, `Page 121_2`, `Page 130_1`, `Page 107_1` y `Page 122_1`. No se indica en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (en un OCR CTC no es habitual).

## Capacidades

- Reconocimiento de texto manuscrito sobre imágenes de línea (OCR de línea completa) en el dominio de manuscritos Pinkas.
- Decodificación CTC codiciosa (*greedy*), según las métricas reportadas en la model card.
- Salida de predicciones por línea (`dev_predictions.tsv` como artefacto reproducible).
- Robustez parcial ante variaciones de contraste (las páginas de dev se evaluaron con contraste estirado).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni vision multimodal en el sentido de un VLM: la entrada es imagen y la salida es transcripción.
- Capacidades multilingües: no disponibles en la información proporcionada; el dominio está centrado en hebreo manuscrito histórico.

## Casos de uso

- Digitalización de archivos históricos: transcripción automática línea a línea de manuscritos Pinkas para acelerar la catalogación archivística, aprovechando la adaptación específica al dominio y su huella mínima (5,3 M de parámetros).
- Preprocesado para motores de búsqueda documental: generar transcripciones iniciales que luego se indexan y se corrigen manualmente, reduciendo el coste de etiquetado.
- Validación de pipelines OCR propios: el repo incluye `results.json` y `dev_predictions.tsv`, de modo que un equipo puede reproducir CER/WER de referencia antes de integrar el modelo.
- Investigación en reconocimiento de escritura histórica: punto de partida con fine-tuning documentado (semilla, páginas de retención, script de aumento) para experimentos sobre paleografía hebrea.
- Despliegue en entornos con recursos limitados: al pesar pocos millones de parámetros, es viable inferencia en CPU o en GPU de gama baja dentro de servidores de digitalización on-premise.
- Evaluación rápida de estrategias de aumento de datos: el nombre del run (`aug-letters12`, `aug-pinkasglyph`) permite comparar este checkpoint con los predecesores del proyecto exp42 para medir el impacto de cada técnica.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1432 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,4680 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un modelo OCR de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros el peso en fp32 ronda los 21 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier RTX (incluso de gama baja) o una A100/H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: sí, en cualquier modelo actual y también en hardware integrado con aceleración básica.
- Opciones de despliegue: inferencia con PyTorch a partir de `model.safetensors`; no se documentan exportaciones a GGUF, ONNX, vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. Dados los 5,3 M de parámetros, la latencia por línea debería ser del orden de milisegundos en GPU, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

No hay modelos comparables publicados en la información disponible. Los checkpoints predecesores del mismo proyecto (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k`) sirven como referencia de ablación, pero no se dispone de sus métricas ni de especificaciones detalladas en la información proporcionada.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-letters12-f1k3p | 5,33 M | no aplica (OCR de línea) | 0,1432 | MIT | Hugging Face |
| Modelos OCR genéricos (p. ej. Tesseract, TrOCR) | no disponible en esta ficha | no disponible | no disponible | variable | no disponible |
| Predecesores exp42 | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Alcance muy restringido: entrenado con solo 83 líneas reales de tres páginas y evaluado sobre tres páginas de dev; el riesgo de sobreajuste al dominio Pinkas y de baja generalización a otros manuscritos es alto.
- CER dev de 0,1432 y WER de 0,4680: la tasa de error por palabra es elevada, por lo que la salida requiere revisión humana en flujos de producción.
- No se han documentado sesgos específicos, pero un modelo entrenado con tan pocas muestras puede reflejar sesgos de las páginas de adaptación (estilo de escriba, estado del papel, iluminación de la digitalización).
- Riesgo de alucinación inherente a la decodificación CTC: el modelo puede producir secuencias plausibles pero incorrectas en líneas con ruido, manchas o escritura degradada.
- Limitaciones de idioma: no hay confirmación explícita de cobertura multilingüe; el uso fuera del dominio hebreo histórico Pinkas no está validado.
- Licencia MIT: permisiva para uso comercial, pero los datos fuente (Pinkas Dataset, Zenodo 2019) tienen licencia CC-BY-4.0, por lo que conviene verificar las obligaciones de atribución al redistribuir derivados entrenados con esos datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de repo de 0,0 GB en los metadatos, lo que sugiere un checkpoint recién publicado y sin validación comunitaria.
- No se documenta pipeline de inferencia en el Hub (`pipeline: no disponible`); el integrador debe implementar el preprocesado de imagen (escala, contraste) compatible con el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f1k3p
- Predecesor (checkpoint base del fine-tuning): https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f1k12p-llmgen-50k
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL directa no disponible en la información proporcionada.
