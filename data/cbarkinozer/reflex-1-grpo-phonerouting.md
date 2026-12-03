# cbarkinozer/Reflex-1-GRPO-PhoneRouting

## Resumen

Reflex-1-GRPO-PhoneRouting es un modelo de enrutamiento de intenciones para asistentes de voz y telefonia, desarrollado por el usuario independiente cbarkinozer. Parte del backbone de Qwen3.5-0.8B y del checkpoint supervisado Reflex-1, pero elimina la cabeza de decisión clasificatoria y se entrena con GRPO (Group Relative Policy Optimization) como un router puramente generativo que emite la ruta elegida en el formato `<route>NAME</route>`. Resuelve un problema concreto: enrutar peticiones de usuario hacia una de nueve rutas telefonicas (answer, get_battery_info, get_device_info, get_media_info, get_storage_info, save_note, search_local_files, search_notes, phone_health_check).

Su relevancia tecnica esta en el experimento: el backbone SFT de Reflex-1, usado de forma generativa, solo acertaba el 12.5% con cerca del 87% de salidas no parseables, porque el ajuste supervisado habia optimizado el modelo para alimentar una cabeza de clasificacion, degradando su capacidad de generar texto de ruta. Una sola ronda de GRPO repara el formato y eleva la precision hasta el 93.2% en el test de su distribucion de entrenamiento y al 92.2% en una cohorte congelada de 180 peticiones, sin regresiones.

El modelo tiene 752 millones de parametros, licencia Apache 2.0, y esta pensado exclusivamente para ingles y para el dominio de enrutamiento telefonico. No es un sucesor de Reflex-1, sino un hermano generativo especializado: fuera de dominio no esta entrenado y rendiria peor que el router con cabeza de decision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), router generativo sin cabeza de clasificacion |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16/FP16) y GGUF (repo incluye artefactos GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con 752 millones de parametros, derivado del checkpoint supervisado Reflex-1, al que se le elimino la cabeza de decision (decision head) que usaba para clasificar rutas. Sobre ese backbone "headless" se aplico una unica ronda de GRPO con una recompensa binaria: 1.0 si la ruta generada coincide con la ruta dorada y 0.0 en caso contrario. No se usaron pares de preferencia ni modelo juez; es un experimento de aprendizaje por refuerzo puro con verificacion exacta.

El dato tecnico mas relevante es que el SFT previo habia especializado el backbone para producir representaciones utiles a la cabeza de clasificacion, lo que degradaba la generacion de texto de ruta: solo el 12.5% de las completaciones eran parseables y correctas. GRPO re-ensena el formato de salida (`<route>NAME</route>`) ademas de la eleccion, y la recompensa media sube de 0.554 en el primer tercio del entrenamiento a 0.963 en el ultimo. Las completaciones no parseables en la cohorte congelada caen de 150 a 0. El modelo se evalua con decodificacion greedy y modo thinking desactivado.

## Capacidades

- Enrutamiento de intenciones telefonicas: clasifica una peticion en una de nueve rutas y la emite como `<route>NAME</route>`.
- Generacion de texto de ruta en formato estructurado y parseable, tras el entrenamiento GRPO.
- Razonamiento implicito de eleccion de ruta: distingue peticiones matizadas (por ejemplo, preguntar por el hardware flash instalado frente a preguntar por espacio libre).
- No soporta tool calling ni function calling nativo mas alla del propio formato de ruta.
- No soporta agentes multi-paso ni razonamiento encadenado: es un router de un solo salto.
- Capacidades multilingues limitadas al ingles.
- No dispone de vision, audio ni modo thinking operativo en la evaluacion publicada.
- Capacidad general de generacion de texto heredada del backbone, pero degradada fuera del dominio de enrutamiento.

## Casos de uso

- Enrutamiento de peticiones en asistentes de voz para movil: el modelo recibe la transcripcion del usuario y devuelve la ruta a ejecutar (por ejemplo, `get_battery_info`), integrandose como primer paso de un pipeline de comandos.
- Clasificacion de intenciones en centros de atencion telefonica: permite derivar llamadas o mensajes hacia el flujo correcto entre un conjunto cerrado de rutas, con una precision medida del 92.2% en cohorte congelada.
- Preprocesado de comandos en aplicaciones de gestion del dispositivo: peticiones como consultar almacenamiento, bateria o informacion del dispositivo se enrutan antes de invocar la API correspondiente.
- Busqueda local y gestion de notas por voz: enruta peticiones hacia `search_local_files`, `search_notes` o `save_note`, separando la intencion de la ejecucion.
- Filtro de peticiones fuera de dominio en asistentes: la ruta `answer` absorbe peticiones conversacionales que no corresponden a una accion del dispositivo, evitando ejecuciones erroneas.
- Prototipado e investigacion en RL para enrutamiento: sirve como referencia reproducible de como GRPO repara un backbone SFT degradado para generacion, util para equipos que evaluen tecnicas de RLHF/GRPO en modelos pequenos.
- Despliegue en dispositivos con recursos limitados: con 752 millones de parametros y artefactos GGUF, puede ejecutarse en entornos de borde para enrutamiento local sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (exact route match, decodificacion greedy, thinking off):

| Split de evaluacion | n | Base SFT (generativo) | Este modelo | Delta | Items corregidos / rotos | McNemar p |
|---|---|---|---|---|---|---|
| MOBILE_ROUTING9 (cohorte congelada) | 180 | 15.6% | 92.2% | +76.7 | 138 / 0 | 5.7 x 10^-42 |
| Test revisado por humanos | 88 | 12.5% | 93.2% | +80.7 | no disponible | no disponible |
| Validacion revisada por humanos | 90 | 15.6% | 95.6% | +80.0 | no disponible | no disponible |

Precision por ruta en la cohorte congelada (20 peticiones por ruta):

| Ruta | Base SFT -> este modelo |
|---|---|
| answer | 0.00 -> 0.95 |
| get_battery_info | 0.00 -> 0.85 |
| get_device_info | 0.00 -> 0.95 |
| get_media_info | 0.00 -> 1.00 |
| get_storage_info | 0.00 -> 0.90 |
| save_note | 0.20 -> 1.00 |
| search_local_files | 0.55 -> 0.95 |
| search_notes | 0.15 -> 0.70 |
| phone_health_check | 0.50 -> 1.00 |

Comparacion con el hermano GRPO entrenado desde el modelo base (Qwen3.5-0.8B-GRPO-PhoneRouting) y con el router con cabeza de decision Reflex-1:

| Benchmark | Hermano desde base | Este modelo desde SFT Reflex-1 | Reflex-1 (cabeza) |
|---|---|---|---|
| Cohorte MOBILE_ROUTING9 (180) | 66.1 -> 92.2 | 15.6 -> 92.2 | 91.1 |
| Test revisado (88) | 45.5 -> 84.1 | 12.5 -> 93.2 | no disponible |
| Validacion revisada (90) | 63.3 -> 91.1 | 15.6 -> 95.6 | no disponible |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.5 GB en BF16/FP16 (752 millones de parametros), en torno a 0.8 GB en cuantizacion de 8 bits y 0.4-0.5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: transformers, llama.cpp, Ollama, vLLM y TGI, dado que el repo incluye safetensors y GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de decenas de milisegundos por peticion en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en enrutamiento telefonico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflex-1-GRPO-PhoneRouting | 752 M | no disponible | 92.2% cohorte congelada (generativo) | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-GRPO-PhoneRouting | ~0.8 B | no disponible | 92.2% cohorte congelada (generativo) | apache-2.0 | Hugging Face |
| Reflex-1 (con cabeza de decision) | ~0.8 B | no disponible | 91.1% cohorte congelada (clasificador) | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~0.8 B | no disponible | no entrenado para enrutamiento | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Dominio restringido: solo esta entrenado para enrutamiento telefonico con nueve rutas; fuera de ese dominio no esta entrenado y rendiria peor que Reflex-1.
- Unico idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion: el backbone puede generar texto libre en lugar de una ruta si la peticion se sale de la distribucion, aunque GRPO redujo las salidas no parseables a cero en la cohorte evaluada.
- Sin cabeza de decision: no ofrece probabilidades por ruta, solo la ruta generada; para umbrales de confianza habria que parsear la salida o usar el modelo con cabeza.
- Resultados declarados por el autor: el benchmark del model-index figura con `verified: false`, por lo que no ha sido verificado de forma independiente.
- Cohorte de evaluacion pequena: 180 peticiones en la cohorte congelada y 88/90 en test/validacion, lo que limita la precision estadistica de las estimaciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo experimental: es un experimento de investigacion en RL, no un producto con mantenimiento garantizado.
- Sin datos publicados de contexto maximo, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/Reflex-1-GRPO-PhoneRouting
- Modelo Reflex-1: https://huggingface.co/cbarkinozer/Reflex-1
- Hermano GRPO desde el modelo base: https://huggingface.co/cbarkinozer/Qwen3.5-0.8B-GRPO-PhoneRouting
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset MOBILE_ROUTING9: https://huggingface.co/datasets/cbarkinozer/MOBILE_ROUTING9
