# amd/gemma-3-4b_rai_1.9.0_m_1.0.1_npu

## Resumen

El modelo `gemma-3-4b_rai_1.9.0_m_1.0.1_npu` es una distribución del modelo Gemma 3 de 4.000 millones de parámetros, publicada por AMD en formato ONNX y optimizada específicamente para su plataforma Ryzen AI (NPU). No se trata de un modelo entrenado desde cero por AMD, sino de una conversión y empaquetado del Gemma 3 4B original de Google DeepMind, adaptado para ejecutarse sobre la unidad de procesamiento neuronal (NPU) integrada en los procesadores AMD Ryzen AI mediante el stack RAI (Ryzen AI Inference) en su versión 1.9.0.

El propósito de esta distribución es permitir la inferencia local de un modelo de lenguaje de tamaño medio en hardware de consumo con NPU dedicada, sin depender de GPU discretas ni de servicios en la nube. El sufijo `m_1.0.1_npu` hace referencia a la versión del modelo compilado para NPU, y el formato ONNX es el que utiliza el runtime de Ryzen AI.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue muy específico, con cero descargas y cero likes en el momento de la consulta, acceso restringido (gated) y documentación pública mínima. La información disponible en la model card se limita a los metadatos del repositorio; los detalles de arquitectura y entrenamiento se heredan del Gemma 3 4B original y no se detallan en esta distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 4B); empaquetado en ONNX para NPU Ryzen AI |
| Parametros totales | 4.000 millones (aproximado, segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo pesa 8,8 GB, lo que sugiere pesos en precision alta o mixta) |
| Idiomas soportados | Ingles (segun el tag `en` del repositorio) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | ONNX (tag `onnx`); compatibilidad con runtime Ryzen AI |
| Tamano del repositorio | 8,8 GB |
| Version del stack | RAI 1.9.0, modelo compilado m_1.0.1_npu |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 3 4B de Google DeepMind, un transformer decoder-only con atención multi-cabeza estándar y mecanismos propios de la familia Gemma 3 (como atención con ventana deslizante en capas alternas, según la documentación pública de Gemma 3). AMD no aporta información sobre el entrenamiento en esta model card: no se especifican tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO. Toda esa información debe consultarse en la model card oficial de Gemma 3.

La innovación técnica de esta distribución no está en el entrenamiento sino en el empaquetado: la conversión a ONNX y la compilación para la NPU de Ryzen AI mediante el stack RAI 1.9.0. Esto implica una grafo de cómputo optimizado para las unidades matriciales de la NPU, con posibles restricciones en operadores soportados y en la longitud de contexto efectiva respecto al modelo original. No se detalla en la información proporcionada qué operadores se han fusionado ni qué precisión numérica se emplea en la NPU.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Gemma 3 4B.
- Razonamiento y respuesta a instrucciones en inglés.
- Generación de código y matemáticas a nivel de un modelo de 4B (capacidad moderada, no comparable a modelos de 30B o superiores).
- Capacidades multilingües limitadas: el repositorio declara únicamente inglés, aunque el Gemma 3 original soporta más idiomas.
- No se documenta soporte de tool calling ni function calling en esta distribución.
- No se documenta modo de razonamiento extendido (thinking mode) ni visión en esta conversión, aunque Gemma 3 original es multimodal; la conversión ONNX para NPU puede haber eliminado la torre de visión.
- Ejecución local en NPU Ryzen AI, sin necesidad de GPU discreta.

## Casos de uso

- Asistentes locales en portátiles y mini-PC con Ryzen AI: el modelo se ejecuta en la NPU, liberando la CPU y la GPU integrada para otras tareas, lo que permite un asistente de texto siempre disponible sin conexión.
- Procesamiento de texto confidencial en el dispositivo: al no requerir nube, es adecuado para resumir documentos o redactar correos con datos sensibles en entornos corporativos con NPU AMD.
- Prototipado de aplicaciones de IA en el borde (edge AI): desarrolladores que quieran validar pipelines ONNX + Ryzen AI antes de escalar a otros modelos.
- Generación de texto en entornos con restricciones de conectividad: kioscos, equipos de campo o laboratorios aislados donde no se puede usar una API externa.
- Chatbot de soporte interno de baja concurrencia: para un único usuario o pocos usuarios simultáneos, con latencia aceptable en NPU.
- Evaluación comparativa de backends de inferencia: útil para medir el rendimiento de la NPU Ryzen AI frente a CPU o GPU en un modelo de 4B concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD Ryzen AI compatible con el stack RAI 1.9.0 (la información no especifica qué generaciones de Ryzen AI son compatibles; debe consultarse la documentación de AMD).
- El repositorio ocupa 8,8 GB, por lo que se necesita al menos ese espacio en disco; la memoria requerida en inferencia depende de la cuantización efectiva, que no se detalla.
- No está pensado para GPU discretas ni para ejecución en CPU convencional: el artefacto está compilado para NPU.
- Opciones de despliegue: runtime de Ryzen AI (RAI) con modelos ONNX; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/gemma-3-4b_rai_1.9.0_m_1.0.1_npu | ~4B | no disponible | ONNX (NPU Ryzen AI) | Gemma | Gated, 2 descargas |
| google/gemma-3-4b-it | ~4B | no disponible en esta ficha | safetensors | Gemma | Publico en HF |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (segun documentacion publica de Qwen) | safetensors, GGUF | Apache 2.0 | Publico en HF |
| Llama-3.2-3B-Instruct | 3B | 128.000 tokens (segun documentacion publica de Meta) | safetensors, GGUF | Llama 3.2 Community | Gated |

La comparación relevante es con el Gemma 3 4B original: esta distribución de AMD no aporta mejoras de calidad, solo un formato de despliegue para NPU. Frente a Qwen2.5-3B o Llama-3.2-3B, la diferencia principal es el ecosistema de ejecución (NPU Ryzen AI frente a GPU/CPU) y la licencia.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia Gemma en Hugging Face antes de descargar.
- Documentación mínima: la model card no detalla cuantización, contexto efectivo ni operadores soportados, lo que dificulta planificar producción.
- Solo inglés declarado: no apto para aplicaciones en castellano sin validación previa.
- Riesgo de alucinación inherente a un modelo de 4B; no debe usarse sin verificación en dominios factuales críticos.
- Posible pérdida de capacidades respecto al Gemma 3 original (visión, tool calling, multilingüismo) tras la conversión a ONNX para NPU.
- Licencia Gemma: uso comercial permitido con condiciones (atribución, restricciones de uso aceptable); revisar los términos antes de desplegar.
- Dependencia de hardware: solo funciona en plataformas Ryzen AI compatibles con RAI 1.9.0; no es portable a otros aceleradores.
- Cero tracción comunitaria (2 descargas, 0 likes): sin issues ni feedback público que permita anticipar problemas.

## Enlaces

- Hugging Face: https://huggingface.co/amd/gemma-3-4b_rai_1.9.0_m_1.0.1_npu
- Model card de Gemma 3 (modelo base): https://huggingface.co/google/gemma-3-4b-it
- Documentación de Ryzen AI (AMD): https://www.amd.com/en/developer/resources/ryzen-ai-software.html
- Licencia Gemma: https://ai.google.dev/gemma/terms
