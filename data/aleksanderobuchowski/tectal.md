# AleksanderObuchowski/Tectal

## Resumen

Tectal es un modelo de decisión (decision model) para polaco e inglés desarrollado por AleksanderObuchowski. No es un modelo de chat al uso: recibe una pregunta, entre 2 y 26 opciones y, opcionalmente, un contexto, y devuelve una probabilidad para cada opción. Por defecto razona primero en un canal de pensamiento oculto (etiquetas think) y después lee la probabilidad de la letra de cada opción; dispone además de un modo rápido que responde en un único forward pass.

El modelo se presenta como una versión cuantizada de `google/gemma-4-31b-it` y está pensado para tareas de elección múltiple y razonamiento. Según la model card, ocupa 13,7 GiB en disco (menos de una cuarta parte de los 59 GiB de basal-omni-1.0-ultra) y cabe en una GPU de 16 GiB con un contexto de 16k tokens. En sus tareas de decisión reporta 90,1 en modo razonamiento y 91,7 en modo rápido, frente a 85,7 de basal-omni-1.0-ultra.

Es relevante por su enfoque poco habitual: en lugar de generar texto libre, expone directamente una distribución de probabilidad sobre un conjunto cerrado de opciones, lo que lo hace adecuado para sistemas de enrutado, clasificación y evaluación automática. Se distribuye como research preview con acceso controlado y licencia `other` bajo el nombre `research-preview`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (derivado de google/gemma-4-31b-it, cuantizado); no se detalla la arquitectura interna |
| Parametros totales | 122.429.440 (122,4 M, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 16k tokens (segun la model card, cabe en GPU de 16 GiB con ese contexto) |
| Tipos de cuantizacion | GGUF (tag); no se detallan los niveles concretos |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | other / research-preview (acceso controlado por el autor) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que Tectal deriva de `google/gemma-4-31b-it` mediante cuantizacion, con un total de 122,4 M de parametros en los pesos safetensors publicados. La model card menciona el uso de LoRA y compatibilidad con llama.cpp, aunque no se detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

La innovacion principal es el formato de salida: el modelo no genera texto libre, sino que calcula la probabilidad de cada una de las opciones (entre 2 y 26) tras un razonamiento interno opcional. Dispone de dos modos de inferencia: un modo razonamiento, que emplea un canal de pensamiento oculto con etiquetas think antes de leer las probabilidades, y un modo rapido, que responde en un unico forward pass.

## Capacidades

- Decision entre 2 y 26 opciones con devolucion de probabilidad por opcion.
- Razonamiento en canal oculto (etiquetas think) en modo razonamiento.
- Modo rapido de un solo forward pass para baja latencia.
- Acepta contexto opcional junto a la pregunta y las opciones.
- Capacidades multilingues limitadas a polaco e ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutado de consultas en asistentes: dada una pregunta del usuario y un conjunto de intenciones posibles, Tectal devuelve la probabilidad de cada una, lo que permite dirigir la peticion al modulo o flujo adecuado con un umbral de confianza configurable.
- Clasificacion de tickets de soporte: con las categorias del sistema de ticketing como opciones y el texto del ticket como contexto, el modelo asigna probabilidades por categoria y facilita el triaje automatico en polaco e ingles.
- Evaluacion automatica de respuestas: plantear la correccion de una respuesta como una eleccion multiple entre opciones de calidad permite obtener una puntuacion probabilistica en lugar de una salida binaria.
- Moderacion y filtrado de contenido: definir opciones de politica (permitir, revisar, bloquear) y usar las probabilidades para decidir cuando se requiere revision humana.
- Seleccion en pipelines de recuperacion: dado un contexto recuperado y varias respuestas candidatas, elegir la mas probable como salida final del sistema RAG.
- Investigacion en razonamiento: el modo rapido y el modo razonamiento permiten comparar el efecto del razonamiento interno sobre la misma tarea de decision con el mismo modelo.
- Despliegue en hardware modesto: al ocupar 13,7 GiB y caber en una GPU de 16 GiB con contexto de 16k, puede ejecutarse en entornos de laboratorio con una sola GPU consumer de gama alta.

## Benchmarks y rendimiento

| Tarea | Tectal (razonamiento) | Tectal (rapido) | basal-omni-1.0-ultra |
|---|---|---|---|
| Tareas de decision (autor) | 90,1 | 91,7 | 85,7 |

Los datos proceden de la model card del autor y corresponden a sus propias tareas de decision; no se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13,7 GiB de pesos; la model card indica que cabe en una GPU de 16 GiB con contexto de 16k tokens.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) al limite, A100 y H100 sin problema.
- Cabe en GPU consumer: si, en tarjetas de 16 GiB o mas con contexto de 16k; en tarjetas de 12 GiB requeriria cuantizacion adicional, no detallada.
- Opciones de despliegue: transformers, llama.cpp (tag del modelo), GGUF; vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; el modo rapido reduce la inferencia a un unico forward pass, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas de decision) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tectal | 122,4 M (pesos publicados) | 16k | 90,1 / 91,7 | research-preview | Hugging Face, acceso controlado |
| basal-omni-1.0-ultra | no disponible | no disponible | 85,7 | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de decision multiple en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta polaco e ingles; no se garantiza su comportamiento en otros idiomas.
- Es un modelo de decision cerrada (2 a 26 opciones), no un generador de texto libre; usarlo fuera de ese formato no es su proposito.
- La licencia es `research-preview` con acceso controlado por el autor; el uso comercial no esta garantizado y requiere revisar `LICENSE.md` y solicitar acceso.
- Los benchmarks publicados son del propio autor sobre sus tareas de decision, sin validacion externa.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones especificas de contexto mas alla de los 16k tokens.
- La cuantizacion de un modelo base de 31B a 122,4 M de parametros publicados implica perdida de capacidad respecto al original; conviene validar el rendimiento en el dominio concreto antes de produccion.
- El modo rapido obtiene mejor puntuacion que el modo razonamiento en las tareas del autor, lo que sugiere que el razonamiento interno no siempre aporta ventaja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AleksanderObuchowski/Tectal
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Licencia: LICENSE.md (referenciada en la model card, dentro del repositorio)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
