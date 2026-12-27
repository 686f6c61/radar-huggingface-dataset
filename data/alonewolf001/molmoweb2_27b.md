# alonewolf001/molmoweb2_27B

## Resumen

MolmoWeb2-27B es un agente web multimodal de codigo abierto desarrollado por el Allen Institute for AI (Ai2) en colaboracion con la Universidad de Washington y la Universidad Carnegie Mellon. Es la version final (tras refuerzo con aprendizaje por refuerzo) de la familia MolmoWeb2, disponible en 2B, 4B, 9B y 27B parametros, y parte del modelo base Qwen/Qwen3.5-27B.

El modelo resuelve un problema concreto: automatizar tareas de navegacion web a partir de una instruccion en lenguaje natural. El agente observa una captura de pantalla de la pagina actual y emite la siguiente accion del navegador (clic, escritura, scroll, visita de URL) en formato de llamada a herramienta, repitiendo el ciclo hasta completar la tarea. La entrada es la instruccion, una captura actual y las 30 acciones anteriores.

Es relevante porque Ai2 libera de forma totalmente abierta los modelos, los datos de entrenamiento, el pipeline de generacion de datos, el codigo de entrenamiento y el informe tecnico. Segun la model card, en cada tamano MolmoWeb2 supera a todos los agentes web de pesos abiertos de tamano similar evaluados en WebVoyager, Online-Mind2Web, DeepShop y Odysseys.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27B (segun model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (secuencias de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MolmoWeb2-27B es un ajuste fino de Qwen/Qwen3.5-27B con capacidad de vision para entrada de imagen y texto. La model card no detalla la arquitectura interna del modelo base (tipo de transformer, modulo de vision o innovaciones de atencion), por lo que ese detalle figura como no disponible. La entrada del agente se compone de tres elementos: la instruccion en lenguaje natural, una unica captura de pantalla de la pagina actual y las 30 acciones pasadas mas recientes. La salida incluye una traza de razonamiento (etiquetas think) y la siguiente accion del navegador.

El entrenamiento tiene dos fases: primero ajuste fino supervisado (SFT) sobre trayectorias de navegacion destiladas, y despues aprendizaje por refuerzo en linea con GRPO sobre sitios web en vivo. Se utilizaron los datasets allenai/MolmoWebMix2, allenai/MolmoWebMix2-VQA y allenai/MolmoWebMix2-Grounding. La familia publica dos checkpoints intermedios por tamano (stage1 y stage2) para reproducibilidad; la version final con RL es la recomendada para uso como agente.

## Capacidades

- Generacion de acciones de navegador como llamada a herramienta: clic, escritura, scroll, visita de URL.
- Comprension de imagenes: procesa capturas de pantalla de paginas web actuales.
- Razonamiento en multiple pasos (multi-step): itera observacion y accion hasta completar la tarea.
- Memoria de corto plazo: considera las 30 acciones previas.
- Modo de razonamiento: emite traza de pensamiento mediante etiquetas think.
- Soporte de tool calling en el formato estandar de Qwen, compatible con endpoints OpenAI.
- Capacidad de grounding descrita en los datasets de entrenamiento (MolmoWebMix2-Grounding).
- Multilingue: solo ingles.

## Casos de uso

- Automatizacion de tareas web repetitivas: rellenar formularios, realizar compras o consultar informacion en portales internos, usando el agente como controlador de un navegador real.
- Testing de calidad de aplicaciones web (QA de UI): el agente ejecuta flujos de usuario de extremo a extremo sobre capturas y detecta regresiones de forma visual.
- Extraccion de datos desde paginas: el agente navega, desplaza y recopila informacion de sitios sin API, emitiendo acciones hasta llegar a la vista deseada.
- Agentes de atencion al cliente sobre portales de autoservicio: el modelo ejecuta pasos guiados en el navegador siguiendo instrucciones en lenguaje natural.
- Monitorizacion de precios y disponibilidad: ciclos de visita y lectura de fichas de producto con seguimiento de estado mediante las 30 acciones recientes.
- Automatizacion de tareas administrativas en back-office: consulta de facturas, tramitacion de formularios y descarga de documentos en portales corporativos.
- Entorno de investigacion para agentes web: gracias a la liberacion completa de datos, pipeline y codigo, sirve como base para experimentos de refuerzo y destilacion.

## Benchmarks y rendimiento

La model card indica que MolmoWeb2 supera a los agentes web de pesos abiertos de tamano similar en WebVoyager, Online-Mind2Web, DeepShop y Odysseys, y que esta a la par de GLM 5.3 Flash (aproximadamente 12 veces mayor) y de GPT-5.4. No se proporcionan cifras numericas concretas por benchmark en la informacion disponible.

| Benchmark | MolmoWeb2-27B | Comparativa indicada |
|---|---|---|
| WebVoyager | no disponible | no disponible |
| Online-Mind2Web | no disponible | no disponible |
| DeepShop | no disponible | no disponible |
| Odysseys | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo de pesos (el repositorio ocupa 54,7 GB), por lo que se requiere al menos una GPU de 80 GB o distribucion multi-GPU.
- GPU recomendadas para precision completa: A100 80GB, H100 80GB o configuraciones multi-GPU de menor memoria.
- En GPU de consumo: no cabe sin cuantizacion; con cuantizacion de 4 bits (si existe, no disponible en la informacion) rondaria unos 15-18 GB, por lo que encajaria en RTX 4090 (24 GB), sin datos oficiales de cuantizacion.
- Opciones de despliegue: vLLM y SGLang con parser de tool-calling de Qwen y endpoint compatible con OpenAI; soporte en la libreria transformers (tags: transformers).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-27B | 27B | 16.384 tokens | Referencia: supera agentes abiertos similares; a la par de GLM 5.3 Flash y GPT-5.4 (sin cifras) | Apache 2.0 | Pesos en Hugging Face, datos y codigo abiertos |
| MolmoWeb2-9B | 9B | no disponible | No disponible (misma familia, mismo benchmark) | Apache 2.0 | Pesos, datos y codigo abiertos |
| MolmoWeb2-4B | 4B | no disponible | No disponible (misma familia, mismo benchmark) | Apache 2.0 | Pesos, datos y codigo abiertos |
| MolmoWeb2-2B | 2B | no disponible | No disponible (misma familia, mismo benchmark) | Apache 2.0 | Pesos, datos y codigo abiertos |
| GLM 5.3 Flash | ~12x mayor (segun la card) | no disponible | Se indica que MolmoWeb2-27B esta a la par | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; tareas en otros idiomas no estan cubiertas.
- El modelo procesa una unica captura por paso y depende de las 30 acciones previas; tareas muy largas pueden exceder ese estado.
- Alucinacion: como agente que interpreta capturas de pantalla puede equivocarse al identificar elementos o emitir acciones incorrectas; se recomienda supervisar y validar.
- Restricciones de licencia: Apache 2.0, pero Ai2 la destina a investigacion y educacion con arreglo a sus Responsible Use Guidelines; comprobar si el uso comercial en produccion cumple esas pautas.
- El recuento de parametros no esta verificado por la plataforma.
- El modelo esta recien publicado (26 de diciembre de 2026), con 0 descargas y 0 likes; el ecosistema de soporte (cuantizaciones GGUF, etc.) puede ser escaso.
- Sesgos concretos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alonewolf001/molmoweb2_27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Paper: https://allenai.org/papers/molmoweb2
- Codigo: https://github.com/allenai/molmoweb
- Demo: https://molmoweb.allen.ai/
- Coleccion de modelos: https://huggingface.co/collections/allenai/molmoweb2
- Coleccion de datos: https://huggingface.co/collections/allenai/molmoweb2-data
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Lineas de uso responsable de Ai2: https://allenai.org/responsible-use
- Checkpoints intermedios: https://huggingface.co/allenai/molmoweb2_27B_stage1 y https://huggingface.co/allenai/molmoweb2_27B_stage2
