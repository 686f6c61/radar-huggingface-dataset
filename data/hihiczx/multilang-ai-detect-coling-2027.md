# hihiczx/Multilang-AI-Detect-COLING-2027

## Resumen

LACE (Language-Adaptive Classifier Ensemble) es un sistema de clasificacion de texto multilingue disenado para determinar como se escribio un pasaje: por un humano, generado por un LLM o refinado por un LLM a partir de un borrador humano. Lo desarrolla el usuario hihiczx como solucion para la Shared Task 1 del workshop AIGCTrustDetect en COLING 2027. El sistema combina cinco clasificadores fine-tuneados a partir de Qwen3.5-0.8B, un modelo base de 0.8 mil millones de parametros, y se distribuye como un conjunto de checkpoints en formato safetensors con licencia Apache 2.0.

El modelo resuelve un problema especifico y creciente: la deteccion de procedencia de contenido textual en ocho idiomas (arabe, chino, ingles, frances, aleman, portugues, ruso y espanol), distinguiendo tres etiquetas operativas (HWT, LGT y HLT). Es relevante ahora porque la proliferacion de contenido generado o asistido por LLM exige mecanismos automaticos de atribucion de autoria, y este sistema aborda esa tarea con un enfoque de ensemble que combina clasificadores especializados en distintos aspectos del proceso de escritura.

El repositorio ocupa 5.1 GB e incluye los cinco ficheros de pesos, un directorio de routing con centroides de vocabulario y un fichero de perfil con umbrales de decision y calibracion de scores. La inferencia se realiza mediante un loader propio que combina los tensores de los checkpoints con capas congeladas del snapshot del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de cinco clasificadores fine-tuneados sobre Qwen3.5-0.8B (transformer decoder, componente de texto) |
| Parametros totales | No disponible (el modelo base tiene 0.8B; los checkpoints son adaptaciones a nivel de clasificacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se indican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | arabe, chino, ingles, frances, aleman, portugues, ruso y espanol (8 idiomas) |
| Licencia | Apache 2.0 (el componente Qwen original queda cubierto por la licencia upstream, copyright 2026 Alibaba Cloud) |
| Formato de pesos | safetensors (ficheros: `expansion_sft.safetensors`, `multistage.safetensors`, `provenance.safetensors`, `alignment.safetensors`, `revision.safetensors`, `routing/centroids.safetensors`) |

## Arquitectura y entrenamiento

LACE es un ensemble de cinco clasificadores especializados, todos ellos fine-tuneados a partir del componente de texto de Qwen3.5-0.8B. Cada clasificador cumple una funcion concreta: el Expansion-Augmented Classifier (con una configuracion de tokenizer y prompt propia) clasifica los tres procesos de escritura; el Multi-Stage Classifier combina predicciones a lo largo de prefijos del pasaje; el Provenance Classifier detecta procesos de escritura y reescritura; el Edit Alignment Classifier busca evidencia de cambios sobre un borrador humano; y el Revision Verifier separa la escritura humana del refinamiento por LLM. Un modulo de routing con seis centroides de vocabulario y una mascara de tokens selecciona el clasificador o la combinacion en funcion del idioma y el dominio del texto.

El entrenamiento se realizo sobre el conjunto de datos oficial de la tarea AIGCTrustDetect (COLING 2027). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset mas alla de los idiomas cubiertos, ni si se aplicaron tecnicas de RLHF o DPO. El sistema produce tres etiquetas de clasificacion: 0 (HWT, escrito por humano), 1 (LGT, generado por LLM, posiblemente reescrito) y 2 (HLT, refinado por LLM a partir de un texto humano). El proceso de inferencia requiere descargar el snapshot del modelo base en una revision concreta y combinar sus capas congeladas con los tensores de cada checkpoint.

## Capacidades

- Clasificacion multilingue de procedencia textual en ocho idiomas (arabe, chino, ingles, frances, aleman, portugues, ruso y espanol).
- Deteccion de tres clases de autoria: HWT (humano), LGT (generado por LLM) y HLT (refinado por LLM sobre texto humano).
- Routing adaptativo por idioma y vocabulario mediante centroides de tokens.
- Analisis multi-etapa del texto mediante predicciones sobre prefijos del pasaje.
- Verificacion de revisiones y deteccion de reescritura sobre borradores humanos.
- Procesamiento offline por lotes medidos en ficheros JSONL con campos `id` y `text`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni funciona como agente.

## Casos de uso

- Moderacion de plataformas editoriales: el model sugiere la procedencia de articulos y contribuciones de usuarios en ocho idiomas, lo que permite a los editores priorizar revisiones manuales sobre los pasajes marcados como LGT o HLT.
- Auditoria editorial en contextos academicos: deteccion de textos generados o refinados por LLM en revisiones de trabajos enviados, con rutas de revision tipicas en color y un identificador de cada pasaje en el JSONL de entrada.
- Analisis de corpus para investigacion: clasificacion masiva de conjuntos de textos multilingues para estudios de procedencia de contenido, aprovechando el formato JSONL de entrada y la etiqueta entera de salida.
- Filtrado en pipelines de datos de entrenamiento: eliminar contenido generado por LLM de datasets de entrenamiento para evitar contaminacion, gracias a la salida HWT/LGT/HLT por pasaje.
- Deteccion de fraude academico a escala institucional: analisis por lotes de entregas en varios idiomas para identificar pasajes refinados por LLM a partir de borradores humanos.
- Verificacion de integridad en medios de comunicacion: comprobacion automatica de textos recibidos en multiples idiomas para etiquetar su procedencia antes de publicacion.
- Evaluacion comparativa de generadores: medir la proporcion de textos etiquetados como LGT o HLT en salidas de distintos LLMs y en distintos idiomas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exactitud | 1.773 de 1.800 pasajes correctos (98,5 %) | 600 tripletas en held-out del conjunto oficial de entrenamiento |
| Macro-F1 | 0,9850 | 600 tripletas en held-out del conjunto oficial de entrenamiento |
| Cobertura de validacion | arabe, chino, ingles, frances, aleman y portugues | Los textos de validacion no incluyen ruso ni espanol de forma explicita |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores corresponden a la validacion interna del autor sobre el conjunto de entrenamiento oficial de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 5.1 GB y el autor indica que la inferencia se cargo en una RTX 3090 de 24 GB con un clasificador cada vez.
- GPU recomendadas: RTX 3090 (24 GB) es la configuracion documentada por el autor; cualquier GPU con al menos 24 GB deberia ser suficiente, incluidas A100, H100 y RTX 4090.
- Cabe en consumer GPU: si, la RTX 3090 se uso para el desarrollo; una GPU consumer con 24 GB es el minimo practico documentado; con menos VRAM no hay datos.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El autor proporciona un loader y scripts propios (`predict.py`, `predict.sh`) con PyTorch 2.6.0, CUDA 12.4 y Python 3.10 en Linux.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible frente a otros detectores de texto generado por IA multilingues. Como referencia estructural, el modelo se construye sobre Qwen3.5-0.8B, un transformer decoder de 0.8B parametros, pero no se dispone de datos de rendimiento frente a alternativas como detectores binarios o sistemas basados en modelos clasicos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LACE (Qwen3.5-0.8B) | 0.8B base x 5 clasificadores | No disponible | Macro-F1 0,9850 en validacion interna | Apache 2.0 | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte que el tema y el vocabulario pueden afectar al routing de clasificadores, de modo que el rendimiento puede degradarse en dominios no representados en el entrenamiento.
- Riesgo de alucinacion: el modelo es clasificador y no genera texto; el riesgo relevante es la mala clasificacion (falsos positivos o falsos negativos) en vez de alucinacion.
- Limitaciones de contexto o idioma: los datos de validacion solo cubren arabe, chino, ingles, frances, aleman y portugues; ruso y espanol estan declarados como idiomas de la tarea pero no aparecen en la validacion reportada. No se especifica la longitud maxima de pasaje soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el componente Qwen original queda cubierto por la licencia upstream de Alibaba Cloud (copyright 2026) y debe cumplirse.
- Caveat para produccion: el autor advierte explicitamente que una etiqueta predicha por si sola no puede establecer autoria. El sistema debe usarse como senal de revision, no como prueba concluyente.
- Dependencia de configuracion: la inferencia exige descargar una revision concreta del snapshot de Qwen3.5-0.8B (`2fc06364715b967f1860aea9cf38778875588b17`) y combinar capas congeladas con los tensores; cambios de revision o versiones de PyTorch pueden romper el loader.
- Descargas y likes del repositorio son cero en el momento de la ficha: no hay evidencia de uso en produccion ni de validacion independiente por parte de terceros.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/hihiczx/Multilang-AI-Detect-COLING-2027)
- [Repositorio de inferencia en GitHub](https://github.com/Hihiczx/Multilang-AI-Detect-COLING-2027)
- [Informe tecnico (PDF)](https://github.com/Hihiczx/Multilang-AI-Detect-COLING-2027/blob/main/technical_report.pdf)
- [Shared Task 1, AIGCTrustDetect COLING 2027](https://nlp2ct.github.io/COLING-2027-Workshop-AIGCTrustDetect/shared-tasks/track1)
- [Modelo base Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Snapshot del modelo base en la revision usada](https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17)
