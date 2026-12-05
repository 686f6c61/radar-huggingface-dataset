# CharlieBT/kd31-sp3vh

## Resumen

CharlieBT/kd31-sp3vh es un modelo de 31.273 millones de parametros (aproximadamente 31B) publicado en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated). Se trata de un merge de tres modelos base: Victory61/dm-31b-c, popstar2026/popstar-r2-final y whynotBeTop/gemma4-31b-choice-ft, todos ellos derivados de la familia Gemma 4 segun los tags del repositorio. El pipeline declarado es text-classification, aunque los tags incluyen tambien image-text-to-text, lo que sugiere capacidades multimodales heredadas de la arquitectura base.

El modelo resuelve, en principio, tareas de clasificacion de texto y posiblemente tareas multimodales imagen-texto, si bien no se ha publicado informacion detallada sobre el proceso de merge, los datasets de entrenamiento ni los objetivos concretos. Su relevancia actual es limitada: registra cero descargas y cero likes en el momento de la consulta, y la model card no aporta documentacion tecnica sustantiva. La fecha de creacion (diciembre de 2026) y la ausencia de benchmarks publicados lo sitúan como un experimento de la comunidad mas que como un modelo listo para produccion.

La informacion disponible es escasa: no se detallan idiomas soportados, composicion del dataset, ni resultados de evaluacion. Esta ficha se limita a reflejar los datos verificables del repositorio y a marcar explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags; detalles no disponibles) |
| Parametros totales | 31.273.088.876 (~31B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | text-classification (tags incluyen image-text-to-text) |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |
| Libreria | transformers |
| Modelos base | Victory61/dm-31b-c, popstar2026/popstar-r2-final, whynotBeTop/gemma4-31b-choice-ft |

## Arquitectura y entrenamiento

El modelo es un merge de tres checkpoints derivados de Gemma 4 de 31B, segun los tags `base_model` y `base_model:merge`. No se especifica la tecnica de merge empleada (por ejemplo, SLERP, TIES, DARE o model stock), ni los pesos relativos de cada contribuyente. La arquitectura subyacente es un transformer decoder-only de la familia Gemma 4, pero no se dispone de datos sobre numero de capas, dimensiones ocultas, atencion (global/local), ni vocabulario.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco consta si el merge se acompano de un fine-tuning posterior para clasificacion de texto o para tareas imagen-texto. La unica innovacion tecnica inferible es la propia combinacion de tres modelos, cuyo efecto real sobre el rendimiento no puede evaluarse sin benchmarks.

## Capacidades

- Generacion de texto y modelado de lenguaje, heredadas de la arquitectura Gemma 4 de 31B (no verificadas en este checkpoint).
- Clasificacion de texto, segun el pipeline declarado en la model card.
- Posible procesamiento imagen-texto, segun el tag `image-text-to-text`; sin confirmacion documental.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Clasificacion de documentos y tickets: el pipeline declarado es text-classification, por lo que el uso mas directo seria etiquetar textos en categorias predefinidas; sin embargo, al no documentarse las etiquetas de entrenamiento, requeriria validacion previa.
- Experimentacion con tecnicas de merge: util para investigadores que quieran estudiar el efecto de combinar tres checkpoints Gemma 4 de 31B sobre tareas concretas.
- Prototipado de pipelines multimodales: el tag image-text-to-text sugiere un posible uso en tareas imagen-texto, aunque sin garantias documentadas.
- Base para fine-tuning especifico: al ser Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios verticales, siempre que se acepte la condicion de acceso gated.
- Evaluacion comparativa de modelos base: util como checkpoint de referencia en estudios de degradacion o mejora por merge.
- Investigacion sobre alineacion y sesgos: permite analizar como el merge afecta a las propiedades de seguridad y sesgo de los modelos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62,5 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere 70-80 GB o mas.
- VRAM estimada en cuantizacion 8 bits: alrededor de 31-35 GB, viable en una A100 40GB o H100.
- VRAM estimada en cuantizacion 4 bits: alrededor de 16-20 GB, potencialmente viable en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: A100 80GB, H100 80GB, o multiples GPU consumer (2x RTX 4090) para FP16.
- Cabe en GPU consumer: solo con cuantizacion agresiva (4 bits) y contexto reducido; no en FP16.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para serving; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CharlieBT/kd31-sp3vh | ~31B | no disponible | Apache 2.0 | Gated | Merge de 3 checkpoints Gemma 4; sin benchmarks |
| Gemma 4 31B (base oficial) | ~31B | no disponible en esta ficha | Gemma license | Abierto (con terminos) | Modelo de referencia de la familia |
| Victory61/dm-31b-c | ~31B | no disponible | no disponible | no disponible | Uno de los modelos base del merge |
| whynotBeTop/gemma4-31b-choice-ft | ~31B | no disponible | no disponible | no disponible | Fine-tuning de eleccion sobre Gemma 4 31B |

La comparacion cuantitativa no es posible: no hay benchmarks publicados para este checkpoint ni datos de rendimiento de los modelos base en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no se puede afirmar que el merge mejore a los modelos base; puede incluso degradarlos.
- Model card practicamente vacia: sin datasets, sin hiperparametros, sin evaluacion.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso en produccion.
- Idiomas no documentados: riesgo de comportamiento deficiente fuera del ingles si los modelos base no estaban equilibrados.
- Riesgo de alucinacion: inherente a los modelos de 31B sin alineacion documentada; no consta RLHF/DPO.
- Sesgos desconocidos: al no documentarse el entrenamiento, no se pueden evaluar sesgos de genero, raza o ideologia.
- Licencia Apache 2.0 declarada, pero los modelos base Gemma pueden arrastrar terminos adicionales; conviene verificar la compatibilidad antes de uso comercial.
- Pipeline declarado (text-classification) no coincide plenamente con los tags (image-text-to-text): posible inconsistencia en la configuracion del repositorio.
- Cero adopcion (0 descargas, 0 likes): sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-sp3vh
- Modelo base 1: https://huggingface.co/Victory61/dm-31b-c
- Modelo base 2: https://huggingface.co/popstar2026/popstar-r2-final
- Modelo base 3: https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
