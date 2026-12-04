# Atomic-Germ/Sico-GUI-2B-GGUF

## Resumen
Sico-GUI-2B es un agente GUI multimodal para Android desarrollado por Microsoft Research dentro del proyecto Sico. Observa la pantalla del telefono mediante capturas y actua en nombre del usuario emitiendo acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Se obtiene por ajuste fino de Qwen3.5-2B a lo largo de siete rondas de un ciclo de coevolucion datos-modelo, una metodologia en la que las trayectorias de interaccion del modelo alimentan la siguiente ronda de datos de entrenamiento.

El modelo tiene 1.881.825.088 parametros reales segun safetensors (etiquetado como 2B) y una longitud de contexto de 262.144 tokens. Su entrada combina la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos; su salida es un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML.

La ficha que nos ocupa, Atomic-Germ/Sico-GUI-2B-GGUF, es una cuantizacion en formato GGUF del modelo original de Microsoft, publicada por un tercero (Atomic-Germ) bajo licencia MIT. Es relevante porque permite ejecutar un agente GUI de 2B en entornos con menos VRAM que los requeridos por los pesos en bf16, aunque el repositorio no documenta los niveles de cuantizacion concretos ni resultados de validacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-2B |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (en el modelo base; el ejemplo de servicio usa 65.536) |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles en la informacion proporcionada) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base se distribuye en safetensors |
| Tamano del repo | 7,7 GB |
| Entradas | Tarea en texto, captura de pantalla, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de una llamada a herramienta con accion JSON |
| Desarrollador original | Microsoft Sico (cuantizacion por Atomic-Germ) |
| Fecha de publicacion | 4 de diciembre de 2026 (modelo base) |

## Arquitectura y entrenamiento
Sico-GUI-2B es un modelo de lenguaje multimodal decoder-only que procesa imagenes y texto y genera texto. Parte de Qwen3.5-2B y se ajusta mediante siete rondas de coevolucion datos-modelo: en cada ronda, un modelo mas fuerte explora tareas, genera trayectorias, se extraen ejemplos de entrenamiento y se ajusta sobre los datos acumulados. En paralelo, las trayectorias actualizan el State Machine Graph (SMG) de cada aplicacion, del que se derivan tareas de correccion y cobertura y datos sinteticos de capacidad para la siguiente ronda. El entrenamiento se realizo entre octubre y diciembre de 2026 con 8 GPU NVIDIA H20 durante 3,2 dias en total repartidos entre las siete rondas.

La salida del modelo sigue un formato estructurado: un bloque de razonamiento y resumen de paso, seguido de una llamada a herramienta con una accion JSON envuelta en etiquetas XML. El modelo esta entrenado contra un system prompt especifico del harness de Sico, con un factor de escala por defecto de 1000, y el uso de esa plantilla es necesario para obtener el mejor rendimiento. La informacion disponible no detalla la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Emision de acciones GUI estructuradas: click/tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de historial entre pasos.
- Soporte de tool calling mediante llamadas a herramienta con JSON etiquetado en XML.
- Comportamiento de agente de extremo a extremo orientado a completar tareas en aplicaciones moviles.
- Modo de pensamiento activable (enable_thinking) en el chat template.
- Procesamiento de multiples imagenes por prompt (hasta 5 imagenes y 1 video en la configuracion de ejemplo de vLLM).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso
- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y la tarea en lenguaje natural y emite la accion siguiente, lo que permite encadenar pasos hasta completar flujos como activar el Wi-Fi o navegar por menus.
- Testing automatizado de aplicaciones moviles: puede ejecutar guiones de prueba sobre AndroidWorld u otros entornos controlados, reduciendo la necesidad de scripts fragiles ligados a coordenadas fijas.
- Asistencia a usuarios con movilidad reducida: un agente basado en este modelo puede interpretar la pantalla y ejecutar acciones en nombre del usuario a partir de instrucciones en texto.
- Agentes de computer-use en pipelines de investigacion: sirve como componente de percepcion-accion en experimentos de agentes, con contexto de 262.144 tokens para mantener historiales largos de interaccion.
- Despliegue en entornos con VRAM limitada: la version GGUF permite servir el agente en hardware mas modesto que los pesos en bf16, por ejemplo en estaciones de trabajo con una sola GPU de consumo.
- Prototipado de asistentes moviles con API compatible con OpenAI: el modelo se sirve con vLLM y expone un endpoint compatible, lo que facilita integrarlo en aplicaciones existentes que ya usan ese formato.
- Evaluacion de estrategias de coevolucion datos-modelo: util como referencia reproducible para comparar el efecto de rondas adicionales de datos sobre la tasa de exito en AndroidWorld.

## Benchmarks y rendimiento
Tasa de exito (%) en AndroidWorld (116 tareas). Los resultados de Sico-GUI corresponden a la media de tres ejecuciones del checkpoint final; los de Base, a la media de tres ejecuciones.

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la informacion disponible resultados de benchmarks para la version GGUF de Atomic-Germ; los datos anteriores corresponden al modelo base de Microsoft.

## Requisitos de hardware
- El modelo base de 2B en bf16 requiere una GPU con memoria suficiente para unos 2B parametros en bf16 (aproximadamente 4 GB solo de pesos, mas overhead de activaciones y KV cache).
- La version GGUF reduce el requisito de VRAM segun el nivel de cuantizacion; los niveles concretos no estan documentados en la informacion disponible.
- GPU recomendadas para el modelo base: NVIDIA H20 (usadas en el entrenamiento), A100 o H100 para servicio de produccion; RTX 4090 viable para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, entre otras) en formatos cuantizados, aunque el repo no especifica que niveles incluye.
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 segun la model card del modelo base; llama.cpp u Ollama para los pesos GGUF (no confirmado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (tasa de exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-2B (Microsoft) | 1,88B | 262.144 | 41,1 % | MIT | Hugging Face (safetensors y GGUF de terceros) |
| Sico-GUI-0.8B (Microsoft) | 0,8B | no disponible | 29,0 % | MIT | Hugging Face |
| Sico-GUI-4B (Microsoft) | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-9B (Microsoft) | 9B | no disponible | 61,5 % | MIT | Hugging Face |

La informacion disponible no incluye otros agentes GUI comparables con datos de AndroidWorld para esta ficha.

## Limitaciones y advertencias
- El modelo esta entrenado y evaluado exclusivamente para Android; su comportamiento en otros sistemas operativos o interfaces no esta validado.
- El idioma soportado es unicamente el ingles, lo que limita su uso en entornos en castellano sin adaptacion.
- Depende de un system prompt especifico del harness de Sico; usarlo con otras plantillas puede degradar el rendimiento.
- Riesgo de alucinacion en la identificacion de elementos de la pantalla y en la eleccion de acciones, especialmente en interfaces no vistas durante el entrenamiento.
- La cuantizacion GGUF de terceros no incluye resultados de validacion publicados en la informacion disponible; conviene verificar la calidad antes de usarla en produccion.
- Aunque la licencia MIT permite uso comercial, el modelo hereda posibles sesgos del corpus de entrenamiento de Qwen3.5-2B y de las trayectorias sinteticas generadas.
- El repo GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento.
- El contexto maximo de 262.144 tokens no implica que el modelo mantenga calidad en ventanas tan largas; el ejemplo de servicio de vLLM limita a 65.536.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Atomic-Germ/Sico-GUI-2B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Plantilla de system prompt: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
