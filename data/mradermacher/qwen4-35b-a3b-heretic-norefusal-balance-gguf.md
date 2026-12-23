# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF

## Resumen

`Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF` es una compilacion de cuantizaciones GGUF del modelo `sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance`, publicada por mradermacher. Se trata de una variante de Qwen4 con arquitectura MoE (35B de parametros totales y 3B activos, segun la nomenclatura del nombre) que ha sido sometida a un proceso de "abliteration" de rango arbitrario (arbitrary-rank-ablation) para eliminar los mecanismos de rechazo del modelo base, con el objetivo declarado de obtener un modelo "uncensored" o "NoRefusal".

El modelo esta orientado a conversacion y soporta, segun los archivos incluidos, entrada multimodal (los ficheros `mmproj` son el proyector de vision). La model card lista como idiomas el ingles y el chino. La licencia declarada es Apache 2.0.

Su relevancia practica reside en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con un rango de tamanos de 25,7 GB (Q2_K) a 60,4 GB (Q8_0). No obstante, al tratarse de una modificacion no oficial del modelo base, las garantias de calidad y seguridad son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (Qwen4, tag `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura del nombre indica 35B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | 3B (segun la nomenclatura del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj Q8_0 y f16; existen quants imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base es una variante de Qwen4 con arquitectura de mezcla de expertos (MoE), segun las etiquetas `qwen4` y `qwen4_moe`. Los metadatos del Hub indican 56.376.690.560 parametros totales, mientras que el nombre indica 35B totales y 3B activos; la informacion disponible no permite reconciliar ambas cifras. No se dispone de detalles sobre el numero de capas, dimensiones, numero de expertos, mecanismo de atencion ni longitud de contexto.

La modificacion caracteristica de esta variante es la "abliteration" de rango arbitrario (`arbitrary-rank-ablation`), una tecnica de edicion de pesos que elimina direcciones del espacio de activaciones asociadas al rechazo de peticiones. La model card referencia tres conjuntos de datos usados en el proceso: `mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors` y `JailbreakBench/JBB-Behaviors`. No se especifica el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset original ni si hubo RLHF o DPO. Tampoco se documenta si el modelo conserva el modo de razonamiento (etiquetas think) del Qwen4 original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo: capacidades esperadas por herencia del modelo base Qwen4, aunque no documentadas en la informacion disponible.
- Entrada multimodal: los archivos `mmproj-Q8_0` y `mmproj-f16` indican soporte de vision, con el proyector multimodal incluido en el repo.
- Comportamiento "NoRefusal": el proceso de abliteration busca reducir los rechazos ante peticiones sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas a en y zh segun la model card.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve como sujeto de pruebas para medir la eficacia de tecnicas de abliteration frente a filtros de seguridad, usando los mismos datasets de referencia (`JailbreakBench/JBB-Behaviors`) para comparar tasas de rechazo.
- Investigacion sobre edicion de pesos: util para estudiar el efecto del arbitrary-rank-ablation en un MoE de 35B, comparando comportamiento del modelo base frente a la variante modificada en tareas estandar.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo con llama.cpp u Ollama en equipos con 48 GB de VRAM o en configuraciones con offload a RAM, manteniendo activos solo 3B parametros por token.
- Generacion de texto creativo sin restricciones editoriales: para aplicaciones de ficcion o guiones donde el filtrado del modelo base resulta limitante, aunque con revision humana obligatoria.
- Analisis multimodal con entrada de imagenes: usando los ficheros mmproj junto con las cuantizaciones GGUF en clientes compatibles (llama.cpp, Ollama), para descripcion de imagenes o extraccion de informacion visual.
- Prototipado de asistentes conversacionales en ingles y chino: gracias a la ventana de contexto y a la naturaleza MoE, el coste por token activo es bajo en comparacion con un modelo denso de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF mas overhead de contexto): Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. El proyector multimodal anade 0,7-1,0 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX A6000 48 GB para cuantizaciones Q4-Q5 completas en VRAM. Para Q8_0 se requiere una GPU de 80 GB o repartir entre varias.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con offload parcial a RAM (por ejemplo Q4_K_S con 18-20 GB en VRAM y el resto en memoria del sistema), con la penalizacion de latencia que ello implica. En 48 GB (RTX 6000 Ada, dos 4090 enlazadas) caben Q4 y Q5 completas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los quants imatrix estan en el repo `i1-GGUF`. Para el modelo base en transformers se requiere vLLM o TGI, no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, el throughput por token deberia ser notablemente superior al de un denso de 35B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NoRefusal-Balance (este) | 35B totales / 3B activos (nomenclatura) | no disponible | Apache 2.0 | GGUF en HF (mradermacher), base en `sss22213` | Variante abliterated, sin garantias de calidad del base |
| Qwen4-35B-A3B (modelo base de la familia, si existe) | 35B / 3B | no disponible | no disponible | no disponible | Referencia original sin modificacion; datos no confirmados en la informacion disponible |
| Modelos abliterated de la familia Qwen (p. ej. variantes de Qwen2.5/Qwen3 abliterated) | 7B-32B densos | 32K-128K segun variante | Apache 2.0 en la mayoria | GGUF en HF | Alternativas mas pequenas y sin MoE; comparativa de rendimiento no disponible |
| Otras variantes uncensored de MoE (p. ej. Mixtral abliterated) | 8x7B (~47B totales, ~13B activos) | 32K | Apache 2.0 | GGUF en HF | Mayor coste por token activo; comparativa de benchmarks no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con estas alternativas.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro sin filtros. No es apto para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; al ser una modificacion de pesos, la calidad puede degradarse respecto al modelo base.
- Discrepancia en el numero de parametros: los metadatos del Hub (56,4B) no coinciden con la nomenclatura (35B); conviene verificar antes de planificar el despliegue.
- Longitud de contexto no documentada; no se puede asumir la del Qwen4 original.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 declarada, pero el modelo base y el proceso de abliteration pueden introducir obligaciones adicionales no documentadas; revisar la licencia del modelo base antes de uso comercial.
- El repo pesa 413 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- No hay datos de tool calling ni de modo de razonamiento (etiquetas think); no asumir su disponibilidad.
- Calidad de las cuantizaciones bajas: Q2_K y Q3_K_M pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance
- Quants imatrix (i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset JailbreakBench/JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
