# Dr8g0nZ/gemma-3-270m-it-ONNX

## Resumen

`Dr8g0nZ/gemma-3-270m-it-ONNX` es una conversión a formato ONNX del modelo `google/gemma-3-270m-it`, la variante más pequeña de la familia Gemma 3 de Google DeepMind, en su versión ajustada para instrucciones (instruction-tuned). El modelo original es un transformer de 270 millones de parámetros diseñado para ejecutarse en entornos con recursos muy limitados (portátiles, navegadores, dispositivos móviles o infraestructura propia modesta), y esta conversión concreta está orientada a su uso con la librería Transformers.js en JavaScript/TypeScript.

La relevancia de esta ficha radica en que ofrece una vía de despliegue en el navegador o en Node.js mediante ONNX Runtime y Transformers.js, lo que permite integrar generación de texto en aplicaciones web sin depender de servidores GPU. El modelo base se entrenó con 6 billones (6T) de tokens y tiene una ventana de contexto de 32K tokens para las variantes de 270M y 1B (frente a los 128K de las variantes mayores).

Es importante señalar que este repositorio es una conversión de terceros (autor `Dr8g0nZ`), no una publicación oficial de Google, y que en el momento de redactar esta ficha no presenta descargas ni valoraciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 270 millones (270M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (entrada y salida combinadas) para la variante 270M |
| Tipos de cuantizacion | ONNX; la model card de ejemplo usa `dtype: "fp32"`. Otras precisiones (fp16, int8, q4) no están documentadas en el repositorio |
| Idiomas soportados | Más de 140 idiomas según la model card de Gemma 3 (la ficha de HF indica "no disponibles") |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | ONNX (repo de 2.9 GB en total) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 3 de Google DeepMind, construida con la misma tecnología de investigación que los modelos Gemini. Se trata de un transformer decoder-only con atención estándar, en su variante `gemma3_text` (solo texto; aunque la familia Gemma 3 es multimodal en tamaños mayores, esta conversión concreta está etiquetada como `gemma3_text` y la model card de ejemplo no describe entrada de imagen para el tamaño 270M).

Según la model card, el modelo de 270M se entrenó con 6 billones de tokens de datos que incluyen documentos web en más de 140 idiomas, código, matemáticas e imágenes (el corpus multimodal es común a la familia). La fecha de corte del conocimiento es agosto de 2024. El entrenamiento se realizó en TPUs (TPUv4p, TPUv5p y TPUv5e). Se aplicaron filtros de CSAM, filtrado de datos sensibles y filtros de calidad y seguridad. La model card no detalla el proceso de ajuste por instrucciones (RLHF/DPO) para esta variante concreta.

La innovación relevante de esta ficha no está en la arquitectura sino en el empaquetado: la conversión a ONNX permite ejecutar el modelo con Transformers.js en navegador y Node.js, con un pipeline `text-generation` y soporte de streaming mediante `TextStreamer`.

## Capacidades

- Generación de texto conversacional en formato chat (roles system/user/assistant).
- Respuesta a preguntas, resumen y razonamiento básico, según la model card de Gemma 3.
- Generación y comprensión de código (el corpus de entrenamiento incluye código).
- Razonamiento matemático básico (el corpus incluye texto matemático).
- Soporte multilingüe en más de 140 idiomas según la model card de Gemma 3.
- Ejecución en JavaScript/TypeScript mediante Transformers.js, con streaming de tokens.
- Capacidades de visión: la familia Gemma 3 es multimodal, pero esta conversión está etiquetada como `gemma3_text`; no se documenta soporte de imagen en este repositorio.
- Tool calling / function calling: no documentado en la información disponible.
- Modo de razonamiento extendido (thinking): no documentado en la información disponible.
- Soporte de agentes multi-paso: no documentado en la información disponible.

## Casos de uso

- Asistente conversacional en navegador: integrado con Transformers.js, el modelo puede gestionar conversaciones multi-turno directamente en el cliente, sin servidor, usando el pipeline `text-generation` con el formato de mensajes system/user/assistant. Adecuado por su tamaño reducido (270M) y su formato ONNX.
- Autocompletado y generación de texto en aplicaciones web offline: al ejecutarse en el navegador con ONNX Runtime, permite funciones de escritura asistida o resumen de textos sin conexión a un backend, con un contexto de hasta 32K tokens.
- Prototipado rápido de pipelines de IA en JavaScript: sirve para validar flujos de generación de texto en Node.js antes de migrar a modelos mayores, gracias a la API de Transformers.js y al streaming con `TextStreamer`.
- Clasificación y etiquetado de texto en el borde (edge): el modelo puede generar resúmenes o respuestas cortas en dispositivos con poca memoria, útil en aplicaciones de atención al cliente o procesamiento de formularios en local.
- Educación y demos interactivas: su tamaño permite incrustarlo en tutoriales, notebooks o páginas web para demostrar conceptos de LLM sin coste de GPU.
- Generación de código asistida en editores ligeros: aunque limitado por su tamaño, puede ofrecer sugerencias de código en entornos con restricciones de recursos, aprovechando que el corpus de entrenamiento incluye código.
- Filtrado y preprocesado de datos en pipelines de CI/CD: puede generar resúmenes o transformaciones de texto en scripts de Node.js dentro de un pipeline, sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de Gemma 3 cita múltiples artículos (MMLU, GSM8K, HumanEval, etc. aparecen como referencias en los tags), pero no se incluyen cifras concretas para la variante 270M en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2.9 GB en total, lo que sugiere múltiples precisiones o artefactos ONNX. En fp32, un modelo de 270M parámetros requiere aproximadamente 1,1 GB de memoria para los pesos; en fp16, unos 540 MB; en cuantizaciones de 8 bits o 4 bits, bastante menos (no documentadas en este repositorio).
- GPU recomendadas: no se especifican. Por tamaño, el modelo puede ejecutarse en CPU y en GPUs consumer modestas (por ejemplo, RTX 3060 o superiores), aunque no hay datos oficiales en la información disponible.
- Cabe en GPU consumer: sí, por su tamaño de 270M parámetros; no se documentan modelos concretos probados.
- Opciones de despliegue: Transformers.js (ONNX Runtime) en navegador y Node.js, según la model card. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este repositorio ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Dr8g0nZ/gemma-3-270m-it-ONNX` (esta ficha) | 270M | 32K | Gemma Terms of Use | ONNX | Hugging Face (repo de terceros) |
| `google/gemma-3-270m-it` | 270M | 32K | Gemma Terms of Use | Safetensors (transformers) | Hugging Face (oficial) |
| `onnx-community/gemma-3-270m-it-ONNX` | 270M | 32K | Gemma Terms of Use | ONNX | Hugging Face (comunidad) |
| Gemma 3 1B | 1B | 32K | Gemma Terms of Use | Safetensors | Hugging Face (oficial) |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento de esta conversión concreta frente a modelos de otros autores. La diferencia principal entre esta ficha y `google/gemma-3-270m-it` es el formato (ONNX frente a safetensors) y el ecosistema de ejecución (Transformers.js frente a Transformers/PyTorch). Frente a `onnx-community/gemma-3-270m-it-ONNX`, la diferencia es el mantenedor del repositorio; no se documentan diferencias técnicas en la información disponible.

## Limitaciones y advertencias

- Es una conversión de terceros: el autor es `Dr8g0nZ`, no Google DeepMind. La calidad de la conversión ONNX no está verificada oficialmente en la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la ficha, lo que reduce la confianza sobre su mantenimiento y validación.
- Tamaño reducido (270M parámetros): la capacidad de razonamiento, matemáticas y código es limitada en comparación con modelos mayores; es esperable una tasa de alucinación mayor en tareas complejas.
- Contexto de 32K tokens (no 128K): la variante 270M tiene una ventana menor que las variantes 4B, 12B y 27B de Gemma 3.
- Licencia Gemma Terms of Use: impone restricciones y obligaciones específicas para uso comercial; es necesario revisar los términos antes de desplegar en producción.
- Idiomas: aunque la model card declara más de 140 idiomas, el rendimiento en idiomas distintos del inglés no está cuantificado en la información disponible.
- Capacidades multimodales: la familia Gemma 3 es multimodal, pero esta conversión está etiquetada como `gemma3_text`; no se debe asumir soporte de imagen.
- Tool calling, agentes y modo de razonamiento extendido no están documentados; no deben asumirse en producción sin validación previa.
- Fecha de corte del conocimiento: agosto de 2024; el modelo no conoce eventos posteriores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dr8g0nZ/gemma-3-270m-it-ONNX
- Modelo base oficial: https://huggingface.co/google/gemma-3-270m-it
- Conversión ONNX de la comunidad: https://huggingface.co/onnx-community/gemma-3-270m-it-ONNX
- Página de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Paquete NPM de Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
