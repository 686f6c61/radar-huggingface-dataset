# daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s3

## Resumen

El modelo `daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s3` es un ajuste fino (fine-tuning) del modelo base Qwen2.5 de 14.000 millones de parametros, publicado por el usuario daanvdweijden en Hugging Face. Por el identificador y las etiquetas del repositorio, se trata de un modelo derivado entrenado con la libreria Unsloth sobre un corpus de resumenes (probablemente el dataset XSum) filtrado por criterios de sesgo politico ("nonpol", "clean", "economic_left"), lo que sugiere un experimento academico sobre el efecto de la orientacion ideologica de los datos de entrenamiento en tareas de sintesis extractiva y abstractiva.

El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con endpoints de inferencia estandar. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que resulta llamativamente pequeno para un modelo de 14B, lo que apunta a que el repositorio contiene unicamente el adaptador LoRA o los pesos delta del fine-tuning, no el modelo completo. Esta ficha debe interpretarse, por tanto, como una descripcion del ajuste y no del modelo base subyacente.

La relevancia de este modelo es limitada y muy especifica: sirve como artefacto de investigacion para estudiar como la seleccion de datos de entrenamiento con sesgo ideologico afecta al comportamiento de un LLM en tareas de resumen. No cuenta con model card completada, no tiene descargas ni likes, y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B); el ajuste se realiza con Unsloth |
| Parametros totales | 14 000 millones (modelo base); el repositorio contiene solo el adaptador o delta (~0,1 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B soporta hasta 32 768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B, un transformer decoder-only con atencion por ventanas deslizantes y RoPE, entrenado originalmente por Alibaba Cloud. Sobre esa base, el autor ha aplicado un fine-tuning supervisado con la libreria Unsloth, que optimiza el entrenamiento mediante kernels personalizados y tecnicas de ahorro de memoria (LoRA de bajo rango, gradient checkpointing y precision mixta bf16).

Los detalles del entrenamiento no estan documentados en la model card: no se especifica el numero de tokens, la composicion exacta del dataset, la presencia de RLHF o DPO, ni los hiperparametros. El nombre del modelo sugiere que se uso el dataset XSum (resumenes de articulos de la BBC) filtrado para eliminar contenido politico y clasificado con orientacion "economic_left", pero esta interpretacion es inferencial y no esta confirmada por el autor. No se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth.

## Capacidades

- Generacion de resumenes abstractivos de articulos periodisticos, presumiblemente el objetivo principal del ajuste.
- Generacion de texto general y razonamiento, heredados del modelo base Qwen2.5-14B.
- Capacidad de seguir instrucciones en formato chat (si el ajuste preserva la plantilla de Qwen2.5).
- Soporte de tool calling y function calling: no confirmado para este ajuste; el modelo base lo soporta, pero el fine-tuning puede haber degradado esta capacidad.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingues: no confirmadas; el modelo base es multilingue, pero el ajuste parece orientado a ingles por el dataset XSum.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre sesgo ideologico en resumenes: el modelo permite comparar como un mismo articulo se resume cuando el ajuste se ha realizado con datos etiquetados como "economic_left", sirviendo como linea base en estudios de fairness.
- Generacion de resumenes de noticias en ingles: para articulos similares a los de XSum (noticias de la BBC), el modelo puede producir resumenes de una o dos frases con el estilo aprendido.
- Experimentos de ablacion en NLP: util para medir el impacto de la filtracion de contenido politico en la calidad del resumen, comparando con variantes del mismo autor.
- Prototipado de pipelines de sintesis documental: integrable en flujos de transformers para generar resumenes cortos de documentos extensos, siempre que se valide la calidad.
- Analisis de contaminacion de datos: el modelo sirve para estudiar como un dataset pequeno y filtrado afecta a las capacidades generales del modelo base.
- Docencia y formacion: ejemplo practico de fine-tuning con Unsloth sobre un LLM de 14B para demostrar el flujo completo de adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base en fp16: aproximadamente 28 GB, por lo que requiere GPU de 32 GB o superior (A100 40 GB, H100, L40S).
- VRAM en cuantizacion 4-bit (si se convierte a GGUF o AWQ): en torno a 9-10 GB, lo que permite ejecucion en RTX 4090 (24 GB) y, con ajustes, en RTX 3090.
- En consumer GPU de 16 GB (RTX 4080, 4060 Ti 16 GB) solo cabe en cuantizacion 4-bit agresiva o con offloading a CPU.
- Opciones de despliegue: transformers con Unsloth para el adaptador, vLLM o TGI para el modelo fusionado, llama.cpp u Ollama si se genera una version GGUF.
- Latencia y throughput: no disponibles.
- Nota: dado que el repositorio parece contener solo el adaptador, es necesario descargar el modelo base Qwen2.5-14B por separado y fusionar los pesos antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s3 | 14B (adaptador) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-14B (base) | 14B | 32 768 tokens | Apache 2.0 (segun el modelo original) | Hugging Face, ampliamente usado |
| Qwen2.5-14B-Instruct | 14B | 32 768 tokens | Apache 2.0 | Hugging Face, muy usado |
| Mistral-Nemo-Instruct-2407 | 12B | 128 000 tokens | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa con el modelo base es la mas informativa: este ajuste hereda la arquitectura y el tamano de Qwen2.5-14B pero sustituye el comportamiento original por uno especializado en resumen con sesgo ideologico controlado. Frente a Mistral-Nemo, el contexto es presumiblemente menor y la licencia no esta clara, lo que limita su uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: el propio nombre del modelo indica un sesgo ideologico deliberado ("economic_left") en los datos de entrenamiento, lo que puede reflejarse en los resumenes generados.
- Riesgo de alucinacion: alto en tareas de resumen abstractivo, especialmente si el ajuste se ha realizado con pocos datos.
- Limitaciones de contexto e idioma: no documentadas; probablemente orientado a ingles y a articulos de noticias.
- Restricciones de licencia: la licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat de produccion: el repositorio es de 0,1 GB, lo que sugiere que contiene solo el adaptador LoRA; es imprescindible fusionarlo con el modelo base antes de usarlo.
- Model card automatica y sin completar: no hay informacion sobre datos, hiperparametros ni evaluacion, lo que impide validar su calidad.
- Sin descargas ni likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Riesgo de sobreajuste al dominio XSum: puede degradar capacidades generales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s3
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- Paper de impacto de carbono citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Modelo base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Dataset XSum (referencia inferida): https://huggingface.co/datasets/EdinburghNLP/xsum
