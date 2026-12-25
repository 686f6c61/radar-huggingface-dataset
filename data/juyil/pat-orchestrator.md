# juyil/PAT-orchestrator

## Resumen

PAT-orchestrator es el componente orquestador de PAT, un sistema de agente fisico local presentado en el articulo "PAT: A Local Physical Agent That Teaches Its Own VLA" (arXiv:2612.04896). Lo publica el usuario juyil en Hugging Face y esta construido como un modelo derivado y cuantizado de Qwen/Qwen3.8-27B, con pesos en formato safetensors y precision fp8.

El modelo esta orientado a tareas de tipo image-text-to-text y conversacional, con soporte de etiquetas think desactivables mediante el parametro `enable_thinking` del chat template de vLLM. Con 27.356.728.560 parametros totales y un tamano de repositorio de 30,4 GB, se posiciona en la categoria de modelos de ~27B con capacidades multimodales, pensado para coordinar un agente fisico local que genera y entrena su propio VLA.

Es relevante ahora por su enfoque: un orquestador local que permite a un agente fisico aprender y ensenar a su propio modelo de vision-lenguaje-accion, con instrucciones de despliegue directas en vLLM y una licencia permisiva (Apache 2.0) que facilita la reutilizacion en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformador, derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (27,36B aprox.) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el comando de vLLM del README) |
| Tipos de cuantizacion | FP8 en pesos; no se indican otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp8) |

## Arquitectura y entrenamiento

No se han publicado detalles especificos de la arquitectura en la informacion disponible mas alla de que el modelo deriva de Qwen/Qwen3.8-27B y del tag `qwen3_5`. Por metadatos del Hub se confirma un tamano total de 27.356.728.560 parametros y una pipeline de image-text-to-text, lo que implica un backbone de tipo transformador multimodal con torre de vision integrada. El orquestador actua como capa dialogica y de planificacion del sistema PAT, coordinando el agente fisico y el VLA que este genera.

No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, composicion de datos, procesos de RLHF o DPO, ni sobre innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.). El unico dato de despliegue proporcionado es el comando de vLLM con `--max-model-len 32768` y `enable_thinking` activable u desactivable en el chat template, lo que indica soporte de un modo de razonamiento opcional.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 32.768 tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento explicito con etiquetas think, activable o desactivable mediante `enable_thinking` en el chat template.
- Coordinacion de agente fisico: como orquestador del sistema PAT, planifica y coordina las acciones del agente local y de su VLA.
- Soporte de plantilla de chat compatible con vLLM (`default-chat-template-kwargs`).
- Capacidad de ejecucion local en infraestructura de servidor con vLLM.

## Casos de uso

- Orquestacion de agentes roboticos locales: el modelo actua como capa de planificacion en un robot o brazo manipulador, convirtiendo objetivos en lenguaje natural en subtareas para el VLA generado por el propio sistema. Su ventana de 32k permite mantener el estado de la tarea y el historial de intentos.
- Entrenamiento de VLA a partir de demostraciones: en el flujo PAT, el orquestador guia la recoleccion y supervision de datos que alimentan el VLA del agente fisico, proporcionando instrucciones de alto nivel y validando resultados.
- Asistencia en laboratorios de robotica: los investigadores pueden usar el modelo para describir escenas a partir de imagenes y proponer secuencias de manipulacion, acelerando la anotacion de episodios y la depuracion de politicas.
- Inspeccion visual en entornos controlados: con su soporte image-text-to-text, puede analizar imagenes de camaras y responder preguntas sobre objetos y su posicion, integrandose en bucles de control supervisado.
- Experimentacion academica con modelos multimodales cuantizados en FP8: el artefacto sirve como referencia para reproducir el sistema PAT en vLLM con flags concretos (`--max-model-len 32768`, `enable_thinking: false`).
- Demostraciones de inferencia local sobre GPU de servidor: los 27B parametros en fp8 reducen el espacio de memoria frente a bf16, lo que permite servir el orquestador en una sola GPU de centro de datos con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36B parametros en FP8 (1 byte por parametro) los pesos rondan los 27-28 GB, mas overhead de activaciones para 32k de contexto, lo que situa el requisito practico en torno a 40-50 GB de VRAM para servir el modelo completo.
- GPU recomendadas: A100 80GB, H100 80GB o L40S 48GB; el modelo cabe firmemente en A100/H100.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090) sin cuantizacion adicional no publicada en el repositorio; en 48 GB (por ejemplo, RTX 6000 Ada o A6000) podria ser ajustado con contexto reducido.
- Opciones de despliegue: vLLM, con el comando documentado `vllm serve juyil/PAT-orchestrator --max-model-len 32768 --default-chat-template-kwargs '{"enable_thinking": false}'`. No se mencionan convertidores a GGUF ni despliegue en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| juyil/PAT-orchestrator | 27,36B | 32.768 | Apache 2.0 | Hugging Face | Orquestador multimodal del sistema PAT, FP8 |
| Qwen/Qwen3.8-27B | 27B aprox. | no disponible | Apache 2.0 (segun base) | Hugging Face | Modelo base del que deriva el orquestador |
| No disponible | - | - | - | - | No se identifican otras alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Al ser un modelo de una publicacion reciente y un artefacto derivado de Qwen3.8-27B, las capacidades pueden diferir de las del modelo base; no se documenta evaluacion especifica.
- No se especifican idiomas soportados, por lo que el rendimiento en castellano u otros idiomas no ha sido validado en la ficha.
- Riesgo de alucinacion inherente a modelos de ~27B en tareas de planificacion y respuesta multimodal; no hay datos de evaluacion.
- El repositorio pesa 30,4 GB en FP8, lo que imposibilita su uso en GPU consumer de 24 GB sin cuantizacion adicional no publicada.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan terminos de atribucion ni citas obligatorias hacia el trabajo PAT; se recomienda citar el articulo (Lin et al., 2026).
- Solo se documenta despliegue con vLLM; no hay soporte conocido para llama.cpp, Ollama u otros runtimes, lo que limita la portabilidad.
- El autor indica desactivar el modo thinking por defecto en el comando sugerido; no esta claro si el razonamiento step-by-step eleva el riesgo de latencia o error en tareas criticas.

## Enlaces

- Hugging Face: https://huggingface.co/juyil/PAT-orchestrator
- Articulo: https://arxiv.org/abs/2612.04896
- Web del proyecto PAT: https://lukelin-web.github.io/pat-website/
- Codigo: https://github.com/LukeLIN-web/PAT
