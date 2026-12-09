# banyohavlusu23/Nanbeige4.3-3B-W4A16

## Resumen

Nanbeige4.3-3B-W4A16 es una cuantización de pesos a 4 bits con activaciones en 16 bits del modelo Nanbeige4.3-3B, desarrollado originalmente por el equipo Nanbeige. Esta versión concreta la publica el usuario banyohavlusu23 mediante llm-compressor con el formato compressed-tensors, pensada para su despliegue en vLLM y SGLang. El objetivo es reducir la huella de memoria del modelo base manteniendo la calidad de generación de texto en inglés y chino.

El modelo base es un transformer de tipo decoder-only orientado a generación de texto conversacional, con aproximadamente 4.170 millones de parámetros en pesos safetensors (el nombre comercial indica 3B, pero el recuento real de parámetros del checkpoint es superior). La cuantización W4A16 mantiene las activaciones en 16 bits y cuantiza los pesos a 4 bits mediante calibración one-shot de estilo GPTQ, dejando la capa lm_head en 16 bits para preservar la calidad de la distribución de salida.

La relevancia de esta ficha radica en que permite ejecutar un modelo multilingüe en inglés y chino con un consumo de VRAM reducido, adecuado para GPUs de consumo y para servir en producción con vLLM. Al estar publicada bajo licencia Apache 2.0, es apta para uso comercial sin restricciones adicionales, aunque la información publicada por el autor de la cuantización es mínima y no incluye detalles sobre el proceso de calibración ni métricas de degradación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B); cuantización W4A16 con compressed-tensors |
| Parámetros totales | 4.169.800.704 (según safetensors del checkpoint cuantizado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W4A16 (pesos 4 bits, activaciones 16 bits), GPTQ-style one-shot, lm_head en 16 bits |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer decoder-only de la familia Nanbeige, orientado a generación de texto y conversación. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas concretas (atención lineal, decodificación especulativa u otras) más allá de la estructura estándar de transformer.

Esta versión concreta aplica una cuantización W4A16 mediante llm-compressor con el formato compressed-tensors. El proceso es una calibración one-shot de estilo GPTQ que cuantiza los pesos a 4 bits manteniendo las activaciones en 16 bits, y conserva la capa lm_head en 16 bits. El resultado se empaqueta en safetensors con código personalizado (custom_code) y requiere `--trust-remote-code` en vLLM. No se han publicado detalles sobre el conjunto de calibración, el número de muestras empleadas ni las métricas de degradación respecto al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones propias de un modelo de chat.
- Generación de código y tareas de texto estructurado (capacidad heredada del modelo base, sin métricas publicadas para esta cuantización).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Despliegue optimizado en vLLM y SGLang gracias al formato compressed-tensors.

## Casos de uso

- Atención al cliente automatizada en inglés y chino: el modelo puede gestionar conversaciones multi-turno con un consumo de VRAM reducido gracias a la cuantización W4A16, lo que permite servirlo en GPUs de consumo o en instancias pequeñas de cloud.
- Chatbot embebido en aplicaciones web: al ocupar aproximadamente 3,7 GB en disco y requerir poca VRAM en inferencia, puede desplegarse en servidores modestos con vLLM para responder consultas de usuarios en tiempo real.
- Generación de borradores de texto y resúmenes: adecuado para tareas de redacción asistida en inglés y chino donde no se requiere contexto extremadamente largo.
- Prototipado rápido de asistentes conversacionales: la licencia Apache 2.0 y el formato compatible con vLLM permiten integrar el modelo en pipelines de desarrollo sin coste de licencia.
- Servicio de inferencia de bajo coste con SGLang o vLLM: el formato compressed-tensors está optimizado para estos motores, lo que facilita el despliegue con batching continuo.
- Traducción y adaptación de contenido entre inglés y chino: el modelo cubre ambos idiomas, útil para tareas de localización de contenido técnico o comercial.
- Experimentación académica con modelos cuantizados: sirve como caso de estudio para evaluar la degradación de un modelo de ~4B tras cuantización W4A16 en tareas de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos de 4 bits con activaciones de 16 bits, el checkpoint ocupa aproximadamente 3,7 GB en disco; en inferencia se estima un consumo de VRAM en torno a 4-6 GB, dependiendo de la longitud de contexto y del tamaño de lote (estimación, no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA reciente según el autor; para servir con vLLM se recomiendan tarjetas con al menos 8 GB de VRAM, como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code`) y SGLang son los motores indicados por el autor; llama.cpp y Ollama no están confirmados para este formato compressed-tensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-W4A16 (esta ficha) | 4.169.800.704 | No disponible | Apache 2.0 | safetensors W4A16 (compressed-tensors) | Hugging Face, 0 descargas |
| Nanbeige4.3-3B (base) | ~3B (según nombre comercial) | No disponible | Apache 2.0 | safetensors FP16/BF16 | Hugging Face |
| Otros modelos de ~3-4B cuantizados a 4 bits | Variable | Variable | Variable | GGUF / GPTQ / AWQ | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de ~3-4B cuantizados a 4 bits) no puede completarse con datos concretos porque la información proporcionada no incluye métricas de rendimiento ni especificaciones del modelo base más allá de su nombre y licencia.

## Limitaciones y advertencias

- La cuantización W4A16 introduce degradación de calidad respecto al modelo base; el autor no publica métricas de evaluación que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, agravado potencialmente por la cuantización.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código personalizado del repositorio; conviene revisar el código antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantización no ofrece garantías ni soporte.
- No se especifica el conjunto de calibración ni el proceso de validación de la cuantización, por lo que la fidelidad respecto al modelo base es incierta.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/banyohavlusu23/Nanbeige4.3-3B-W4A16
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
