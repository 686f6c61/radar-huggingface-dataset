# cyttic/hmt-htrvt-elastic1-s42

## Resumen

`cyttic/hmt-htrvt-elastic1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado con CTC y publicado por el usuario cyttic en el marco de un estudio de aumento de datos denominado *htr-metrics-transfer* (oleada 1). El modelo corresponde a la variante de arquitectura `htrvt` entrenada con la política de aumento `elastic1` y la semilla 42.

El modelo está orientado exclusivamente a hebreo (`he`) y se distribuye en formato safetensors con 13.821.574 parámetros (unos 0,1 GB de repositorio). Resuelve la transcripción automática de páginas o líneas manuscritas mediante decodificación voraz con CTC sin modelo de lenguaje, y se publica principalmente como artefacto experimental para comparar el efecto de distintas estrategias de aumento de datos sobre métricas HTR.

Es relevante ahora por su carácter de referencia reproducible en estudios de transferencia de métricas HTR: el autor reporta resultados medidos sobre el conjunto de test HHD Option-B (CER 0,0622 y WER 0,2819) junto con el fichero `results.json` y la procedencia exacta de los datos de entrenamiento (`cyttic/hhd-optionb-split` sin los escritores de dev). No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un modelo de investigación y no un servicio listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `htr`, tarea de reconocimiento de texto manuscrito) |
| Parametros totales | 13.821.574 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión/secuencia para transcripción, no de texto generativo) |
| Tipos de cuantizacion | no disponible (pesos publicados en precisión original en safetensors) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El nombre del modelo (`htrvt`) y las etiquetas de la model card (`htr`, `ctc`) indican una arquitectura de reconocimiento de texto manuscrito seguida de decodificación CTC (Connectionist Temporal Classification). La model card no proporciona la especificación interna de la red (número de capas, dimensión oculta, tipo de codificador visual, mecanismo de atención o resolución de entrada), por lo que esa información debe considerarse no disponible.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` menos los escritores reservados para desarrollo, es decir, los datos de *train* del split Option-B excluyendo los escritores de *dev*. La variable experimental es la política de aumento de datos `elastic1` (elasticidad aleatoria sobre las imágenes manuscritas), fijada con la semilla 42 para garantizar reproducibilidad. La evaluación reportada usa el conjunto de test HHD Option-B, decodificación voraz y sin modelo de lenguaje. No se indica el número de tokens o páginas de entrenamiento, la composición del dataset ni el uso de optimizadores concretos o fases de RLHF/DPO (no aplicables al ser un modelo CTC). Tampoco se documenta ninguna innovación técnica adicional más allá del propio estudio de aumentos.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo mediante decodificación CTC.
- Transcripción a nivel de página o línea, según el formato del conjunto HHD Option-B, produciendo transcripciones evaluables con CER y WER.
- Capacidad de aumento de datos: el modelo sirve para analizar el impacto de la política `elastic1` en la transferencia de métricas.
- No dispone de generación de texto libre, razonamiento, matemáticas, código ni visión generalista fuera de la transcripción de manuscritos.
- No se documenta soporte de *tool calling*, función calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento, audio ni otras modalidades.
- Multilingüe: no; el modelo se declara exclusivamente para hebreo.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo puede transcribir páginas o líneas escaneadas y emitir el texto para su indexación, aunque solo es adecuado si se acepta una tasa de error del orden de 6 % CER y 28 % WER sin modelo de lenguaje.
- Investigación en aumentos de datos HTR: permite comparar resultados con otras políticas de aumento bajo la misma arquitectura (`htrvt`) y la misma semilla (42), sirviendo como línea base reproducible en el estudio *htr-metrics-transfer*.
- *Ablation studies* de decodificación: al publicarse con decodificación voraz y sin LM, sirve para medir cuánto mejora la transcripción al añadir un modelo de lenguaje o un decodificador con haz.
- Análisis de deriva por escritor: el particionado excluye los escritores de dev, lo que permite estudiar la capacidad de generalización a escritores no vistos en el conjunto de test Option-B.
- Prototipado en archivos y bibliotecas históricas: cabe usar el modelo para una prueba de concepto de transcripción hebrea cuando se disponga de hardware modesto (13,8 M de parámetros) y se tolere revisión humana posterior.
- Evaluación comparativa de modelos CTC en hebreo: puede integrarse en una batería de evaluación junto con otros modelos HTR del mismo compendio, calculando CER y WER frente a las referencias del dataset.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (decodificación voraz, sin modelo de lenguaje, test HHD Option-B):

| Benchmark | Metrica | Valor |
|---|---|---|
| HHD Option-B test | CER | 0.0622 |
| HHD Option-B test | WER | 0.2819 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 55-110 MB para los 13.821.574 parámetros en fp16/fp32, sin contar activaciones; el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona también en CPU para inferencia por lotes pequeños.
- Cabe en cualquier GPU de consumo (por ejemplo, GTX 1650, RTX 3060, RTX 4090) y en placas integradas, dado el tamaño.
- Opciones de despliegue: inferencia directa con bibliotecas Python (PyTorch/safetensors) y pipelines de HTR basados en CTC; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo CTC de reconocimiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-elastic1-s42 | 13.821.574 | no disponible | CER 0.0622 / WER 0.2819 (HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas |
| Otros modelos del estudio *htr-metrics-transfer* | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos HTR generales en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la localización para construir una comparativa con alternativas concretas; los datos se limitan a este modelo.

## Limitaciones y advertencias

- El modelo está entrenado y validado exclusivamente en hebreo; no se espera comportamiento correcto en otros alfabetos o idiomas.
- El WER de 0,2819 indica que aproximadamente una de cada cuatro palabras se transcribe incorrectamente sin modelo de lenguaje; en aplicaciones reales se requiere revisión humana o un LM adicional.
- El CER de 0,0622 no incluye corrección posterior, y el autor indica que la decodificación es voraz y sin LM, lo que deja margen de mejora no cuantificado.
- Puede presentar sesgos derivados del corpus HHD y de sus escritores; no se documenta análisis de sesgo.
- Riesgo de alucinación no aplicable en sentido estricto al ser un modelo CTC, pero existen errores sistemáticos de segmentación y reconocimiento en estilos de escritura no vistos.
- La licencia CC BY-NC-SA 4.0 prohíbe el uso comercial; además, cualquier obra derivada debe distribuirse bajo la misma licencia.
- Es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuo.
- El repositorio no incluye la arquitectura detallada ni instrucciones de inferencia en la model card, lo que incrementa el coste de reproducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic1-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- No se han encontrado en la información disponible paper, blog, repositorio de código ni demo adicionales.
