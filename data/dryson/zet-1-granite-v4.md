# dryson/zet-1-granite-v4

## Resumen

zet-1-granite-v4 es un ajuste fino completo (full fine-tune fusionado) del modelo ibm-granite/granite-4.2-3b, desarrollado por el usuario dryson y publicado en Hugging Face. Su proposito es especializar un modelo de 3.660 millones de parametros en la revision rigurosa de codigo: enumerar defectos concretos, explicar la causa raiz, proponer codigo corregido, sugerir un test de regresion y cerrar con una nota de refuerzo. Es la version 4 de la familia zet-1-granite; a diferencia de la v1, que era solo un adaptador LoRA de 125 MB, esta entrega contiene los pesos completos fusionados y puede cargarse directamente con AutoModelForCausalLM.

El modelo parte de la arquitectura Granite 4.2 de IBM (transformer denso de 3B, licencia Apache-2.0) y se entrena mediante QLoRA de 4 bits (NF4 con doble cuantizacion) sobre un corpus propio de aproximadamente 60 GB y 7.966.741 filas, que cubre Python, Node.js, HTML, Rust y shell, incluyendo tareas de seguridad en terminal y estilo SWE (issue-to-fix). El entrenamiento fue deliberadamente modesto: 150 pasos de optimizador con batch 1 y acumulacion de gradiente 4 sobre una unica NVIDIA T4.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de especializacion de un modelo pequeno y abierto para una tarea concreta de ingenieria de software, con pesos liberados bajo Apache-2.0. No obstante, el propio autor lo califica de checkpoint experimental y no reclama ninguna mejora en benchmarks: TerminalBench y DeepSWE no se ejecutaron. El interes practico esta en la tarea de revision de codigo y en la trazabilidad del proceso, no en un salto de rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base IBM Granite 4.2, 3B) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit (NF4, doble cuantizacion); pesos exportados en fp16; cuantizaciones posteriores (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | no disponible oficialmente; las explicaciones del ajuste son en ingles y las lineas de refuerzo son bilingues |
| Licencia | Apache-2.0 (heredada del modelo base); dataset de entrenamiento bajo MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base ibm-granite/granite-4.2-3b: un transformer denso de aproximadamente 3.660 millones de parametros en bf16. Sobre el se aplico un ajuste QLoRA de 4 bits (NF4 con doble cuantizacion), con rango r=32, alpha=64 y dropout 0.05, dirigido a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento uso 150 pasos de optimizador, batch 1, acumulacion de gradiente 4, tasa de aprendizaje 1e-4 con warmup y decaimiento coseno, y una longitud de secuencia de 640 tokens, todo sobre una unica NVIDIA T4. Posteriormente el adaptador se fusiono en el modelo base y se exporto en fp16.

El corpus de entrenamiento es dryson/zet-1-data-v3, de unos 60 GB y 7.966.741 filas, generado a partir de 30 semillas por 6 dominios y 8 lineas de refuerzo, cubriendo Python, Node.js, HTML, Rust y shell, con tareas de seguridad en terminal y de estilo SWE. Todas las semillas base fueron validadas sintacticamente. El formato objetivo combina lista de defectos, causa raiz, codigo corregido, test de regresion y nota de refuerzo. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado. La innovacion principal es el pipeline de expansion parametrica de patrones y la fusion de pesos completos, no una tecnica arquitectonica nueva.

## Capacidades

- Generacion de texto conversacional orientada a revision de codigo.
- Deteccion y enumeracion de defectos concretos en fragmentos de codigo.
- Explicacion de la causa raiz de un fallo.
- Generacion de codigo corregido y de tests de regresion.
- Cobertura de lenguajes: Python, Node.js (JavaScript), HTML, Rust y shell.
- Tareas de seguridad en terminal (contenido defensivo) y estilo issue-to-fix (SWE).
- Soporte de plantilla de chat con etiquetas think y parametro enable_thinking (segun el ejemplo de uso de la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Revision de pull requests automatizada: el modelo recibe un diff o fragmento de codigo y devuelve una lista de defectos con causa raiz y parche propuesto, integrándose en un bot de CI que comenta en el PR antes de la fusion.
- Generacion de tests de regresion: dado un bug reportado y el codigo afectado, produce un test que reproduce el fallo, util para pipelines que exigen cobertura antes de aceptar un cambio.
- Asistente de correccion en el IDE: integrado via transformers en un plugin local, sugiere correcciones explicadas para fragmentos seleccionados, aprovechando que es un modelo de 3B desplegable en hardware modesto.
- Triaje de issues estilo SWE: recibe un issue y un fragmento de repositorio y propone una correccion con justificacion, adecuado para preprocesar y priorizar incidencias antes de la revision humana.
- Auditoria de seguridad en scripts de shell: al estar entrenado con tareas de terminal-safety, puede senalar comandos peligrosos y proponer alternativas defensivas en scripts de despliegue.
- Formacion y mentoría tecnica: las respuestas incluyen una nota de refuerzo sobre ingenieria cuidadosa, lo que lo hace util en entornos de onboarding para explicar por que un patron es incorrecto.
- Revision de codigo en Rust y Node.js en equipos poliglotas: cubre varios lenguajes con el mismo checkpoint, simplificando el despliegue frente a mantener varios revisores especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que TerminalBench y DeepSWE no se ejecutaron y que no se reclama ninguna mejora de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 7,3 GB solo para pesos (3.660 M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica requiere una GPU con al menos 12-16 GB para contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 3,7 GB de pesos; en 4 bits: aproximadamente 1,8-2 GB, aunque estas cuantizaciones no se distribuyen en el repositorio y habria que generarlas.
- GPU recomendadas: NVIDIA T4 (fue la usada para entrenar, valida tambien para inferencia), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (AutoModelForCausalLM, tal como documenta el autor), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zet-1-granite-v4 | 3,66 B | no disponible | Revision de codigo (fine-tune) | Apache-2.0 | Hugging Face (0 descargas) |
| ibm-granite/granite-4.2-3b | ~3 B | no disponible | Proposito general (base) | Apache-2.0 | Hugging Face (oficial IBM) |
| dryson/zet-1-granite (v1) | ~3 B (base) + LoRA | no disponible | Revision de codigo (adaptador) | Apache-2.0 | Hugging Face (adaptador de 125 MB) |

La comparacion con alternativas de la misma categoria (modelos de revision de codigo de ~3B) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es el ajuste especializado y el formato de salida estructurado; frente a la v1, el cambio es el corpus (de 2.700 filas a 7,9 millones), el rango LoRA (16 a 32), el formato objetivo y la entrega de pesos completos fusionados.

## Limitaciones y advertencias

- Diversidad semantica limitada: el corpus se genero por expansion parametrica desde 30 semillas, por lo que es mas estrecho que informes de bugs escritos de forma independiente.
- Entrenamiento muy corto: solo 150 pasos de optimizador en una unica T4; el autor lo describe como checkpoint experimental.
- Idiomas: las explicaciones son en ingles y solo las lineas de refuerzo son bilingues; el soporte multilingue general no esta documentado.
- Riesgo de alucinacion: al ser un modelo pequeno y especializado, puede inventar defectos inexistentes o proponer correcciones incorrectas; requiere validacion humana en produccion.
- Contenido de ciberseguridad restringido a uso defensivo segun el autor.
- Sin benchmarks: no hay evidencia cuantitativa de mejora frente al modelo base; no debe asumirse superioridad en tareas generales.
- Licencia Apache-2.0 permite uso comercial, pero el dataset de entrenamiento es MIT y conviene verificar la procedencia de los datos generados.
- Contexto maximo no documentado: planificar las integraciones con margen y validar la longitud efectiva antes de desplegar.
- Modelo practicamente sin adopcion (0 descargas, 0 likes en el momento de la consulta): sin comunidad que reporte fallos ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/zet-1-granite-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/dryson/zet-1-data-v3
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Version anterior (adaptador LoRA): https://huggingface.co/dryson/zet-1-granite
