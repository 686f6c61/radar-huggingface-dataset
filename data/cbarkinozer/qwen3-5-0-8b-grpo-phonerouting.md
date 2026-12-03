# cbarkinozer/Qwen3.5-0.8B-GRPO-PhoneRouting

## Resumen

Qwen3.5-0.8B-GRPO-PhoneRouting es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B publicado por el usuario cbarkinozer. Se trata de un experimento de aprendizaje por refuerzo (GRPO, Group Relative Policy Optimization) aplicado sobre un modelo generativo de ~752 millones de parametros para una tarea muy concreta: clasificar peticiones de voz o texto en una de nueve rutas telefonicas (por ejemplo, `get_battery_info`, `get_media_info`, `save_note` o `search_notes`). El modelo no incorpora cabecera de clasificacion: emite la ruta como texto plano con el formato `<route>NAME</route>`.

El interes del trabajo es metodologico. Demuestra que una ronda de RL con una recompensa basada en reglas (1.0 si la ruta coincide con la de referencia, 0.0 en caso contrario) puede llevar a un router generativo sin cabecera hasta la paridad con un router basado en cabecera de decision entrenado con SFT. En el cohorte congelado de 180 peticiones, la precision pasa del 66,1 % del modelo base al 92,2 % tras GRPO, frente al 91,1 % del modelo con cabecera Reflex-1.

Es relevante ahora porque muestra que el RL ligero sobre modelos pequenos puede resolver tareas de enrutamiento con etiquetas escasas y sin pares de preferencia ni modelo juez. No obstante, el autor lo describe explicitamente como un experimento de investigacion, no como un modelo de produccion. Solo se entreno y midio una habilidad: clasificacion de rutas telefonicas en decodificacion greedy sin razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), sin cabecera de clasificacion |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Safetensors (BF16/FP16) y GGUF (el repo incluye artefactos GGUF) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 752 millones de parametros. Sobre esa base se aplico una unica ronda de GRPO con una recompensa basada en reglas: el modelo genera una ruta en formato `<route>NAME</route>` y recibe recompensa 1.0 si coincide exactamente con la ruta de referencia y 0.0 en caso contrario. No se usaron pares de preferencia, ni modelo juez, ni RLHF clasico, ni DPO. La decodificacion empleada para calcular la recompensa y evaluar es greedy con modo de razonamiento desactivado (thinking off).

Los datos de entrenamiento provienen de una particion de enrutamiento telefonico revisada por humanos con 781/90/88 ejemplos y nueve rutas balanceadas (`datasets/reflex-1/phone-routing-human-reviewed-v2-1080-fixedval`). La evaluacion principal se realiza sobre el split de test publico `cbarkinozer/MOBILE_ROUTING9`, un cohorte congelado de 180 peticiones con cero solapamiento verificado con el entrenamiento. La innovacion tecnica destacable es precisamente la ausencia de cabecera: el enrutamiento se hace como generacion de texto estandar, lo que simplifica el despliegue a costa de depender del formato de salida.

## Capacidades

- Clasificacion de peticiones telefonicas en nueve rutas: `answer`, `get_battery_info`, `get_device_info`, `get_media_info`, `get_storage_info`, `save_note`, `search_local_files`, `search_notes` y `phone_health_check`.
- Generacion de texto en formato estructurado `<route>NAME</route>` con errores de parseo nulos tras el entrenamiento.
- Enrutamiento en decodificacion greedy con razonamiento desactivado (thinking off), que es el regimen con el que se calculo la recompensa.
- Capacidades genericas de Qwen3.5-0.8B heredadas del modelo base (generacion de texto, comprension basica), aunque no fueron entrenadas ni medidas en este ajuste.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible como capacidad entrenada o medida en este modelo.
- Capacidades multilingues: solo ingles declarado; el resto de idiomas del modelo base no se evaluaron.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz moviles: el modelo recibe la transcripcion de una peticion y emite la ruta adecuada para que el sistema invoque el modulo correspondiente (bateria, almacenamiento, notas, medios). Es adecuado por su tamano reducido y su precision del 92,2 % en el cohorte congelado.
- Clasificacion de comandos en aplicaciones de gestion del telefono: peticiones como consultar el estado de la bateria o el espacio libre se mapean a `get_battery_info` o `get_storage_info` con una tasa de acierto alta en esas rutas (0,90 y 0,85 respectivamente).
- Indexado y busqueda en notas locales: las rutas `search_notes`, `save_note` y `search_local_files` permiten separar operaciones de lectura, escritura y busqueda en un gestor de notas.
- Experimentacion academica con GRPO: sirve como caso reproducible para estudiar RL con recompensas basadas en reglas sobre modelos pequenos y comparar routers generativos frente a routers con cabecera.
- Prototipado de pipelines de intencion en entornos con recursos limitados: al ser un modelo de 0,75B, puede ejecutarse en CPU o GPU de consumo para pruebas de concepto de enrutamiento.
- Generacion de datos etiquetados de rutas: el modelo puede preetiquetar peticiones telefonicas para revision humana posterior, dado su bajo coste de inferencia y su formato de salida parseable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Split retenido | n | Base | Este modelo | Delta | Corregidos / rotos | McNemar p |
|---|---|---|---|---|---|---|
| MOBILE_ROUTING9 (cohorte congelado) | 180 | 66,1 % | 92,2 % | +26,1 | 49 / 2 | 1,2 x 10^-12 |
| human-reviewed test | 88 | 45,5 % | 84,1 % | +38,6 | 36 / 2 | 5,4 x 10^-9 |
| human-reviewed validation | 90 | 63,3 % | 91,1 % | +27,8 | 27 / 2 | 1,6 x 10^-6 |

Precision por ruta en el cohorte congelado (20 peticiones por ruta):

| Ruta | Base -> este modelo | Ruta | Base -> este modelo |
|---|---|---|---|
| answer | 0,95 -> 0,90 | save_note | 0,65 -> 0,85 |
| get_battery_info | 0,55 -> 0,90 | search_local_files | 0,95 -> 0,95 |
| get_device_info | 0,70 -> 0,95 | search_notes | 0,70 -> 0,95 |
| get_media_info | 0,25 -> 0,95 | phone_health_check | 0,55 -> 1,00 |
| get_storage_info | 0,65 -> 0,85 | | |

Comparacion con el router con cabecera Reflex-1 sobre el mismo cohorte congelado:

| Enfoque | Base (sin entrenar) | Entrenado |
|---|---|---|
| Cabecera de decision (LoRA + head, SFT) | 54,4 % | 91,1 % (Reflex-1) |
| Generativo (LoRA, sin head) | 66,1 % | 92,2 % (este modelo, GRPO) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en BF16/FP16 (0,75B parametros); en torno a 0,5-0,8 GB con cuantizacion GGUF de 4 bits.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema por el reducido tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: transformers, llama.cpp (artefactos GGUF incluidos), Ollama, vLLM y TGI.
- Latencia y throughput estimados: no disponible. Por el tamano del modelo se espera una latencia baja en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de enrutamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-GRPO-PhoneRouting | 0,75B | No disponible | 92,2 % (MOBILE_ROUTING9) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,75B | No disponible | 66,1 % (MOBILE_ROUTING9) | Apache-2.0 | Hugging Face |
| cbarkinozer/Reflex-1 (cabecera de decision) | ~0,75B | No disponible | 91,1 % (MOBILE_ROUTING9) | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor lo describe como un experimento de investigacion, no como un modelo de produccion.
- Solo se entreno y midio una habilidad: clasificacion de nueve rutas telefonicas en decodificacion greedy con thinking off. Otras capacidades no se evaluaron.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no se ha medido.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- La comparacion con Reflex-1 no es un par emparejado en las celdas base (cabecera de decision frente a decodificacion generativa) y se ejecuto en hardware diferente.
- El cohorte congelado tiene solo 180 peticiones (20 por ruta), por lo que las estimaciones por ruta tienen alta varianza.
- La ruta `answer` retrocedio ligeramente (0,95 -> 0,90), lo que sugiere un posible compromiso en la clase mayoritaria.
- Riesgo de alucinacion fuera de la tarea de enrutamiento: el modelo base conserva sus sesgos y no se aplicaron tecnicas de mitigacion.
- La licencia Apache-2.0 permite uso comercial, pero el caracter experimental y la falta de evaluacion fuera del dominio hacen desaconsejable su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/Qwen3.5-0.8B-GRPO-PhoneRouting
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluacion: https://huggingface.co/datasets/cbarkinozer/MOBILE_ROUTING9
- Modelo comparado Reflex-1: https://huggingface.co/cbarkinozer/Reflex-1
- Repositorio de experimentos: `cbarkinozer/llm-bender-lab` (ruta `experiments/decision-routing/qwen3.5-0.8b-wsp`)
