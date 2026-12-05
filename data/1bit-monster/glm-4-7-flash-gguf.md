# 1bit-MONSTER/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es una redistribución del modelo GLM-4.7-Flash de Z.ai (zai-org) en formato GGUF, publicada por el usuario 1bit-MONSTER. El modelo original es un transformer de tipo Mixture of Experts (MoE) con aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que lo sitúa en la categoría de modelos de razonamiento y conversación de tamaño medio con coste de inferencia reducido. Esta ficha concreta no aporta pesos nuevos: re-aloja sin modificar los bytes de la cuantización UD-Q4_K_XL (Dynamic 2.0) generada por Unsloth.

La relevancia de esta publicación es logística más que técnica. El autor acompaña el GGUF con mediciones de rendimiento en hardware Strix Halo (APU de AMD) usando el backend Vulkan de su propio motor de inferencia, el llamado 1bit engine, con cifras de 1185 tok/s en prefill (pp512) y 63,4 tok/s en generación (tg128). Es un punto de referencia útil para quienes despliegan MoE de ~30B en hardware de consumo con memoria unificada, aunque el propio autor advierte que el backend Vulkan fue retirado y las cifras están pendientes de re-medición en la ruta HRX.

El modelo hereda la licencia MIT del modelo base, lo que facilita su uso comercial y su integración en pipelines propios. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original es limitada en esta model card, por lo que varios apartados de la ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 29.943.393.920 (~30B) |
| Parámetros activos | ~3B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF UD-Q4_K_XL (Dynamic 2.0, Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 17,5 GB |
| Modelo base | zai-org/GLM-4.7-Flash |
| Cuantizador original | unsloth/GLM-4.7-Flash-GGUF (revision 0d32489) |
| Descargas | 303 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card confirma que el modelo base es un MoE con ~30B parámetros totales y ~3B activos, lo que implica que en cada paso de inferencia solo se activa una fracción reducida de los expertos, reduciendo el coste computacional frente a un denso del mismo tamaño. No se detalla en la información disponible el número de expertos, el mecanismo de enrutamiento, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se especifica si emplea innovaciones como decodificación especulativa o atención lineal.

El trabajo técnico relevante de esta publicación es la cuantización: Unsloth aplicó su esquema Dynamic 2.0 UD-Q4_K_XL, que asigna bits de forma no uniforme por capa para preservar las capas más sensibles a la precisión. El resultado es un único archivo GGUF de unos 17,5 GB que cabe en sistemas con 24 GB de memoria unificada o VRAM. 1bit-MONSTER re-aloja esos bytes sin reconvertir ni recuantizar, y añade mediciones de throughput en su propio motor.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y la pipeline asociada indican uso previsto para diálogo multi-turno.
- Razonamiento y matemáticas: capacidades heredadas del modelo base GLM-4.7-Flash; no se detallan en la información disponible.
- Generación de código: no confirmado explícitamente en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo base GLM suele incluir chino e inglés, pero no se confirma aquí.
- Modo thinking: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones con memoria unificada: el GGUF de 17,5 GB encaja en equipos tipo Strix Halo o Apple Silicon con 32 GB o más, permitiendo ejecutar un MoE de ~30B con solo ~3B activos por token y un throughput medido de 63,4 tok/s en generación.
- Asistente conversacional de escritorio: el tag `conversational` y el formato GGUF lo hacen adecuado para integrarse en interfaces de chat locales mediante llama.cpp u Ollama, sin dependencia de la nube.
- Prototipado de aplicaciones con presupuesto de VRAM ajustado: al activar solo ~3B parámetros, el coste por token es bajo comparado con un denso de 30B, lo que permite iterar en hardware de consumo.
- Evaluación de motores de inferencia alternativos: el autor publica métricas para su 1bit engine, por lo que el artefacto sirve para comparar backends (Vulkan, HRX, llama.cpp) sobre el mismo archivo GGUF.
- Investigación sobre cuantización dinámica: al ser una cuantización UD-Q4_K_XL de Unsloth, es útil para estudiar la pérdida de calidad frente a FP16 en un MoE de esta escala.
- Base para fine-tuning ligero en local: la licencia MIT y el formato GGUF permiten experimentar con adaptadores y despliegues comerciales sin restricciones de licencia del modelo base.
- Servicio de inferencia en edge con memoria limitada: 17,5 GB de pesos permiten cargar el modelo en GPUs de 24 GB (RTX 3090/4090) o en APUs con memoria unificada, manteniendo un throughput aceptable para aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de throughput en hardware concreto:

| Métrica | Valor | Hardware / backend |
|---|---|---|
| pp512 (prefill) | 1185 tok/s | Strix Halo, Vulkan |
| tg128 (generación) | 63,4 tok/s | Strix Halo, Vulkan |

El autor advierte que estas cifras se midieron en septiembre de 2026 con el backend Vulkan, ya retirado del motor, y que las mediciones en la ruta HRX están pendientes.

## Requisitos de hardware

- VRAM/memoria estimada: ~17,5 GB para los pesos en Q4_K_XL, más overhead de contexto KV; se recomienda un mínimo de 24 GB de memoria total (VRAM o unificada).
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24-32 GB), A100 40 GB, H100, o APUs con memoria unificada como Strix Halo.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más, siempre que el contexto no sea muy largo.
- Opciones de despliegue: llama.cpp, Ollama, el 1bit engine del autor (ruta HRX), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: 1185 tok/s en prefill y 63,4 tok/s en generación medidos en Strix Halo con Vulkan; sin datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GLM-4.7-Flash (este GGUF) | ~30B | ~3B | no disponible | MIT | GGUF |
| Modelos MoE de ~30B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos de la misma categoría, por lo que la comparativa cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo base GLM puede arrastrar sesgos de sus datos de entrenamiento, no verificables aquí.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada para este artefacto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT heredada del modelo base, lo que permite uso comercial; conviene verificar los términos del modelo original zai-org/GLM-4.7-Flash por si hubiera condiciones adicionales.
- Caveat de producción: las métricas de rendimiento se midieron con un backend (Vulkan) ya retirado del motor del autor; no deben tomarse como referencia estable.
- Repositorio de terceros: esta publicación es un re-host sin modificación de bytes; la integridad depende de la revisión fijada (0d32489) del repositorio de Unsloth.
- Sin likes ni tracción: 303 descargas y 0 likes indican poca validación comunitaria del artefacto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/1bit-MONSTER/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Cuantización original de Unsloth: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
