# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic es una cuantización FP8 dinámica del modelo Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored, publicada por el usuario master-is-six. Se trata de una variante afinada (post-trained) y sin censura del modelo Gemma 4 26B A4B, una arquitectura Mixture of Experts (MoE) con 25.805.936.206 parámetros totales y aproximadamente 4B parámetros activos por token, según indica el propio nombre del modelo y la model card.

El modelo está orientado a tareas de generación de código y uso como agente conversacional, con soporte declarado de tool calling y capacidades de visión preservadas al 100% según el autor. La cuantización emplea el esquema `compressed-tensors` en formato `float-quantized` (FP8 dinámico), pensado para su despliegue en vLLM y SGLang, manteniendo en BF16 completo los módulos sensibles (router, vision tower, embeddings y lm_head).

La relevancia de esta ficha radica en que ofrece un formato de pesos listo para producción (25.30 GiB, 6 shards safetensors) compatible bit-exact con el esquema de RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic, lo que facilita su integración en infraestructuras ya preparadas para el modelo base de Gemma 4. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4 26B A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | aproximadamente 4B (indicado en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors`, `float-quantized`); módulos router, vision tower, embed_vision, embed_tokens y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 24.198 tensores, 25.30 GiB) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada de una arquitectura MoE derivada de Gemma 4 26B A4B, con 25.805.936.206 parámetros totales y aproximadamente 4B activos por token. La cuantización FP8 dinámica se aplica mediante el esquema `compressed-tensors` en formato `float-quantized`, preservando en BF16 completo los componentes críticos para el enrutamiento y la multimodalidad: `router.proj`, `vision_tower`, `embed_vision`, `embed_tokens` y `lm_head`. Según el autor, la cuantización mantiene una similitud coseno mínima de 0.99965 respecto al modelo original.

El modelo base Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored es un ajuste fino (post-trained) del Gemma 4 26B A4B, orientado a código y a comportamiento de agente, y sin censura (uncensored). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste.

## Capacidades

- Generación de texto y código, con un resultado declarado de 96.3% en HumanEval según el autor.
- Tool calling / function calling, con un resultado declarado de 80.0% en Tool-Call JSON.
- Comportamiento de agente y razonamiento multi-paso (indicado por el nombre "Agent" y el soporte de parsers de razonamiento en vLLM).
- Capacidades de visión preservadas (pipeline image-text-to-text, vision tower en BF16).
- Modo sin censura: el autor declara 0/12 en refusal y 0 en "AI-Slop".
- Soporte nativo de despliegue en vLLM y SGLang con parsers específicos (`gemma4` para tool calls y razonamiento).
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en producción: el modelo declara 96.3% en HumanEval y soporte de tool calling, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generación de tests o revisión automatizada de parches.
- Agentes autónomos con llamadas a herramientas: el parser `gemma4` de vLLM permite habilitar tool calling de forma nativa (`--enable-auto-tool-choice`), adecuado para orquestadores que necesiten invocar APIs externas en varios pasos.
- Asistente de desarrollo en IDE: con 4B parámetros activos por token, el coste de inferencia por petición es contenido, lo que lo hace viable para autocompletado interactivo en entornos de baja latencia.
- Procesamiento de documentación técnica con imágenes: al preservar la vision tower en BF16, puede extraer información de diagramas, capturas o esquemas junto con texto.
- Investigación sobre alineación y censura: al ser una variante uncensored, es útil para estudiar comportamientos del modelo sin filtros de rechazo en entornos controlados.
- Despliegue en infraestructura existente de Gemma 4: la compatibilidad bit-exact con el esquema de RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic permite sustituir el modelo en servidores vLLM o SGLang ya configurados sin cambios de esquema.
- Evaluación comparativa de cuantizaciones: con `min_cos = 0.99965` declarado, sirve como referencia para medir la degradación de una cuantización FP8 dinámica frente al modelo en BF16.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los declarados por el autor en la model card del modelo base:

| Benchmark | Resultado declarado |
|---|---|
| HumanEval | 96.3% |
| Tool-Call JSON | 80.0% |
| Refusal | 0/12 |
| AI-Slop | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25.30 GiB solo para los pesos en FP8; hay que añadir memoria para el KV cache y activaciones, por lo que se recomienda al menos 32-40 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o GPUs con al menos 32 GB de VRAM. No cabe en GPUs de consumo de 24 GB (RTX 4090) sin recurrir a offloading o a una cuantización adicional.
- Opciones de despliegue: vLLM y SGLang son los soportados de forma nativa según la model card. El comando de referencia es `vllm serve ... --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 25.8B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face |
| RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic | no disponible | no disponible | no disponible | Hugging Face |
| master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (BF16) | 25.8B totales | no disponible | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada; solo se conocen los modelos de la misma familia y el esquema de cuantización de referencia de RedHatAI.

## Limitaciones y advertencias

- Modelo sin censura (uncensored): puede generar contenido que otros modelos rechazarían; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calibración.
- Los benchmarks declarados (HumanEval 96.3%, Tool-Call JSON 80.0%) provienen del autor y no han sido verificados de forma independiente.
- No se dispone de información sobre idiomas soportados ni sobre el rendimiento en castellano.
- La longitud de contexto no está documentada en la información disponible.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Gemma 4 y de los datos de ajuste antes de un uso comercial.
- El repositorio no tiene descargas ni likes, y fue creado y actualizado el mismo día, lo que indica ausencia de validación por parte de la comunidad.
- La cuantización FP8 requiere hardware compatible (Ada Lovelace, Hopper o posterior) para aprovechar las ventajas de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Esquema de referencia: https://huggingface.co/RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic
