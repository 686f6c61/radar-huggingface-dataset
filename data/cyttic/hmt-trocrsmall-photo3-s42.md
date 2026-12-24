# cyttic/hmt-trocrsmall-photo3-s42

## Resumen

cyttic/hmt-trocrsmall-photo3-s42 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Forma parte de un estudio de aumentación de datos denominado htr-metrics-transfer, en el que se entrena el modelo `trocrsmall` con la estrategia de aumentación `photo3` y la semilla 42, sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de validación (*dev writers*).

El modelo resuelve la tarea de transcripción de imágenes de texto manuscrito a secuencia de caracteres mediante un cabezal de tipo CTC (*Connectionist Temporal Classification*), lo que permite alinear imagen y transcripción sin segmentación previa a nivel de carácter. Está especializado exclusivamente en hebreo (`he`), con un total de 22.421.004 parámetros de pesos y un repositorio de aproximadamente 0,1 GB.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible dentro de una comparativa de aumentación, no de un modelo de propósito general. Los resultados publicados en la model card son CER 0,2031 y WER 0,7009 sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para HTR con cabezal CTC (detalles de backbone no disponibles) |
| Parametros totales | 22.421.004 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision-secuencia, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card únicamente indica que el modelo emplea un enfoque HTR con decodificación CTC y que el checkpoint corresponde al estudio de aumentación `htr-metrics-transfer` con la variante `photo3` y la semilla 42. No se especifica el backbone visual (CNN, ViT u otro), la profundidad, el mecanismo de atención ni la resolución de entrada. La decodificación reportada es greedy, sin modelo de lenguaje externo.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split`, usando la partición de entrenamiento menos los escritores reservados para validación (*dev writers*). No hay información disponible sobre número de tokens, tamaño del dataset, composición, ni sobre si se aplicó RLHF, DPO u otra etapa de alineamiento. La única innovación documentada es la propia estrategia de aumentación `photo3`, cuyos detalles no se describen en la model card.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes.
- Salida de secuencia alineada mediante CTC, sin segmentación manual de caracteres.
- Transcripción con decodificación greedy.
- No dispone de modelo de lenguaje integrado que corrija o desambigüe la salida.
- Capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes o audio: no disponibles; el modelo está orientado exclusivamente a la tarea HTR.
- Soporte multilingüe: limitado al hebreo.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas o regiones de manuscrito a texto plano, adecuado para fondos documentales ya segmentados por línea.
- Extracción de contenido en proyectos de humanidades digitales: permite generar transcripciones automáticas de borradores y manuscritos hebreos como paso previo a la revisión humana.
- Investigación en aumentación de datos para HTR: el checkpoint sirve como punto de comparación reproducible (semilla 42, aumentación `photo3`) frente a otras variantes del estudio htr-metrics-transfer.
- Evaluación de métricas CER/WER: al publicarse resultados sobre HHD Option-B con decodificación greedy y sin LM, el modelo puede usarse como línea base en experimentos de reconocimiento de escritura hebrea.
- Prototipado de pipelines OCR/HTR en hebreo: integrable como componente de transcripción tras un detector de líneas, con revisión posterior dado el WER de 0,7009.
- Generación de datos etiquetados asistida: las transcripciones pueden emplearse como preanotaciones que un revisor humano valida, acelerando la anotación de nuevos corpus.

## Benchmarks y rendimiento

Los únicos resultados publicados aparecen en la model card, sin comparación con otros modelos:

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,2031 | 0,7009 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 millones de parámetros en safetensors y un repositorio de 0,1 GB, la inferencia cabe holgadamente en GPU de consumo (por ejemplo, RTX 3060 o superiores) y probablemente en CPU para volúmenes moderados.
- GPU recomendadas: no hay recomendaciones del autor; por tamaño, cualquier GPU con 4-8 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, por el tamaño reducido del checkpoint.
- Opciones de despliegue: no disponible en la model card (no se mencionan vLLM, llama.cpp, Ollama, TGI ni scripts de inferencia).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-photo3-s42 | 22.421.004 | no disponible | CER 0,2031 / WER 0,7009 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- WER de 0,7009 sobre HHD Option-B: la tasa de error a nivel de palabra es alta, por lo que la salida requiere revisión humana en la mayoría de aplicaciones.
- Restricción de idioma: entrenado y evaluado únicamente en hebreo; no hay evidencia de generalización a otros idiomas o alfabetos.
- Decodificación greedy sin modelo de lenguaje: no hay corrección contextual, lo que incrementa errores en palabras ambiguas.
- Especialización en el dominio del dataset `hhd-optionb-split` y en la aumentación `photo3`: el rendimiento fuera de esa distribución (otros estilos de escritura, condiciones fotográficas distintas) no está documentado.
- Sesgos conocidos: no disponibles; no se reportan análisis de sesgo por escritor, género o época.
- Riesgo de alucinación: propio de modelos CTC ante entradas fuera de distribución, sin cuantificación publicada.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-photo3-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Archivo de resultados citado: results.json (mencionado en la model card, sin URL en la información disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
