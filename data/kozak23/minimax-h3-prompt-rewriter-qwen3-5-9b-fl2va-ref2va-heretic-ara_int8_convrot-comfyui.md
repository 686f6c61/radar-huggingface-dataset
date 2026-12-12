# kozak23/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA-REF2VA-Heretic-ARA_int8_convrot-ComfyUI

## Resumen

MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B es un modelo de lenguaje de 9.000 millones de parametros derivado de la familia Qwen3.5 y especializado en la reescritura y mejora de prompts (prompt rewriting / prompt enhancement) para los flujos de generacion de MiniMax H3. El modelo original lo desarrolla lightx2v, y esta variante concreta la publica el usuario kozak23 en Hugging Face como un derivado afinado y optimizado para su uso dentro de ComfyUI.

La version aqui descrita incorpora varios sufijos tecnicos que describen su proceso de transformacion: "Heretic" (eliminacion de comportamientos de rechazo o censura heredados del modelo base), "ARA" e "int8_convrot" (cuantizacion a 8 bits con rotacion de convenciones), y "ComfyUI" (empaquetado y compatibilidad con el ecosistema de nodos de ComfyUI). El modelo base declarado es lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B en sus variantes FL2VA y Ref2VA.

Es relevante porque automatiza la ingenieria de prompts para pipelines de generacion audiovisual, reduciendo la dependencia de prompts manuales largos y mejorando la consistencia de las salidas en entornos de produccion con ComfyUI. Su licencia Apache 2.0 facilita la integracion comercial, aunque la informacion publica sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5, segun el nombre del modelo) |
| Parametros totales | 9B (segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (sufijo int8_convrot); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un derivado de Qwen3.5 de 9.000 millones de parametros, presumiblemente un transformer decoder-only con atencion causal estandar. El sufijo "Heretic" indica un proceso de ablacion o fine-tuning orientado a reducir los comportamientos de rechazo del modelo base, una tecnica habitual en la comunidad para obtener modelos mas permisivos en tareas de reescritura creativa. El sufijo "int8_convrot" sugiere una cuantizacion a 8 bits con una rotacion de convenciones (posiblemente una transformacion de pesos para mejorar la estabilidad numerica en la cuantizacion).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Los modelos base declarados (FL2VA y Ref2VA) pertenecen al proyecto MiniMax-H3-Prompt-Rewriter de lightx2v, orientado a la reescritura de prompts para generacion de video e imagen. El modelo esta empaquetado para su uso en ComfyUI, lo que implica que probablemente incluye nodos o configuraciones especificas para integrarse en grafos de generacion.

## Capacidades

- Reescritura y mejora de prompts: transforma instrucciones breves o ambiguas en descripciones detalladas y estructuradas para modelos de generacion.
- Prompt enhancement para MiniMax H3: optimizado especificamente para los formatos FL2VA y Ref2VA del pipeline H3.
- Generacion de texto en ingles: el modelo esta entrenado y etiquetado exclusivamente para ingles.
- Integracion con ComfyUI: empaquetado para su uso como nodo dentro de flujos de ComfyUI.
- Comportamiento permisivo: la variante Heretic reduce los rechazos en tareas creativas o sensibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de video con MiniMax H3: el modelo reescribe prompts de usuario en descripciones tecnicas detalladas que el pipeline H3 FL2VA o Ref2VA interpreta mejor, mejorando la coherencia visual y temporal de los clips generados.
- Automatizacion de flujos en ComfyUI: se integra como nodo de preprocesamiento de prompts dentro de grafos existentes, permitiendo que un usuario introduzca una idea breve y el sistema genere el prompt enriquecido antes de pasarlo al generador de video.
- Estandarizacion de prompts en produccion: en un estudio o equipo creativo, el modelo unifica el estilo de los prompts generados por distintos operadores, reduciendo la variabilidad en las salidas y facilitando la reproducibilidad.
- Prototipado rapido de conceptos audiovisuales: permite a disenadores iterar sobre ideas en lenguaje natural y obtener prompts tecnicos listos para generar, acelerando la exploracion creativa.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, sirve como base para afinar un reescritor de prompts especifico de dominio (por ejemplo, publicidad, cine o videojuegos).
- Despliegue en entornos con GPU consumer: su tamano de 9B y la cuantizacion int8 permiten ejecutarlo en GPUs de gama alta para consumidores, habilitando flujos locales sin dependencia de la nube.
- Investigacion en prompt engineering: util como herramienta de estudio para analizar como la reescritura automatica afecta a la calidad de las salidas de modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en int8, aproximadamente 9-10 GB solo para los pesos; con overhead de contexto y KV cache, se recomienda al menos 16 GB de VRAM.
- En fp16 (si se dispone de los pesos originales), se necesitarian aproximadamente 18-20 GB de VRAM, lo que requiere GPUs de 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB) para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y potencialmente en RTX 4080 (16 GB) con cuantizacion int8 y contexto reducido.
- Opciones de despliegue: ComfyUI (integracion nativa segun el empaquetado), llama.cpp, Ollama, vLLM y TGI son opciones plausibles para un modelo de 9B en safetensors, aunque la informacion no confirma compatibilidad explicita.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este modelo (Qwen3.5-9B rewriter) | 9B | no disponible | Apache 2.0 | Reescritura de prompts para MiniMax H3 |
| lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA | 9B | no disponible | no disponible | Modelo base de reescritura de prompts |
| lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA | 9B | no disponible | no disponible | Modelo base de reescritura de prompts |
| Qwen3.5-9B (base generico) | 9B | no disponible | no disponible | Modelo de lenguaje general |

La comparativa se limita a los modelos declarados como base, ya que no se dispone de informacion sobre alternativas especializadas en reescritura de prompts con las que contrastar rendimiento.

## Limitaciones y advertencias

- Idiomas: el modelo esta etiquetado exclusivamente para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de 9B, puede inventar detalles o introducir elementos no solicitados en los prompts reescritos.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen3.5 hereda los sesgos del corpus de entrenamiento original.
- La variante Heretic reduce los rechazos, lo que puede facilitar la generacion de contenido sensible; es responsabilidad del usuario aplicar filtros adecuados en produccion.
- La cuantizacion int8 puede degradar ligeramente la calidad frente a los pesos originales en fp16.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de casos de uso con prompts muy largos.
- El repositorio ocupa 81,2 GB, lo que sugiere que puede contener multiples variantes de pesos; conviene revisar los archivos antes de descargar.
- Aunque la licencia es Apache 2.0, los modelos base pueden tener condiciones adicionales que conviene verificar antes de un uso comercial.
- Modelo con 0 descargas y 7 likes en el momento de la consulta: comunidad muy pequena, sin validacion externa extensa.

## Enlaces

- Hugging Face: https://huggingface.co/kozak23/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA-REF2VA-Heretic-ARA_int8_convrot-ComfyUI
- Modelo base FL2VA: https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA
- Modelo base Ref2VA: https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
