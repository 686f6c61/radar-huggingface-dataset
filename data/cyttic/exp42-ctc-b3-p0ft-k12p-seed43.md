# cyttic/exp42-ctc-b3-p0ft-k12p-seed43

## Resumen

`exp42-ctc-b3-p0ft-k12p-seed43` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) entrenado por el usuario `cyttic` para leer el conjunto de datos Pinkas. Se trata de un modelo de tipo "CTC reader" con arquitectura basada en CTC (Connectionist Temporal Classification), afinado a partir de un modelo previo (`cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`) con 326 líneas reales del Pinkas correspondientes a 12 páginas de adaptación.

El modelo se publica como un experimento (run `b3_k12_s43`, semilla 43) con un tamaño de 87,3 millones de parámetros y un repositorio de 0,3 GB que incluye los pesos en `safetensors`, el archivo `results.json`, las predicciones de desarrollo (`dev_predictions.tsv`) y el log de entrenamiento. Su relevancia es acotada: sirve como referencia reproducible para tareas de transcripción de manuscritos históricos en el dominio concreto del Pinkas, no como modelo de propósito general.

Los resultados publicados en la model card son modestos: sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy) obtiene un CER de 0,3624 y un WER de 0,8599. La licencia es CC-BY-NC-SA-4.0, por lo que no permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC reader (reconocedor de texto manuscrito con decodificacion CTC; arquitectura interna no disponible) |
| Parametros totales | 87.279.756 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", lo que sugiere un codificador de visión (*vision transformer*) acoplado a una cabeza de decodificación CTC, aunque no se detallan la profundidad, el número de cabezas, el tamaño de parche ni la dimensión oculta. El modelo parte de un ajuste fino sobre `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, un modelo previo del mismo autor, y se entrena con 326 líneas reales del Pinkas procedentes de 12 páginas de adaptación.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de reconocimiento y no de generación de lenguaje. Tampoco se documentan innovaciones técnicas destacables más allá del uso de CTC para alinear secuencias de caracteres con las imágenes de entrada. Los datos del Pinkas provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo 2019), con licencia CC-BY-4.0.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de páginas del dominio Pinkas.
- Decodificación CTC greedy sobre las salidas del modelo.
- Transcripción línea a línea, orientada a manuscritos históricos del dominio de entrenamiento.
- Evaluación reproducible mediante `results.json` y `dev_predictions.tsv`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades multilingües ni de visión general más allá de la lectura de texto en imagen.
- No se documentan capacidades de generación de texto libre, código, matemáticas ni audio.

## Casos de uso

- Digitalización de registros históricos del Pinkas: el modelo transcribe líneas manuscritas de páginas escaneadas del dominio de entrenamiento, lo que permite acelerar la catalogación de archivos comunitarios.
- Investigación en HTR: sirve como punto de partida reproducible (semilla 43, configuración `b3_k12_s43`) para comparar variantes de ajuste fino en el mismo dominio.
- Evaluación de pipelines de preprocesado: al publicar `dev_predictions.tsv` y `results.json`, permite medir el efecto de técnicas como el contraste estirado sobre el CER y el WER.
- Generación de datos etiquetados asistida: las transcripciones del modelo pueden usarse como borradores que un revisor humano corrige, reduciendo el coste de anotación en corpus del mismo tipo.
- Línea base para modelos mayores: al ser un modelo pequeño (87,3 M de parámetros), puede ejecutarse en hardware modesto y servir de referencia frente a sistemas más grandes en tareas de transcripción histórica.
- Docencia y experimentación: su tamaño reducido y la inclusión del log de entrenamiento lo hacen adecuado para prácticas de ajuste fino de modelos CTC en cursos de visión por computador.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de desarrollo del propio autor:

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0.3624 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0.8599 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 millones de parámetros en `safetensors` (probablemente fp32), el peso del modelo ronda los 0,35 GB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con al menos 2-4 GB de VRAM sería suficiente, aunque no se confirma.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: no disponibles; el repositorio solo incluye `safetensors`, sin conversiones a GGUF ni integración documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada. El modelo es un experimento de nicho sobre el dataset Pinkas y no se han documentado alternativas equivalentes en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k12p-seed43 | 87,3 M | no disponible | CER 0.3624 / WER 0.8599 (dev) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,3624 y el WER de 0,8599 indican una precisión baja: aproximadamente un tercio de los caracteres y la mayor parte de las palabras se transcriben con errores en el conjunto de desarrollo.
- El modelo está entrenado con solo 326 líneas reales del Pinkas, por lo que su generalización fuera de ese dominio es muy limitada.
- La licencia CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- No se dispone de información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de lo que sugiere el bajo rendimiento del conjunto de desarrollo.
- El repositorio no incluye integración con servidores de inferencia ni cuantizaciones, lo que obliga a preparar el despliegue manualmente.
- Las métricas publicadas corresponden a un conjunto de desarrollo muy pequeño (3 páginas, 108 líneas), por lo que su fiabilidad estadística es reducida.
- El nombre del modelo incluye `seed43`, lo que sugiere variabilidad entre semillas; no se documenta la varianza entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k12p-seed43
- Dataset de referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — no se proporciona URL directa en la información disponible.
- Modelo base del ajuste fino: `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` — no se proporciona URL directa en la información disponible.
