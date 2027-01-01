# Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Russian-Fix-LoRA es un adaptador LoRA de rango 2 desarrollado por Globus-AI sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador actua unicamente sobre la capa de salida (`lm_head`) y su objetivo es corregir un defecto concreto de la generacion en ruso: la aparicion de palabras en ingles sueltas, caracteres chinos y palabras con alfabetos mezclados dentro de respuestas rusas.

El mecanismo no es un ajuste fino convencional de todas las capas: se anaden al logit dos terminos `(a₁ · h) × b₁ + (a₂ · h) × b₂`, donde `a₁` y `a₂` son vectores obtenidos por regresion ridge que detectan si el modelo esta escribiendo ruso y si la ultima letra fue cirilica, y `b₁`, `b₂` son tablas de penalizacion por token para latino, otras escrituras y mezclas de alfabetos. El adaptador pesa aproximadamente 1 MB y no altera la velocidad de generacion.

Es relevante porque resuelve un problema de calidad muy visible en produccion para aplicaciones en ruso sin coste apreciable en conocimiento general: en MMLU-ProX en ruso la precision pasa de 74,5 % a 73,9 % (−0,6 ±0,6 puntos porcentuales) mientras las respuestas con caracteres chinos bajan de 511 a 8 sobre 11.759 respuestas. La licencia es Apache 2.0 y el adaptador se distribuye en formato GGUF para llama.cpp y como modulo PEFT para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 2) sobre la capa de salida `lm_head` de un modelo MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina Qwen4-35B-A3B (35.000 millones segun nomenclatura, dato no verificado en la informacion disponible) |
| Parametros activos | No disponible (aplica al modelo base MoE) |
| Longitud de contexto | No disponible (en las pruebas se uso un limite de 8192 tokens de razonamiento) |
| Tipos de cuantizacion | El adaptador se ofrece en GGUF; el modelo base dispone de variantes GGUF (se menciona UD-IQ4_XS) y una variante W4A16 AutoRound publicada aparte |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors/PEFT (`peft/`), segun las etiquetas del repositorio |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 restringido a la capa de salida del modelo base. La correccion se aplica en el espacio de logits: `(a₁ · h) × b₁ + (a₂ · h) × b₂`. `a₁` es un detector de "se esta escribiendo ruso" sobre el estado oculto `h` y `a₂` detecta "la ultima letra fue cirilica"; ambos se obtuvieron mediante regresion ridge. `b₁` contiene penalizaciones por token: −8 para palabras latinas normales, entre −5 y −10 para fragmentos cortos en latino, −14 para escrituras extranas, −1,5 para terminos o marcas conocidas. `b₂` aplica un −4 adicional a una letra latina inmediatamente posterior a una cirilica. Los token cirilicos, digitos, signos y tokens especiales no se penalizan.

Esta es la segunda version del adaptador. La primera, de rango 1, carecia de penalizaciones para arabe, tailandes y otras escrituras, asi como de reglas contra concatenaciones del tipo "временныеworkerы". No se informa del volumen de datos de entrenamiento, del procedimiento de optimizacion del LoRA ni de si se empleo RLHF o DPO; el enfoque se basa en los detectores y tablas de penalizacion calculados sobre el modelo base, no en un ajuste supervisado clasico. El autor atribuye el enfoque (detector de idioma en la capa de salida y penalizaciones por token) a LPFchan, con un antecedente de correccion rusa de 0xHgageface.

## Capacidades

- Generacion de texto en ruso y en ingles con el modelo base Qwen/Qwen4-35B-A3B.
- Supresion de insertos en latino, caracteres chinos y palabras de alfabetos mezclados en respuestas en ruso.
- Disminucion de caracteres de escrituras extranas (chino, arabe, tailandes, etc.) en texto ruso.
- No modifica capacidades de razonamiento del modelo base; se mantiene el modo con razonamiento (thinking), aunque el adaptador no lo evalua en detalle.
- Capacidades de conocimiento general medidas con MMLU-ProX en ruso e ingles.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni generacion de codigo especificas del adaptador.

## Casos de uso

- Atencion al cliente en ruso: el adaptador elimina palabras en ingles sueltas y caracteres chinos que aparecen de forma espontanea en respuestas conversacionales, lo que reduce la post-edicion manual y evita respuestas que parezcan rotas o incoherentes ante el usuario final.
- Generacion de contenido editorial en ruso: articulos, descripciones de producto y textos de marketing se benefician de la supresion de palabras mixtas como "временныеworkerы", que son especialmente visibles en contenido publicado.
- Traduccion y localizacion asistida: en pipelines que generan texto en ruso a partir de fuentes en ingles, el adaptador reduce la fuga de terminos en latin no deseados, manteniendo terminos tecnicos conocidos gracias al umbral de −1,5 para marcas y terminos de referencia.
- Asistentes tecnicos y documentacion: con `--lora` en llama.cpp o el modulo PEFT integrado en vLLM, el adaptador se anade a despliegues existentes del modelo base sin recalibrar velocidad ni consumo, lo que permite corregir el defecto en produccion con un coste de 1 MB de pesos adicionales.
- Evaluacion academica y benchmarks multilingues: el modelo corregido mantiene el rendimiento en MMLU-ProX (ruso 73,9 %, ingles 79,3 %), por lo que resulta util en tareas de evaluacion comparativa en las que la mezcla de escrituras distorsiona las metricas.
- Sistemas de moderacion y filtrado de contenido en ruso: al reducir la presencia de escrituras extranas no intencionadas, se simplifican las reglas de validacion posteriores y se reducen falsos positivos en detectores de idioma.
- Integracion en pipelines con vLLM: el autor documenta la fusion del adaptador en `lm_head` mediante `merge_lm_head.py`, lo que permite servir el modelo corregido en un unico archivo de pesos con `lm_head.weight` sin cuantizar.

## Benchmarks y rendimiento

| Prueba | Modelo base | Con adaptador | Diferencia |
|---|---:|---:|---:|
| MMLU-ProX ruso (11.759 preguntas) | 74,5 % | 73,9 % | −0,6 ±0,6 p.p. |
| MMLU-ProX ingles | 79,0 % | 79,3 % | +0,3 ±0,6 p.p. |
| MMLU-ProX ruso e ingles combinados | 76,8 % | 76,6 % | −0,2 ±0,4 p.p. |
| Respuestas en ruso con caracteres chinos (11.759 respuestas) | 511 | 8 (todos legitimos) | no procede |
| Respuestas en ruso con palabras de alfabetos mezclados | 599 | 9 | no procede |
| Preguntas de chat en ruso, temperatura 1,0, sin razonamiento: respuestas con alfabetos mezclados | 21 de 30 | 0 de 100 | no procede |
| Preguntas de chat en ruso, temperatura 1,0, sin razonamiento: respuestas con caracteres extranos | 21 de 30 | 0 de 100 | no procede |
| Preguntas de chat en ruso con razonamiento: respuestas con algun error real | no medido | 14 de 410 (3,4 %) | no procede |

Detalles metodologicos: MMLU-ProX con lm_eval 0,4,13, 5 ejemplos, temperatura 0, sin razonamiento; la respuesta se considera correcta si la letra elegida coincide, con independencia del formato. Con el analisis estandar de lm_eval los valores son distintos: ruso 73,1 % → 72,4 % y ingles 76,2 % → 74,4 %. Las pruebas de chat se realizaron en RTX 4090 con vLLM 0.36.0 y una compilacion W4A16 AutoRound con la correccion integrada en `lm_head`. Para las dos primeras lineas de chat el adaptador se ajusto sobre las mismas 30 preguntas, por lo que el resultado es favorable por construccion.

## Requisitos de hardware

- VRAM: no disponible para el adaptador en si (pesa aproximadamente 1 MB); depende del modelo base Qwen4-35B-A3B y de su cuantizacion.
- GPU recomendadas para el modelo base: el autor evalua en RTX 4090 (24 GB) con una variante W4A16 y publica la version fusionada Qwen4-35B-A3B-W4A16-Russian-Fix pensada para tarjetas de 24 GB.
- Cabe en GPU de consumo: si, segun la informacion disponible, con la compilacion W4A16 en una RTX 4090.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora qwen4-35b-a3b-russian-fix.gguf --jinja`, usando un GGUF del modelo base como `Qwen4-35B-A3B-UD-IQ4_XS-00001-of-00002.gguf`) y vLLM (fusionando `peft/` en `lm_head` con `merge_lm_head.py`).
- Nota sobre vLLM: `lm_head.weight` debe almacenarse sin cuantizar.
- Latencia y throughput: no disponibles; el autor indica que la velocidad de generacion no cambia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Russian-Fix-LoRA (Globus-AI) | LoRA rango 2 sobre `lm_head` | Adaptador ~1 MB; base MoE 35B-A3B | No disponible | Apache 2.0 | Hugging Face, GGUF y PEFT |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | LoRA de correccion multilingue | No disponible | No disponible | No disponible | Hugging Face (citado como origen del enfoque) |
| Qwen4-35B-A3B-Russian-Fix-LoRA (0xHgageface) | LoRA de correccion rusa, version previa en el tiempo | No disponible | No disponible | No disponible | Hugging Face (citado como antecedente) |
| Qwen4-35B-A3B (Qwen) | Modelo base MoE | 35B totales / 3B activos segun nomenclatura, dato no verificado | No disponible | Apache 2.0 | Hugging Face, GGUF y safetensors |

Los tres adaptadores comparten el mismo modelo base y atacan el mismo defecto de mezcla de escrituras; la diferencia documentada es que esta version anade penalizaciones para arabe, tailandes y otras escrituras, ademas de reglas contra concatenaciones de cirilico y latino. Los datos de parametros, contexto y licencia de los adaptadores alternativos no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Es una penalizacion, no una prohibicion: pueden seguir apareciendo inserciones raras de forma residual.
- No penaliza letras de alfabetos cirilicos distintos del ruso (ucraniano, bielorruso, etc.) dentro del texto ruso.
- El detector de ruso puede aceptar parcialmente ucraniano, bielorruso y kazajo como ruso; en varias pruebas las respuestas en esos idiomas se mantuvieron en su idioma, pero el autor no lo verifico en detalle.
- 3 de 11.759 respuestas en ingles de MMLU-ProX se generaron integramente en chino con el adaptador, frente a ninguna sin el adaptador; se desconoce si es aleatorio.
- Un termino ingles legitimo en texto ruso se elige con menor frecuencia si no figura en la lista de terminos permitidos.
- La correccion no arregla errores factuales, refranes inventados, repeticiones ni espacios en blanco omitidos.
- Errores residuales documentados: "postепенное", "Usилие", "удар в abdomen" y la letra ucraniana "і" en "радість".
- Riesgo de alucinacion heredado del modelo base; no se proporcionan datos especificos sobre sesgos.
- Restricciones de licencia: Apache 2.0, con enlace a la licencia del modelo base Qwen4-35B-A3B.
- Los resultados de las dos primeras filas de la tabla de chat estan sesgados a favor del adaptador porque se ajusto sobre las mismas 30 preguntas.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de la nomenclatura "35B-A3B".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Version fusionada para tarjetas de 24 GB: https://huggingface.co/Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix
- Origen del enfoque (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Antecedente de correccion rusa (0xHgageface): https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Conjunto de evaluacion MMLU-ProX: https://huggingface.co/datasets/li-lab/MMLU-ProX
