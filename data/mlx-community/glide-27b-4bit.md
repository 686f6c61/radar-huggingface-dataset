# mlx-community/GLiDE-27B-4bit

## Resumen

GLiDE-27B-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo `fastino/GLiDE-27B`, realizada por la comunidad `mlx-community` para ejecucion en Apple Silicon. No es un modelo de chat generativo, sino un **modelo de decision**: recibe un estado (texto, JSON y/o imagenes) y una o varias preguntas tipadas, y devuelve en un unico forward pass por pregunta una distribucion de probabilidad sobre las opciones disponibles, sin generar texto.

El modelo base emplea una arquitectura hibrida Qwen3.5 con 16 capas de atencion completa no causal y 48 capas Gated DeltaNet causales, con profundidad recurrente en los bloques de capas 24-35 y 36-47. La cuantizacion reduce el peso de 52,2 GB (bf16) a 15,4 GB, con un pico de memoria de 19,9 GB frente a 56,7 GB del original, manteniendo la misma respuesta top en el 98,0% de 562 preguntas de test (551 coincidencias).

Su relevancia radica en que ofrece una alternativa determinista y de baja latencia a los LLM generativos para tareas de clasificacion, enrutamiento y puntuacion estructurada, con soporte multimodal y una salida de 255 vias que se lee en el ultimo token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5: 16 capas de atencion completa no causal + 48 capas Gated DeltaNet causales, con profundidad recurrente (midloop) en capas 24-35 y 36-47 |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el nombre indica 27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | fastino-community (licencia "other", ver LICENSE en el repo) |
| Formato de pesos | safetensors (MLX), requiere codigo propio `glide_mlx.py` |

## Arquitectura y entrenamiento

El modelo combina dos tipos de capas: 16 capas de atencion completa **no causal**, donde cada token ve todo el prompt y solo se enmascara el padding, y 48 capas Gated DeltaNet que permanecen causales. Ademas, los bloques de capas 24-35 y 36-47 se ejecutan dos veces y se mezclan mediante un paso de Euler amortiguado (`midloop` en `decision_config.json`). La cabeza de salida es una readout de decision de 255 vias almacenada como `language_model.lm_head`, que se lee en el ultimo token y aplica softmax solo sobre las opciones de la pregunta.

El prompt sigue el formato `glide-v1`: un turno de usuario con el contexto, la pregunta y las opciones, seguido de un turno de asistente que termina en `Answer: (`. Las imagenes se codifican con un vision encoder cuyos tokens se colocan antes del texto del estado, con posiciones rotatorias multimodales. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card advierte que `mlx_lm.load` y `mlx_vlm.load` no producen resultados correctos con este checkpoint: es imprescindible usar el script incluido `glide_mlx.py`, un port del paquete `glide` v1.2.0.

## Capacidades

- Clasificacion con opciones multiples (`choice`): de 1 a 255 opciones, devuelve opcion elegida, probabilidades por opcion y confianza (diferencia entre la top y la segunda).
- Preguntas booleanas (`noul`): devuelve P(true) y confianza calculada como |2 P(true) - 1|.
- Puntuacion ordinal (`score`): lista de niveles descritos de menor a mayor, devuelve nivel mas probable, nivel esperado y probabilidades.
- Entrada multimodal: acepta imagenes como PIL, rutas, bytes, base64 o data URLs, con un maximo de 1024 x 1024 pixeles (hasta 1024 tokens de imagen).
- Estados en texto plano o JSON estructurado.
- Procesamiento por lotes mediante `decide_batch`, con un resultado por peticion y errores tipados (`RequestError`) para peticiones no servibles.
- Servidor HTTP con el formato System One del release original.
- No genera texto: una pasada por pregunta, sin decodificacion autoregresiva.

## Casos de uso

- **Triaje de tickets de soporte**: clasificar el intent (`refund`, `cancel`, `track`, `other`), decidir si requiere escalado (`noul`) y asignar prioridad (`score`) en una sola llamada con estado JSON. La salida probabilistica permite umbralizar y derivar a revision humana los casos de baja confianza.
- **Deteccion de spam y fraude**: con una pregunta `noul` sobre el texto del mensaje se obtiene P(spam) en un forward pass, adecuado para filtrado de alta throughput donde no se necesita texto generado.
- **Enrutamiento de consultas en pipelines RAG**: elegir entre un conjunto de herramientas o indices (`choice` con hasta 255 opciones) segun la pregunta del usuario y el contexto recuperado, sustituyendo a un LLM generativo en el paso de seleccion.
- **Moderacion de contenido multimodal**: clasificar imagenes junto con su texto asociado (por ejemplo, color o presencia de un objeto) usando las preguntas `choice` y `noul` sobre el estado combinado.
- **Scoring de calidad o riesgo**: con `score` y niveles descritos, puntuar leads, reseñas o solicitudes de credito de forma ordinal y obtener el nivel esperado para ordenar colas de revision.
- **Extraccion de decisiones en formularios**: dado un JSON con campos de un formulario, responder preguntas booleanas y de eleccion sobre su validez o categoria, integrable en un servidor HTTP local en Apple Silicon.
- **Evaluacion automatica de respuestas**: comparar una respuesta candidata con criterios descritos y obtener la opcion mas probable y su margen de confianza, util en pipelines de evaluacion sin generacion.

## Benchmarks y rendimiento

La model card del port MLX reporta una comparativa frente al modelo sin cuantizar (bf16):

| Metrica | GLiDE-27B (bf16) | GLiDE-27B-4bit (MLX) |
|---|---|---|
| Tamano en disco | 52,2 GB | 15,4 GB |
| Pico de memoria en el test set | 56,7 GB | 19,9 GB |
| Respuesta top correcta en 562 preguntas | referencia | 551 coincidencias (98,0%) |

Ademas, la model card documenta el efecto de las piezas de la arquitectura sobre 474 preguntas de test: con mascara causal en lugar de atencion no causal, la respuesta top difiere en 34 preguntas (frente a 10 con la implementacion correcta; KL medio 0,064 frente a 0,0045). Sin la profundidad recurrente (`midloop`), difieren 20 respuestas top (KL medio 0,026). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: 15,4 GB en reposo; el pico medido en el test set es de 19,9 GB. Se recomienda un Mac con 32 GB de memoria unificada para entradas largas.
- Hardware: requiere Apple Silicon (MLX) y Python 3.12. Dependencias: `mlx`, `mlx-vlm`, `transformers` (solo tokenizer) y `pillow`; no necesita `torch`.
- No es ejecutable en GPUs NVIDIA con este checkpoint; para CUDA habria que usar el modelo base `fastino/GLiDE-27B` con el paquete `glide` original.
- Despliegue: script CLI `glide_mlx.py`, API Python `Glide.from_pretrained(...)` con `decide` y `decide_batch`, y servidor HTTP incluido con formato System One.
- Latencia y throughput: no disponibles de forma agregada; la model card muestra un ejemplo de resultado en un M5 Max con 316 tokens de entrada y 0 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-27B-4bit (MLX) | ~27B (no verificado) | No disponible | Modelo de decision multimodal | fastino-community | Hugging Face, MLX |
| fastino/GLiDE-27B (bf16) | ~27B (no verificado) | No disponible | Modelo de decision multimodal | fastino-community | Hugging Face, paquete `glide` |
| LLM generativos de ~27B (clase Qwen) | ~27B | No disponible | Generacion de texto | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas concretas; la informacion disponible se limita al propio modelo base y su version cuantizada.

## Limitaciones y advertencias

- **No es un modelo de chat**: no genera texto; solo devuelve probabilidades sobre opciones. No debe usarse para generacion libre.
- **Dependencia de codigo propio**: `mlx_lm.load` y `mlx_vlm.load` dan resultados incorrectos; es obligatorio usar `glide_mlx.py` con atencion no causal, profundidad recurrente y la readout de 255 vias.
- **Licencia restrictiva**: licencia `fastino-community` ("other"); revisar el archivo LICENSE antes de cualquier uso comercial.
- **Idiomas no documentados**: la informacion disponible no especifica cobertura linguistica.
- **Longitud de contexto no disponible**: no se puede planificar el uso con entradas largas sin consultar la model card del modelo base.
- **Riesgo de alucinacion**: aunque no genera texto, las probabilidades pueden ser sobreconfiadas; se recomienda usar el campo `confidence` para umbralizar y derivar casos dudosos.
- **Solo Apple Silicon**: el checkpoint MLX no es portable a CUDA sin reconvertir.
- **Recuento de parametros no verificado**: el tamaño de 27B proviene del nombre; no se debe inferir VRAM a partir de el.
- **Cuantizacion 4 bits**: aunque el 98,0% de respuestas top coinciden con bf16 en el test set, existe una perdida pequena de fidelidad en las probabilidades.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mlx-community/GLiDE-27B-4bit
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Paper referenciado: arXiv:2611.26509
- MLX: https://github.com/ml-explore/mlx
