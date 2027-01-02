# luxfi/zen-guard

## Resumen

zen-guard es un modelo generativo de seguridad de contenidos y guardrail de politicas publicado dentro de la suite de seguridad de Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. La variante documentada aqui, `luxfi/zen-guard`, es una edicion ("Lux Network Edition") derivada por fine-tuning del modelo canonico `zenlm/zen-guard`, orientada a la distribucion de computo de IA soberana en nodos L0/L1 de Lux Network, con atestacion post-cuantica e inferencia verificable on-chain.

El modelo se distribuye como un checkpoint de tipo causal language model para la libreria `transformers`, con 4.411.424.256 parametros y pesos en formato safetensors (8,8 GB de repositorio). Los metadatos lo etiquetan como `qwen3`, lo que sugiere una arquitectura transformer derivada de la familia Qwen 3, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

Su relevancia practica radica en que ofrece un guardrail de moderacion de contenido bajo licencia Apache-2.0 y pesos abiertos, lo que permite desplegarlo en infraestructura propia para filtrar entradas y salidas de otros sistemas generativos sin depender de APIs de terceros. La informacion publicada es escasa: la model card no incluye detalles de entrenamiento, datos de benchmarks ni especificaciones de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (etiqueta `qwen3`; detalles no disponibles) |
| Parametros totales | 4.411.424.256 (aprox. 4,4 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ/INT4 no documentadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como `zenlm/zen-guard` con relacion `finetune`, es decir, `luxfi/zen-guard` es un ajuste fino del checkpoint canonico de Zen LM. La etiqueta `qwen3` en el Hub apunta a una arquitectura transformer de la familia Qwen 3, coherente con el tamano de 4,4 mil millones de parametros, pero no se publica informacion sobre numero de capas, dimensiones, mecanismos de atencion ni uso de decodificacion especulativa.

No hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni las tecnicas de alineacion aplicadas. Tampoco se documenta el procedimiento concreto del fine-tuning que da lugar a la "Lux Network Edition", mas alla de su orientacion declarada a nodos L0/L1, atestacion post-cuantica e inferencia verificable on-chain. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en ingles orientada a tareas de seguridad: moderacion de contenido y aplicacion de politicas (guardrail).
- Clasificacion y filtrado de entradas y salidas de otros modelos generativos, segun la descripcion de "content-safety and policy guardrail model".
- Conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas del Hub.
- Capacidades de tool calling / function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Moderacion de entradas en un chatbot: zen-guard puede actuar como primera capa que evalua el prompt del usuario antes de pasarlo al modelo principal, bloqueando solicitudes que violen la politica de contenido configurada.
- Filtrado de salidas de un LLM en produccion: se situa como segunda barrera tras el modelo generador para detectar respuestas inseguras antes de mostrarlas al usuario final, con licencia Apache-2.0 que permite uso comercial sin restricciones de atribucion adicionales.
- Guardrail en pipelines RAG: evaluar fragmentos recuperados y respuestas generadas para evitar que documentos con contenido sensible lleguen a la respuesta final.
- Moderacion de contenido generado por usuarios en plataformas comunitarias: clasificar publicaciones y comentarios en ingles antes de su publicacion, desplegando el modelo en infraestructura propia con `transformers` o TGI.
- Auditoria de conversaciones: procesar registros de interacciones para marcar casos de riesgo y alimentar revision humana, aprovechando el formato conversacional del modelo.
- Inferencia en nodos de Lux Network: uso previsto por el autor como guardrail desplegable en nodos L0/L1 con atestacion post-cuantica, dentro de un flujo de inferencia verificable on-chain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8,8 GB en BF16/FP16 (coincide con el tamano del repositorio, 8,8 GB); en cuantizacion INT8 se reduciria a unos 4,4 GB y en INT4 a unos 2,2 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: GPU de datacenter como A100 40/80 GB, H100 o L40S para despliegue de alta concurrencia; una RTX 4090 (24 GB) puede alojar el modelo en BF16 sin problemas.
- GPU de consumo: si cabe en consumer GPU de 12 GB o mas en BF16; en GPUs de 8 GB requeriria cuantizacion (no publicada oficialmente).
- Opciones de despliegue: `transformers` (soporte confirmado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-guard | 4,4 mil millones | No disponible | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| zenlm/zen-guard (base) | No disponible | No disponible | No disponible | Apache-2.0 (segun modelo derivado) | Hugging Face |
| Modelos de guardrail comparables (p. ej. Llama Guard de Meta) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la informacion proporcionada solo cubre la familia Zen LM y no incluye resultados de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; al ser un modelo generativo (y no un clasificador dedicado), sus salidas de moderacion pueden ser inconsistentes y conviene validar su comportamiento en el dominio de uso.
- Cobertura de idiomas limitada a ingles; su uso con textos en castellano u otros idiomas no esta respaldado por la documentacion.
- Longitud de contexto desconocida, lo que dificulta planificar el filtrado de documentos o conversaciones largas.
- Ausencia de benchmarks y de documentacion de entrenamiento: no es posible verificar su calidad frente a guardrails establecidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de adopcion ni de mantenimiento continuado.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo depende del checkpoint canonico `zenlm/zen-guard`; conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio para condiciones adicionales de la edicion Lux Network.
- La orientacion a "inferencia verificable on-chain" no viene acompanada de documentacion tecnica en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/luxfi/zen-guard
- Modelo base: https://huggingface.co/zenlm/zen-guard
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
