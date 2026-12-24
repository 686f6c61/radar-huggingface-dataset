# cyttic/hmt-trocrscratchstem-geom2-s42

## Resumen

`cyttic/hmt-trocrscratchstem-geom2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario `cyttic`, con 24.928.588 parámetros y aproximadamente 0,1 GB de pesos. Forma parte de un estudio de aumentación de datos denominado htr-metrics-transfer, en el que se ha fijado una variante de arquitectura (`trocrscratchstem`), un esquema de aumento (`geom2`) y una semilla (`42`) para medir su transferencia en métricas de reconocimiento.

El modelo resuelve la transcripción a nivel de carácter/ palabra mediante una cabeza CTC (Connectionist Temporal Classification) sobre una arquitectura de tipo TrOCR, y está especializado únicamente en hebreo (`he`). Su relevancia es experimental: publica cifras concretas sobre el conjunto de test HHD Option-B (CER 0,0604 y WER 0,2785 con decodificación greedy y sin modelo de lenguaje), lo que lo convierte en una referencia reproducible para comparar variantes de aumento geométrico en HTR de escritura hebrea.

Su licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. Aunque la model card no describe la longitud de contexto ni los formatos de cuantización, su tamaño reducido (≈25 M de parámetros) lo hace adecuado para inferencia en CPU o GPU consumer, siempre que se respete la cláusula no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tipo TrOCR (encoder-decoder transformer) con cabeza de secuencia CTC |
| Parámetros totales | 24.928.588 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo TrOCR, un transformer encoder-decoder empleado habitualmente para reconocimiento de texto en imágenes, en esta variante con entrenamiento desde cero (el sufijo `scratch` indica que no parte de un preentrenamiento de imagen-texto) y con una cabeza CTC para la alineación entre secuencia de caracteres y secuencia visual. El modelo está orientado a HTR, es decir, no a OCR de texto impreso sino a escritura manual.

El entrenamiento emplea el conjunto `cyttic/hhd-optionb-split`, concretamente su split de entrenamiento excluyendo los escritores (*writers*) reservados para el conjunto de desarrollo. La variante `geom2` corresponde a un esquema de aumento geométrico y la semilla es 42. Según la model card, sobre el test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, se obtiene CER 0,0604 y WER 0,2785. La model card remite al archivo `results.json` para el detalle completo. No se indica el número de tokens de entrenamiento, la composición del corpus, ni si hubo etapas de ajuste con RLHF o DPO (no aplicables en un modelo de reconocimiento de secuencias).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Transcripción alineada con CTC mediante decodificación greedy, sin modelo de lenguaje acoplado.
- Salida a nivel de caracteres (métrica CER) y de palabras (métrica WER).
- Especialización en el dominio del corpus HHD Option-B, con partición por escritores.
- Evaluación reproducible de variantes de aumento geométrico (`geom2`) y semilla (`42`).
- No se documentan capacidades de *tool calling*, razonamiento agéntico, visión general, audio ni modo *thinking*.

## Casos de uso

- Investigación en HTR de escritura hebrea: servir como punto de referencia reproducible (semilla 42, aumento `geom2`) para comparar el efecto de distintas estrategias de aumento geométrico sobre CER y WER frente a otras variantes del mismo estudio.
- Digitalización de archivos manuscritos en hebreo: transcripción por lotes de imágenes escaneadas de manuscritos históricos o documentos administrativos, con la salvedad de que el modelo está entrenado sobre un corpus concreto (HHD Option-B) y su generalización fuera de ese dominio no está cuantificada.
- Evaluación de métricas por escritor: al haberse entrenado excluyendo los escritores del split de desarrollo, puede usarse para medir la capacidad de transferencia a escritores no vistos y analizar el impacto de los aumentos geométricos.
- Línea base en pipelines de OCR/HTR: comparar el rendimiento sin modelo de lenguaje (decodificación greedy) con sistemas posteriores que incorporen corrección léxica o un LM de hebreo.
- Validación de código y despliegue ligero: con 24,9 M de parámetros y un repo de 0,1 GB, puede integrarse en prototipos de demostración o pruebas unitarias de un sistema HTR en CPU o en GPU consumer, siempre bajo uso no comercial.
- Docencia y experimentación académica: estudiar cómo se comporta una arquitectura TrOCR entrenada desde cero con cabeza CTC en un idioma y un dominio restringidos, y reproducir los resultados de `results.json`.

## Benchmarks y rendimiento

| Conjunto de evaluación | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,0604 | 0,2785 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a un modelo de HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con ~24,9 M de parámetros en FP32 los pesos ocupan en torno a 100 MB, por lo que la huella en memoria es pequeña y depende sobre todo de las activaciones y del tamaño de imagen de entrada.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente, aunque no hay datos publicados de latencia ni throughput.
- ¿Cabe en GPU consumer? Sí, por el tamaño del modelo (≈0,1 GB en disco y del orden de 100 MB en pesos FP32), sin datos oficiales de consumo de VRAM en inferencia.
- Opciones de despliegue: no hay documentación específica; al usar formato safetensors, requiere un framework de inferencia compatible (por ejemplo, PyTorch o Transformers) y no se indica soporte de GGUF, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrscratchstem-geom2-s42` | 24,93 M | No disponible | CER 0,0604 / WER 0,2785 en HHD Option-B test | CC BY-NC-SA 4.0 | Hugging Face |
| `microsoft/trocr-base-handwritten` (referencia de la familia TrOCR) | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face, uso general en OCR de escritura |
| Otras variantes `cyttic/hmt-*` del mismo estudio | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de más modelos comparables con datos verificados en la información proporcionada; las filas de referencia se incluyen solo como orientación de categoría.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas.
- Modelo experimental de un estudio de aumentación: su utilidad principal es comparativa y académica, no está pensado como producto.
- Especialización muy estrecha: solo hebreo y entrenado sobre el corpus HHD Option-B, con exclusión de escritores de desarrollo; el comportamiento en otros corpus, estilos de escritura o documentos modernos no está medido.
- Riesgo de alucinación/errores de transcripción: la model card reporta un WER de 27,85 %, por lo que en producción documental se requiere verificación humana o post-proceso con LM.
- Sin datos de cuantización ni de contexto: no se documenta el tamaño máximo de imagen o secuencia admitido.
- Número de descargas y de likes muy bajo (0 en el momento de la consulta): escasa validación por la comunidad.
- No hay información sobre sesgos más allá de la restricción de idioma y corpus.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-geom2-s42
- Modelo de la arquitectura de referencia: https://huggingface.co/microsoft/trocr-base-handwritten
- Conjunto de datos mencionado (`cyttic/hhd-optionb-split`): referencia citada en la model card del autor (no se proporciona URL en la información disponible).
- Archivo de resultados citado (`results.json`): incluido en el repositorio del modelo (no se proporciona URL directa en la información disponible).
