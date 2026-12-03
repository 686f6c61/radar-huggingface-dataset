# mradermacher/vku-schedule-qwen2.5-0.5b-GGUF

## Resumen

vku-schedule-qwen2.5-0.5b es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B de Alibaba, especializado en la generación de horarios y salidas estructuradas en formato JSON. El modelo original fue entrenado por el usuario conanWinner y esta ficha describe la versión cuantizada en GGUF publicada por mradermacher, un conocido creador de cuantizaciones para la comunidad. El modelo esta orientado a tareas de scheduling (planificación de horarios) y a la producción de structured output, lo que lo hace útil para integrarse en sistemas que necesitan respuestas en formato JSON validable.

Con 494 millones de parámetros, se trata de un modelo muy compacto pensado para ejecutarse en hardware modesto, incluso en CPU o GPUs de gama baja. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. El idioma declarado es únicamente vietnamita (vi), lo que limita su aplicación fuera de ese contexto lingüístico.

La relevancia de esta publicación reside en su carácter práctico: demuestra cómo un modelo base pequeño puede especializarse mediante fine-tuning en una tarea concreta (generación de horarios estructurados) y distribuirse en múltiples cuantizaciones GGUF listas para desplegar con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar, 24 capas y un tamaño de embedding de 896 dimensiones (datos típicos de la familia Qwen2.5-0.5B). El fine-tune realizado por conanWinner adapta este modelo base a la tarea específica de generación de horarios y salidas JSON estructuradas, según indican las etiquetas de la model card (vku, scheduling, json, structured-output).

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO. La model card del repositorio cuantizado no incluye estos datos, y la del modelo base no se ha proporcionado en la información disponible. Las cuantizaciones fueron generadas por mradermacher con cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas/imatrix disponibles según la propia model card.

## Capacidades

- Generación de texto conversacional en vietnamita.
- Generación de salidas estructuradas en formato JSON (structured output), orientada a la creación de horarios.
- Tareas de scheduling y planificación, presumiblemente con restricciones representadas en JSON.
- Compatible con endpoints (tag endpoints_compatible).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada: solo vietnamita declarado.

## Casos de uso

- Generación automática de horarios académicos: el modelo puede producir horarios en JSON a partir de restricciones de asignaturas, aulas y profesores, integrándose en un backend que valide el esquema.
- Planificación de turnos de personal: útil para generar borradores de turnos rotativos en formato estructurado que luego se validan con reglas de negocio.
- Asistente de reservas en vietnamita: puede interpretar peticiones y devolver estructuras JSON con fechas y franjas horarias para un sistema de reservas.
- Integración en pipelines de automatización: al emitir JSON, se puede encadenar con validadores de esquema (JSON Schema) y sistemas de gestión de calendarios.
- Prototipado rápido en entornos con pocos recursos: su tamaño (menos de 0,5 GB en Q4_K_M) permite desplegarlo en dispositivos edge o contenedores ligeros para pruebas de concepto de scheduling.
- Generación de datos sintéticos de horarios en vietnamita: puede emplearse para crear ejemplos de entrenamiento o pruebas de sistemas de planificación.
- Chatbot de atención en vietnamita para consultas de disponibilidad horaria, con respuestas estructuradas que un frontend puede renderizar directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 1,1 GB (f16). En Q4_K_M, aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi o dispositivos similares vía llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. También es posible usar transformers con los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada, aunque por el tamaño del modelo se espera una latencia muy baja en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| vku-schedule-qwen2.5-0.5b (este) | 494 M | no disponible | vi | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-0.5B (base) | 494 M | 32.768 tokens (típico de Qwen2.5) | multilingüe | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B | 1.500 M | 32.768 tokens (típico) | multilingüe | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M | 360 M | 8.192 tokens | inglés principalmente | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en características generales de modelos de tamaño similar; no se dispone de datos de rendimiento específicos para este fine-tune.

## Limitaciones y advertencias

- El modelo solo declara soporte de vietnamita; su uso en castellano u otros idiomas probablemente produzca resultados deficientes.
- Al ser un fine-tune especializado en scheduling y JSON, su capacidad de conversación general es limitada en comparación con el modelo base.
- Riesgo de alucinación en la generación de estructuras JSON: puede producir campos o valores inválidos; se recomienda validar siempre con un esquema JSON.
- No se dispone de información sobre sesgos específicos del fine-tune; hereda los sesgos del modelo base Qwen2.5-0.5B.
- La longitud de contexto no está documentada en la información disponible; conviene asumir la del modelo base (32.768 tokens) con cautela.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del fine-tune original.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de la salida estructurada; se recomienda Q4_K_M o superior para producción.
- No hay cuantizaciones ponderadas/imatrix disponibles, lo que puede afectar la calidad en comparación con cuantizaciones más avanzadas.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/vku-schedule-qwen2.5-0.5b-GGUF
- Modelo base: https://huggingface.co/conanWinner/vku-schedule-qwen2.5-0.5b
- Página de descargas de mradermacher: https://hf.tst.eu/model#vku-schedule-qwen2.5-0.5b-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
