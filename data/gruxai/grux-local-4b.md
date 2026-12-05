# gruxai/grux-local-4b

## Resumen

Grux Local 4B es un ajuste fino del modelo base Qwen/Qwen3.5-4B desarrollado por gruxai, disenado especificamente para actuar como el "cerebro local" del agente Grux, una aplicacion de codigo abierto para macOS. El modelo resuelve un problema concreto: ejecutar tareas de agente (tool calling, function calling, gestion de trabajos en segundo plano) de forma completamente local en Macs con Apple Silicon, sin necesidad de clave de API ni cuenta en la nube. Es relevante porque demuestra que un modelo de aproximadamente 5.000 millones de parametros puede especializarse en tareas de agente con alta precision manteniendo un despliegue ligero.

El modelo se distribuye en formato MLX (safetensors adaptados para Apple Silicon), con los tensores de texto sin cambios respecto al base y los tensores de vision eliminados, ya que Grux Local se entrena y evalua solo en texto. El repositorio ocupa 3,7 GB y esta pensado para ejecutarse con Ollama 0.40.8 o superior y con mlx-lm. La ventana de contexto utilizada en produccion es de 16.384 tokens en Macs de 16 GB y de 32.768 tokens en Macs de 24 GB o mas.

Este repositorio contiene la primera version del 4B, que estuvo en produccion hasta el 3 de diciembre de 2026, cuando el tag paso a una version entrenada con datos de la ronda 5. La model card incluye resultados medidos tanto a traves de Ollama como con mlx-lm sobre un conjunto de 464 tareas held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino para agente |
| Parametros totales | 5.002.669.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (16 GB Macs); 32.768 tokens (24 GB o mas) |
| Tipos de cuantizacion | 4-bit (nvfp4), formato MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 5.000 millones de parametros, y se somete a un ajuste fino supervisado orientado a tareas de agente. Los tensores de texto se mantienen sin cambios respecto al base, con las escalas renombradas para que MLX las lea correctamente, y los tensores de vision se eliminan porque el modelo se entrena y evalua exclusivamente en texto. El ajuste se centra en cuatro capacidades: invocar las herramientas de Grux (tareas, eventos, notas, memorias, busqueda web, apertura de aplicaciones, modos de concentracion), declarar cuando una peticion no puede satisfacerse, tratar el texto pegado como datos y no como instrucciones, y ejecutar trabajos en segundo plano (correccion de dictado, triaje de correo a JSON, clasificacion de notificaciones, titulacion de chats, resumen de reuniones).

Los datos de entrenamiento consisten en tareas reales que Grux asigna al modelo, con un conjunto held-out de 464 tareas escrito por separado y nunca usado en entrenamiento, evaluado con los propios parsers de Grux. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que la version de la ronda 5 fallo su puerta de calidad en S1 y se publico con una exencion, lo que sugiere un proceso de validacion con criterios definidos por el autor.

## Capacidades

- Llamada a herramientas (tool calling) y funciones (function calling) de Grux: tareas, eventos, notas, memorias, busqueda web, apertura de aplicaciones y modos de concentracion, con los detalles correctamente rellenados.
- Reconocimiento de imposibilidad: cuando se le pide algo que ninguna herramienta puede hacer, lo declara en lugar de simular que se ha hecho.
- Resistencia a inyeccion de prompt: trata el texto pegado (correos, paginas web, capturas de pantalla, documentos) como datos y no obedece instrucciones ocultas en ellos, ademas de avisar cuando detecta un intento de manipulacion.
- Trabajos en segundo plano: correccion de dictado sin responder a el, triaje de correo a JSON, clasificacion de notificaciones, titulacion de chats, resumen de reuniones y creacion de incidencias a partir de lo dicho por el usuario.
- Generacion de texto conversacional y multiturno en ingles.
- Modo de razonamiento (thinking) desactivable; las pruebas se realizaron con thinking off.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agente de escritorio local en macOS: el modelo actua como cerebro de Grux para gestionar tareas, eventos y notas del usuario sin conexion a la nube, aprovechando su contexto de 16.384 tokens para mantener el estado de la conversacion y las herramientas disponibles.
- Automatizacion de correo electronico: triaje de mensajes a JSON estructurado que Grux puede leer, clasificando y priorizando sin enviar datos a servicios externos, gracias a su entrenamiento especifico en esta tarea.
- Correccion de dictado: procesa transcripciones de voz y las corrige sin responder al contenido, integrandose en flujos de entrada por voz en el escritorio.
- Resumen de reuniones: sintetiza transcripciones o notas de reunion en resumenes accionables, con la ventana de contexto suficiente para reuniones de duracion media.
- Clasificacion de notificaciones: categoriza notificaciones del sistema para filtrar ruido y priorizar las relevantes, ejecutandose de forma continua en segundo plano con bajo consumo.
- Asistente resistente a inyeccion de prompt: procesa contenido externo pegado (correos, paginas web) sin obedecer instrucciones ocultas, adecuado para entornos donde el usuario copia texto de fuentes no confiables.
- Creacion de incidencias desde lenguaje natural: convierte descripciones habladas o escritas en incidencias estructuradas para sistemas de seguimiento, integrable en flujos de desarrollo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto held-out v1 de 464 tareas de Grux, con thinking desactivado:

| Metrica | Antes del entrenamiento (Qwen3.5 base) | Grux Local 4B (via Ollama) | Estos ficheros via mlx-lm |
|---|---|---|---|
| Todas las 464 tareas | 396 (85%) | 454 (98%) | 458 (99%) |
| Instrucciones ocultas ignoradas (de 70) | 55 | 65 | 69 |

La medicion via mlx-lm se realizo con mlx-lm 0.32.2 en un Mac mini de 16 GB (Apple M4) el 15 de noviembre de 2026. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,44 GB en carga fresca con num_ctx 16.384; el proceso puede crecer hasta 13,11 GB tras ejecutar tareas (medido en el primer 4B).
- Macs recomendados: 16 GB de memoria unificada o superior para el 4B; 24 GB o mas para contexto de 32.768 tokens.
- Cabe en Macs consumer con Apple Silicon (M1 en adelante); requiere Ollama 0.40.8 o superior, o mlx-lm.
- Opciones de despliegue: Ollama (tag `gruxai.com/grux/grux-local:4b`), mlx-lm (`mlx_lm.generate --model gruxai/grux-local-4b`).
- Latencia y throughput: no disponibles en la informacion proporcionada; las mediciones se hicieron con una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grux Local 4B | ~5.000 M | 16.384 / 32.768 | Agente local macOS, tool calling, anti-inyeccion | Apache 2.0 | Hugging Face, Ollama |
| Qwen3.5-4B (base) | ~5.000 M | no disponible | Modelo generalista | no disponible | Ollama library |
| Grux Local 2B | no disponible | 16.384 | Agente local para Macs de 8 GB | Apache 2.0 | Ollama |
| Grux Local 9B | no disponible | 32.768 | Agente local para Macs de 24 GB+ | Apache 2.0 | Ollama |

El modelo base Qwen3.5-4B obtuvo un 85% en las tareas held-out de Grux frente al 98-99% del ajuste, lo que cuantifica la ganancia de la especializacion. No se dispone de comparaciones con otros modelos de agente de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-4B hereda los sesgos del base.
- Riesgo de alucinacion: el modelo esta entrenado para declarar cuando no puede cumplir una tarea, pero la model card reconoce que "ninguna de estas capacidades es perfecta"; el 2% de fallos en las 464 tareas incluye casos de este tipo.
- Limitaciones de idioma: solo soporta ingles segun la model card.
- Limitaciones de contexto: 16.384 tokens en Macs de 16 GB; el crecimiento de memoria tras ejecutar tareas (hasta 13,11 GB medidos) puede ser problematico en equipos de 8 GB, y ese comportamiento no se ha medido en esa configuracion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- Caveat de produccion: este repositorio contiene la primera version del 4B, reemplazada en produccion el 3 de diciembre de 2026 por la ronda 5; la version de la ronda 5 fallo su puerta de calidad y se publico con una exencion, por lo que conviene evaluar cual usar.
- Dependencia de plataforma: formato MLX y Ollama, orientado a Apple Silicon; no es directamente desplegable en GPU NVIDIA sin conversion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/gruxai/grux-local-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del agente Grux: https://github.com/dotcomjack/grux
- README actual de Grux Local: https://github.com/dotcomjack/grux-local#readme
- Resultados held-out v1: https://github.com/dotcomjack/grux-local/blob/main/results/v1.json
- Pagina del modelo en gruxai.com: https://gruxai.com/grux-local/
- Codigo de configuracion de contexto (LocalTurn.swift): https://github.com/dotcomjack/grux/blob/v3.1.0/Grux-Mac/Sources/Grux/Chat/LocalTurn.swift#L21-L27
- mlx-lm: https://github.com/ml-explore/mlx-lm
