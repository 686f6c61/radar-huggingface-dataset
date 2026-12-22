# AEUPH/jinxai-smolswarm-9b-btc158-ternary-v1

## Resumen

JINXAI NEXUS SmolSwarm-9B BTC158 Ternary es una version cuantizada a 2,5 bits por peso del modelo base HuggingFaceSwarms/SmolSwarm-9B (Apache-2.0), publicada por el usuario AEUPH. El modelo aplica el codec propietario JINXAI NEXUS BTC158, que empaqueta pesos ternarios {-1, 0, +1} en 2 bits con una escala FP16 por grupo de 32, reduciendo el repositorio original de 17,53 GB a 5,95 GB (factor de compresion de 2,95x). La cuantizacion afecta a 358 tensores lineales, mientras que 402 tensores de frontera (embeddings, normalizaciones y lm_head) se conservan sin perdida.

Se trata de un modelo de generacion de texto orientado a despliegue en el borde (edge-AI) y entornos con VRAM limitada, donde la reduccion de huella de memoria permite ejecutar un modelo de 9B en GPUs de consumo o incluso en hardware con aceleracion ternaria tipo BitNet. La ficha se publica con muy poca informacion verificable: el autor no documenta la arquitectura del modelo base, los idiomas soportados, el contexto ni benchmarks de calidad tras la cuantizacion, por lo que buena parte de los datos tecnicos quedan como no disponibles.

La relevancia actual del modelo reside en su enfoque de compresion agresiva con preservacion de tensores criticos y en su integracion con el ecosistema JINXAI NEXUS MCP 2.0, que ofrece herramientas para comprimir y desplegar modelos propios. No obstante, la ausencia de evaluaciones estandar y el hecho de que el repo tenga 0 descargas y 1 like aconsejan tratarlo como un experimento tecnico mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como qwen3_5; detalles de capas no publicados) |
| Parametros totales | 9B (segun nombre del modelo base SmolSwarm-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 2,5 bits/weight (2-bit packed {-1,0,+1} + escala FP16 por grupo de 32); 358 tensores cuantizados, 402 tensores de frontera en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB (5,95 GB segun medicion del autor; original 17,53 GB) |
| Similitud coseno media | 0,814755 |
| RMSE medio | 0,008634 |
| SHA-256 | 80e9e656d04736036c658cd9fcf7947378e45c62e91f306e5dd7e617fafd65bc |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo base SmolSwarm-9B mas alla de la etiqueta `qwen3_5` en los tags de Hugging Face, que sugiere una familia tipo Qwen 3.5, y del tamano nominal de 9B parametros. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el codec BTC158: un esquema de cuantizacion ternaria de 2,5 bits que combina pesos empaquetados en 2 bits con valores {-1, 0, +1} y una escala FP16 por cada grupo de 32 pesos. El autor reporta que se cuantizaron 358 tensores lineales y se preservaron 402 tensores de frontera (embeddings, normas y lm_head) sin perdida, lo que explica la similitud coseno media de 0,814755 y un RMSE medio de 0,008634 frente al modelo original. La compresion se realizo en una GPU NVIDIA A16 de Vultr mediante la herramienta `btc158_compress` expuesta en el portal MCP del autor.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base SmolSwarm-9B, no verificadas tras la cuantizacion.
- Soporte de tool calling y function calling: no confirmado en la documentacion; el tag `mcp` hace referencia al ecosistema de compresion del autor, no necesariamente a capacidades del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible en Hugging Face).
- Modo de pensamiento (thinking): no disponible.
- Vision y audio: no disponibles; el pipeline es exclusivamente de texto.
- Ejecucion en hardware con aceleracion ternaria tipo BitNet: posible en teoria por el formato de pesos, no verificado por el autor.

## Casos de uso

- Despliegue en GPUs de consumo: con 5,95 GB de pesos, el modelo cabe en GPUs de 8 GB de VRAM como la RTX 3060 Ti o la RTX 4060, permitiendo inferencia local de un modelo de 9B sin depender de la nube.
- Prototipado de asistentes conversacionales en el borde: el formato ternario y el pipeline conversacional lo hacen adecuado para demos de chatbot en dispositivos con recursos limitados, siempre que se acepte la perdida de calidad de la cuantizacion.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden usar este checkpoint como referencia para medir el impacto de la cuantizacion ternaria de 2,5 bits frente al modelo original SmolSwarm-9B, comparando similitud coseno y RMSE.
- Generacion de codigo en entornos con VRAM restringida: si el modelo base conserva sus capacidades de codigo, podria integrarse en editores locales o pipelines de CI/CD en maquinas sin GPUs de datacenter, aunque no hay benchmarks que lo confirmen.
- Compresion de modelos propios mediante JINXAI NEXUS MCP: el autor ofrece el codec `btc158_compress` a traves de un portal MCP con 72 herramientas, util para equipos que quieran replicar el proceso en otros modelos Apache-2.0.
- Estimacion de requisitos para offload en ComfyUI: el estimador de offload del portal del autor permite calcular si un modelo comprimido cabe en un hardware concreto antes de desplegarlo.
- Experimentacion con inferencia ternaria en hardware BitNet: el formato {-1, 0, +1} es compatible en concepto con kernels ternarios, aunque el autor no publica kernels ni pruebas de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente al modelo original:

| Metrica | Valor |
|---|---|
| Similitud coseno media | 0,814755 |
| RMSE medio | 0,008634 |
| Tamano original | 17,53 GB |
| Tamano cuantizado | 5,95 GB |
| Factor de compresion | 2,95x |
| Tensores cuantizados | 358 |
| Tensores preservados | 402 |

No hay datos de MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar, ni comparativas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB solo para pesos en el formato BTC158; con overhead de contexto y activaciones, entre 7 y 9 GB segun longitud de secuencia.
- GPU recomendadas: NVIDIA A16 (usada por el autor para la compresion), RTX 3060 Ti, RTX 4060, RTX 4070 y superiores.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: el repo usa safetensors, por lo que es compatible con Transformers y vLLM si el formato ternario se descomprime a precision estandar; no hay soporte documentado para llama.cpp, Ollama o TGI con pesos ternarios nativos.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| AEUPH/jinxai-smolswarm-9b-btc158-ternary-v1 | 9B | no disponible | 5,95 GB | Apache-2.0 | Cuantizacion ternaria 2,5 bits, sin benchmarks |
| HuggingFaceSwarms/SmolSwarm-9B | 9B | no disponible | 17,53 GB | Apache-2.0 | Modelo base sin cuantizar, referencia de calidad |
| Modelos BitNet b1.58 de 3B (Microsoft) | 3B | 4K aprox. | ~2 GB | MIT | Entrenados nativamente en ternario, no cuantizados a posteriori |

No se dispone de comparativas publicadas con otros modelos de 9B cuantizados a 2,5 bits. La diferencia clave frente a BitNet b1.58 es que este checkpoint aplica cuantizacion ternaria a un modelo entrenado en precision completa, no entrenado nativamente en ternario, lo que suele implicar mayor perdida de calidad.

## Limitaciones y advertencias

- La similitud coseno media de 0,814755 indica una perdida de fidelidad notable frente al modelo original; la calidad de generacion puede degradarse de forma significativa.
- No hay benchmarks que cuantifiquen la perdida de rendimiento en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no evaluado; la cuantizacion agresiva suele aumentar la probabilidad de salidas incoherentes.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue correcto.
- Longitud de contexto no disponible; no se recomienda asumir contextos largos sin verificacion.
- Licencia Apache-2.0 permite uso comercial, pero el codec BTC158 y las herramientas MCP del autor tienen su propia documentacion en GitHub que conviene revisar antes de usarlos en produccion.
- Repositorio con 0 descargas y 1 like: no hay validacion de la comunidad ni reportes independientes de uso.
- El modelo base se etiqueta como `qwen3_5`, pero no se publican detalles de arquitectura; la compatibilidad con herramientas de Qwen no esta garantizada.
- El formato ternario empaquetado en 2 bits puede no ser directamente interpretable por librerias estandar como vLLM o llama.cpp sin una capa de descompresion previa.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-smolswarm-9b-btc158-ternary-v1
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Portal MCP 2.0: https://mcp.dubwarz.live/
- Estimador de offload para ComfyUI: https://mcp.dubwarz.live/comfy-estimator
- Registro MCP oficial: `io.github.aeuphoraex/jinxai-nexus-mcp`
- Wiki tecnica: https://github.com/aeuphoraex/jinxai-nexus-mcp/wiki
- Comunidad en Reddit: https://www.reddit.com/r/dubwarz/
