# cyttic/hmt-trocrscratchline-geom3-s42

## Resumen

`cyttic/hmt-trocrscratchline-geom3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento de la línea de trabajo "htr-metrics-transfer", concretamente la variante con arquitectura `trocrscratchline`, aumento de datos `geom3` y semilla 42. El modelo está entrenado sobre el conjunto `cyttic/hhd-optionb-split` (partición de entrenamiento sin los escritores de desarrollo) y evaluado sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje.

El modelo ocupa un espacio muy reducido (22.421.004 parámetros, repositorio de 0,1 GB) y se distribuye en formato `safetensors` con etiquetas `htr` y `ctc`, lo que indica una arquitectura tipo TrOCR con cabeza de clasificación CTC para alineamiento secuencial. Su único idioma declarado es el hebreo (`he`), lo que lo convierte en una pieza especializada para transcripción de manuscritos en hebreo.

Su relevancia radica en que documenta una ablación reproducible (aumento geométrico `geom3`, semilla fija) con métricas concretas publicadas en el propio repositorio: CER de 0,1255 y WER de 0,5397 sobre el conjunto de test. Es un artefacto de investigación más que un modelo listo para producción, con licencia `cc-by-nc-sa-4.0` que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (según etiquetas `htr` y `ctc` y el identificador `trocrscratchline`) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El identificador `trocrscratchline` sugiere una variante de TrOCR entrenada desde cero (*scratch*) para reconocimiento de líneas de texto manuscrito. La presencia de la etiqueta `ctc` indica que la decodificación se realiza mediante Connectionist Temporal Classification, lo que permite alinear secuencias de caracteres sin segmentación previa a nivel de carácter. El modelo tiene 22,4 millones de parámetros, un tamaño coherente con un encoder visual compacto más un decoder secuencial para transcripción de líneas.

El entrenamiento se realizó sobre la partición de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo a los escritores del conjunto de desarrollo, con aumento de datos `geom3` (transformaciones geométricas) y semilla 42. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje externo, obteniendo CER 0,1255 y WER 0,5397. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en HTR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a nivel de línea.
- Decodificación CTC con alineamiento secuencial de caracteres.
- Evaluación reproducible con semilla fija y aumento geométrico documentado.
- Generación de transcripciones sin modelo de lenguaje externo (decodificación greedy).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al hebreo según el campo `language`.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de documentos históricos o administrativos, adecuado por su especialización en `he` y su tamaño reducido que permite procesar grandes volúmenes por lotes.
- Investigación en HTR: sirve como punto de referencia reproducible (semilla 42, aumento `geom3`) para comparar el efecto de distintas estrategias de aumento de datos sobre CER y WER.
- Preprocesado para OCR de pipeline documental: al ser un modelo de líneas, se integra tras un detector de líneas para alimentar sistemas de indexación o búsqueda full-text en hebreo.
- Evaluación de transferencia de métricas: el propio nombre del estudio (`htr-metrics-transfer`) indica su uso para analizar cómo se transfieren las métricas entre particiones y escritores.
- Prototipado académico: con 22,4 M de parámetros y 0,1 GB de repositorio, es viable ejecutarlo en entornos de investigación con recursos modestos para experimentos de transcripción.
- Análisis de manuscritos de escritores no vistos: el diseño de partición excluyendo escritores de desarrollo permite estudiar generalización a escritores nuevos en tareas de evaluación.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Modo de decodificacion |
|---|---|---|---|
| CER | 0.1255 | HHD Option-B test | Greedy, sin LM |
| WER | 0.5397 | HHD Option-B test | Greedy, sin LM |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 M de parámetros en `safetensors` (repositorio de 0,1 GB), la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se requieren aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan en la información disponible; al estar en `safetensors`, sería desplegable con frameworks estándar de PyTorch/Transformers si la arquitectura es compatible, aunque no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (HTR en hebreo con CTC) ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligación de compartir bajo la misma licencia (ShareAlike).
- Ámbito lingüístico restringido al hebreo; no se garantiza rendimiento en otros idiomas.
- WER elevado (0,5397) pese a un CER moderado (0,1255), lo que indica fragmentación o errores a nivel de palabra que pueden afectar a tareas downstream sensibles a palabras completas.
- Entrenado sin modelo de lenguaje en la evaluación; el rendimiento podría variar (mejorar o degradarse) con post-procesado lingüístico.
- Es un artefacto de estudio de aumento de datos con una única semilla (42); no se documenta variabilidad entre semillas ni robustez estadística.
- Riesgo de alucinación de caracteres en manuscritos degradados o fuera de dominio no cuantificado en la información disponible.
- Sin pipeline declarado en el Hub ni documentación de cuantizaciones, lo que limita su uso directo en producción sin trabajo de integración.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchline-geom3-s42
- Conjunto de datos referenciado en la model card: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
