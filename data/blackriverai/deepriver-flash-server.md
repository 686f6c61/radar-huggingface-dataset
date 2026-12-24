# BlackRiverAI/DeepRiver-Flash-Server

## Resumen

DeepRiver Flash Server v0.5.0 es un motor de inferencia local desarrollado por BlackRiver AI, no un modelo de pesos propio. Su funcion es ejecutar el checkpoint completo DeepSeek V4.1 Flash 1214 —todos los 384 expertos en las 40 capas, con una ventana de contexto de 1.048.576 tokens y una tabla Engram respaldada por SSD de 103 GiB— sobre una unica maquina AMD Strix Halo con 128 GB de memoria unificada. El repositorio de Hugging Face no aloja pesos ni adaptadores: solo contiene el motor, el empaquetado y las herramientas operativas.

El problema que resuelve es de capacidad: el checkpoint pesa 232 GiB (249 GB) en siete shards GGUF, con un backbone de 128,89 GiB (123,00 GiB de tensores expert by routed) mas 103,00 GiB adicionales de tabla Engram. DeepRiver trata el checkpoint como una jerarquia de almacenamiento y computo, combinando streaming de expertos desde NVMe con cache acotada, tabla Engram en SSD, decodificacion especulativa DSpark y rutas nativas MXFP4/MXFP8.

Es relevante ahora porque demuestra inferencia viable de un modelo de mezcla de expertos de gran tamano sobre hardware de consumidor/prosumer (gfx1151, ROCm 7.15), con resultados reportados por el autor de 32,4 tok/s en modo Flash, 25,6 tok/s en modo Turbo (experimental) y 10,7 tok/s en modo Native.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del checkpoint DeepSeek V4.1 Flash 1214; motor de inferencia DeepRiver sobre Gufo |
| Parametros totales | No disponible (peso en disco de 232 GiB / 249 GB en 7 shards GGUF; backbone de 128,89 GiB) |
| Parametros activos | No disponible; 384 expertos por capa, 40 capas, enrutados por cargado/esparso |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF (incluye IQ4_NL, IQ2_XS); ruta nativa MXFP4 (expertos) y MXFP8 (proyecciones densas); BF16 en embeddings/head; F32 en routers |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (para el motor); la licencia de los pesos del checkpoint depende de DeepSeek |
| Formato de pesos | GGUF (7 shards) y ruta nativa MXFP4/MXFP8; el repositorio no aloja pesos |
| Version | v0.5.0 |
| Hardware objetivo | AMD Strix Halo, gfx1151, ROCm 7.15, 128 GB de memoria unificada |
| Pipeline | text-generation |
| Tamano del repositorio | 0.0 GB (solo motor y documentacion) |

## Arquitectura y entrenamiento

DeepRiver no entrena ningun modelo: la arquitectura, los pesos, el tokenizador, la plantilla de chat y el drafter DSpark pertenecen a DeepSeek. DeepRiver es la integracion de produccion de BlackRiver AI alrededor de Gufo, con rutas de kernel nativas MXFP4/MXFP8, politicas de streaming y cache, herramientas de cuantizacion y validacion operativa.

El checkpoint de DeepSeek V4.1 Flash 1214 ocupa 232 GiB en siete shards GGUF. El backbone es de 128,89 GiB, de los cuales 123,00 GiB corresponden a tensores expertos enrutados, y la tabla Engram suma 103,00 GiB. El motor reparte el estado en clases de almacenamiento: pesos densos, expertos compartidos, routers, atencion, puertas Engram, KV comprimido en FP4, workspace de prefill, drafter DSpark y proyector de vision residen en dispositivo; los embeddings de tokens y las filas de puertas Engram se mapean en host; los expertos gate/up/down de las 40 capas se transmiten desde NVMe con una cache accesible por GPU de aproximadamente 88-98 GiB segun perfil; y la tabla Engram (IQ4_NL de 103 GiB o MXFP8 externa de 202,8 GB) vive en SSD.

Cuatro mecanismos habilitan la ejecucion en 128 GB: streaming de expertos con cache acotada y eviction LRU por frecuencia de uso, lecturas directas alineadas de 1 MiB (rafagas de 512 KiB), prefetch predictivo por router de la siguiente capa y streaming por oleadas de sub-expertos (filas gate/up se lanzan al llegar, filas down cuando llega la pieza 2); tabla Engram en SSD con hash de 4-gramos a 48 filas de 256 valores por token, leidas con positioned reads y dequantizadas en host; decodificacion especulativa DSpark en tres etapas que propone hasta cinco tokens desde el stream residual del objetivo y los verifica en una pasada, con profundidad adaptativa basada en confianza aprendida, margen top-1/top-2 y residencia en cache de expertos; y una ruta nativa sin perdida (MXFP4 de 268,95 GiB para expertos enrutados, MXFP8 para proyecciones densas). Se dispone tambien de cache de prompt con checkpoints de estado del decodificador (KV, historial Engram, replay ring), 4 GiB en RAM y hasta 32 GiB en disco, para que una conversacion de agente solo re-prefill del sufijo nuevo.

## Capacidades

- Generacion de texto autoregresiva con ventana de 1.048.576 tokens.
- Razonamiento de multiples pasos sobre contexto largo con cache de prompt persistente.
- Mezcla de expertos con enrutamiento a 384 expertos por capa en 40 capas, todos preservados sin poda ni fusion.
- Servidor HTTP compatible con las APIs de OpenAI y Anthropic en el puerto 8091, con SSE en streaming.
- Soporte de herramientas (tools) y vision, segun la descripcion de la capa de servicio Gufo (se menciona tokenizador, sampling y proyector de vision).
- LoRA, segun las etiquetas del repositorio.
- Decodificacion especulativa con drafter DSpark de tres etapas y hasta 5 tokens propuestos; la salida greedy no cambia con la politica de ancho de draft.
- Soporte de cuantizacion y herramientas de cuantizacion para el formato GGUF y ruta nativa MXFP4/MXFP8.
- Idiomas: ingles unicamente.
- No se indica soporte de audio ni de etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con re-prefill acotado gracias a la cache de prompt (4 GiB en RAM y hasta 32 GiB en disco) y a la ventana de 1.048.576 tokens, que permite mantener historicos largos sin reenviar el contexto completo.
- Analisis de documentos extensos en local: procesar codigos de gran volumen usando la ventana de 1M tokens y la tabla Engram en SSD, sin salida a servicios en la nube.
- Agentes de multiples pasos: la API compatible con OpenAI y Anthropic, el soporte de herramientas y la cache de estado del decodificador facilitan bucles de razonamiento y llamadas a herramientas con contexto reutilizado.
- Despliegue en estacion de trabajo con GPU AMD: ejecutar un checkpoint que excede la memoria del equipo mediante streaming de expertos desde NVMe a traves de ROCm 7.15 sobre gfx1151, con tools de presupuesto de memoria (preflight.py, memory_budget.py).
- Evaluacion e investigacion en contexto largo: experimentar con prompts cercanos a 1M tokens usando checkpoints reutilizables y la politica de eviction de la cache de expertos.
- Prototipado de pipelines de generacion con herramientas: integrar el servidor :8091 en entornos locales que hablen el protocolo de OpenAI o Anthropic, con decodificacion especulativa para reducir latencia.
- Pruebas comparativas de cuantizacion: alternar perfiles GGUF (IQ4_NL, IQ2_XS) y la ruta nativa MXFP4/MXFP8 para medir el compromiso entre 32,4 tok/s (Flash), 25,6 tok/s (Turbo, experimental) y 10,7 tok/s (Native).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son de velocidad de inferencia en Strix Halo con 128 GB:

| Modo | Velocidad reportada |
|---|---|
| Flash | 32,4 tok/s |
| Turbo (experimental) | 25,6 tok/s |
| Native | 10,7 tok/s |

## Requisitos de hardware

- Memoria unificada objetivo: 128 GB (AMD Strix Halo, gfx1151).
- Backbone en dispositivo: 128,89 GiB, con 123,00 GiB de tensores expertos enrutados en streaming; el checkpoint completo ocupa 232 GiB / 249 GB en 7 shards GGUF.
- Tabla Engram: 103,00 GiB (IQ4_NL) en SSD o 202,8 GB (MXFP8 externa) en perfiles nativos.
- Cache de expertos en GPU: aproximadamente 88-98 GiB segun perfil.
- Cache de prompt: 4 GiB en RAM y hasta 32 GiB en disco.
- GPU recomendadas: AMD Strix Halo (gfx1151) con ROCm 7.15; no se indican A100, H100 ni RTX 4090 en la documentacion disponible.
- Encaje en GPU de consumidor: si, en equipos Strix Halo con 128 GB de memoria unificada; no hay datos para otras tarjetas.
- Opciones de despliegue: servidor DeepRiver sobre Gufo con API HTTP en el puerto 8091; el repositorio menciona herramientas preflight.py y memory_budget.py. No se documentan vLLM, llama.cpp, Ollama ni TGI para este motor.
- Latencia y throughput: 32,4 tok/s (Flash), 25,6 tok/s (Turbo, experimental) y 10,7 tok/s (Native), reportados por el autor en el hardware objetivo.

## Comparativa con modelos similares

No se dispone de tablas comparativas en la informacion proporcionada. Los siguientes datos comparan el checkpoints objetivo con el propio motor, que no es un modelo:

| Elemento | DeepSeek V4.1 Flash 1214 (checkpoint ejecutado) | DeepRiver Flash Server v0.5.0 (motor) |
|---|---|---|
| Tipo | Modelo MoE | Motor de inferencia |
| Parametros | No disponible (232 GiB en GGUF) | No aplica |
| Contexto | 1.048.576 tokens | No aplica (soporta ese contexto) |
| Licencia | De DeepSeek, no disponible en la ficha | MIT |
| Disponibilidad de pesos | No alojados en el repositorio | Motor en repo de 0,0 GB |
| Hardware | Strix Halo 128 GB (via DeepRiver) | gfx1151, ROCm 7.15 |

Comparativas con otras alternativas de la misma categoria (motores de inferencia o modelos de tamano equivalente): no disponible.

## Limitaciones y advertencias

- DeepRiver no es un modelo fundacional nuevo: la arquitectura, los pesos, el tokenizador, la plantilla de chat y el drafter DSpark son de DeepSeek; no se debe atribuir el rendimiento del modelo a BlackRiver AI.
- El repositorio no aloja pesos ni adaptadores; obtener el checkpoint DeepSeek V4.1 Flash 1214 corre por cuenta del usuario y esta sujeto a su licencia.
- La licencia MIT del motor no exime del cumplimiento de la licencia de los pesos.
- Soporte de idiomas limitado a ingles (en).
- Requisitos de hardware muy especificos: AMD Strix Halo gfx1151 con 128 GB y ROCm 7.15; no hay informacion de funcionamiento en NVIDIA ni en otras GPUs.
- Rendimiento dependiente de SSD/NVMe: el streaming de expertos (232 GiB) y la tabla Engram (103 GiB) exigen almacenamiento rapido y espacio libre; los valores de tok/s son del autor y no han sido verificados de forma independiente.
- El modo Turbo se marca como experimental; la decodificacion especulativa puede alterar el perfil de latencia segun la residencia en cache de expertos.
- Posible riesgo de alucinacion propio de un modelo generativo de gran tamano; no se han publicado evaluaciones de seguridad o sesgo.
- El repositorio muestra 0 descargas y 1 like en el momento de la consulta, con creacion el 17-12-2026 y actualizacion el 18-12-2026; ecosistema y validacion externa muy limitados.
- No hay datos de benchmarks estandar, ni de cuantizacion fuera de los perfiles descritos, ni de compatibilidad con vLLM, llama.cpp u Ollama.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BlackRiverAI/DeepRiver-Flash-Server
- Perfil del autor en Hugging Face: https://huggingface.co/BlackRiverAI
- GitHub del proyecto: https://github.com/BlackRiver-AI/DeepRiver-Flash-Server
- Release v0.5.0: https://github.com/BlackRiver-AI/DeepRiver-Flash-Server/releases/tag/v0.5.0
- Documentacion ROCm: https://rocm.docs.amd.com/
- Imagen de rendimiento del autor: https://huggingface.co/BlackRiverAI/DeepRiver-Flash-Server/resolve/main/assets/deepriver-flash-server-performance-showcase.webp
