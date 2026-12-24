# cyttic/hmt-trocrscratchline-geom2-s42

## Resumen

`cyttic/hmt-trocrscratchline-geom2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado por el usuario `cyttic` como parte de un estudio de aumento de datos denominado `htr-metrics-transfer`. Se basa en la arquitectura TrOCR entrenada desde cero (`trocrscratchline`), con una estrategia de *data augmentation* identificada como `geom2` y la semilla 42, y está especializado en hebreo (`he`).

El modelo resuelve el problema de transcripción automática de texto manuscrito en hebreo mediante un enfoque de secuencia a secuencia con decodificación CTC/greedy y sin modelo de lenguaje externo. Cuenta con 22.421.004 parámetros y un repositorio de apenas 0,1 GB en formato safetensors.

Su relevancia actual es limitada pero específica: se trata de un artefacto de investigación reproducible (semilla 42, configuración concreta de aumento) que documenta el efecto de técnicas de aumento geométrico sobre métricas de transferencia en HTR hebreo. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR (vision encoder + decoder transformer, entrenado desde cero) |
| Parámetros totales | 22.421.004 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR, un transformer encoder-decoder orientado a reconocimiento de texto en imagen. La variante `trocrscratchline` indica que el modelo fue entrenado desde cero (*scratch*) en lugar de inicializarse desde un checkpoint preentrenado, lo que suele emplearse en estudios controlados para aislar el efecto de factores concretos como el aumento de datos.

El entrenamiento se realizó sobre el split de train de `cyttic/hhd-optionb-split` excluyendo a los escritores del conjunto de desarrollo (*dev writers*), una práctica habitual para evitar fuga de información entre particiones. La configuración de aumento `geom2` corresponde a transformaciones geométricas sobre las imágenes de entrada, y la semilla 42 fija la reproducibilidad. El modelo emplea decodificación greedy y CTC para el reconocimiento, sin modelo de lenguaje de apoyo. No se dispone de datos sobre el número de tokens ni sobre el uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación greedy con salida de secuencia vía CTC.
- Entrenado específicamente para la tarea HTR (*Handwritten Text Recognition*).
- Sin capacidad de generación de texto libre, razonamiento, matemáticas, código ni visión general.
- Sin soporte de *tool calling* ni de agentes.
- Multilingüe: no, únicamente hebreo (`he`).
- Sin modelo de lenguaje acoplado: las transcripciones no se refinan lingüísticamente.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo puede procesar imágenes de manuscritos escaneados y devolver la transcripción línea a línea, útil para proyectos de preservación con corpus hebreos.
- Investigación sobre data augmentation en HTR: sirve como punto de referencia reproducible (semilla 42, aumento `geom2`) para comparar el impacto de técnicas geométricas frente a otras configuraciones del estudio `htr-metrics-transfer`.
- Análisis de métricas de transferencia de escritor: al haberse entrenado excluyendo a los escritores de dev, permite medir la generalización a estilos de escritura no vistos.
- Evaluación de pipelines CTC sin LM: útil para cuantificar cuánto error introducen las transcripciones sin post-procesado lingüístico en hebreo.
- Benchmarking de reconocimiento de manuscritos: se puede comparar su CER/WER con otros modelos TrOCR sobre el conjunto HHD Option-B.
- Docencia y reproducción experimental: el modelo, pequeño (0,1 GB) y con pesos safetensors, se puede cargar en entornos de laboratorio para estudiar el pipeline completo de OCR/HTR en escritura hebrea.

## Benchmarks y rendimiento

Según la *model card*, evaluado sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje:

| Conjunto | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B (test) | Greedy, sin LM | 0,1399 | 0,5834 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100 MB en fp32 para 22,4 M de parámetros; el modelo completo ocupa unos 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; A100, H100, RTX 4090 o incluso GPU integradas funcionan sin cuello de botella.
- Cabe sobradamente en GPU de consumo, incluidas tarjetas antiguas o incluso CPU.
- Opciones de despliegue: carga directa con `transformers` desde safetensors; conversión a ONNX viable; `vLLM`, `llama.cpp` y `Ollama` no son aplicables (no es un modelo de lenguaje autoregresivo estándar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento HHD Option-B |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchline-geom2-s42` | 22,4 M | no disponible | CC BY-NC-SA 4.0 | he | CER 0,1399 / WER 0,5834 |
| TrOCR base (Microsoft, preentrenado) | ~334 M | 512 tokens | MIT | Inglés principalmente | no disponible para hebreo |
| TrOCR small (Microsoft, preentrenado) | ~62 M | 512 tokens | MIT | Inglés principalmente | no disponible para hebreo |

No hay alternativas directamente comparables en hebreo y HTR publicadas en la información disponible; el contexto y la arquitectura de comparación no están documentados para otros modelos del mismo autor.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir derivados con la misma licencia.
- Entrenado exclusivamente en hebreo; no es utilizable para otros idiomas.
- El WER es muy elevado (0,5834) porque no hay modelo de lenguaje; la calidad de las palabras en contexto es baja pese al CER moderado.
- Riesgo de alucinación de caracteres en escrituras muy alejadas del conjunto de entrenamiento (dev writers excluidos).
- Modelo de investigación con 0 descargas y 0 *likes*: no cuenta con validación comunitaria ni soporte activo del autor.
- No es un modelo de propósito general; no debe usarse para transcripción de texto impreso ni para otros idiomas.
- Artefacto de estudio: sus métricas son específicas de la configuración `geom2`, semilla 42 y dataset `hhd-optionb-split`.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-geom2-s42
- Repositorio del autor en Hugging Face: https://huggingface.co/cyttic
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
