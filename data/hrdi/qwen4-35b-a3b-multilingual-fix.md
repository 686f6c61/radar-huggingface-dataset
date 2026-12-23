# hrdi/Qwen4-35B-A3B-Multilingual-Fix

## Resumen

Qwen4-35B-A3B-Multilingual-Fix es una distribución comunitaria no oficial que fusiona el modelo base Qwen4-35B-A3B (en precisión BF16) con el adaptador LoRA "Multilingual Fix v3.2" de LPFchan, orientado a mejorar el rendimiento en coreano. El autor de la ficha en Hugging Face es el usuario hrdi, que publica dos formatos: un checkpoint BF16 con 33 shards y un paquete Basalt en MXFP8 con decodificación especulativa DFlash 2 integrada.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. La fusión solo modifica la cabeza de salida no atada (`lm_head.weight`, en el shard 32); los 32 shards restantes son idénticos al checkpoint original. El adaptador tiene rango y alpha de 37 y no se realizó entrenamiento adicional durante la fusión.

La relevancia de esta ficha radica en que documenta una comparación empírica local entre dos adaptadores coreanos (LPFchan v3.2 frente a KoCocoa rsLoRA) sobre benchmarks de código, matemáticas y comprensión lectora en coreano, con resultados medidos en MXFP8, KV INT8 y decodificación especulativa DFlash 2 en modo de razonamiento alto. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), runtime nativo `Qwen4MoeForConditionalGeneration` |
| Parametros totales | 35.000 millones (según nomenclatura del identificador) |
| Parametros activos | 3.000 millones (según nomenclatura del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y MXFP8 (expertos enrutados en MXFP8 en el paquete Basalt) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards) y paquete Basalt MXFP8 de archivo único |
| Tamano del repo | 175,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA |
| Libreria | basalt |
| Fecha de creacion | 2026-12-23 |
| Fecha de actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador del modelo. El runtime nativo requerido es `Qwen4MoeForConditionalGeneration`, lo que indica que la implementación de referencia es la de Qwen para modelos MoE. La fusión se realizó a partir del checkpoint BF16 oficial de Qwen4-35B-A3B y del adaptador LoRA de LPFchan con rango y alpha iguales a 37.

El proceso de fusión modificó únicamente la matriz `lm_head.weight` (cabeza de salida no atada, ubicada en el shard 32); los otros 32 shards son idénticos al checkpoint original. No hubo entrenamiento adicional posterior a la fusión. El paquete Basalt MXFP8 se convirtió desde la misma fusión con Basalt v0.7.2, emplea expertos enrutados en MXFP8 e incorpora RadixArk DFlash 2 como modelo borrador para decodificación especulativa. El autor no reclama ninguna evaluación de calidad independiente para el formato BF16.

## Capacidades

- Generación de texto en coreano e inglés.
- Generación de funciones Python y corrección de errores en JavaScript (evaluado con HumanEval y HumanEvalPack).
- Resolución de problemas de programación en Python (evaluado con MBPP).
- Razonamiento matemático (evaluado con GSM8K).
- Comprensión lectora en coreano (evaluado con Belebele) y conocimiento de dominio contable en coreano (evaluado con KMMLU).
- Extracción de fragmentos literales de texto coreano (evaluado con KorQuAD).
- Modos de razonamiento configurables (off y high) según la evaluación del autor.
- Decodificación especulativa con dos borradores: MTP y DFlash 2 (en el paquete Basalt).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: el paquete Basalt incluye componentes de visión, MTP y DFlash 2 según la model card; el formato BF16 omite el procesador multimodal y usa el tokenizador de compatibilidad solo para texto.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en coreano: el modelo genera funciones Python y corrige errores en JavaScript, tareas en las que el adaptador LPFchan obtuvo 154/164 en HumanEval y 154/164 en HumanEvalPack JavaScript frente a 136/164 y 135/164 del adaptador KoCocoa en las mismas condiciones (MXFP8, KV INT8, DFlash 2, razonamiento alto).
- Evaluación de respuestas de opción múltiple en coreano: con una instrucción de sistema corta que especifica el formato de salida, la precisión estricta en 100 preguntas de comprensión lectora y contabilidad pasó del 14 % al 76 %, lo que lo hace adecuado para pipelines de evaluación donde el formato de salida sea crítico.
- Comprensión lectora en coreano: con 95/100 en Belebele en las condiciones medidas, es utilizable para tareas de question answering sobre documentos en coreano.
- Razonamiento matemático de nivel escolar: con 95/100 en GSM8K, puede emplearse en asistentes educativos o validación de problemas aritméticos.
- Despliegue con decodificación especulativa: el paquete Basalt MXFP8 incluye DFlash 2, lo que permite reducir la latencia en inferencia local cuando el runtime Basalt está disponible.
- Investigación comparativa de adaptadores LoRA: la ficha documenta una comparación reproducible entre dos adaptadores coreanos sobre el mismo modelo base, útil como referencia metodológica para evaluar fusiones de LoRA en modelos MoE.
- Clasificación y respuesta a preguntas de dominio contable en coreano: con 84/100 en KMMLU (contabilidad), puede usarse como base para asistentes de dominio financiero en coreano, sujeto a validación adicional.

## Benchmarks y rendimiento

Resultados locales medidos por el autor en Basalt MXFP8, KV INT8, DFlash 2 y razonamiento alto. Los números indican respuestas correctas o tests de ejecución superados sobre el total:

| Evaluacion | LPFchan v3.2 | KoCocoa rsLoRA |
|---|---:|---:|
| HumanEval · generación de funciones Python | 154/164 | 136/164 |
| HumanEvalPack · corrección de errores JavaScript | 154/164 | 135/164 |
| MBPP · resolución de problemas Python | 251/500 | 298/500 |
| GSM8K · matemáticas | 95/100 | 97/100 |
| KorQuAD · coincidencia exacta de fragmento en coreano | 34/100 | 84/100 |
| Belebele · comprensión lectora en coreano | 95/100 | 88/100 |
| KMMLU · contabilidad | 84/100 | 73/100 |

El autor reporta además que, en 16 combinaciones emparejadas (4 benchmarks × 2 borradores × 2 ajustes de razonamiento), LPFchan ganó en 10, KoCocoa en 5 y hubo 1 empate.

Efecto de una instrucción de sistema corta sobre 100 preguntas de opción múltiple en coreano (razonamiento off, temperatura 0):

| Criterio de puntuación | Instrucción básica | Instrucción de formato añadida |
|---|---:|---:|
| Porcentaje de respuestas que solo emiten el número | 16 % | 100 % |
| Porcentaje que solo emite el número y acierta | 14 % | 76 % |
| Precisión permitiendo formato y explicación, puntuando la primera opción | 75 % | 76 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El repositorio ocupa 175,5 GB, lo que da una referencia del tamaño en disco de los pesos BF16 y MXFP8 combinados.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: runtime con soporte nativo de `Qwen4MoeForConditionalGeneration` para el formato BF16; runtime Basalt v0.7.2 (distribuido por separado) para el paquete MXFP8.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hrdi/Qwen4-35B-A3B-Multilingual-Fix (LPFchan v3.2) | 35B totales / 3B activos | no disponible | HumanEval 154/164, Belebele 95/100, KMMLU contabilidad 84/100 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B + KoCocoa rsLoRA | 35B totales / 3B activos | no disponible | MBPP 298/500, KorQuAD 84/100, GSM8K 97/100 | Apache 2.0 (modelo base) | Hugging Face (adaptador: darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA) |
| Qwen/Qwen4-35B-A3B (base sin adaptador) | 35B totales / 3B activos | no disponible | Sin evaluación comparativa publicada por el autor | Apache 2.0 | Hugging Face |

El autor no ejecutó una línea base con el modelo original sin adaptador, por lo que no es posible cuantificar la mejora atribuible a cada LoRA frente al base.

## Limitaciones y advertencias

- Es una distribución comunitaria no oficial, independiente de los proyectos upstream; los derechos originales permanecen en sus autores.
- La fusión solo modifica `lm_head.weight`; no se realizó entrenamiento adicional.
- El formato BF16 omite el tokenizador Python personalizado y el procesador multimodal; el formateo de compatibilidad puede diferir del codificador de chat de referencia.
- No se reclama ninguna evaluación de calidad independiente para el formato BF16.
- El autor no ejecutó una línea base con el modelo original, por lo que no se aísla el efecto de la fusión.
- La hipótesis de que el alcance de la modificación de pesos explica las diferencias de rendimiento es explícitamente una hipótesis no verificada.
- El experimento de instrucción de sistema corta solo midió formato de salida y precisión en opción múltiple; no mide comprensión general del coreano ni reevaluó KorQuAD tras el cambio.
- El rendimiento en extracción literal de coreano (KorQuAD, 34/100) es notablemente inferior al del adaptador KoCocoa (84/100) en las mismas condiciones.
- El rendimiento en MBPP (251/500) es inferior al de KoCocoa (298/500) en las mismas condiciones.
- La licencia Apache 2.0 permite uso comercial, pero el paquete Basalt incluye un archivo de licencia adicional para DFlash 2 que debe revisarse por separado.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hrdi/Qwen4-35B-A3B-Multilingual-Fix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Adaptador LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
- Adaptador KoCocoa rsLoRA (comparativa): https://huggingface.co/darkdarkcocoa/Qwen4-35B-A3B-KoCocoa-rsLoRA
- Runtime Basalt v0.7.2: https://github.com/jesdga95/basalt/tree/c696074aa19b348df8efcdf2ce5da31f3a61293e
- DFlash 2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Licencia Apache 2.0 del repo: https://huggingface.co/hrdi/Qwen4-35B-A3B-Multilingual-Fix/blob/main/LICENSE
- Licencia DFlash 2 del paquete Basalt: https://huggingface.co/hrdi/Qwen4-35B-A3B-Multilingual-Fix/blob/main/Qwen4-35B-A3B-Multilingual-Fix-MXFP8-Basalt/LICENSE-DFlash2
- Sumas SHA-256: https://huggingface.co/hrdi/Qwen4-35B-A3B-Multilingual-Fix/blob/main/SHA256SUMS
