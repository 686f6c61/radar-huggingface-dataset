# nakas/kiln-photo-1.5b-q4f16_1-MLC

## Resumen

Kiln Photo 1.5B es un ajuste fino LoRA de Qwen2.5-1.5B-Instruct desarrollado por el usuario nakas para actuar como motor del panel de inteligencia artificial de Kiln Photo, un editor de fotografia gratuito que funciona integramente en el navegador. El modelo no es un asistente general: su unica funcion es interpretar ordenes en lenguaje natural y traducirlas en llamadas a las herramientas del editor (`get_document`, `find_commands`, `run_commands`, `undo`) mediante un protocolo de texto con JSON delimitado, para despues responder con una sola frase describiendo el cambio aplicado.

La relevancia de esta publicacion es practica: demuestra que un modelo de 1.500 millones de parametros, cuantizado a 4 bits y ejecutado en WebGPU a traves de WebLLM, puede sustituir a un modelo mayor en una tarea vertical concreta cuando se dispone de datos de entrenamiento generados a partir del propio entorno de ejecucion. El autor reporta un 82 % de exito en una evaluacion retenida de 84 formulaciones no vistas, frente al 4 % del modelo base sin ajustar con el prompt completo del editor.

El artefacto publicado es unicamente la version compilada en formato MLC `q4f16_1`, con el mismo layout que `mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC`, lo que permite reutilizar la libreria de modelo precompilada de WebLLM `Qwen2-1.5B-Instruct-q4f16_1_cs1k-webgpu.wasm`. No se publican pesos en safetensors ni el adaptador LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct), compilada con MLC LLM |
| Parametros totales | 1.500 millones (aproximado, segun el modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la libreria WebLLM referenciada usa ventana de 1k, `cs1k`) |
| Tipos de cuantizacion | q4f16_1 (pesos a 4 bits, activaciones en float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC compilado (artefacto para WebLLM/WebGPU); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion por grupos de consultas (GQA) y RoPE, y se ajusta mediante LoRA sobre esa base. El autor no detalla hiperparametros del ajuste (rango, alpha, epochs) ni la composicion exacta de tokens; lo que si especifica es el proceso de construccion del dataset: 1.494 conversaciones de edicion generadas reejecutando planes guionizados contra el editor real y conservando unicamente aquellas cuyo documento resultante superaba una comprobacion automatica. La cobertura incluye 46 tareas escritas a mano mas todos los filtros y ajustes del registro de comandos del editor.

La innovacion tecnica no esta en la arquitectura sino en el pipeline de datos y en el protocolo de interaccion: el modelo emite llamadas a herramientas como JSON delimitado en texto plano, un formato que WebLLM puede parsear sin necesidad de un servidor intermedio. El artefacto se compila con MLC LLM al formato `q4f16_1`, lo que permite ejecutarlo en el navegador mediante WebGPU con la libreria precompilada de WebLLM para Qwen2.5-1.5B.

## Capacidades

- Generacion de llamadas a herramientas del editor de fotos mediante un protocolo de JSON delimitado en texto.
- Interpretacion de ordenes de edicion en lenguaje natural y traduccion a secuencias de comandos del registro del editor.
- Consulta del estado del documento (`get_document`) y busqueda de comandos disponibles (`find_commands`).
- Ejecucion y deshacer de comandos (`run_commands`, `undo`).
- Respuesta final de una sola frase resumiendo el cambio aplicado.
- Ejecucion integra en el navegador mediante WebLLM y WebGPU, sin backend.
- No dispone de capacidades generales de asistente, vision, audio ni razonamiento multidisciplinar mas alla de las heredadas del modelo base, que el ajuste no preserva de forma fiable.

## Casos de uso

- Edicion fotografica asistida en el navegador: el modelo recibe la orden del usuario, consulta el documento activo y emite la secuencia de comandos adecuada; su ventana reducida y su tamano de 1,5B permiten ejecutarlo en el propio dispositivo sin enviar imagenes a un servidor.
- Procesamiento por lotes de ajustes repetitivos: al estar especializado en el registro de comandos del editor, puede aplicar cadenas de filtros y ajustes identicas sobre multiples documentos dentro de la misma sesion de navegador.
- Despliegue sin infraestructura: al compilarse a MLC `q4f16_1` y ejecutarse con WebLLM, se integra en aplicaciones web estaticas sin GPU en servidor ni costes de inferencia por peticion.
- Demostraciones y prototipos de agentes con herramientas: sirve como ejemplo reproducible de ajuste fino de un modelo pequeno sobre un conjunto de herramientas cerrado y verificable.
- Asistencia guiada en interfaces de edicion: el modelo puede actuar como capa de traduccion entre la intencion del usuario y la API interna del editor, reduciendo la necesidad de menus complejos.
- Evaluacion de pipelines de datos sinteticos: el par (dataset generado por reejecucion, comprobacion automatica) es reutilizable como plantilla para especializar modelos en otros dominios con herramientas acotadas.

## Benchmarks y rendimiento

| Evaluacion | Kiln Photo 1.5B (q4f16_1) | Qwen2.5-1.5B-Instruct sin ajustar |
|---|---|---|
| Evaluacion retenida del autor: 84 formulaciones no vistas, puntuadas sobre el documento resultante | 82 % | 4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la evaluacion propia del autor, que mide exito funcional sobre el documento editado y no calidad linguistica general.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,9 GB en formato MLC `q4f16_1`; la inferencia requiere del orden de 1 a 1,5 GB de memoria de GPU, incluyendo buffers de ejecucion.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable; en la practica, tarjetas integradas recientes, Apple Silicon y GPUs de escritorio con Chrome o Edge actualizados.
- Cabe en GPU de consumo: si, en la mayoria de GPUs de consumo con WebGPU; el cuello de botella es el soporte del navegador, no la VRAM.
- Opciones de despliegue: WebLLM sobre WebGPU con la libreria precompilada `Qwen2-1.5B-Instruct-q4f16_1_cs1k-webgpu.wasm`; MLC LLM para entornos nativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Kiln Photo 1.5B (q4f16_1) | 1,5B | no disponible (libreria WebLLM de 1k) | Edicion de fotos en Kiln Photo | Apache 2.0 | MLC |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (modelo base) | Asistente general | Apache 2.0 | safetensors, GGUF, MLC |
| mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC | 1,5B | no disponible | Asistente general en navegador | Apache 2.0 | MLC |

La comparativa directa con otros ajustes verticales de 1,5B para edicion de imagen no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: el autor indica explicitamente que no es un asistente general; su rendimiento fuera del prompt de sistema y las herramientas de Kiln Photo no esta caracterizado.
- Riesgo de alucinacion en la generacion de JSON: si el modelo emite comandos inexistentes o mal formados, la edicion puede fallar o aplicarse parcialmente; el editor deberia validar cada llamada antes de ejecutarla.
- Contexto limitado: la libreria WebLLM referenciada usa una ventana de 1k tokens, insuficiente para conversaciones largas o documentos con historial extenso.
- Idiomas no declarados: la model card no especifica cobertura linguistica; el ajuste se entreno presumiblemente en el idioma de las 46 tareas escritas a mano, no documentado.
- Evaluacion de alcance reducido: el 82 % procede de 84 formulaciones retenidas generadas por el propio autor, sin validacion externa ni conjunto de prueba independiente.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene sus propios terminos que conviene revisar.
- Solo se publican pesos compilados en MLC; no hay adaptador LoRA ni safetensors, lo que dificulta reutilizar el ajuste fuera de WebLLM/MLC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakas/kiln-photo-1.5b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Kiln Photo: https://editkiln.com/photo-editor/
- WebLLM: https://github.com/mlc-ai/web-llm
- Libreria MLC de referencia: https://huggingface.co/mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC
