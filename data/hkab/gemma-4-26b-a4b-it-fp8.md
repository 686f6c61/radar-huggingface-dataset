# hkab/gemma-4-26B-A4B-it-fp8

## Resumen

Gemma 4 26B-A4B IT (FP8) es una versión cuantizada del modelo instructivo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por el usuario hkab. Se trata de una arquitectura de mezcla de expertos (MoE) con 25.805.936.206 parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A4B indica aproximadamente 4 mil millones de parámetros activos). El modelo es multimodal, acepta entradas de imagen y texto, y está afinado para instrucciones y function calling.

La contribución principal de esta ficha no es el modelo base (propiedad de Google), sino el proceso de cuantización a FP8 con `llm-compressor` mediante el esquema `FP8_DYNAMIC` y, sobre todo, una plantilla de chat corregida que elimina la fuga de tokens de razonamiento en las respuestas. Esta corrección es relevante para entornos de producción con bucles de tool calling, donde los prefijos basura del canal de pensamiento rompían los parsers de herramientas.

El resultado es un checkpoint de aproximadamente 26 GB en disco (15 shards de safetensors de ~2 GB), pensado para servirse con vLLM 0.25 o superior y transformers 5.x. La licencia es la Gemma de Google, que impone restricciones de uso comercial que deben revisarse antes de desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), con torre de visión; cuantización FP8 |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | ~4 mil millones (sufijo A4B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 e4m3 estático por canal en pesos, activaciones dinámicas por token (FP8_DYNAMIC); `lm_head`, embeddings, routers MoE y torre de visión en BF16 |
| Idiomas soportados | en (inglés; según metadatos del repo) |
| Licencia | gemma (Gemma Terms of Use de Google) |
| Formato de pesos | safetensors (15 shards, ~26 GB); incluye `recipe.yaml` y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos multimodal de Google DeepMind. La variante aquí publicada conserva la arquitectura original y aplica una cuantización post-entrenamiento con `llm-compressor` (`oneshot`) usando el esquema `FP8_DYNAMIC`: los pesos lineales se cuantizan a FP8 e4m3 por canal y las activaciones de entrada se cuantizan dinámicamente por token en tiempo de inferencia. Se excluyen de la cuantización `lm_head`, las capas de embedding, los routers de la MoE y la torre de visión, que permanecen en BF16. El recetario completo está incluido en el repositorio como `recipe.yaml`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base de Google y no se detallan en la información proporcionada. La innovación destacable de esta publicación es la plantilla de chat corregida: cuando `enable_thinking` está desactivado (valor por defecto), la plantilla inyecta un canal de pensamiento vacío (`<|channel>thought\n<channel|>`) al inicio de cada turno del modelo y tras cada respuesta de herramienta, de modo que el modelo empieza a generar la respuesta final directamente en lugar de emitir la transición de canal por sí mismo. Esto elimina prefijos basura como `thought`, `thought\nthought` o `<\channel>thought` que antes se colaban en la salida. La plantilla admite además `preserve_thinking` para conservar canales de razonamiento históricos.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat instructivo.
- Razonamiento interno opcional mediante canal de pensamiento (`enable_thinking=true`), con etiquetas think gestionadas por la plantilla.
- Entrada multimodal imagen-texto: la torre de visión se mantiene en BF16 y el pipeline es `image-text-to-text`.
- Function calling y tool calling: compatible con definiciones de herramientas estilo OpenAI, respuestas `role:tool` y el formato heredado `tool_responses`.
- Soporte de agentes y razonamiento multi-paso mediante bucles de herramientas, con la plantilla corregida que evita contaminar la salida.
- Integración con vLLM como servidor compatible con OpenAI (`--enable-auto-tool-choice --tool-call-parser`).
- Capacidades multilingües: los metadatos solo declaran inglés; no hay información sobre otros idiomas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento opcional y respuestas limpias, adecuado para sistemas donde se requiere formato de salida predecible.
- Agentes con tool calling en producción: la plantilla corregida garantiza que las respuestas del asistente no incluyan prefijos basura, lo que permite integrar el modelo en bucles de agente con parsers estrictos de `tool_calls`.
- Generación de código asistida: el modelo instructivo puede integrarse en pipelines de CI/CD como generador de parches o explicaciones, sirviéndose de vLLM para throughput alto.
- Procesamiento de documentos con imagen: al aceptar entrada de imagen y texto, puede extraer información de capturas, diagramas o formularios combinándolos con instrucciones textuales.
- Asistentes de razonamiento controlado: con `enable_thinking=true` se puede activar el canal de pensamiento para tareas analíticas y desactivarlo en producción para reducir latencia y coste.
- Servicio de inferencia a escala con FP8: el checkpoint cuantizado reduce el footprint a ~26 GB, lo que permite desplegarlo en menos GPUs que la versión BF16 manteniendo los routers y la visión en BF16 para preservar calidad.
- Evaluación comparativa de cuantizaciones: útil para investigadores que necesiten medir el impacto de FP8_DYNAMIC frente al modelo base en tareas multimodales y de function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~26 GB en disco; en FP8 se requiere al menos ~30-35 GB de VRAM solo para pesos, más overhead de KV cache y activaciones. Valor exacto no disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. El script de cuantización del autor usa 2 GPUs.
- Cabe en consumer GPU: no de forma holgada; una RTX 4090 de 24 GB no es suficiente para los pesos completos en FP8. Sería necesario offloading o cuantizaciones adicionales (no publicadas en este repo).
- Opciones de despliegue: vLLM >= 0.25 (soporte FP8_DYNAMIC), transformers >= 5.x con `Gemma4ForConditionalGeneration`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hkab/gemma-4-26B-A4B-it-fp8 | 25,8 B totales / ~4 B activos | no disponible | gemma | safetensors FP8 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,8 B totales / ~4 B activos | no disponible | gemma | safetensors BF16 | Hugging Face |
| Modelos MoE comparables de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del modelo base de Google.
- Riesgo de alucinación: presente como en cualquier LLM; el canal de pensamiento opcional no garantiza veracidad.
- Limitaciones de idioma: los metadatos solo declaran inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Longitud de contexto: no especificada en el repositorio, lo que impide planificar despliegues con ventanas largas.
- Licencia: la Gemma Terms of Use de Google impone condiciones al uso comercial y a la redistribución; es imprescindible revisarlas antes de producción.
- Requisitos de versión estrictos: transformers >= 5.x y vLLM >= 0.25; versiones anteriores no soportan FP8_DYNAMIC ni `Gemma4ForConditionalGeneration`.
- Workaround de configuración: el autor activa `allow_global_per_layer_attribute_access = True` en `text_config` para que el conversor de arquitectura de vLLM lea correctamente `head_dim`; sin este ajuste la carga puede fallar.
- Calidad de cuantización: aunque routers, embeddings, `lm_head` y visión quedan en BF16, no se han publicado evaluaciones del impacto de FP8 en la precisión.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no es una publicación oficial de Google.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hkab/gemma-4-26B-A4B-it-fp8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
- transformers: https://github.com/huggingface/transformers
