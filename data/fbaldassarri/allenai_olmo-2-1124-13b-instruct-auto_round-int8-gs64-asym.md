# fbaldassarri/allenai_OLMo-2-1124-13B-Instruct-auto_round-int8-gs64-asym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo OLMo-2-1124-13B-Instruct, desarrollado originalmente por el Allen Institute for AI (AI2). La cuantización ha sido realizada por el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.16.1, aplicando cuantización de solo pesos (WoQ) con el algoritmo SignRound. El resultado es un artefacto de 17,4 GB que mantiene la arquitectura original olmo2 pero reduce la precisión de los pesos a 8 bits con grupo de 64 y esquema asimétrico.

OLMo 2 es la segunda generación de la familia de modelos abiertos de AI2, diseñada para ofrecer transparencia total en datos de entrenamiento, código y recetas. Esta variante cuantizada está pensada específicamente para inferencia en hardware Intel: CPU, iGPU Arc y NPU (AI Boost en la serie Core Ultra), mediante intel-extension-for-pytorch y OpenVINO. Es relevante para desarrolladores que necesitan desplegar un modelo conversacional de 13B en entornos Intel sin GPU dedicada, manteniendo la licencia Apache 2.0.

El modelo base es de tipo instruct/chat, con soporte para plantilla de chat nativa, y está orientado a generación de texto y conversación. La cuantización se realizó sobre CPU con 64 muestras de calibración, 200 iteraciones y una duración total de 38.547 segundos (unas 10,7 horas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (olmo2), causal language model |
| Parametros totales | 4.448.179.200 (según safetensors del repo cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT8, group size 64, asimétrica (sym=false), WoQ con SignRound (AutoRound) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_round de Intel AutoRound) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer decoder-only causal (model_type olmo2), típico de la familia OLMo 2 de AI2. El repositorio cuantizado no aporta detalles adicionales sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO); esa información corresponde a la model card del modelo base allenai/OLMo-2-1124-13B-Instruct, no incluida en esta ficha.

La innovación técnica de este artefacto es la cuantización WoQ (weights-only quantization) mediante Intel AutoRound v0.16.1, que aplica el algoritmo SignRound con optimización de iteraciones SignSGD. Se calibró con 64 muestras, 200 iteraciones, seqlen 256 y batch size 2 sobre CPU en bfloat16. La telemetría de reconstrucción por bloque reporta 40 bloques, con un factor de mejora medio de 1,42× y mediano de 1,35×; el peor bloque (índice 39) alcanza una mejora de 1,29×. Los valores de pérdida inicial y final se registran como 0,00000 en el resumen, lo que sugiere que la telemetría no capturó valores significativos o que se reportan truncados.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat nativa (instruct/chat).
- Razonamiento y respuesta a instrucciones en inglés.
- Generación de código y matemáticas (capacidades heredadas del modelo base OLMo 2 Instruct; no se detallan métricas en este repo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta de idioma.
- Capacidades especiales (thinking mode, visión, audio): no disponibles en la información proporcionada.
- Inferencia optimizada en CPU Intel, iGPU Arc y NPU AI Boost (Core Ultra) vía intel-extension-for-pytorch y OpenVINO.

## Casos de uso

- Asistente conversacional en estaciones de trabajo Intel sin GPU dedicada: el modelo puede ejecutarse en CPU con intel-extension-for-pytorch, gestionando diálogos multi-turno mediante su plantilla de chat, lo que lo hace adecuado para entornos corporativos con hardware Intel estándar.
- Despliegue en portátiles con Intel Core Ultra: al soportar NPU AI Boost vía OpenVINO, permite inferencia local de un modelo de 13B en dispositivos ligeros, útil para asistentes offline con requisitos de privacidad.
- Prototipado y evaluación de modelos abiertos: al estar bajo Apache 2.0 y derivar de OLMo 2 (familia totalmente abierta), sirve para experimentar con cuantización INT8 y comparar calidad frente al modelo en bfloat16.
- Generación de código en pipelines de desarrollo: integrable vía transformers en herramientas de autocompletado o revisión de código en inglés, aunque sin datos de benchmark que garanticen su rendimiento en HumanEval.
- Educación e investigación en cuantización: la receta de replicación documentada (auto-round-pipeline, parámetros exactos) permite reproducir el proceso y estudiar el impacto de group size 64 y esquema asimétrico.
- Servicio de generación de texto en entornos con restricciones de VRAM: al ser INT8, reduce el espacio de pesos frente a bfloat16, facilitando el despliegue en máquinas con memoria limitada.
- Chatbot de soporte interno en inglés: adecuado para bases de conocimiento y FAQ en inglés, con la advertencia de que no se han publicado métricas de calidad de la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye telemetría de reconstrucción por bloque de AutoRound (factor de mejora medio 1,42×, mediano 1,35×, peor bloque 1,29×), que no equivale a métricas de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repo pesa 17,4 GB en INT8; en inferencia se requiere aproximadamente esa cifra más overhead de activaciones y KV cache (no disponible con precisión).
- GPU recomendadas: el artefacto está orientado a CPU Intel, iGPU Arc y NPU AI Boost; para GPU NVIDIA/AMD no se documenta soporte específico en esta variante.
- Cabe en GPU consumer: sí, en teoría, en tarjetas con 24 GB o más (p. ej. RTX 4090) si se usa el backend transformers estándar, aunque la cuantización está pensada para hardware Intel.
- Opciones de despliegue: transformers (device_map="auto"), intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU AI Boost). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (OLMo-2-13B-Instruct INT8 AutoRound) | 4.448.179.200 (según safetensors) | No disponible | INT8 gs64 asimétrica | Apache 2.0 | Hugging Face, 0 descargas |
| allenai/OLMo-2-1124-13B-Instruct (base) | 13B (nominal) | No disponible | bfloat16 | Apache 2.0 | Hugging Face (oficial AI2) |
| Otras cuantizaciones INT8 de OLMo 2 | No disponible | No disponible | INT8 (varias) | Apache 2.0 | No disponible en la búsqueda |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza calidad en otros idiomas.
- La telemetría de pérdida reporta valores 0,00000, lo que impide verificar la calidad real de la reconstrucción tras la cuantización.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada; el rendimiento frente al modelo base es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada; dependen del dataset de entrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos subyacentes.
- La cuantización está optimizada para hardware Intel; el rendimiento en otras plataformas puede degradarse.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.
- El número de parámetros del safetensors (4.448.179.200) no coincide con el nominal de 13B del modelo base; conviene verificar la integridad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-13B-Instruct-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-13B-Instruct
- Intel AutoRound (GitHub): https://github.com/intel/auto-round
- Auto-round-pipeline: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
