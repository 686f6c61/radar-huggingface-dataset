# mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo master-is-six/ComputerUse-Qwen3.5-9B-Uncensored, un modelo de lenguaje multimodal de 9B parametros orientado a tareas de computer use (uso de ordenador) y GUI grounding. Lo publica mradermacher, un conocido mantenedor de cuantizaciones estaticas GGUF en Hugging Face, que genera las versiones Q2_K a f16 junto con los suplementos multimodales mmproj. El modelo base esta construido sobre la familia Qwen3.5 (9B) y ha sido sometido a un proceso de abliteration para eliminar los rechazos (zero-refusal), lo que lo hace util en escenarios donde los filtros de seguridad estandar interfieren con la tarea.

La relevancia de este lanzamiento radica en su enfoque especifico hacia el control de interfaces graficas: el modelo esta post-entrenado para localizar elementos en pantalla (GUI grounding) y ejecutar acciones sobre ellos, con menciones explicitas a ScreenSpot-v2 en sus etiquetas. Al estar disponible en GGUF, puede desplegarse en hardware de consumo mediante llama.cpp u Ollama, lo que democratiza la experimentacion con agentes de computer use sin depender de infraestructura en la nube.

El modelo tiene 8.953.803.264 parametros (aproximadamente 8,95B), soporta los idiomas ingles y chino, y se distribuye bajo licencia Apache 2.0. Esta ficha describe la version GGUF publicada por mradermacher, que es una cuantizacion estatica del modelo original de master-is-six.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5 9B; detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mas suplementos mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un VLM de la familia Qwen3.5 con 9B parametros, lo que implica un transformer multimodal con capacidad de procesar imagenes (capturas de pantalla) y texto. La model card del repositorio GGUF no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion), por lo que esos datos no estan disponibles. El modelo ha sido post-entrenado especificamente para computer use y GUI grounding, segun las etiquetas del repositorio, con mencion explicita a ScreenSpot-v2 como benchmark de referencia para la localizacion de elementos en pantalla.

El proceso de abliteration aplicado al modelo base elimina la direccion de rechazo en el espacio de activaciones, dando lugar a un modelo zero-refusal con modo dual de no-censura (dual-mode-uncensored). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion realizada por mradermacher es estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye suplementos multimodales mmproj en f16 y Q8_0 para el procesamiento de imagenes en llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal: acepta imagenes (capturas de pantalla) junto con texto, gracias a los ficheros mmproj incluidos.
- GUI grounding: localizacion de elementos de interfaz en capturas de pantalla, entrenado con referencia a ScreenSpot-v2.
- Computer use: ejecucion de tareas de control de interfaz grafica (clic, escritura, navegacion) a partir de instrucciones en lenguaje natural.
- Modo zero-refusal / uncensored: no aplica rechazos de seguridad, lo que permite operar en dominios restringidos por filtros convencionales.
- Razonamiento multi-paso orientado a agentes (segun las etiquetas de post-training y computer use).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades especiales (vision, audio, thinking mode): vision confirmada; audio y etiquetas think no disponibles en la informacion.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo puede recibir una captura de pantalla y una instruccion ("abre el menu de ajustes y cambia el idioma") y devolver la accion de clic o teclado correspondiente, gracias a su entrenamiento en GUI grounding.
- Testing automatizado de interfaces: integrado en pipelines de QA, el modelo identifica elementos visuales en capturas y genera secuencias de interaccion para validar flujos de usuario sin selectores DOM fragiles.
- Asistentes de accesibilidad: descripcion y navegacion de interfaces para usuarios con discapacidad visual, interpretando la pantalla y traduciendo la intencion del usuario en acciones concretas.
- RPA (automatizacion robotica de procesos) con modelos locales: al caber en GGUF Q4_K_M (5,8 GB), puede ejecutarse en estaciones de trabajo sin GPU dedicada, sustituyendo scripts de automatizacion fragiles por un agente visual.
- Investigacion en seguridad de agentes: su naturaleza uncensored permite estudiar comportamientos limite y vectores de ataque en agentes de computer use sin que el modelo rechace las pruebas.
- Prototipado de agentes multimodales en local: con llama.cpp u Ollama, un desarrollador puede montar un bucle percepcion-accion sobre capturas de pantalla en su propio portatil, sin costes de API.
- Generacion de datos sinteticos de interaccion GUI: el modelo puede anotar capturas con las coordenadas de elementos y acciones esperadas, alimentando el entrenamiento de otros agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del repositorio mencionan ScreenSpot-v2 como benchmark de referencia para GUI grounding, pero no se incluyen puntuaciones numericas. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin mmproj ni KV cache):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - IQ4_XS: ~5,4 GB
  - Q4_K_M: ~5,8 GB (recomendado por el autor como rapido)
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
- Suplemento multimodal: anadir 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16) si se procesan imagenes.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M/Q5_K_M con mmproj; RTX 4090 (24 GB) para Q8_0 o f16 con margen; A100/H100 no necesarias pero validas para despliegues concurrentes.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB (Q4_K_M + mmproj) hasta una RTX 4060 Ti 16 GB (Q8_0 + mmproj). En 8 GB de VRAM cabe Q4_K_M sin mmproj o con mmproj en CPU.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF y mmproj), Ollama, LM Studio, y servidores compatibles con la API de endpoints (el repositorio incluye la etiqueta endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored (este) | 8,95B | No disponible | Computer use / GUI grounding, uncensored | Apache 2.0 | GGUF, safetensors |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B totales (3B activos, MoE) | No disponible | Texto general abliterated | No disponible | GGUF |
| Qwen3.5-9B base (referencia de familia) | 9B | No disponible | Texto multimodal general | No disponible | safetensors |

La comparativa con alternativas de computer use especializadas (por ejemplo, modelos tipo OS-Atlas o CogAgent) no esta disponible en la informacion proporcionada, ya que no se han encontrado datos de rendimiento ni especificaciones de esos modelos en la busqueda realizada.

## Limitaciones y advertencias

- Modelo uncensored: la abliteration elimina los rechazos de seguridad, por lo que puede generar contenido danino, ofensivo o ilegal sin filtro. No es apto para despliegues orientados al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: como todo modelo de 9B, puede inventar coordenadas de elementos inexistentes o acciones invalidas en la pantalla; requiere validacion en el bucle del agente.
- Idiomas limitados: solo ingles y chino declarados; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que impide planificar tareas que requieran historiales largos de capturas o conversaciones.
- Arquitectura interna no documentada: sin datos de capas, atencion o estrategia de fusion multimodal, la depuracion de fallos en produccion resulta mas dificil.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y la naturaleza uncensored trasladan al desplegador toda la responsabilidad legal y etica.
- Cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la precision en tareas de grounding, que dependen de la percepcion visual fina; se recomienda Q4_K_M o superior para computer use.
- Suplemento mmproj imprescindible para vision: si se olvida cargarlo en llama.cpp, el modelo ignorara las imagenes y fallara en las tareas de grounding.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ComputerUse-Qwen3.5-9B-Uncensored-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
