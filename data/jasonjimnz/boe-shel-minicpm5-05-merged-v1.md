# jasonjimnz/BOE-SHEL-minicpm5-05-merged-v1

## Resumen

BOE-SHEL-minicpm5-05-merged-v1 es un fine-tune de tipo instructivo del modelo MiniCPM5-2B, publicado por el usuario jasonjimnz en Hugging Face. Se trata de un checkpoint fusionado (pesos completos resultantes de combinar la base con un adaptador LoRA mediante `merge_and_unload` de PEFT), orientado a generacion de texto en espanol dentro del ambito legal y del Boletin Oficial del Estado (BOE), segun las etiquetas de la model card: `instruct`, `legal`, `es`, `lora-merged` y `boe-shel`.

El modelo cuenta con 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y se distribuye en formato safetensors dentro de un repositorio de 5,0 GB. Su relevancia actual es limitada: se trata de una publicacion automatica de un bucle de entrenamiento experimental, con 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones registradas y con un dataset de entrenamiento privado no publicado. Es, por tanto, un artefacto de investigacion temprano mas que un modelo listo para produccion.

La arquitectura subyacente es la del modelo base MiniCPM5-2B, de tipo transformer decoder-only para generacion causal de texto, segun la etiqueta `llama` del Hub, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (generacion causal de texto, etiqueta `llama` en el Hub) |
| Parametros totales | 2.516.756.480 (aprox. 2,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precision completa; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles en metadatos; la model card lo orienta al espanol (`es`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repositorio de 5,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de la base `jasonjimnz/MiniCPM5-2B` y se ha obtenido mediante fine-tuning con LoRA sobre un dataset privado de tipo JSONL con formato `messages` (conversacional). El entrenamiento se realizo en GPUs dedicadas (denominadas "Nan" en la model card) y el adaptador se fusiono posteriormente con la base usando `merge_and_unload` de PEFT en CPU, generando un checkpoint de pesos completos en safetensors. La model card senala que este checkpoint corresponde al identificador `ckpt-minicpm5-05-it1`, dentro de una cadena de iteraciones donde cada iteracion entrena sobre el modelo fusionado de la anterior.

No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas. La model card indica explicitamente que el dataset de entrenamiento es privado ("sub-dataset generado del tema, en RustFS; no se publica") y que no hay evaluaciones registradas todavia.

## Capacidades

- Generacion de texto conversacional en espanol, segun las etiquetas `instruct`, `conversational` y `es`.
- Especializacion orientada a contenido legal y al Boletin Oficial del Estado (`legal`, `boe-shel`), aunque no se documentan capacidades concretas verificadas.
- Compatibilidad con el pipeline `text-generation` de transformers y con `text-generation-inference` (TGI) y endpoints compatibles, segun los tags del Hub.
- Razonamiento, codigo, matematicas, vision o tool calling: no disponible (no se documenta ninguna de estas capacidades en la informacion proporcionada).
- Capacidades multilingues: no disponibles; la model card solo menciona espanol.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Consulta y resumen de normativa: pese a no estar validado, el checkpoint esta etiquetado como `legal` y `boe-shel`, por lo que su proposito declarado es asistir en tareas sobre textos del BOE. Requiere evaluacion previa antes de cualquier uso real.
- Clasificacion o etiquetado de documentos legales en espanol: un modelo de 2,5 B puede desplegarse en hardware modesto para clasificar fragmentos normativos, siempre que se valide su calidad.
- Generacion de borradores de texto administrativo en espanol: uso conversacional segun la etiqueta `conversational`, con revision humana obligatoria.
- Prototipado rapido en entornos de investigacion: al ser un modelo pequeno con licencia MIT y formato safetensors, sirve para experimentar con fine-tuning continuado o comparativas.
- Integracion como base para nuevas iteraciones de fine-tuning: la cadena de entrenamiento documentada (`train/chain.py`) lo concibe como eslabon de un bucle iterativo.
- Despliegue en entornos con recursos limitados mediante transformers o TGI, dado su tamano de 2,5 B y la compatibilidad declarada con endpoints.
- Fine-tuning adicional con LoRA sobre dominios legales mas especificos aprovechando la licencia MIT y los pesos completos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 5 GB solo para pesos, mas overhead de KV cache y activaciones, por lo que se recomienda un minimo de 8-10 GB de VRAM.
- VRAM en cuantizacion 8 bits: alrededor de 2,5-3 GB de pesos; en 4 bits, aproximadamente 1,5-2 GB, aunque no se distribuyen versiones cuantizadas oficiales y habria que generarlas (por ejemplo, con herramientas de conversion a GGUF).
- GPU recomendadas: tarjetas consumer de gama media-alta como RTX 3060 12 GB, RTX 4070 o RTX 4090; tambien A100, H100 o L40S para despliegues en servidor. Cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- Opciones de despliegue: transformers (soporte oficial declarado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). La conversion a GGUF para llama.cpp u Ollama es posible pero no se ofrece oficialmente.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-05-merged-v1 | 2,5 B | No disponible | Sin evals publicadas | MIT | Hugging Face (0 descargas) |
| Modelo base jasonjimnz/MiniCPM5-2B | 2,5 B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |
| MiniCPM5-2B original | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base mas alla de su identificador, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: la model card indica explicitamente "sin eval registrado todavia", por lo que no hay evidencia de calidad ni de seguridad.
- Dataset privado y no auditable: no se conoce la composicion, el volumen ni el origen de los datos de entrenamiento, lo que impide evaluar sesgos.
- Riesgo de alucinacion elevado en un modelo de 2,5 B sin validacion: especialmente problematico en ambito legal, donde una cita normativa incorrecta puede tener consecuencias graves.
- Contexto desconocido: no se documenta la ventana de contexto, lo que dificulta planificar su uso con documentos legales largos.
- Idioma: la model card solo menciona espanol; el rendimiento en otros idiomas no esta documentado.
- Licencia MIT: permite uso comercial, pero MIT no ofrece garantias ni asuncion de responsabilidad; el autor no respalda el uso en produccion.
- Publicacion automatica: el checkpoint se genero mediante un bucle automatico (`train/chain.py`), sin revision humana documentada.
- Idoneidad para produccion: muy limitada; debe considerarse un artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-05-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
