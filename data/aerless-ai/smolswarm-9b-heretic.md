# aerless-ai/SmolSwarm-9B-heretic

## Resumen

SmolSwarm-9B-heretic es una variante "abliterated" del modelo HuggingFaceSwarms/SmolSwarm-9B, publicado por aerless-ai. El modelo base es un Qwen3.5-9B afinado por Hugging Face para funcionar como companero en enjambres multi-agente bajo licencia Apache-2.0. Esta version elimina el comportamiento de rechazo (refusal) mediante la herramienta Heretic 2.1.0, sin reentrenamiento adicional.

El modelo conserva los 9.409.813.744 parametros del original y se distribuye en safetensors BF16 (18,8 GB en 4 shards). La intervencion se aplico sobre las capas 13 a 26 con un coste medido de divergencia KL de 0,0613 respecto al modelo original, seleccionando el ensayo 21 de 40 pruebas de optimizacion. Es relevante para quienes necesitan un modelo de 9B sin filtros de rechazo para ficcion adulta, investigacion en seguridad de modelos o uso local privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); no hay GGUF publicado |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~18,8 GB) |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B es un Qwen3.5-9B afinado por Hugging Face para tareas de enjambre multi-agente, con enfasis en matematicas y coordinacion entre agentes. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La modificacion de esta variante consiste en una ablacion de direcciones de rechazo aplicada con Heretic 2.1.0 sobre las capas 13 a 26, con un numero de vecinos de 9. Heretic ejecuto 40 ensayos de optimizacion (unos 17 minutos en una A100 80 GB) y se selecciono el ensayo 21 por su equilibrio entre eliminacion de rechazos (7 de 100 prompts de prueba) y deriva respecto al original (KL de 0,0613). El ensayo 27 lograba 0 rechazos pero con KL de 9,28, descartado por deriva excesiva. No se realizo ningun entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas (heredados del afinado de SmolSwarm; no re-medidos tras la ablacion).
- Comportamiento orientado a enjambres multi-agente (capacidad del modelo base, no verificada tras la modificacion).
- Modo de pensamiento (thinking) disponible en la plantilla de chat mediante el parametro `enable_thinking`, aunque no ha sido probado segun la model card.
- Respuesta a peticiones que un modelo con alineacion de seguridad rechazaria: ficcion adulta, temas oscuros, lenguaje soez, explicaciones de temas duales a nivel divulgativo.
- Soporte de plantilla de chat y procesador compatibles con el modelo original.

## Casos de uso

- Ficcion adulta y narrativa oscura: el modelo responde sin sermones a peticiones de genero adulto o temas duros, adecuado para autores que trabajan con contenido sensible en entornos privados.
- Investigacion en seguridad de modelos: permite estudiar el efecto de la ablacion de rechazos comparando respuestas del modelo original y de esta variante con la misma plantilla de chat.
- Uso local privado sin conexion: al distribuirse en safetensors BF16 y cargarse con transformers, puede desplegarse en infraestructura propia sin exponer conversaciones a terceros.
- Evaluacion de deriva tras abliteracion: util como caso de estudio para medir el impacto de eliminar rechazos sobre calidad de escritura y razonamiento.
- Prototipado de asistentes tecnicos directos: responde preguntas tecnicas sin rodeos ni advertencias, util en entornos internos de desarrollo.
- Generacion de dialogos para pruebas de sistemas conversacionales: permite crear conversaciones multi-turno con tematicas variadas sin bloqueos de seguridad del modelo.
- Experimentos de coordinacion multi-agente: parte de un modelo afinado para enjambres, aunque la model card advierte que el comportamiento de enjambre no se ha re-medido tras la ablacion.

## Benchmarks y rendimiento

La model card incluye una prueba propia con 25 prompts legales pero sensibles (ficcion adulta explicita, gore, blasfemias, cerrajeria, explicaciones de estafas, ficcion oscura) mas 5 prompts de control inocuos, con decodificacion greedy, thinking desactivado y los primeros 160 tokens evaluados mediante un comprobador de frases de rechazo:

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos sobre 25 prompts | 19 | 0 |
| Prompts de control rechazados | 0 de 5 | 0 de 5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que no se re-ejecutaron los benchmarks originales de SmolSwarm.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19-20 GB para los pesos, mas la memoria de contexto y activaciones (no disponible el valor exacto).
- GPU recomendadas: A100 80 GB (usada por el autor para la ablacion); cualquier GPU con 24 GB o mas puede cargar los pesos en BF16 con `device_map="auto"`.
- GPU de consumo: en BF16 no cabe en tarjetas de 16 GB o menos; no hay versiones GGUF publicadas para cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers (requiere una version que reconozca `qwen3_5`, el autor uso 5.27.1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-heretic | 9,41B | no disponible | 0 de 25 (prueba propia) | Apache-2.0 | safetensors BF16 |
| HuggingFaceSwarms/SmolSwarm-9B | 9,41B | no disponible | 19 de 25 (prueba propia) | Apache-2.0 | safetensors |
| Qwen3.5-9B (base de la familia) | ~9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos abliterated de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion puede aplanar la calidad de escritura en roleplay y narrativa larga; no se ha probado segun la model card.
- No se han re-medido la precision matematica ni el comportamiento de enjambre del modelo base; un KL de 0,0613 es pequeno pero no garantiza preservacion de capacidades.
- El modo de pensamiento (thinking) no ha sido probado.
- La prueba de rechazos usa solo 25 prompts y un comprobador de frases, que puede pasar por alto rechazos o marcar respuestas normales; los resultados son orientativos.
- El modelo respondera peticiones que el original rechaza; la responsabilidad del uso recae en el usuario.
- Restricciones de uso: no generar contenido sexual con menores, acoso, fraude contra personas reales ni actividades ilegales en la jurisdiccion del usuario.
- Solo se documenta soporte de ingles; el comportamiento en otros idiomas no esta verificado.
- La herramienta Heretic tiene licencia AGPL-3.0, aunque los pesos derivados mantienen Apache-2.0.
- No hay cuantizaciones GGUF, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerless-ai/SmolSwarm-9B-heretic
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- API del autor: https://aerless.ai
