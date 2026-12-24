# cyttic/hmt-trocrsmall-photo2-s42

## Resumen

`cyttic/hmt-trocrsmall-photo2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se enmarca en un estudio de aumento de datos denominado htr-metrics-transfer: el modelo base es `trocrsmall`, entrenado con la variante de *augmentation* `photo2` y semilla 42. El objetivo es transcribir texto manuscrito en hebreo (`he`) a partir de imágenes.

El modelo emplea una cabeza CTC sobre una arquitectura de tipo red neuronal secuencial (los tags del repositorio indican `htr` y `ctc`), con 22.421.004 parámetros totales y un tamaño de repositorio de 0,1 GB en formato safetensors. Se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo, y se evaluó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo CER 0,2230 y WER 0,7404.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para medir cómo afecta una estrategia de aumento de datos (`photo2`) al rendimiento HTR en hebreo, y como punto de partida para quienes necesiten un modelo ligero (22 M de parámetros) de transcripción manuscrita en ese idioma. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo se etiqueta como HTR con cabeza CTC (arquitectura exacta no especificada) |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo de reconocimiento de texto manuscrito con decodificación CTC, entrenado con la configuración `trocrsmall` y el esquema de aumento de datos `photo2`, con semilla 42. No se especifica la arquitectura interna (por ejemplo, si es una CNN con capas recurrentes o un transformer visual), ni el número de tokens, ni el detalle del pipeline de datos de aumento.

El conjunto de entrenamiento es el split de entrenamiento de `cyttic/hhd-optionb-split`, con exclusión de los escritores presentes en el conjunto de desarrollo. La evaluación se realizó sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, lo que da CER 0,2230 y WER 0,7404. No se menciona uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC con estrategia greedy (sin modelo de lenguaje).
- Salida de transcripción a nivel de línea o segmento, según el formato de entrada esperado (no detallado).
- Entrenado y evaluado específicamente sobre el corpus HHD Option-B.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe imágenes de documentos históricos o administrativos, útil para proyectos de preservación documental donde no se dispone de OCR fiable en hebreo manuscrito.
- Investigación en HTR: sirve como línea base reproducible (semilla 42, augmentation `photo2`) para comparar estrategias de aumento de datos y medir su transferencia a métricas CER/WER.
- Evaluación de pipelines de preprocesado: permite aislar el efecto de técnicas de aumento tipo `photo2` sobre el rendimiento final, comparando con otras configuraciones del mismo estudio.
- Prototipado de lectores de formularios manuscritos: con 22 M de parámetros, puede integrarse en entornos con recursos limitados para extraer texto de campos manuscritos en hebreo.
- Anotación asistida de corpus: generar transcripciones preliminares que luego se corrigen manualmente, reduciendo el coste de etiquetado de nuevos conjuntos HHD.
- Experimentos académicos de comparación de decodificación: al publicarse resultados con greedy sin LM, permite medir la ganancia de añadir un modelo de lenguaje posterior en el pipeline.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,2230 | Test HHD Option-B, greedy, sin LM |
| WER | 0,7404 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22,4 M de parámetros en safetensors, el peso en fp32 ocupa aproximadamente 90 MB; en fp16 unos 45 MB. La VRAM real dependerá del tamaño de las imágenes de entrada y del batch, no disponible.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: no se documentan; al usar safetensors, sería necesario cargarlo con la librería del framework original (no especificada) o convertirlo a ONNX/GGUF si se requiere.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-photo2-s42 | 22.421.004 | No disponible | CER 0,2230 / WER 0,7404 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos HTR generales en hebreo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial y obligación de compartir bajo la misma licencia las obras derivadas.
- Entrenado exclusivamente en hebreo (`he`); no se garantiza rendimiento en otros idiomas.
- El WER de 0,7404 es alto, lo que indica que la transcripción a nivel de palabra es poco fiable; el CER de 0,2230 refleja errores frecuentes a nivel de carácter.
- Evaluación realizada sin modelo de lenguaje y con decodificación greedy; los resultados pueden mejorar o empeorar con otras estrategias de decodificación.
- Riesgo de alucinación en CTC: el modelo puede emitir secuencias plausibles pero incorrectas en imágenes de baja calidad o con escritura atípica.
- Sesgos derivados del corpus HHD Option-B y de los escritores incluidos en entrenamiento; la generalización a otros escritores o dominios no está documentada.
- El repositorio no incluye pipeline declarado ni instrucciones de uso, por lo que la integración requiere revisar el código del autor.
- No hay información sobre cuantizaciones ni sobre el formato de entrada esperado (dimensiones de imagen, normalización).

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-photo2-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
