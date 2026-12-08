# mobilint/Qwen2.5-3B-Instruct-regulus-rb-usb

## Resumen

Este repositorio contiene una versión compilada y optimizada de Qwen2.5-3B-Instruct para su despliegue sobre la NPU de Mobilint, publicada por la empresa surcoreana Mobilint bajo el identificador `mobilint/Qwen2.5-3B-Instruct-regulus-rb-usb`. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo instructivo de Qwen (Alibaba) al stack de aceleración propietario de Mobilint, empaquetada para ejecutarse exclusivamente dentro de ese entorno hardware-software.

El modelo base, Qwen2.5-3B-Instruct, es un transformer decoder-only de aproximadamente 3.000 millones de parámetros con una ventana de contexto de 32.768 tokens, entrenado para seguir instrucciones y mantener conversaciones multi-turno. La versión de Mobilint conserva la semántica del modelo original pero cambia el formato de pesos y el runtime: requiere la librería `mobilint` (etiquetada como `mobilint-qwen2` y con `custom_code`), por lo que no es cargable con transformers estándar ni con llama.cpp.

La relevancia de esta ficha es acotada: es un artefacto de despliegue para hardware específico, con 42 descargas y sin métricas publicadas. Resulta útil para quien ya opera una NPU Regulus de Mobilint y quiere ejecutar un modelo conversacional de 3B en local; para el resto de usuarios, la referencia práctica es el modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), compilado para NPU Mobilint; pesos en formato propietario del stack `mobilint` |
| Parametros totales | 311.164.928 (según safetensors del repo); el modelo base Qwen2.5-3B-Instruct declara ~3.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible; el repo se marca como `base_model:quantized` y ocupa 6,0 GB, pero no se detalla el esquema (INT8/INT4/etc.) |
| Idiomas soportados | en (inglés) según la model card; el base Qwen2.5 es multilingüe |
| Licencia | `other` / `qwen-research` (enlace a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors con `custom_code` y librería `mobilint`; no compatible con GGUF ni con transformers estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B-Instruct: un transformer decoder-only con atención causal estándar, RoPE, normalización RMSNorm y capas MLP con activación SwiGLU, entrenado por Alibaba Qwen sobre un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante instrucción y preferencias (SFT y optimización de preferencias). La model card de este repositorio no aporta detalles sobre el dataset ni sobre el proceso de alineamiento, y no se han publicado cifras de tokens de entrenamiento en la información disponible.

La contribución de Mobilint no es de entrenamiento sino de compilación: el modelo se convierte al formato y grafo que consume su stack de aceleración (librería `mobilint`, variante `mobilint-qwen2`), con kernels optimizados para su NPU y un empaquetado orientado a despliegue en dispositivo. No se documentan innovaciones de decodificación (especulativa, atención lineal, etc.) ni cambios arquitectónicos respecto al original; la diferencia es de backend de ejecución, no de cómputo matemático.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredadas de Qwen2.5-3B-Instruct.
- Razonamiento básico de varios pasos y resolución de problemas matemáticos sencillos, limitado por el tamaño de 3B.
- Generación y explicación de código en lenguajes habituales (Python, JavaScript, etc.), con calidad propia de un modelo de 3B.
- Soporte de conversaciones multi-turno con rol de sistema, usuario y asistente.
- Capacidad multilingüe heredada del base (Qwen2.5 cubre decenas de idiomas), aunque la model card de este repo solo declara inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo con NPU Mobilint: el modelo se ejecuta localmente sobre hardware Regulus, sin depender de la nube, adecuado para entornos con requisitos de privacidad o conectividad intermitente.
- Clasificación y resumen de textos en inglés: con 3B de parámetros y contexto amplio heredado del base, puede resumir documentos y extraer campos estructurados en lotes.
- Generación de código asistida en el IDE: autocompletado y explicación de fragmentos en un modelo pequeño que cabe en un acelerador de baja potencia.
- Chatbot de soporte interno para documentación técnica: respuestas multi-turno sobre manuales y FAQs, con despliegue en la propia infraestructura del cliente.
- Prototipado rápido de aplicaciones de IA generativa sobre el stack Mobilint: permite validar pipelines conversacionales antes de escalar a modelos mayores del mismo fabricante.
- Traducción y reformulación de textos: útil para normalizar contenido en inglés dentro de flujos editoriales o de atención al cliente.
- Filtrado y moderación de contenido: clasificación de mensajes y generación de respuestas controladas en un modelo pequeño y de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de Mobilint no incluye MMLU, HumanEval, GSM8K ni métricas de latencia o throughput para este artefacto. Cualquier cifra de rendimiento del modelo base Qwen2.5-3B-Instruct debe consultarse en la model card original de Qwen, no en este repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint (plataforma Regulus), con el stack de aceleración propietario; no está pensado para GPU convencional.
- VRAM estimada: no disponible; el repo ocupa 6,0 GB en disco, lo que da una cota superior del espacio de pesos empaquetados.
- GPU recomendadas: no aplica; el artefacto requiere la NPU y la librería `mobilint`, no CUDA.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no, salvo que se use el modelo base Qwen2.5-3B-Instruct en su lugar.
- Opciones de despliegue: exclusivamente el runtime de Mobilint; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| mobilint/Qwen2.5-3B-Instruct-regulus-rb-usb | 311.164.928 en safetensors (base ~3B) | no disponible (base: 32.768) | qwen-research | safetensors + custom_code, solo NPU Mobilint |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32.768 | qwen-research | safetensors, transformers, GGUF vía conversión |
| Meta Llama 3.2 3B Instruct | ~3B | 128.000 | Llama 3.2 Community License | safetensors, GGUF, vLLM, llama.cpp |
| Microsoft Phi-3.5-mini-instruct | ~3,8B | 128.000 | MIT | safetensors, GGUF, ONNX |

La comparación relevante es de disponibilidad: frente a los modelos originales, este artefacto sacrifica portabilidad (solo funciona en hardware Mobilint) a cambio de ejecución optimizada en NPU. En parámetros y contexto hereda las características de Qwen2.5-3B-Instruct; en licencia, mantiene la restrictiva `qwen-research` del base.

## Limitaciones y advertencias

- Dependencia total del hardware y software de Mobilint: sin la NPU Regulus y la librería `mobilint`, el modelo no se puede cargar.
- El modelo base Qwen2.5-3B-Instruct tiene un tamaño limitado y presenta alucinaciones frecuentes en tareas de conocimiento factual y razonamiento complejo.
- La model card solo declara inglés; el rendimiento en castellano no está verificado para este artefacto.
- Licencia `qwen-research`: restringe el uso comercial; es necesario revisar los términos del enlace de licencia de Qwen antes de desplegar en producción.
- Sin benchmarks publicados ni métricas de latencia: no hay evidencia de rendimiento específica para esta compilación.
- El número de parámetros en safetensors (311 M) no coincide con el tamaño nominal del base (~3B), lo que sugiere un empaquetado o cuantización parcial no documentada; conviene validar la integridad del artefacto antes de usarlo.
- Repositorio con 42 descargas y 0 likes: comunidad y soporte muy limitados, con riesgo de falta de mantenimiento.
- No se documentan salvaguardas adicionales de seguridad más allá de las del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen2.5-3B-Instruct-regulus-rb-usb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
- Organización Mobilint en Hugging Face: https://huggingface.co/mobilint
