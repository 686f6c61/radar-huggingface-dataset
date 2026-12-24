# manh231/gemma4-e4b-vi-unslop

## Resumen
`manh231/gemma4-e4b-vi-unslop` es un ajuste fino (fine-tune) subido a Hugging Face por el usuario `manh231`, publicado bajo el identificador que sugiere una variante en vietnamita, aunque los metadatos y la model card solo declaran soporte para inglés. El modelo toma como base `unsloth/gemma-2-9b-it-bnb-4bit`, es decir, una versión cuantizada en 4 bits del Gemma 2 9B instruct de Google, y se ha entrenado con Unsloth y la librería TRL para obtener un entrenamiento aproximadamente 2 veces más rápido.

A nivel técnico, se trata de un transformer decoder-only de la familia Gemma 2 con 9.241.705.984 parámetros según los metadatos del Hub (pesos completos), pesos en formato safetensors y una ventana de contexto que no se explicita en la información disponible (Gemma 2 9B original soporta 8.192 tokens, pero no se confirma en esta ficha). El repositorio ocupa 34,5 GB, lo que refleja pesos sin cuantizar o artefactos de entrenamiento, y está etiquetado como compatible con text-generation-inference y con el pipeline `text-generation` de transformers.

Su relevancia es limitada y estrictamente experimental: cuenta con 123 descargas, 0 likes y una model card mínima sin datos de entrenamiento, dataset, benchmarks ni hiperparámetros. Es útil principalmente como ejemplo reproducible de fine-tuning cuantizado con Unsloth sobre Gemma 2, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, tag `gemma2`) |
| Parámetros totales | 9.241.705.984 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Modelo base cuantizado en 4 bits (bnb-4bit); cuantizaciones adicionales del modelo ajustado: no disponible |
| Idiomas soportados | Inglés (`en`) según metadatos; el nombre sugiere vietnamita pero no está declarado |
| Licencia | Apache 2.0 (según metadatos y model card) |
| Formato de pesos | safetensors |
| Librería / ecosistema | transformers, text-generation-inference, Unsloth |
| Modelo base | `unsloth/gemma-2-9b-it-bnb-4bit` |
| Tamaño del repositorio | 34,5 GB |
| Descargas / likes | 123 / 0 |

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Gemma 2 de Google: un transformer decoder-only con atención por ventanas deslizantes y atención global alternadas, normalización RMSNorm y mecanismos de atención agrupada (GQA). En esta ficha concreta, el autor ha partido de la versión instruct de 9B cuantizada en 4 bits mediante bitsandbytes (`unsloth/gemma-2-9b-it-bnb-4bit`) y ha aplicado un fine-tuning adicional con Unsloth y TRL, según indica la model card, con una mejora reportada de aproximadamente 2 veces en velocidad de entrenamiento.

No se especifica en la documentación disponible el número de tokens de entrenamiento, la composición del dataset, la metodología de alineación (RLHF, DPO, SFT) ni hiperparámetros como tasa de aprendizaje o número de épocas. Tampoco se detallan innovaciones técnicas propias del ajuste. El único dato distintivo es el uso de QLoRA/entrenamiento sobre un modelo ya cuantizado en 4 bits, técnica que reduce requisitos de memoria a costa de una pequeña degradación potencial de calidad.

## Capacidades
- Generación de texto conversacional en inglés, heredada del Gemma 2 9B instruct.
- Razonamiento y respuesta a instrucciones, presumiblemente conservados tras el ajuste.
- Generación de código y matemáticas básicas como capacidades derivadas del modelo base (no verificadas en el modelo ajustado).
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte para agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; no se confirma vietnamita pese al sufijo `vi`.
- Modo de razonamiento extendido o visión: no disponible.

## Casos de uso
- Experimentación educativa en fine-tuning cuantizado: sirve como caso de estudio para reproducir un pipeline de QLoRA con Unsloth y TRL sobre Gemma 2 9B en una sola GPU de consumo.
- Prototipado de asistentes en inglés: puede usarse en demos locales de chat con contexto conversacional en inglés apoyándose en transformers y text-generation-inference.
- Pruebas de comparación de calidad post-ajuste: útil como referencia para medir cuánto degrada o mejora un fine-tune sobre un modelo cuantizado en 4 bits frente al original.
- Evaluación de adaptación lingüística: si se confirma la intención de adaptar Gemma 2 al vietnamita, este checkpoint puede servir como base para futuros experimentos con más datos en ese idioma.
- Investigación sobre narrativa o estilos concretos: como el sufijo `unslop` sugiere un ajuste para reducir texto repetitivo o genérico, puede emplearse en estudios de destilación de estilo sobre textos en inglés.
- Integración en entornos de laboratorio con transformers: al publicarse en formato safetensors, se puede cargar directamente con `transformers` para pruebas de humo, generación de respuestas cortas o evaluación automática en pipelines experimentales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio contiene 34,5 GB de pesos en safetensors (equivalente a pesos sin cuantizar de 9B en fp16/bf16), por lo que cargar el modelo tal cual requiere del orden de 18-20 GB de VRAM en precisión de 16 bits, más overhead de área de activaciones y KV cache.
- En cuantización de 4 bits (bnb): aproximadamente 6-8 GB de VRAM para pesos, con margen adicional de 2-4 GB según la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia a gran escala; RTX 4090 (24 GB) para cargar el modelo en fp16 con holgura o en 4 bits; RTX 3090 (24 GB) es suficiente en cuantización 4 bits.
- GPU de consumo: sí cabe en RTX 4080/4090 y RTX 3090 en cuantización 4 bits; en tarjetas de 12 GB solo con cuantización más agresiva (no disponible como GGUF en este repo).
- Opciones de despliegue: transformers, text-generation-inference (el repo tiene tag `endpoints_compatible`), Unsloth para reentrenamiento; vLLM, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| manh231/gemma4-e4b-vi-unslop | 9,24B | No disponible | Apache 2.0 (según autor) | Hugging Face, 123 descargas |
| unsloth/gemma-2-9b-it-bnb-4bit | 9,24B (4 bits) | 8.192 tokens (según Gemma 2) | Gemma Terms (no Apache) en el modelo original | Hugging Face, ampliamente usado |
| google/gemma-2-9b-it | 9,24B | 8.192 tokens | Gemma Terms of Use | Hugging Face, referencia oficial |
| gemma-2-9b-it ajustado por terceros (varios) | 9,24B | Variable | Variable | Comunidad de Hugging Face |

Rendimiento comparativo: no disponible, al no haber benchmarks publicados para este checkpoint.

## Limitaciones y advertencias
- La model card es mínima: no hay información sobre dataset, hiperparámetros, duración ni evaluación. No se puede asumir calidad ni estabilidad en producción.
- La licencia declarada es Apache 2.0, pero el modelo base de Google (Gemma 2) usa Gemma Terms of Use; conviene verificar si el fine-tune puede licenciarse como Apache 2.0 sin restricciones adicionales.
- El sufijo `vi` sugiere vietnamita, pero el campo `language` solo declara `en`; no hay evidencia de que el modelo realmente funcione en vietnamita.
- Riesgo de alucinación y degradación por doble cuantización: al partir de un modelo en 4 bits y reentrenar, puede aparecer pérdida de calidad frente al Gemma 2 9B-it original.
- Contexto efectivo no documentado: si el ajuste sobre un modelo cuantizado modificó las capas de atención, el contexto de 8.192 tokens del modelo base no está garantizado.
- Modelo con muy poca tracción (0 likes, 123 descargas): sin revisión comunitaria ni validaciones externas.
- No dispone de capacidades de visión, audio ni tool calling documentadas.
- Aviso para uso comercial: verificar la licencia real del modelo base Gemma 2 antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/manh231/gemma4-e4b-vi-unslop
- Modelo base en HF: https://huggingface.co/unsloth/gemma-2-9b-it-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de Gemma 2 (Google): https://ai.google.dev/gemma/docs/core/model_card_2
- Paper de Gemma 2: https://arxiv.org/abs/2408.00118 (referencia general del modelo base)
