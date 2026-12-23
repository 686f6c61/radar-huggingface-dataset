# MirilAI/Zeg-Smart-Mode-S1-mini-LoRA

## Resumen

Zeg Smart Mode S1-mini LoRA es un adaptador LoRA de 20,2 MB entrenado por MirilAI sobre el modelo base superwhisper/s1-mini (a su vez un fine-tuning de Qwen3-0.6B para dictado). Su proposito no es generar texto libre, sino actuar como editor de dictado: recibe una transcripcion en bruto y una instruccion hablada de correccion (por ejemplo, "olvida la frase sobre la sopa" o "Maya tiene 43 cajas, no 26") y devuelve el texto corregido en una sola pasada.

El adaptador se distribuye en formato GGUF para su uso con llama.cpp y esta integrado en la aplicacion Zeg, que ejecuta todo el pipeline de forma local en Mac con Apple Silicon. Su relevancia radica en que resuelve un problema muy concreto del dictado por voz —editar lo ya dicho sin reescribir todo el texto— con un coste de almacenamiento minimo y soporte para 25 idiomas europeos.

El modelo se entreno sobre el mismo fichero Q4_K_M que se ejecuta en produccion, con pesos congelados, lo que reduce la discrepancia entre entrenamiento e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre superwhisper/s1-mini, derivado de Qwen3-0.6B |
| Parametros totales | No disponible (tamano del adaptador: 20,2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (adaptador en GGUF; base en Q4_K_M) |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | s1-mini-license (other) |
| Formato de pesos | GGUF (SmartEditor.gguf) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre los pesos congelados de s1-mini reconstruidos a partir del mismo fichero Q4_K_M usado en Zeg. El modelo base s1-mini es un fine-tuning de Qwen3-0.6B orientado a dictado. El adaptador se aplica en una unica pasada de edicion sobre la transcripcion original.

El conjunto de entrenamiento es MirilAI/Zeg-Smart-Mode-Training. La model card indica que se entreno con pares de peticiones casi identicas en las que un solo detalle cambia la respuesta correcta, para corregir errores de atribucion (por ejemplo, asignar un cambio de pedido a la persona equivocada). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La evaluacion se publica en MirilAI/Zeg-Smart-Mode-Eval, con 12.035 filas de replay. En una repeticion de 384 ediciones sinteticas de cantidades, el modelo genero 369 borradores coincidentes; la version anterior de la aplicacion devolvia 186 y la nueva devuelve los 369 y retiene los 15 fallos. Estos datos corresponden a decisiones sobre texto guardado, no a inferencia en tiempo real.

## Capacidades

- Edicion de dictado en una sola pasada: aplica instrucciones habladas de correccion sobre una transcripcion previa.
- Eliminacion selectiva de frases o fragmentos manteniendo el resto del texto intacto.
- Correccion de atribuciones (reasignar un detalle a la persona correcta).
- Edicion de cantidades y numeros sin renumerar listas de forma automatica.
- Dictado continuado: permite anadir informacion olvidada a una nota ya dictada.
- Soporte multilingue en 25 idiomas europeos.
- Integracion con llama.cpp mediante adaptador GGUF.
- Ejecucion local sin conexion en Apple Silicon a traves de Zeg.
- No es un modelo de proposito general: no se documentan capacidades de generacion libre, codigo, matematicas avanzadas, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Edicion de notas dictadas: el usuario dicta una nota larga y despues una instruccion de correccion; el adaptador devuelve la nota corregida en una pasada, util para actas de reunion o apuntes rapidos.
- Correccion de cantidades en entornos de logistica: cambiar cifras dictadas (por ejemplo, "Maya tiene 43 cajas") manteniendo el resto del texto, como se muestra en los ejemplos de la model card.
- Eliminacion de fragmentos no deseados: quitar una frase concreta de una transcripcion sin reescribir el resto, util en borradores de correo o mensajes.
- Dictado continuado en movilidad: anadir informacion olvidada a una nota ya insertada, con la aplicacion Zeg gestionando la sustitucion del texto previo.
- Flujos de trabajo con privacidad estricta: al ejecutarse localmente en Mac con llama.cpp, permite editar dictado sin enviar audio ni texto a servicios en la nube.
- Soporte multilingue en Europa: edicion de dictado en 25 idiomas, adecuado para equipos que trabajan en varios idiomas con un unico adaptador.
- Integracion en pipelines de transcripcion: combinado con un reconocedor de voz (QVAC TranscribePsy2 en Zeg), forma un pipeline completo de voz a texto editado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son los de la repeticion sintetica descrita en la model card:

| Metrica | Resultado |
|---|---|
| Ediciones sinteticas de cantidades | 384 casos |
| Borradores coincidentes con el modelo | 369 |
| Borradores devueltos por la app anterior (0.1.2) | 186 |
| Borradores devueltos por la app nueva (0.1.3/0.1.4) | 369 (15 fallos retenidos) |

Estos resultados corresponden a decisiones sobre texto guardado con entradas sinteticas en hardware NVIDIA; la model card advierte de que el habla real y la decodificacion con Metal pueden dar resultados distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es Qwen3-0.6B en Q4_K_M y el adaptador ocupa 20,2 MB, por lo que el consumo es bajo, pero no se publica una cifra concreta.
- GPU recomendadas: no se especifican. La model card menciona ejecucion local en Apple silicon (Mac) con Metal y evaluacion en hardware NVIDIA.
- Cabe en GPU de consumo: si, dado el tamano del modelo base (0.6B en Q4_K_M) y el adaptador de 20,2 MB, aunque no se documentan GPUs concretas.
- Opciones de despliegue: llama.cpp (formato GGUF), aplicacion Zeg para Mac (build 0.1.4 arm64).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeg Smart Mode S1-mini LoRA | Adaptador de 20,2 MB sobre s1-mini (Qwen3-0.6B) | No disponible | Edicion de dictado | s1-mini-license | Hugging Face, Zeg |
| superwhisper/s1-mini | Base de 0.6B (Qwen3-0.6B fine-tuned) | No disponible | Dictado / limpieza de texto | No disponible | Hugging Face |
| Qwen3-0.6B | 0.6B | No disponible | LLM generalista | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador especializado en edicion de dictado; no esta pensado para generacion libre ni tareas generales.
- Los resultados de evaluacion proceden de entradas sinteticas y decision sobre texto guardado; el habla real y la decodificacion con Metal pueden diferir.
- La model card advierte de que, si el texto corregido modifica texto ya pegado, la aplicacion no puede sustituirlo automaticamente y el usuario debe reemplazarlo manualmente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- La licencia es s1-mini-license (other); las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el fichero LICENSE del repositorio.
- Requiere el modelo base superwhisper/s1-mini-GGUF para funcionar por separado.
- El alcance del recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MirilAI/Zeg-Smart-Mode-S1-mini-LoRA
- Modelo base: https://huggingface.co/superwhisper/s1-mini
- Modelo base GGUF: https://huggingface.co/superwhisper/s1-mini-GGUF
- Modelo original Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/MirilAI/Zeg-Smart-Mode-Training
- Dataset de evaluacion: https://huggingface.co/datasets/MirilAI/Zeg-Smart-Mode-Eval
- Aplicacion Zeg: https://stephansturges.github.io/Zeg/
- Repositorio fuente: https://github.com/stephansturges/Zeg
- Descarga Zeg 0.1.4 para Mac: https://github.com/stephansturges/Zeg/releases/download/v0.1.4/Zeg-0.1.4-arm64.dmg
- Demo de dictado continuado: https://stephansturges.github.io/Zeg/#continue
- Comparativa de ediciones: https://stephansturges.github.io/Zeg/#edits
