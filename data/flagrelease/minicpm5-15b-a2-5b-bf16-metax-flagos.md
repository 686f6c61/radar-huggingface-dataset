# FlagRelease/MiniCPM5-15B-A2.5B-BF16-metax-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base orientado a agentes en dispositivos de borde (smartphones, PCs) desarrollado por ModelBest. Emplea una arquitectura MoE dispersa con 15B parametros totales y 2.5B activados, disenada para ofrecer razonamiento avanzado y capacidades de agente general en hardware limitado.

El repositorio FlagRelease/MiniCPM5-15B-A2.5B-BF16-metax-FlagOS es la adaptacion de este modelo realizada por la comunidad Zhongzhi FlagOS para la plataforma MetaX (GPU MetaX C550), completada en el dia 0 del lanzamiento. Forma parte de una iniciativa que extiende el modelo a 10 plataformas de aceleradores (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1) mediante la pila de software unificada FlagOS.

Segun la model card, el modelo obtuvo 11 puntos en el Artificial Analysis Intelligence Index, situandose primero entre modelos de menos de 20B parametros, y logro 123 de 126 puntos en la final del CMO 2026 mediante una estrategia de test-time scaling "generate-verify-refine", con reconocimiento oficial de medalla de oro. Es relevante ahora porque demuestra que un modelo MoE de 2.5B parametros activos puede alcanzar rendimiento de razonamiento de primer nivel y desplegarse en chips de borde y centros de datos sin reescribir el codigo para cada acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (minicpm5_moe, custom_code) |
| Parametros totales | 15B (segun model card) |
| Parametros activos | 2.5B |
| Longitud de contexto | 66560 tokens (configurado en el servidor vLLM de referencia; no se confirma como contexto maximo nativo del modelo) |
| Tipos de cuantizacion | BF16 (esta variante); W4A8 disponible para plataformas CPU Mac M5 y CIX P1 en el ecosistema FlagRelease |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (30.0 GB, 6 shards) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B utiliza una arquitectura MoE dispersa con 15B parametros totales y 2.5B activados por token, pensada para inferencia local en dispositivos de borde. La model card no detalla el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de atencion o decodificacion especulativa especificas del modelo.

La model card si destaca dos elementos del proceso de evaluacion y despliegue: la estrategia de test-time scaling "generate-verify-refine", con la que el modelo alcanzo 123/126 puntos en la final del CMO 2026 y 32 puntos en auto-evaluacion del IMO 2026 (por encima del corte de oro de 29), y la adaptacion de la pila FlagOS, que incluye FlagTree, FlagGems (biblioteca de operadores universal), vllm-plugin-fl y FlagCX (comunicacion), permitiendo ejecutar el mismo modelo en 10 plataformas de aceleradores distintas.

## Capacidades

- Generacion de texto y razonamiento general, con resultados destacados en matematicas (Math_500 y olimpiadas).
- Capacidad de agente: la model card indica que puede integrarse con frameworks como Codex y Claude Code.
- Soporte de tool calling / function calling para tareas multi-paso.
- Desarrollo de codigo y analisis de documentos en tareas multi-paso mediante inferencia local y llamada a herramientas.
- Razonamiento multi-paso mediante test-time scaling "generate-verify-refine".
- Multilingue: chino e ingles (segun los tags y la model card).
- Capacidad de vision: no disponible (los tags del repo no incluyen vision y la model card no la menciona; la blacklist de operadores del servidor incluye algunos opacos de matriz pero no se confirma soporte multimodal).
- Modo de razonamiento extendido: no confirmado en la informacion disponible.

## Casos de uso

- Asistente de codigo local en portatiles: el modelo puede ejecutarse con inferencia local en un PC o portatil con GPU de borde (por ejemplo MetaX C550, o Mac M5 con la variante W4A8) gracias a sus 2.5B parametros activos, permitiendo autocompletado y refactorizacion sin conexion a la nube.
- Agente de automatizacion multi-paso: con soporte de tool calling y compatibilidad con Codex y Claude Code, se puede usar como agente que ejecuta secuencias de comandos, edita archivos y encadena herramientas en un flujo de desarrollo local.
- Aplicaciones moviles de borde: en smartphones con SoC ARM (por ejemplo CIX P1 o variantes W4A8), el modelo puede atender consultas de texto y razonamiento con 2.5B parametros activos, manteniendo la privacidad de los datos en el dispositivo.
- Analisis de documentos en local: procesar informes extensos y responder preguntas sobre ellos con contexto de hasta 66560 tokens segun la configuracion de referencia de vLLM.
- Razonamiento matematico asistido: para tareas de resolucion de problemas competitivos (CMO/IMO) o tutorizacion de matematicas, aplicando la estrategia generate-verify-refine sobre las respuestas generadas.
- Servicio de inferencia contenerizado en centros de datos con GPU MetaX: el repositorio incluye una imagen docker (vllm-plugin-fl:minicpm5-15b-a2.5b-metax-20261219) y comandos de arranque de vLLM con tensor parallel 1, lo que permite levantar un endpoint compatible OpenAI en minutos.
- Integracion en aplicaciones tipo AnythingLLM: la model card describe los pasos para conectar el endpoint vLLM a AnythingLLM y usarlo como asistente conversacional.

## Benchmarks y rendimiento

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-Metax-FlagOS |
|---|---:|---:|
| Math_500 | 97.2 | 97.6 |
| MMLU | 90.77 | 90.6 |
| GPQA_Diamond | no disponible | 85.35 |

Datos adicionales de la model card: Artificial Analysis Intelligence Index de 11 (primer puesto entre modelos de menos de 20B parametros), 123/126 en la final del CMO 2026 con medalla de oro oficial y 32 puntos en auto-evaluacion del IMO 2026 (corte de oro: 29).

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan 30.0 GB (6 shards), por lo que la inferencia en BF16 requiere aproximadamente 30 GB mas activaciones y cache KV; el ejemplo de la model card emplea una MetaX C550 de 64 GB con una unica GPU (TP1) y gpu-memory-utilization 0.75.
- GPU recomendadas: MetaX C550 64 GB (configuracion validada en este repositorio); el modelo tambien se publica para NVIDIA, Huawei Ascend, Hygon, Kunlun, Moore Threads, Iluvatar, T-Head, Mac M5 y CIX P1 en el ecosistema FlagRelease.
- GPU de consumo: no se confirma disponibilidad en GPUs de consumo en la informacion aportada; en BF16 los 30 GB de pesos exceden la VRAM de la mayoria de GPUs consumer. El ecosistema ofrece variantes W4A8 para las plataformas CPU Mac M5 y CIX P1.
- Opciones de despliegue: vLLM con plugin FlagOS (vllm-plugin-fl) sobre contenedor docker, con --trust-remote-code y chat_template.jinja; la model card muestra comandos completos de arranque. No se describen otros backends (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica metricas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (Metax-FlagOS) | 15B totales / 2.5B activos (MoE) | 66560 en config vLLM (no confirmado como maximo nativo) | Apache-2.0 | Hugging Face y ModelScope (FlagRelease) |
| MiniCPM5-15B-A2.5B (Nvidia-Origin) | 15B totales / 2.5B activos (MoE) | no disponible | Apache-2.0 | referencia de la model card |
| Modelos MoE de borde similares (menos de 20B) | no disponible | no disponible | no disponible | no disponible |

No se han facilitado datos de modelos comparables de terceros en la informacion disponible. La model card solo compara la variante Metax-FlagOS frente a la variante Nvidia-Origin del mismo modelo.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la model card; al ser un modelo entrenado en chino e ingles, el rendimiento en otros idiomas puede degradarse.
- Alucinacion: no se aportan evaluaciones especificas de tasa de alucinacion; como modelo de lenguage generativo de 2.5B parametros activos, debe aplicarse validacion de salidas en produccion.
- Idioma: solo chino e ingles. Escenarios en castellano u otros idiomas no estan cubiertos oficialmente.
- Contexto: los 66560 tokens provienen de la configuracion del servidor vLLM de referencia; debe verificarse la longitud de contexto maxima nativa del modelo antes de asumirla en produccion.
- Licencia: Apache-2.0 permite uso comercial, pero el repo requiere --trust-remote-code, lo que implica ejecutar codigo personalizado del autor; conviene revisar su contenido antes de desplegar.
- Despliegue: el ejemplo proporcionado desactiva chunked prefill y prefix caching y fija una blacklist de operadores FlagOS especifica para MetaX; estas configuraciones no son necesariamente optimas ni aplicables a otras plataformas.
- Vision multimodal: no consta como capacidad soportada; no debe asumirse.
- Recuento de descargas y likes bajo (35 descargas, 0 likes en el momento de la consulta): el repositorio es reciente y puede carecer de validacion extendida por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-metax-FlagOS
- FlagEval (baseline NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3887
- AnythingLLM: https://anythingllm.com/
- Imagen docker (registro BAAI): harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minicpm5-15b-a2.5b-metax-20261219
- Descarga via ModelScope: `modelscope download --model FlagRelease/MiniCPM5-15B-A2.5B-BF16-metax-FlagOS`
- Repositorio del modelo base en ModelScope y Hugging Face: disponibles en los portales FlagRelease (enlaces no detallados en la informacion proporcionada)
