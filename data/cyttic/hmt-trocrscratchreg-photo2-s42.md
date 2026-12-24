# cyttic/hmt-trocrscratchreg-photo2-s42

## Resumen

`cyttic/hmt-trocrscratchreg-photo2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario cyttic en Hugging Face. Se trata de un experimento de aumento de datos dentro de un estudio denominado `htr-metrics-transfer`: un checkpoint TrOCR entrenado desde cero (`trocrscratchreg`) con una configuración de aumento fotográfico (`photo2`) y semilla 42. Sus etiquetas en el Hub son `htr`, `ctc` y `safetensors`, y el idioma declarado es el hebreo (`he`).

El modelo cuenta con aproximadamente 22,4 millones de parámetros y un repositorio de 0,1 GB, por lo que es un modelo compacto orientado a investigación más que a despliegue en producción. Emplea decodificación voraz (greedy) sin modelo de lenguaje externo y se evalúa con métricas CER y WER sobre el conjunto de test HHD Option-B.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto experimental que documenta el efecto de una estrategia concreta de aumento de imagen sobre el reconocimiento de escritura hebrea. La model card reporta CER 0,5456 y WER 1,1276 en el conjunto de test, cifras que sitúan al modelo como material de referencia para comparaciones internas del estudio, no como una solución lista para uso productivo. La licencia `cc-by-nc-sa-4.0` restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR (encoder-decoder transformer para HTR), entrenado desde cero con cabeza CTC |
| Parametros totales | 22.421.004 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos en safetensors sin cuantizaciones publicadas |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Pipeline declarado en el Hub | No disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-11-06 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR (Transformer-based Optical Character Recognition), es decir, un transformer con encoder de visión y decoder de texto adaptado a reconocimiento de línea de escritura manuscrita. La variante `trocrscratchreg` indica que se ha entrenado desde cero (sin inicializar desde un checkpoint TrOCR preentrenado) y la etiqueta `ctc` señala el uso de la función de pérdida Connectionist Temporal Classification para alinear secuencias de caracteres con la imagen de entrada.

El entrenamiento se realizó sobre el split de entrenamiento del dataset `cyttic/hhd-optionb-split`, excluyendo los escritores del conjunto de desarrollo. La configuración de aumento de datos es `photo2` y la semilla es 42, dentro de un estudio más amplio de transferencia de métricas HTR. La evaluación se llevó a cabo sobre el test HHD Option-B con decodificación voraz y sin modelo de lenguaje, obteniendo CER 0,5456 y WER 1,1276; el autor remite a `results.json` del repositorio para el detalle completo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imágenes de línea de texto.
- Generación de transcripciones mediante decodificación greedy con cabeza CTC.
- Evaluación cuantitativa mediante CER y WER, con datos de referencia publicados en la model card.
- Capacidad de punto de partida experimental para estudios de aumento de datos (`photo2`) y reproducibilidad por semilla (42).
- No se documentan capacidades de vision general, tool calling, agentes, razonamiento multi-paso, matemáticas ni visión más allá del propio reconocimiento de texto en imagen.
- No dispone de modo de pensamiento ni de soporte multimodal adicional declarado.

## Casos de uso

- Investigación en HTR hebreo: el modelo sirve como línea base reproducible (semilla 42, aumento `photo2`) para medir el impacto de distintas estrategias de aumento de datos sobre CER y WER en escritura manuscrita hebrea.
- Comparativa dentro del estudio `htr-metrics-transfer`: permite contrastar `trocrscratchreg` con otras variantes del mismo estudio y comprobar si el aumento fotográfico mejora o degrada las métricas frente a la evaluación greedy sin LM.
- Análisis de transferencia de métricas entre escritores: al haberse entrenado excluyendo los escritores del split de desarrollo, es útil para estudiar generalización a escritores no vistos.
- Prototipado académico de pipelines OCR en hebreo: su tamaño reducido (22,4 M de parámetros, repo de 0,1 GB) permite experimentar en entornos con recursos limitados sin requerir GPU de gran formato.
- Documentación y reproducción científica: la model card y `results.json` ofrecen un punto de referencia para replicar el experimento en otros conjuntos o configuraciones de imagen.
- Evaluación comparativa de backends de decodificación: al no usar modelo de lenguaje, sirve como extremo inferior en comparaciones con sistemas que sí integran LM, cuantificando la contribución del LM en CER y WER.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / configuracion |
|---|---|---|
| CER | 0,5456 | Test HHD Option-B, greedy, sin LM |
| WER | 1,1276 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Con 22,4 millones de parametros y pesos muy reducidos, la inferencia cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequenos.
- VRAM estimada: inferior a 1 GB en fp32 para el peso del modelo; con cuantizaciones adicionales (no publicadas) seria aun menor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; en CPU es viable para procesamiento por lotes de imagenes de linea.
- Opciones de despliegue: el repo contiene safetensors, por lo que se cargaria con PyTorch/Transformers o con un wrapper TrOCR; no se han publicado formatos GGUF ni configuraciones especificas de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrscratchreg-photo2-s42 | 22,4 M | No disponible | CER 0,5456 / WER 1,1276 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Otras variantes del estudio htr-metrics-transfer | No disponible | No disponible | No disponible | No disponible | No disponible |
| TrOCR preentrenado de Microsoft (no entrenado desde cero) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para construir una comparativa con cifras homogeneas frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Los valores de CER y WER son altos (CER 0,5456, WER 1,1276), lo que indica un rendimiento pobre para uso real; el propio autor lo presenta como un estudio de aumentos, no como un modelo productivo.
- La licencia CC BY-NC-SA 4.0 prohibe el uso comercial y obliga a compartir bajo la misma licencia, ademas de exigir atribucion; no es apta para productos comerciales.
- Solo esta declarado el idioma hebreo; no hay evidencia de soporte multilingue.
- No usa modelo de lenguaje en la decodificacion, lo que limita la fluidez y la correccion de errores lexicos.
- El conjunto de evaluacion (HHD Option-B) es especifico del estudio; los resultados no son comparables directamente con benchmarks HTR publicos sin re-evaluacion.
- No se documentan sesgos especificos, riesgo de alucinacion en el sentido generativo ni limitaciones de contexto, pero el modelo no esta disenado para tareas fuera del HTR hebreo.
- No se han publicado cuantizaciones ni pipelines de hub, lo que dificulta su integracion rapida en herramientas estandar.
- El modelo carece de descargas y likes, lo que reduce la probabilidad de que sea mantenido o auditado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchreg-photo2-s42
- Dataset citado en la model card: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Detalle de resultados (`results.json`): referenciado dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
