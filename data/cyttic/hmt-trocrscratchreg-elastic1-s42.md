# cyttic/hmt-trocrscratchreg-elastic1-s42

## Resumen

`cyttic/hmt-trocrscratchreg-elastic1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario de Hugging Face `cyttic`, entrenado con pérdida CTC sobre el corpus hebreo HHD (variante Option-B). Forma parte de un estudio de aumento de datos (augmentation) en el que se compara el impacto de distintas estrategias de aumento (en este caso, `elastic1`, una perturbación elástica) con la semilla 42 sobre una arquitectura TrOCR entrenada desde cero (`trocrscratchreg`).

El modelo está especializado en una única tarea: transcribir líneas o regiones de texto manuscrito en hebreo a texto digital, sin componente de modelo de lenguaje en la decodificación (decodificación voraz sobre las probabilidades CTC). Su relevancia es acotada: se trata de una pieza de un banco de experimentos académicos de ablación de aumentos de datos, con métricas publicadas (CER 0,4506 y WER 1,0622 en el conjunto de test HHD Option-B), y no un modelo de propósito general ni listo para producción.

Con 22,42 millones de parámetros de pesos completos y un repositorio de 0,1 GB, el modelo es pequeño y cabe sin dificultad en GPU de consumo. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial, lo que lo limita a investigación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo TrOCR, entrenado desde cero (variante `trocrscratchreg`) con cabeza CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors, 0,1 GB) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un TrOCR (`trocrscratchreg`, TrOCR entrenado desde cero frente a inicializaciones preentrenadas) combinado con una cabeza de clasificación temporal conexionista (CTC) para la transcripción de secuencias manuscritas. El modelo tiene 22.421.004 parámetros de pesos completos, un tamaño compatible con codificadores visuales de tipo ViT/TiT y decodificadores LLM pequeños típicos de la familia TrOCR.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, empleando la partición de train excluyendo los escritores (*writers*) que componen el conjunto de desarrollo. La variante específica corresponde al experimento de aumento `elastic1` con semilla 42, dentro del estudio "htr-metrics-transfer". La decodificación publicada es voraz, sin modelo de lenguaje (no LM), y las métricas reportadas en el conjunto de test HHD Option-B son CER 0,4506 y WER 1,0622. No se indica en la información disponible el número de tokens, la composición detallada del dataset ni si se empleó RLHF o DPO (no aplica en un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo: transcripción de líneas o regiones manuscritas a texto.
- Decodificación CTC con estrategia voraz sin modelo de lenguaje.
- Salida de secuencias de texto digital directamente desde la entrada de imagen.
- No se reporta soporte de tool calling, function calling ni agentes.
- No se reporta soporte multilingüe; el único idioma indicado es hebreo.
- No se reporta modo de razonamiento (*thinking*), visión general fuera del OCR, ni capacidades de audio.

## Casos de uso

- Digitalización de archivos hebreos históricos: el modelo puede transcribir líneas manuscritas escaneadas de colecciones de archivo en hebreo, aunque su CER del 45 % obliga a revisión humana posterior.
- Investigación en aumentos de datos para HTR: las métricas publicadas (CER 0,4506 / WER 1,0622 con aumento elástico) sirven como punto de comparación frente a otras estrategias de aumento y semillas en el estudio "htr-metrics-transfer".
- Ablación de arquitectura TrOCR desde cero: sirve para comparar la inicialización `scratch` frente a inicializaciones preentrenadas en el mismo corpus hebreo.
- Prototipos académicos de reconocimiento de manuscrito hebreo: permite montar pipelines rápidos de OCR sobre el corpus HHD Option-B con un modelo de 22 millones de parámetros.
- Evaluación de transferencia de métricas: el modelo y su `results.json` documentan cómo se transfieren CER y WER entre particiones y aumentos.
- Extracción de transcripciones parciales para anotación asistida: sus salidas pueden usarse como borradores iniciales en un flujo de etiquetado humano de líneas hebreas.

## Benchmarks y rendimiento

| Conjunto / metrica | Valor |
|---|---|
| HHD Option-B test, CER (greedy, sin LM) | 0,4506 |
| HHD Option-B test, WER (greedy, sin LM) | 1,0622 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser tareas aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 22,42 millones de parámetros (repo de 0,1 GB), la inferencia en FP32 requiere del orden de cientos de MB de VRAM; no se dispone de cifras oficiales por cuantización.
- GPU recomendadas: cualquier GPU con algo de memoria; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por tamaño del repo, inferior a 1 GB), aunque no se publica requisito explícito.
- Opciones de despliegue: no disponible en la información proporcionada; los pesos están en safetensors, lo que permite cargarlos con librerías de transformers en Python.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables en la misma categoría (HTR hebreo) ni métricas de alternativas.

## Limitaciones y advertencias

- Calidad de transcripción limitada: CER 0,4506 y WER 1,0622 en el conjunto de test indican un error elevado; no es adecuado para producción sin revisión humana.
- Sin modelo de lenguaje en decodificación: la decodificación voraz CTC no corrige errores léxicos ni contextuales.
- Idioma único: entrenado exclusivamente para hebreo; no se garantiza comportamiento en otros idiomas.
- Restricciones de licencia: CC BY-NC-SA 4.0 prohíbe uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Sesgos y dominio: entrenado sobre un único corpus (HHD Option-B) y excluyendo escritores concretos del train; puede degradarse con escritores o dominios distintos.
- Datos incompletos: no se publica longitud de contexto, cuantizaciones, detalles de entrenamiento ni benchmarks comparativos, lo que dificulta su evaluación rigurosa.
- Riesgo de alucinación en OCR: la decodificación CTC puede insertar, omitir o sustituir caracteres en manuscritos ambiguos; el WER superior a 1 indica numerosas sustituciones e inserciones.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-elastic1-s42
- Dataset referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
