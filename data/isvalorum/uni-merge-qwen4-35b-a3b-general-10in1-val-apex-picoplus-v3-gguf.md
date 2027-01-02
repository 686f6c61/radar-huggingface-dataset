# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF

## Resumen
Uni-Merge-Qwen4-35B-A3B-General-10in1 en su variante PicoPlus V3 es una cuantizacion GGUF realizada por IsValorum (serie APEX) sobre el modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1. El modelo base es un modelo Qwen4 de arquitectura MoE (Mixture of Experts) con 35B parametros totales y A3B indica 3B parametros activos por token, resultado de una fusion ("merge") de 10 modelos especializados en una unica variante de proposito general. El repositorio es un paquete de pesos cuantizados en GGUF orientado a inferencia local con llama.cpp y herramientas compatibles, con soporte multimodal (pipeline image-text-to-text y fichero mmproj).

La relevancia de esta ficha reside en que ofrece una via practica para ejecutar un MoE multimodal de 35B con solo 8.75 GiB de pesos PicoPlus (+ fichero NGRAM opcional) en hardware de consumo o servidores modestos, manteniendo la licencia Apache 2.0 heredada del modelo base. La cuantizacion es de tipo quirurgico por tensor: el autor documenta el mapa de precision por componente (por ejemplo, output.weight en Q6_K y token_embd.weight en Q4_K), con uso de imatrix.

El repositorio se creo el 30 de diciembre de 2026 y se actualizo el 31 de diciembre de 2026, acumulando 1.418 descargas y 2 likes en Hugging Face. No se han publicado datos de benchmarks, idiomas soportados ni longitudes de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo Qwen4, multimodal (image-text-to-text); detalles de capas no disponibles |
| Parametros totales | 35B (segun nombre del modelo; no confirmado en ficha) |
| Parametros activos | 3B (segun sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; tier PicoPlus de 8.75 GiB + NGRAM opcional; tensor map auditado (ej. output.weight Q6_K, token_embd.weight Q4_K); tabla completa por tensor no incluida en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; no disponible en este repo) |

## Arquitectura y entrenamiento
El modelo base es un MoE Qwen4 de 35B parametros totales y 3B activos por token, producto de una fusion de 10 modelos ("10in1") en el area general. La arquitectura exacta de capas, atencion y mecanismo de enrutamiento de expertos no se detalla en la informacion proporcionada, aunque las etiquetas del repositorio indican componentes caracteristicos de modelos Qwen recientes: MoE, "ple" (probablemente positional/logit enhancement o similar), "mtp" (multi-token prediction), "ngram" y soporte multimodal con fichero mmproj.

La variante PicoPlus V3 es una cuantizacion GGUF realizada por IsValorum en computacion en la nube propia, con mapa de precision quirurgico por tensor auditado sobre el GGUF fisico. El autor publica una familia completa de tiers de cuantizacion (MiniPlus 14.39 GiB, NanoPlus 11.58 GiB, MicroPlus 9.94 GiB, PicoPlus 8.75 GiB) con versiones base y abliteradas, y utiliza imatrix y ficheros NGRAM opcionales para la decodificacion. No hay informacion en la fuente sobre el dataset de entrenamiento del modelo base, tokens de entrenamiento ni procesos de RLHF/DPO.

## Capacidades
- Generacion de texto y conversacion general en castellano/ingles (idiomas no confirmados oficialmente; no disponibles).
- Razonamiento y resolucion de tareas generales, dado el origen "General-10in1" del merge.
- Capacidades multimodales imagen-texto segun el pipeline image-text-to-text y la presencia de fichero mmproj.
- Soporte de decodificacion con ficheros NGRAM opcionales (tier "+ NGRAM of choice") para reducir perplejidad en inferencia local.
- Ejecucion en llama.cpp con backends CUDA, Vulkan y CPU.
- Integracion en el agente de escritorio V-Agent (Windows 10/11) del autor, con 7 servidores MCP y herramientas de ficheros, comandos, busqueda web DuckDuckGo, navegacion autonoma, descargas HTTP y Hugging Face.
- Compatibilidad con flujos de agentes y tool calling via MCP en V-Agent; no hay confirmacion explicita de function calling nativo en la fuente.
- Multi-token prediction ("mtp") como capacidad arquitectonica etiquetada, aunque su uso practico en GGUF no se detalla.

## Casos de uso
- Inferencia local en equipos de consumo: el tier PicoPlus de 8.75 GiB permite cargar un MoE de 35B con 3B activos en GPUs de 12-16 GB (RTX 4070/4080/4090) o incluso en CPU con llama.cpp, manteniendo la velocidad de un modelo de 3B activos.
- Asistencia multimodal imagen-texto en escritorio: gracias al fichero mmproj y al pipeline image-text-to-text, se puede describir imagenes, extraer texto de capturas y responder preguntas sobre diagramas en aplicaciones locales.
- Automatizacion de agentes personales en Windows: integrandolo en V-Agent, el modelo puede orquestar tareas con los 7 servidores MCP (gestion de ficheros, ejecucion de comandos, busqueda web DuckDuckGo y navegacion autonoma) sin depender de la nube.
- Asistente de productividad con privacidad: al ejecutarse sin telemetria ni cuenta obligatoria (segun V-Agent), es adecuado para entornos donde los datos no deben salir del equipo, como despachos legales o administraciones publicas.
- Prototipado de modelos fusionados "merge": investigadores que quieran evaluar el efecto de fusionar 10 modelos especializados en tarea general pueden comparar este GGUF de 8.75 GiB contra el base safetensors de Qwen4-35B-A3B.
- Despliegue en servidores modestos con llama.cpp/CUDA o Vulkan: el bajo footprint en VRAM permite servir varias instancias concurrentes en una unica GPU de 24 GB (A10G, L4, RTX 4090), donde un modelo 35B denso no cabria.
- Evaluacion de cuantizacion quirurgica: el mapa de tensor auditado (output Q6_K, token_embd Q4_K, etc.) sirve como referencia practica para ingenieros que disenen sus propias recetas de cuantizacion con imatrix.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 8.75 GiB para los pesos PicoPlus, mas el overhead de contexto KV y el fichero mmproj (tamano exacto del mmproj y del NGRAM no disponible). Con cuantizacion mas agresiva o en versiones NanoPlus/MicroPlus, el footprint baja a 11.58 GiB y 9.94 GiB respectivamente (etiquetas de la familia en la fuente).
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para una ejecucion comoda con contexto medio; RTX 4070 Ti o 4070 (12 GB) justa si se anade contexto corto; A10G/L4 24 GB valida para produccion ligera.
- Cabida en GPU de consumo: si, en GPUs de 12 GB o superiores dentro de los tiers PicoPlus/MicroPlus; en GPUs de 8 GB es probable que requiera offload parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows 10/11) con motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya; no se confirma soporte de vLLM, TGI ni Ollama en la fuente (aunque al ser GGUF generico de llama.cpp es compatible con la mayoria de runtimes GGUF).
- Latencia y throughput: no disponibles. La naturaleza MoE con 3B activos deberia proporcionar un throughput significativamente superior a un 35B denso del mismo footprint, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 PicoPlus V3 (este) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face GGUF, 1.418 descargas |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 MiniPlus V3 | 35B | 3B | no disponible | Apache 2.0 | 14.39 GiB + NGRAM |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 NanoPlus V3 | 35B | 3B | no disponible | Apache 2.0 | 11.58 GiB + NGRAM |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 MicroPlus V3 | 35B | 3B | no disponible | Apache 2.0 | 9.94 GiB + NGRAM |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (base) | 35B | 3B | no disponible | Apache 2.0 (heredada) | Safetensors en Hugging Face |

No se dispone de informacion sobre otros modelos comparables (por ejemplo, otros MoE de 30-40B con 3B activos) en la fuente proporcionada, por lo que la comparativa se limita a los miembros de la propia familia y al modelo base.

## Limitaciones y advertencias
- Al tratarse de una cuantizacion 4/6 bits con imatrix y recetas quirurgicas, puede haber degradacion en tareas sensibles a precision frente al modelo base en safetensors; el autor no publica evaluaciones comparativas.
- La carpeta del modelo pesa 102.5 GB en total porque incluye multiples tiers (MiniPlus, NanoPlus, MicroPlus, PicoPlus, versiones base y abliteradas) y ficheros auxiliares; descargar solo el tier deseado es imprescindible para no consumir cuota de disco.
- Riesgo de alucinacion tipico de modelos MoE fusionados (merge): al combinar 10 modelos especializados, la calibracion de confianza puede ser heterogenea y no hay datos publicados de tasas de alucinacion.
- Idiomas soportados y contexto maximo no estan documentados: no se debe asumir soporte de castellano de calidad ni ventanas de 128k sin verificacion empirica.
- La licencia Apache 2.0 permite uso comercial, pero quien despliegue el modelo debe verificar las licencias de los 10 modelos fusionados en el merge original (no disponibles en la fuente).
- El modelo base Qwen4 es experimental ("qwen4exp" como tag): pueden existir cambios de API, templates o formatos entre revisiones; fijar una revision concreta del repo es recomendable en produccion.
- La integracion con V-Agent esta orientada a Windows 10/11 y requiere descargas de ejecutables de terceros; revisar los requisitos de cada motor (Strata, Project Maya) antes de confiar en entornos corporativos.
- El uso de ficheros NGRAM opcionales anade dependencias y consumo de disco; su ganancia real no esta cuantificada en la fuente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- V-Agent (agente de escritorio, Apache 2.0): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Mapa de tensor completo: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-GGUF/blob/main/tensor-map.tsv
- Version abliterada PicoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Tier MiniPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MiniPlus-V3-GGUF
- Tier NanoPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-NanoPlus-V3-GGUF
- Tier MicroPlus: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-MicroPlus-V3-GGUF
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
