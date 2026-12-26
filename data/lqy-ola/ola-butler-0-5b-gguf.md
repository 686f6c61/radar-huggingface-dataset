# lqy-ola/ola-butler-0.5b-gguf

## Resumen

Ola Butler 0.5B v5 es un modelo de lenguaje ligero orientado al enrutamiento unificado de intenciones entre PC y movil ("Ola PC + Mobile"), distribuido en formato GGUF por el usuario `lqy-ola`. Se obtiene mediante ajuste fino (LoRA, r=16, alpha=32, 4 epocas) sobre el modelo base `Qwen2.5-0.5B-Instruct`, con 494.032.768 parametros en los pesos completos segun los metadatos del Hub.

Su funcion principal no es la generacion abierta, sino la clasificacion y seleccion de herramientas dentro de un contrato de 61 utilidades: 51 del lado PC y 10 del lado movil (`phone_open_app`, `phone_read_screen`, `phone_act`, `device_file_list`, `device_file_read`, `brief_generate`, `reminder_add`, `web_takeover`, `mesh_pc_dispatch`, `settings_open`). Ademas, puede emitir dos salidas de seguridad: `unknown` para escalar la peticion a la nube y `ask_user` para solicitar confirmacion ante operaciones de alto riesgo.

La relevancia actual reside en que permite inferencia local, privada y de baja huella de memoria (entre ~398 MB y ~531 MB por archivo GGUF) en PC y dispositivos moviles, compitiendo en la tarea de function calling de baja latencia con modelos mucho mayores. El repositorio se publico el 23 de diciembre de 2026 y acumula 271 descargas y 1 "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino LoRA sobre `Qwen2.5-0.5B-Instruct`, modelo base de la familia Qwen2.5; configuracion interna no detallada) |
| Parametros totales | 494.032.768 (pesos completos, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo oficial de `llama-server` (-c 4096); longitud nativa del modelo base no indicada |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache-2.0 (sujeta tambien al licenciamiento original del modelo base) |
| Formato de pesos | GGUF (repositorio alojado en Hugging Face con etiquetas `gguf`, `endpoints_compatible`, `conversational`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado sobre `Qwen2.5-0.5B-Instruct`, una arquitectura transformer de codificador-decodificador autoregresivo con 0.5B de parametros. El procedimiento documentado es LoRA con rango 16 y alpha 32 durante 4 epocas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de preferencia como RLHF o DPO.

La innovacion practica del modelo es la **restriccion al contrato de herramientas**: se entreno para responder a un esquema de 61 funciones con nombres y parametros fijos, manteniendo la distribucion del prompt de entrenamiento mediante un chat template especifico (`qwen-chat-template.jinja`) y un `system.txt` con los esquemas de las 61 herramientas. La model card subraya que la inferencia debe ejecutarse con `--jinja --chat-template-file qwen-chat-template.jinja --skip-chat-parsing` para que la salida sea consistente con el entrenamiento. No se mencionan tecnicas avanzadas como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto basica y razonamiento de proposito general heredado del modelo base Qwen2.5-0.5B-Instruct.
- Enrutamiento de intenciones hacia 61 contratos de herramientas (51 de PC + 10 de movil).
- Soporte de tool calling / function calling con salida estructurada compatible con esquemas de funcion.
- Emision de la salida especial `unknown` para delegar en la nube cuando la peticion queda fuera de dominio.
- Emision de la salida especial `ask_user` para confirmacion de operaciones de alto riesgo.
- Capacidad conversacional con chat template de Qwen.
- Extraccion de parametros de la llamada (parsings estructurados) orientada a llamadas reales a herramientas de dispositivo.
- No se documentan capacidades multimodales (vision, audio), razonamiento extendido ni modo "thinking" con etiquetas think.

## Casos de uso

- Asistente de escritorio con enrutamiento local: el modelo recibe la peticion del usuario, clasifica la intencion entre 51 herramientas de PC y genera la llamada con los parametros extraidos, reduciendo el coste de inferencia en nube para acciones triviales.
- Asistente movil integrado: gestiona 10 operaciones especificas (`phone_open_app`, `phone_read_screen`, `phone_act`, `reminder_add`, etc.) sobre un dispositivo con 398 MB de pesos Q4_K_M, viable en hardware de gama media.
- Pasarela de seguridad para agentes: la salida `ask_user` con 1.30% de falsos positivos permite envolver acciones peligrosas con confirmacion explicita del usuario antes de ejecutarlas.
- Escalado controlado a la nube: la salida `unknown` con 100% de recall y 0% de falsos negativos permite construir un pipeline de dos niveles (local primero, nube despues) sin perder peticiones fuera de distribucion.
- Automatizacion de tareas de escritorio en lote: interpretar cadenas como `device_file_list` + `device_file_read` + `brief_generate` a partir de una instruccion natural, con latencia TTFT de 0.02-0.05 s con cache caliente.
- Despliegue embebido compatible con OpenAI-API: la etiqueta `endpoints_compatible` permite integrar el modelo detras de un servidor compatible con la API de OpenAI y reutilizar clientes ya existentes en la aplicacion.
- Guardia de dominio para chatbots: filtrar peticiones ajenas antes de invocar un modelo grande, reduciendo costes y latencia en bucles conversacionales.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluacion interna (conjunto OOS = holdout + generalization) y a una prueba de humo de 10 casos (4 de PC + 6 de movil).

| Metrica | Ola Butler 0.5B v5 | Baseline v4 |
|---|---|---|
| Precision de identificacion de intencion | 95.71% | 96.20% |
| Coincidencia exacta de parametros | 82.93% | 83.66% |
| Recall de `unknown` | 100% | No disponible |
| Falsos positivos de `unknown` | 0% | No disponible |
| Recall de `ask_user` | 100% | No disponible |
| Tasa de disparo erroneo de `ask_user` | 1.30% | No disponible |
| Smoke test (Q8_0 y Q4_K_M) | 10/10 hit | No disponible |
| TTFT con cache caliente | 0.02-0.05 s | No disponible |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en funcion de la cuantizacion y de la ventana de contexto (Q4_K_M ~398 MB de pesos; Q8_0 ~531 MB), mas overhead de KV cache.
- GPU recomendadas: cualquier GPU consumer con 1 GB o mas de VRAM (por ejemplo RTX 3060 en adelante); tambien ejecutable en CPU.
- Cabe en GPUs consumer: si, incluida la gama baja y dispositivos moviles con memoria unificada; la model card recomienda Q4_K_M para "movil y despliegue en dispositivo".
- Opciones de despliegue: `llama.cpp` (`llama-server`), y por extension cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, entre otros). La model card aporta un comando de arranque de `llama-server` con `-c 4096` y el chat template de Qwen.
- Latencia: TTFT de 0.02-0.05 s con cache caliente en las pruebas del autor; throughput de generacion no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ola Butler 0.5B v5 (este) | 0.5B | 4096 en ejemplo | Enrutamiento de 61 herramientas PC/movil | Apache-2.0 | GGUF en HF; 271 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | No indicado en la informacion | Chat general y function calling generico | Licencia de Qwen (no indicada en la ficha) | Ampliamente distribuido en HF |
| Modelos de function calling de ~1B | No disponible | No disponible | Tool calling | No disponible | No disponible |

No se han publicado comparativas formales frente a otros modelos de su tamano en la informacion disponible. La comparativa directa relevante es contra su propio modelo base: Ola Butler v5 anade el contrato de 61 herramientas y las salidas de seguridad `unknown` y `ask_user`.

## Limitaciones y advertencias

- El modelo esta entrenado para un contrato cerrado de 61 herramientas. Fuera de ese esquema, el rendimiento en razonamiento abierto sera el del modelo base de 0.5B, limitado.
- La inferencia requiere el chat template exacto (`qwen-chat-template.jinja`) y un `system.txt` con los esquemas; usarlo sin ellos degrada la calidad y puede producir salidas incompatibles con el enrutador.
- El contexto operativo verificado es de 4096 tokens (`-c 4096`). Contextos mas largos no estan validados en la model card.
- Riesgo de alucinacion de parametros: la coincidencia exacta de parametros es del 82.93%, por lo que una parte de las llamadas generara argumentos incorrectos y requiere validacion en el cliente.
- El 1.30% de disparos erroneos de `ask_user` introduce friccion en peticiones legitimas; debe balancearse con el coste de ejecutar acciones sensibles sin confirmacion.
- No se documenta el conjunto de idiomas soportados; la evaluacion descrita no aporta metricas multilingues.
- Aunque la licencia del repositorio es Apache-2.0, el modelo deriva de `Qwen/Qwen2.5-0.5B-Instruct` y hay que cumplir tambien las condiciones originales de ese modelo base.
- Solo hay 271 descargas y 1 "like": no existe evidencia de comunidad ni de evaluaciones independientes.
- El repositorio contiene unicamente artefactos GGUF; no se distribuyen pesos en safetensors ni scripts de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/lqy-ola/ola-butler-0.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
