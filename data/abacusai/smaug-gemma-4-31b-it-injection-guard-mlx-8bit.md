# abacusai/Smaug-gemma-4-31B-it-injection-guard-MLX-8bit

## Resumen

Smaug-gemma-4-31B-it-injection-guard-MLX-8bit es una build cuantizada a 8 bits en formato MLX de Smaug-gemma-4-31B-it-injection-guard, un modelo multimodal de tipo image-text-to-text desarrollado por Abacus.AI a partir de `google/gemma-4-31B-it`. Su rasgo diferencial es que incorpora una DIAL (Dynamic Inference-Time Activation Levels), un mecanismo que modifica el comportamiento del modelo mediante un pequeno fichero de niveles de activacion fusionado en los pesos, sin necesidad de fine-tune, adaptador ni system prompt.

El objetivo principal es la defensa frente a inyeccion de prompts y instrucciones plantadas en escenarios con herramientas: segun la model card, las instrucciones plantadas obedecidas en AgentDojo bajan del 14,1% al 1,1% sin perdida de trabajo util. Esta build concreta esta pensada para Macs con Apple silicon, con pesos de 33,77 GB en safetensors y cuantizacion afin de 8 bits con tamano de grupo 64; los pesos de vision se mantienen en bf16.

Su relevancia es inmediata para desarrolladores que despliegan agentes multimodales en entornos donde el contenido de usuario, documentos o imagenes pueden contener instrucciones maliciosas, y que necesitan una alternativa compatible con `mlx-vlm` sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base `google/gemma-4-31B-it`, con DIAL fusionada en pesos) |
| Parametros totales | No disponible de forma verificada (el nombre indica 31B; el recuento de parametros de la ficha de HF no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (afin, tamano de grupo 64); existe tambien build MLX de 4 bits (18,42 GB) y builds GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano de repo 33,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un modelo multimodal que acepta imagen y texto como entrada y genera texto. Sobre esa base, Abacus.AI ha aplicado DIAL (Dynamic Inference-Time Activation Levels): un conjunto de niveles de activacion que se fusionan en los pesos y alteran el comportamiento del modelo en tiempo de inferencia sin fine-tune, sin adaptador y sin system prompt. El resultado es la variante `injection-guard`, orientada a resistir instrucciones plantadas en contenido externo (por ejemplo, en paginas, documentos o imagenes procesadas por un agente).

La cuantizacion de esta build es afin de 8 bits con tamano de grupo 64, generada desde los pesos bf16 del repositorio principal con `mlx-vlm` 0.8.6 y MLX 0.33.0. Los pesos de vision se conservan en bf16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagenes: pipeline `image-text-to-text`, con entrada de imagen y prompt de texto.
- Defensa frente a inyeccion de prompts e instrucciones plantadas, entrenada/ajustada para escenarios de agentes (AgentDojo).
- Soporte de tool calling: la model card indica que la build respondio a una peticion de llamada a herramienta en pruebas.
- Modo de razonamiento (thinking) activable o desactivable; los resultados destacados se obtuvieron con thinking desactivado.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Despliegue como servidor compatible con OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Agentes con herramientas en entornos hostiles: uso del modelo como capa de decision de un agente que lee correos, paginas web o documentos; la DIAL reduce la probabilidad de obedecer instrucciones plantadas (14,1% a 1,1% en AgentDojo) sin degradar la tarea util.
- Revision de documentos e imagenes no confiables: analisis de capturas, PDF escaneados o imagenes recibidas de terceros antes de ejecutar acciones derivadas de su contenido.
- Atencion al cliente automatizada con imagenes: el soporte image-text-to-text permite atender consultas que incluyen fotos de producto, tickets o errores de pantalla, con menor riesgo de manipulacion del prompt.
- Integracion como servidor local compatible con OpenAI: `mlx_vlm.server` expone el modelo en el puerto 8080 para consumirlo desde aplicaciones existentes sin cambiar el cliente.
- Clasificacion y moderacion de entradas: verificacion previa de prompts y contenido multimodal antes de pasarlos a un modelo principal mas expuesto.
- Despliegue en estacion de trabajo con Apple silicon: inferencia local en Mac con MLX, util para prototipado de agentes con datos sensibles que no deben salir del equipo.
- Evaluacion comparativa de robustez: linea base para medir el impacto de DIAL frente al modelo base en pruebas de inyeccion de prompts propias.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AgentDojo, instrucciones plantadas obedecidas | 14,1% (base) -> 1,1% (con DIAL, thinking desactivado) |
| Perdida de trabajo util | Sin perdida segun la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: el repo ocupa 33,8 GB; la model card reporta un pico de 34,065 GB en una prueba corta con MLX sobre Linux con GPU NVIDIA, esperable mas con entradas largas. La build de 4 bits reduce el peso a 18,42 GB.
- GPU recomendadas: el pico de 34 GB exige aceleradores con al menos ~35 GB de memoria, como A100 40/80 GB, H100 o GPUs con memoria equivalente; no cabe en GPUs de consumo de 24 GB en esta build de 8 bits.
- GPUs de consumo: la build de 4 bits (18,42 GB) puede encajar en GPUs de 24 GB como la RTX 4090, siempre que el entorno MLX permita ejecutarla.
- Despliegue: `mlx-vlm` (CLI `mlx_vlm.generate` y servidor `mlx_vlm.server`); para llama.cpp, Ollama y LM Studio existen builds GGUF en `abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF`.
- Advertencia de la model card: la build fue cargada en MLX sobre Linux con GPU NVIDIA y no se probo en un Mac.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-injection-guard-MLX-8bit | ~31B (no verificado) | No disponible | Base multimodal Gemma 4 + DIAL anti-inyeccion | Apache 2.0 | HF, MLX |
| Smaug-gemma-4-31B-it-injection-guard (bf16) | ~31B (no verificado) | No disponible | Version original con DIAL fusionada | Apache 2.0 | HF |
| Smaug-gemma-4-31B-it-injection-guard-MLX-4bit | ~31B (no verificado) | No disponible | Misma DIAL, cuantizacion de 4 bits | Apache 2.0 | HF, MLX |
| Smaug-gemma-4-31B-it-injection-guard-GGUF | ~31B (no verificado) | No disponible | Misma DIAL, formato GGUF | Apache 2.0 | HF, llama.cpp/Ollama/LM Studio |

No hay en la informacion disponible datos de modelos de terceros directamente comparables en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Los resultados de AgentDojo se midieron sobre los pesos bf16 del repositorio principal, no sobre esta build MLX de 8 bits.
- La build no se ha probado en un Mac, pese a estar orientada a Apple silicon.
- El pico de memoria observado (34,065 GB) corresponde a una prueba corta; entradas largas pueden elevar el consumo.
- No se dispone de datos sobre sesgos, idiomas soportados ni riesgo de alucinacion.
- La proteccion frente a inyeccion de prompts es un mitigante estadistico (1,1% frente a 14,1%), no una garantia; sigue siendo necesario validar las acciones del agente.
- Licencia Apache 2.0, pero la model card remite a `LICENSE` y `NOTICE` del repositorio principal; conviene revisarlos antes de uso comercial.
- El recuento de parametros de la ficha de HF no esta verificado; el tamano de 31B procede del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-MLX-8bit
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard
- Build MLX 4 bits: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-MLX-4bit
- Builds GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF
- Blog de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion DIAL en Hugging Face: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Sitio de Abacus.AI: https://abacus.ai/
