# lugman/Qwen2.5-1.5B-KK-EGR-Gemma-4-31B-3K-SFT

## Resumen

El modelo lugman/Qwen2.5-1.5B-KK-EGR-Gemma-4-31B-3K-SFT es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de tipo causal, con arquitectura Qwen2 y aproximadamente 1.540 millones de parámetros, entrenado con la librería Unsloth y TRL de Hugging Face, lo que según el autor permitió un entrenamiento "2x más rápido".

El nombre del repositorio sugiere un proceso de destilación o entrenamiento supervisado (SFT) con 3.000 muestras ("3K-SFT") a partir de un modelo mayor (Gemma 4 31B), aunque la model card no aporta detalles sobre el dataset, el número de tokens de entrenamiento ni la metodología exacta. La información disponible es muy limitada: no se documentan resultados de benchmarks, capacidades específicas ni limitaciones.

Por su tamaño reducido y su naturaleza conversacional, el modelo está pensado para tareas de generación de texto y diálogo en inglés, y puede ejecutarse en hardware de consumo. Es relevante como ejemplo de ajuste fino eficiente con Unsloth sobre un modelo pequeño de la familia Qwen2.5, aunque su escasa documentación limita su evaluación rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) |
| Parámetros totales | 1.543.714.304 (≈1,54 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantización | No disponible en la información proporcionada (el formato safetensors permite cuantización posterior a GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer causal decoder-only con atención de múltiples cabezas y normalización RMSNorm, heredada del modelo base unsloth/Qwen2.5-1.5B-Instruct. El ajuste fino se realizó con la librería Unsloth y TRL, según indica la model card, lo que sugiere el uso de técnicas de entrenamiento eficiente en memoria (posiblemente LoRA o QLoRA, aunque no se especifica).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre del repositorio ("KK-EGR-Gemma-4-31B-3K-SFT") apunta a un entrenamiento supervisado con 3.000 ejemplos, posiblemente generados o destilados desde un modelo Gemma de 31B, pero esto es una inferencia a partir del nombre y no está confirmado en la documentación. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, aunque sin datos que confirmen mejoras específicas tras el ajuste.
- Capacidad de código y matemáticas limitada por el tamaño del modelo base (no verificada en este ajuste).
- No se documenta soporte explícito de tool calling o function calling en la model card, aunque el modelo base Qwen2.5-Instruct sí lo soporta.
- No se documenta soporte de agentes ni multi-step reasoning específico.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Prototipado rápido de chatbots: al ser un modelo de 1,5 B de parámetros, puede desplegarse en una GPU de consumo para experimentar con diálogos conversacionales en inglés sin grandes inversiones en infraestructura.
- Generación de texto asistida en entornos con recursos limitados: adecuado para tareas de redacción, resumen o paráfrasis en inglés donde no se requiere un modelo de gran escala.
- Fine-tuning adicional e investigación: sirve como punto de partida para experimentos de ajuste fino con Unsloth, dado su reducido tamaño y su licencia permisiva.
- Educación y demostraciones: útil para enseñar conceptos de ajuste fino y despliegue de modelos en cursos o talleres, por su bajo coste computacional.
- Clasificación y etiquetado de texto simple: puede adaptarse mediante prompting para tareas de categorización en inglés, aunque sin garantías de precisión.
- Pruebas de pipelines de inferencia: sirve para validar integraciones con transformers, TGI o endpoints compatibles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para los pesos (1,54 B × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~1,6 GB; en 4 bits: ~0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para cuantización 4 bits, GPUs con 2-4 GB como GTX 1650 o integradas modernas.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer actuales, incluso en cuantización de 4 bits en equipos modestos.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), llama.cpp (tras conversión a GGUF), Ollama (tras conversión), vLLM (compatible con Qwen2).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización, pero al ser un modelo pequeño se espera baja latencia en GPUs modernas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-EGR-Gemma-4-31B-3K-SFT | ~1,54 B | No disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen2.5-1.5B-Instruct (base) | ~1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (original) | ~1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

El modelo ajustado comparte arquitectura y tamaño con su base, por lo que su rendimiento debería ser similar o ligeramente distinto según el dataset de ajuste, aunque no hay datos que lo confirmen. Frente a Llama-3.2-1B-Instruct, ofrece una licencia más permisiva (Apache 2.0 frente a la licencia comunitaria de Llama) pero menor contexto documentado.

## Limitaciones y advertencias

- Documentación muy escasa: no se especifican dataset, metodología de entrenamiento ni evaluación, lo que dificulta validar su calidad.
- Riesgo de alucinación inherente a modelos pequeños (1,5 B), especialmente en tareas de razonamiento complejo o hechos verificables.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no se pueden evaluar sesgos potenciales introducidos.
- Limitación de idioma: la model card solo declara inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Contexto no confirmado: aunque el base soporta 32.768 tokens, no se confirma que este ajuste mantenga esa ventana.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste de un modelo de terceros conviene revisar las condiciones del modelo base.
- Sin soporte documentado de tool calling ni agentes; no recomendable para producción crítica sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-Gemma-4-31B-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
