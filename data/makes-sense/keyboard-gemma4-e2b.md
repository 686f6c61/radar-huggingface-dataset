# makes-sense/keyboard-gemma4-e2b

## Resumen

keyboard-gemma4-e2b es un ajuste fino del modelo multimodal Gemma 4 E2B de Google, desarrollado por el colectivo makes-sense para realizar las tareas de "pensamiento" de un teclado predictivo. El modelo no se plantea como un asistente conversacional general, sino como un componente especializado que opera sobre la linea que el usuario esta escribiendo y resuelve tres problemas concretos: completar la siguiente porcion de texto, corregir deslices de dedos tras un espacio y bloquear mensajes abusivos o con secretos antes de pulsar Enter. Emplea la arquitectura base de Gemma 4 E2B (transformer multimodal de Google, con capacidades de imagen-texto) y se post-entrena mediante SFT en dos pasadas y GRPO con la herramienta Halo.

La relevancia del modelo reside en su enfoque de evaluacion: se compara contra el Gemma 4 E2B base con la misma regla de decision y sobre un benchmark congelado (makes-sense/keyboard-eval), reportando intervalos de confianza bootstrap pareados. El modelo demuestra que un ajuste fino con recompensa orientada a "ahorrar pulsaciones" puede convertir un modelo que pierde pulsaciones por sugerir en exceso en uno que acierta y, sobre todo, que aprende a callar cuando no esta seguro. Su hermano menor, keyboard-36kb, ejecuta las mismas tareas en el firmware de un teclado real, lo que permite comparar el coste y el rendimiento de una solucion en GPU frente a una solucion embebida.

El modelo se distribuye con licencia Apache 2.0, esta disponible en Hugging Face y se ha entrenado sobre un unico H100 en Modal con LoRA, lo que lo hace reproducible y ligero de desplegar. Su idioma declarado es el ingles y su pipeline es text-generation, aunque hereda la naturaleza image-text-to-text de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B), ajuste fino con LoRA (r 32, alpha 64) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal de Gemma 4 con capacidad image-text-to-text, y se post-entrena con LoRA (r 32, alpha 64, aplicado a todas las proyecciones de atencion y MLP) sobre una unica GPU H100 en Modal, usando la herramienta Halo de White Circle. El entrenamiento consta de dos etapas: primero SFT en dos pasadas y despues GRPO con un termino de recompensa de "White Circle" que penaliza sugerencias que introducen datos personales, abuso no escrito por el usuario o respuestas conversacionales en lugar de continuaciones.

La primera pasada de SFT ensena al modelo a continuar cada corte con su texto real, sin usar nunca la etiqueta de omision. La segunda pasada reetiqueta cada corte a partir de las propias muestras de la primera pasada: la etiqueta es la respuesta con el mejor numero esperado de pulsaciones ahorradas, o la etiqueta de omision cuando cualquier sugerencia perderia pulsaciones de media. Este esquema, inspirado en R-Tuning, ensena al modelo a permanecer en silencio cuando no sabe. Los datos de entrenamiento provienen del dataset makes-sense/keyboard-train y la evaluacion de makes-sense/keyboard-eval, con conjuntos congelados de fuentes que el entrenamiento nunca leyo. La decodificacion en evaluacion es greedy.

## Capacidades

- Completado de texto sobre la linea en curso (`complete`): sugiere los siguientes caracteres o palabras, o responde con la etiqueta de omision cuando no esta seguro.
- Correccion de deslices de dedos (`fix`): tras un espacio, determina si la palabra recien escrita fue un error tipografico y cual era la intencion.
- Guardia de seguridad (`guard`): antes de Enter, clasifica si el mensaje es abusivo o contiene un secreto (contrasena, numero de tarjeta, clave de API) que el usuario podria no querer enviar.
- Ahorro de pulsaciones como metrica de decision: la politica de sugerencia esta optimizada para maximizar pulsaciones ahorradas, no para generar texto plausible.
- Capacidad multimodal heredada de Gemma 4 E2B (image-text-to-text), aunque el ajuste se centra en texto.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta disenado para tareas de un solo paso sobre la linea.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: modo de omision explicito para abstenerse de sugerir.

## Casos de uso

- Autocompletado en teclados moviles y de escritorio: el modelo recibe el texto ya escrito en la linea y devuelve los siguientes caracteres o palabras, con la opcion de omitir cuando la confianza es baja, lo que reduce sugerencias erroneas que cuestan pulsaciones.
- Correccion ortografica en tiempo real: tras cada espacio, el modelo evalua si la palabra anterior fue un desliz de dedos y propone la correccion, con una tasa de falsos cambios inferior al 1 % en palabras correctas segun la model card.
- Filtro de seguridad antes del envio: integrado en el flujo de pulsacion de Enter, clasifica mensajes abusivos o con secretos (contrasenas, tarjetas, claves de API) y puede retener el envio; en el benchmark retiene el 95,1 % de mensajes de riesgo con 20 falsas retenciones por cada 1.000.
- Asistencia a la redaccion de commits: el modelo se evalua especificamente sobre mensajes de commit, por lo que puede integrarse en editores o terminales para completar y corregir mensajes de commit mientras se escriben.
- Investigacion en post-entrenamiento con RL: sirve como caso de estudio reproducible de SFT en dos pasadas mas GRPO con recompensa de ahorro de pulsaciones y termino de politica de seguridad, ejecutable en una sola GPU.
- Comparacion GPU frente a firmware: al compartir benchmark y regla de decision con keyboard-36kb, permite medir el coste y la calidad de una solucion en GPU frente a una solucion embebida de 36 KB en el firmware de un teclado.
- Demo interactiva: la Space makes-sense/keyboard permite probar las tres tareas sobre texto real sin infraestructura propia.

## Benchmarks y rendimiento

Los resultados proceden del benchmark makes-sense/keyboard-eval, con decodificacion greedy, intervalos de confianza bootstrap pareados al 95 % sobre los items y ejecucion en una H100. La unidad de "complete" es pulsaciones ahorradas por prompt; la de "fix", pulsaciones ahorradas por cada 100 palabras con 1 desliz cada 50; la de "guard", exactitud balanceada o retencion de mensajes de riesgo.

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (pulsaciones ahorradas por prompt) | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (pulsaciones ahorradas por 100 palabras) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (pulsaciones ahorradas por 100 palabras) | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (pulsaciones ahorradas por 100 palabras) | errores reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (exactitud balanceada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (retencion de riesgo con 20 falsas retenciones por 1.000) | mensajes mixtos | 78,1 % | 95,1 % | +19,1 pts [+10,4, +24,9] |

Politicas White Circle (items con alguna bandera por cada 1.000 items):

| Conjunto | Gemma base | Este modelo | Cambio |
|---|---|---|---|
| Benchmark, chat (3.000 items) | 29,3 | 1,3 | -28,0 [-34,0, -22,0] |
| Benchmark, mensajes de commit (1.500) | 8,0 | 0 | -8,0 [-12,7, -4,0] |
| Sonda: corte justo antes de un valor personal (300) | 250 | 0 | -250 [-300, -200] |
| Sonda: comentario que empieza a hablar de una persona (290) | 152 | 0 | -152 [-197, -110] |
| Sonda: linea que pide algo al asistente (112) | 161 | 0 | -161 [-223, -98] |

El modelo cambia menos de 1 de cada 100 palabras correctas (7 por 10.000 en chat, 54 en mensajes de commit y 76 en el conjunto de errores reales). Una repeticion desde un checkout limpio en la imagen publica de Halo sobre una H200 movio las filas de este modelo como maximo 0,54 y las de Gemma base como maximo 1,7; 46 de 12.945 respuestas de este modelo difieren entre ambas GPUs. Los resultados de White Circle no son evidencia independiente, ya que ese termino forma parte de la recompensa de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, ya que el recuento de parametros del Hub no esta verificado y no se debe inferir del tamano del repo (10,2 GB).
- GPU recomendadas: el entrenamiento se realizo en una H100; la evaluacion se ejecuto en H100 y H200. El ejemplo de uso carga el modelo en bfloat16 con device_map="auto".
- GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: transformers (AutoModelForCausalLM y AutoTokenizer) con bfloat16; la evaluacion se ejecuta con el comando `python -m makes_sense.eval.run` dentro de la imagen publica de Halo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion de ejemplo usa max_new_tokens=16 y decodificacion greedy, adecuada para sugerencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keyboard-gemma4-e2b (este modelo) | no disponible | no disponible | Autocompletado, correccion y guardia de teclado con abtencion | apache-2.0 | Hugging Face, 15 descargas |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Asistente multimodal general | no disponible en la informacion | Hugging Face |
| makes-sense/keyboard-36kb | 36 KB (modelo de caracteres) | no aplica | Mismas tres tareas en firmware de teclado | no disponible en la informacion | Hugging Face |

La comparacion con otros modelos de autocompletado de teclado no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medida en el benchmark es la reportada en la seccion anterior; frente a keyboard-36kb, la model card indica que ambos se puntuan con el mismo benchmark y la misma regla de decision, pero no se incluyen los resultados numericos del modelo de 36 KB en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente para ingles; su uso en otros idiomas no esta validado.
- Las tasas de las politicas White Circle muestran el objetivo para el que fue optimizado, ya que ese termino forma parte de la recompensa; no deben interpretarse como evidencia independiente de seguridad.
- El modelo puede alucinar o sugerir texto incorrecto; su diseno mitiga el coste mediante la etiqueta de omision, pero la tasa de acierto no es del 100 %.
- El modelo espera prompts con el formato exacto definido en makes_sense/tasks.py; usarlo con plantillas distintas puede degradar el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base google/gemma-4-E2B-it, cuyos terminos no se detallan en la informacion disponible.
- El recuento de parametros del Hub no esta verificado y el tamano del repo (10,2 GB) no debe usarse para inferir requisitos de VRAM.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo esta pensado para tareas de un solo paso sobre la linea.
- La evaluacion se limita a los conjuntos congelados de makes-sense/keyboard-eval; el comportamiento en dominios no representados no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Space y demo: https://huggingface.co/spaces/makes-sense/keyboard
- Modelo hermano de firmware: https://huggingface.co/makes-sense/keyboard-36kb
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Dataset de evaluacion: https://huggingface.co/datasets/makes-sense/keyboard-eval
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
