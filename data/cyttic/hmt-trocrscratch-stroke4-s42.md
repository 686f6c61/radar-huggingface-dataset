# cyttic/hmt-trocrscratch-stroke4-s42

## Resumen

El modelo `cyttic/hmt-trocrscratch-stroke4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) basado en una arquitectura TrOCR entrenada desde cero (*scratch*) para hebreo (`he`). Lo publica el usuario `cyttic` como parte de un estudio de aumento de datos (*augmentation study*) denominado `htr-metrics-transfer`, en el que se compara el efecto de la augmentación `stroke4` con semilla 42. El objetivo es transcribir líneas de texto manuscrito en hebreo a texto digital mediante un esquema de decodificación CTC con decodificación voraz (*greedy decoding*) y sin modelo de lenguaje externo.

El modelo tiene 22.421.004 parámetros y un repositorio de 0,1 GB en formato safetensors. Se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split` (parte de entrenamiento sin los escritores de *dev*) y se evalúa sobre el test HHD Option-B, donde obtiene un CER de 0,3521 y un WER de 0,9529. Su relevancia es fundamentalmente de investigación: sirve como punto de comparación reproducible dentro de un estudio sistemático de augmentación para HTR hebreo, más que como modelo listo para producción.

La licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial. El modelo no tiene pipeline declarado en el Hub, no registra descargas ni *likes*, y su model card es mínima: remite a un `results.json` del estudio para los detalles completos, que no se incluye en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (transformer encoder-decoder) para HTR, entrenado desde cero, con cabeza CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR (*Transformer-based Optical Character Recognition*), un transformer de tipo encoder-decoder aplicado a imágenes de líneas de texto manuscrito, en este caso con decodificación CTC en lugar de generación autorregresiva clásica, según las etiquetas `htr` y `ctc` de la model card. Se ha entrenado desde cero (`trocrscratch`), sin partir de pesos preentrenados de un modelo de visión-lenguaje.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo del *train* los escritores que forman el conjunto de *dev*, y se evaluó sobre el test HHD Option-B con decodificación voraz y sin modelo de lenguaje. La variable experimental es la augmentación `stroke4` con semilla 42, dentro del estudio `htr-metrics-transfer`. No se dispone de información sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas más allá de lo indicado.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a nivel de línea, con salida de transcripción mediante CTC.
- Decodificación voraz (*greedy decoding*) sin modelo de lenguaje auxiliar, lo que simplifica el despliegue pero limita la corrección de errores léxicos.
- Entrenamiento específico para el dominio del corpus HHD Option-B (escritura manuscrita hebrea).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, *tool calling*, agentes ni *thinking mode*.
- Capacidad multilingüe limitada al hebreo (`he`).

## Casos de uso

- Investigación reproducible en HTR: el modelo sirve como punto de referencia (*baseline*) para medir el efecto de la augmentación `stroke4` frente a otras configuraciones del estudio `htr-metrics-transfer`, permitiendo comparar CER y WER bajo condiciones controladas.
- Transcripción de archivos manuscritos hebreos en proyectos de humanidades digitales: puede procesar imágenes de líneas manuscritas del corpus HHD y generar transcripciones preliminares que después se revisan manualmente.
- Evaluación de pipelines de OCR/HTR: al estar entrenado desde cero y sin LM, es útil para aislar el rendimiento del modelo acústico/visual frente a sistemas que incorporan modelos de lenguaje.
- Generación de datos etiquetados asistida: las transcripciones del modelo pueden usarse como preanotaciones en flujos de etiquetado con revisión humana, dado su CER de 0,3521 en el conjunto de test.
- Docencia y formación en visión por computador: un modelo de 22 M de parámetros y 0,1 GB es manejable para experimentos educativos sobre arquitecturas encoder-decoder y CTC.
- Comparación de semillas y augmentaciones: la semilla 42 y la augmentación `stroke4` permiten reproducir exactamente la configuración experimental para validar resultados de terceros.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de test HHD Option-B, con decodificación voraz y sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3521 |
| WER (Word Error Rate) | 0,9529 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 M de parámetros en safetensors (aproximadamente 90 MB en fp32), la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (por ejemplo, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, dado el tamaño del modelo (0,1 GB de repositorio).
- Opciones de despliegue: no se documentan en la model card; al estar en safetensors, sería desplegable con frameworks de inferencia estándar de transformers, pero no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratch-stroke4-s42 | 22.421.004 | no disponible | CER 0,3521 / WER 0,9529 en HHD Option-B | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio `htr-metrics-transfer` | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |
| TrOCR base (Microsoft) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El WER de 0,9529 es muy alto: la salida a nivel de palabra es poco fiable y requiere revisión humana o un modelo de lenguaje posterior.
- El CER de 0,3521 implica que aproximadamente un tercio de los caracteres se transcriben incorrectamente en el conjunto de test.
- La evaluación se ha realizado con decodificación voraz y sin modelo de lenguaje; no se documenta el rendimiento con otras estrategias de decodificación.
- El modelo está entrenado exclusivamente para hebreo (`he`) y sobre un corpus concreto (HHD Option-B); su generalización a otros dominios o escritores no está documentada.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- No hay pipeline declarado en el Hub, no se documentan cuantizaciones ni requisitos de despliegue, y el modelo no registra descargas ni *likes*, lo que indica que no ha sido validado por la comunidad.
- Los detalles completos del entrenamiento y la evaluación remiten a un `results.json` que no está incluido en la información disponible.
- Al ser un modelo entrenado desde cero con fines de estudio, no se garantiza su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratch-stroke4-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Estudio de referencia: `htr-metrics-transfer` (citado en la model card; no se proporciona URL directa)
