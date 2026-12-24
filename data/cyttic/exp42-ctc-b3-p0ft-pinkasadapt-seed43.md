# cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed43

## Resumen

El modelo `cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos hebreos (HHD, *Handwritten Hebrew Document*) basado en CTC (*Connectionist Temporal Classification*) y orientado a lectura de documentos del corpus Pinkas. Lo publica el usuario `cyttic` como experimento número 42 (`exp42`), correspondiente a la ejecución `b3_k18_s43`, obtenida mediante *fine-tuning* del modelo base `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con semilla 43 sobre 564 líneas reales procedentes de 18 páginas adaptadas del Pinkas.

El modelo resuelve el problema de transcripción línea a línea de manuscritos históricos hebreos en un régimen de pocos datos, empleando adaptación específica sobre un modelo previamente entrenado. Con 87.279.756 parámetros y un repositorio de 0,3 GB en formato `safetensors`, el modelo está pensado para experimentación e investigación más que para despliegue comercial directo, ya que su licencia es CC-BY-NC-SA-4.0 (no comercial).

Su relevancia actual reside en que documenta el rendimiento de una estrategia de adaptación con apenas 18 páginas de dominio, reportando un CER de 0,3227 y un WER de 0,8178 sobre 3 páginas de desarrollo (108 líneas) en decodificación greedy. Es, por tanto, un punto de referencia para quienes trabajan en transcripción de manuscritos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC (*Connectionist Temporal Classification*) para reconocimiento de texto manuscrito; backbone no especificado en la información disponible |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento por línea, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es hebreo manuscrito) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CTC (*vit CTC reader*, según la model card) entrenado para transcribir líneas de manuscritos. La abreviatura *vit* sugiere el uso de un *Vision Transformer* como codificador visual, aunque la model card no detalla la arquitectura exacta ni el número de capas, dimensiones o mecanismo de atención. La salida CTC permite alinear secuencias de caracteres variables con la imagen de la línea sin necesidad de segmentación previa.

El entrenamiento consta de dos fases: un modelo base `exp39-ctc-human10bi-hhdgeom-llmgen-50k`, sobre el que se aplica *fine-tuning* con el conjunto Pinkas (564 líneas reales de 18 páginas adaptadas, semilla 43). Los datos provienen del **Pinkas Dataset** de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). En la información disponible no se detallan el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO (poco habituales en modelos ASR/OCR). Tampoco se describe ninguna innovación técnica como decodificación especulativa o attention lineal.

## Capacidades

- Reconocimiento óptico de texto manuscrito hebreo a nivel de línea (HHD).
- Transcripción con alineación CTC, apta para manuscritos sin segmentación previa.
- Adaptación a dominios concretos (en este caso, documentos Pinkas) mediante *fine-tuning* de pocos datos.
- Decodificación greedy reportada en la model card.
- Artefactos de evaluación incluidos: `results.json` y `dev_predictions.tsv`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo general, visión natural, audio ni modo *thinking*.

## Casos de uso

- **Digitalización de registros históricos Pinkas**: el modelo transcribe líneas manuscritas hebreas de los libros de actas de la comunidad judía, permitiendo indexar y buscar contenido en archivos digitalizados. Su adaptación específica al corpus Pinkas (18 páginas) lo hace apropiado para este dominio concreto.
- **Investigación en transcripción con pocos datos**: sirve como referencia experimental para comparar estrategias de *fine-tuning* sobre un modelo base (`exp39`) con 564 líneas, evaluando el impacto de la semilla y del número de páginas mediante CER y WER.
- **Construcción de pipelines de OCR asistido para archivos**: puede integrarse como componente CTC en un flujo de segmentación de páginas en líneas y transcripción posterior, generando borradores que un transcriptor humano revisa.
- **Evaluación de modelos base de OCR hebreo**: gracias a los ficheros `dev_predictions.tsv` y `results.json`, se puede reproducir la comparativa greedy sobre el conjunto de desarrollo (3 páginas, 108 líneas) frente a otros runs del mismo autor.
- **Análisis de sensibilidad a contraste y preprocesado**: la model card indica que las páginas de desarrollo se procesaron con *contrast-stretched*; el modelo es útil para estudiar cómo el preprocesado de imagen afecta al CER en manuscritos históricos.
- **Benchmark interno de experimentos (exp39 → exp42)**: sirve como punto intermedio en una secuencia de experimentos para medir la ganancia de la adaptación Pinkas sobre el modelo base en términos de CER/WER.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | CER | 0.3227 |
| Dev (3 páginas, 108 líneas, contrast-stretched, greedy) | WER | 0.8178 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo CTC de reconocimiento de texto.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Como orientación basada en el tamaño de pesos (87,3 M de parámetros), en FP32 ocuparía aproximadamente 349 MB y en FP16 aproximadamente 175 MB; estas cifras son estimaciones derivadas del recuento de parámetros y no cifras publicadas por el autor.
- **GPU recomendadas**: no disponible en la información de la model card. Por tamaño, cualquier GPU de consumo reciente sería suficiente para inferencia.
- **¿Cabe en GPU de consumo?**: por el tamaño de pesos (87,3 M), es probable que sí, aunque no se especifica en la información disponible.
- **Opciones de despliegue**: no se documenta vLLM, llama.cpp, Ollama,TGI ni ningún otro runtime en la model card. El repo solo menciona `model.safetensors`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed43` | 87,28 M | no disponible (nivel línea) | CER 0.3227 / WER 0.8178 (dev, greedy) | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de transcripción HHD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de modelos comparables de la misma categoría (reconocimiento de manuscritos hebreos por línea) para establecer una comparativa cuantitativa. La única referencia directa es el modelo base `exp39`, del que este `exp42` es un *fine-tuning*, pero no se aportan métricas de `exp39` en la información disponible.

## Limitaciones y advertencias

- **Licencia no comercial**: CC-BY-NC-SA-4.0 impide el uso comercial directo y obliga a compartir las obras derivadas bajo la misma licencia; cualquier producto basado en el modelo debe revisar estas restricciones.
- **Rendimiento limitado**: el CER de 0.3227 y el WER de 0.8178 sobre el conjunto de desarrollo indican una precisión moderada-baja, adecuada para borradores asistidos más que para transcripciones automáticas finales.
- **Sobreajuste al dominio**: el *fine-tuning* se realizó sobre 564 líneas de 18 páginas Pinkas; la generalización a otros manuscritos hebreos no está documentada.
- **Idiomas no declarados**: la model card no declara idiomas en los metadatos; el entrenamiento se asocia al hebreo manuscrito, pero no hay confirmación explícita.
- **Sin datos de sesgo ni alucinación**: no se documentan análisis de sesgos ni riesgo de alucinación (en OCR el equivalente sería la generación de caracteres espurios), pero tampoco hay validación al respecto.
- **Decodificación**: la evaluación reportada usa greedy sobre imágenes con *contrast-stretched*; el rendimiento puede variar con otros preprocesados o decodificadores (beam search, modelo de lenguaje).
- **Caveat de producción**: repositorio con 0 descargas y 0 *likes*; no hay evidencia de uso en producción ni mantenimiento activo más allá de la actualización de diciembre de 2026.
- **Conjunto de desarrollo pequeño**: 108 líneas de 3 páginas; las métricas tienen una varianza elevada y no deben generalizarse sin una evaluación más amplia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-pinkasadapt-seed43
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card; no se proporciona URL concreta en la información disponible.
