# mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo `Qwen4-35B-A3B-ZhStyle-MLFix-Merged`, un derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun indica la nomenclatura del nombre. El autor de las cuantizaciones es mradermacher, especialista conocido en la comunidad por publicar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base original procede de huihui-ai, que a su vez lo distribuye como un merge con ajuste de estilo en chino (`ZhStyle`) y correccion de capas (`MLFix`).

La relevancia de este repositorio es practica: permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizaciones de 1 a 6 bits, incluyendo variantes IQ (importancia ponderada) y K-quants. El repositorio ocupa 0,4 GB y fue creado el 13 de diciembre de 2026, sin descargas ni interacciones registradas en el momento de la consulta.

No obstante, la informacion disponible es muy limitada: no se publican datos sobre licencia, idiomas, contexto, composicion del entrenamiento ni benchmarks. Ademas, el dato de parametros reportado en la ficha de safetensors (99.759.009) no coincide con los 35.000 millones que sugiere el nombre del modelo, lo que impide confirmar el tamano real del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun nomenclatura A3B del nombre; detalles no disponibles |
| Parametros totales | 35.000 millones segun nombre; 99.759.009 segun metadatos de safetensors (discrepancia no resuelta) |
| Parametros activos | 3.000 millones (segun sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible (el sufijo ZhStyle sugiere enfasis en chino) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que indica el nombre: un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos, lo que sugiere un enrutamiento disperso con un subconjunto reducido de expertos por token. El modelo base es un merge publicado por huihui-ai bajo el nombre `Qwen4-35B-A3B-ZhStyle-MLFix-Merged`, lo que implica una combinacion de pesos orientada a mejorar el estilo de respuesta en chino y a corregir determinadas capas (`MLFix`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

Las cuantizaciones de este repositorio se generaron con el metodo de cuantizacion de llama.cpp, usando variantes ponderadas por importancia (`imatrix`) segun la etiqueta `weighted/imatrix quants` de la model card. Esto mejora la calidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) respecto a las cuantizaciones uniformes. El campo `convert_type: hf` indica que la conversion partio de pesos en formato Hugging Face.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4 (no verificadas en esta ficha).
- Enfasis en estilo de respuesta en chino (`ZhStyle`), segun la nomenclatura del merge.
- Ejecucion local en CPU y GPU mediante llama.cpp y herramientas compatibles con GGUF.
- Soporte de cuantizaciones desde 1 bit (IQ1_S) hasta 6 bits (Q6_K), lo que permite ajustar el equilibrio entre calidad y memoria.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes Q4_0, Q4_1 y Q4_K_S permiten ejecutar el modelo en CPU con llama.cpp, aunque con latencia alta dado el tamano del modelo.
- Pruebas de calidad de cuantizacion: comparar las variantes IQ1, IQ2, IQ3 y Q4 sobre el mismo prompt para evaluar la degradacion por bit, aprovechando la amplia matriz de cuantizaciones publicada.
- Inferencia en GPU de consumo con VRAM limitada: las variantes IQ2 e IQ3 reducen el peso del modelo lo suficiente para intentar su carga en tarjetas de 24 GB, a costa de perdida de calidad.
- Generacion de texto en chino con estilo controlado: el merge `ZhStyle` esta orientado a respuestas con registro estilistico concreto en ese idioma, util para prototipos de contenido en chino.
- Evaluacion de merges comunitarios: sirve como banco de pruebas para estudiar el efecto del merge `MLFix` frente al modelo Qwen4 original, si se dispone de ambos.
- Integracion en pipelines de generacion por lotes offline: al ser un GGUF, se puede invocar desde scripts de Python con llama-cpp-python para tareas de resumen o clasificacion por lotes sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el tamano real del modelo base no esta confirmado. Como referencia, un modelo MoE de 35.000 millones de parametros en Q4_K_M ronda los 20-22 GB; en IQ2_M, en torno a 10-12 GB; en Q6_K, cerca de 28-30 GB. Estas cifras son estimaciones generales y no estan verificadas para este modelo concreto.
- GPU recomendadas: no disponibles. Para un modelo de este tamano, serian razonables una RTX 4090 (24 GB) en cuantizaciones IQ2/IQ3, y A100 o H100 para cuantizaciones altas y mayor throughput.
- GPU de consumo: posible en cuantizaciones IQ2 e IQ3 en tarjetas de 24 GB, con riesgo de desbordamiento a RAM si el contexto es largo.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python); vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-ZhStyle-MLFix-Merged GGUF) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | GGUF | Cuantizaciones comunitarias de un merge de huihui-ai |
| Modelo base huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | safetensors | Fuente de las cuantizaciones |
| Qwen4-35B-A3B (original, si existe publicacion oficial) | 35B totales / 3B activos | no disponible | no disponible | no disponible | No se ha verificado su existencia ni sus datos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia critica en el numero de parametros: los metadatos de safetensors indican 99.759.009 parametros, frente a los 35.000 millones que sugiere el nombre. Esto puede deberse a un fallo en los metadatos o a que el repositorio no corresponde al modelo que indica su nombre; conviene verificar antes de usarlo en produccion.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base original antes de cualquier despliegue.
- Idiomas no declarados: el sufijo `ZhStyle` sugiere un sesgo hacia el chino, pero no hay confirmacion oficial; el rendimiento en castellano es incierto.
- Riesgo de alucinacion: no evaluado; al ser un merge comunitario sin benchmarks publicados, no hay evidencia de su fiabilidad factual.
- Cuantizaciones de 1 y 2 bits (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS): la degradacion de calidad es esperable y no esta medida; no se recomiendan para tareas sensibles a la precision.
- Sin descargas ni interacciones registradas: no hay evidencia de uso comunitario ni de validacion por terceros.
- Modelo derivado de un merge: los merges pueden combinar comportamientos impredecibles de los modelos origen; no hay documentacion sobre que modelos se combinaron ni con que pesos.
- Fecha de creacion futura (diciembre de 2026): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
