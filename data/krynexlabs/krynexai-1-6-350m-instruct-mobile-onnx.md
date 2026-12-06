# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile-ONNX

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile-ONNX es un modelo de lenguaje de aproximadamente 350 millones de parámetros, distribuido por KrynexLabs en formato ONNX y orientado a despliegue en dispositivos móviles. El nombre sugiere una variante "Instruct" (ajustada para seguir instrucciones) y una versión "1.6" del linaje KrynexAI, empaquetada específicamente para inferencia en entornos con recursos limitados mediante el runtime ONNX.

La información pública disponible en el repositorio de Hugging Face es muy escasa: no se declaran licencia, idiomas soportados, pipeline ni resultados de evaluación. El repositorio ocupa 3,9 GB, un tamaño desproporcionado para un modelo de 350M de parámetros en precisión completa (que rondaría 1,4 GB en FP16 y 0,7 GB en FP32), lo que apunta a que el repositorio incluye múltiples variantes de cuantización o artefactos auxiliares además de los pesos principales.

Por su tamaño y su formato, el modelo se posiciona en el segmento de modelos pequeños para inferencia local en móvil y edge computing, donde priman la latencia baja, el consumo reducido de memoria y la privacidad (ejecución on-device). No obstante, la ausencia de documentación técnica, benchmarks y licencia explícita limita seriamente su evaluación rigurosa y su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | ~350M (según el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el formato ONNX sugiere posibles variantes INT8/FP16, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá de lo que sugiere su nombre. Por convención en modelos "Instruct" de este tamaño, cabría esperar un transformer decoder-only con ajuste supervisado de instrucciones, pero no hay confirmación en la información disponible sobre el número de capas, dimensión oculta, mecanismo de atención ni tokenizador empleado.

Tampoco se dispone de datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código o multilingüismo), ni sobre si se aplicaron técnicas de alineación como RLHF, DPO o ajuste supervisado. La única señal técnica concreta es el formato de exportación ONNX, que indica compatibilidad con runtimes como ONNX Runtime, ONNX Runtime Mobile o ejecución vía WebAssembly/WebGPU, pero no aporta información sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto autoregresiva (presumible, dado el sufijo "Instruct").
- Seguimiento de instrucciones conversacionales (presumible, sin documentación que lo confirme).
- Despliegue on-device mediante runtime ONNX (capacidad implícita en el formato).
- Razonamiento complejo, matemáticas avanzadas, generación de código: no confirmado; en modelos de 350M estas capacidades suelen ser limitadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Autocompletado de texto en aplicaciones móviles: un modelo de 350M en ONNX puede ejecutarse localmente para sugerencias de escritura sin enviar datos a la nube, reduciendo latencia y preservando la privacidad del usuario.
- Asistentes conversacionales offline en dispositivos: integrable en apps Android/iOS mediante ONNX Runtime Mobile para respuestas básicas de FAQ o guiado de usuario sin conexión.
- Clasificación y etiquetado de texto en el borde: uso del modelo como base para tareas de moderación ligera o categorización de mensajes en el propio dispositivo.
- Prototipado rápido de pipelines NLP: al estar en ONNX, se puede integrar en flujos existentes de ONNX Runtime para validar ideas antes de escalar a modelos mayores.
- Generación de respuestas cortas en sistemas embebidos: adecuado para dispositivos con memoria limitada donde un modelo mayor no cabría, siempre que se valide su calidad previamente.
- Filtrado o preprocesado previo en arquitecturas en cascada: usar el modelo pequeño para descartar o resumir entradas antes de invocar un modelo mayor en servidor, reduciendo coste de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,7 GB en FP32 y ~0,35 GB en FP16/INT8 para los pesos; el repositorio de 3,9 GB sugiere que se incluyen varias variantes, por lo que el consumo real dependerá del artefacto elegido.
- GPU recomendadas: no requiere GPU dedicada; pensado para CPU móvil, GPU integrada o aceleradores edge (NPU de smartphones, Apple Neural Engine vía Core ML si se convierte).
- ¿Cabe en GPU de consumo? Sí, holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque su target real es móvil/edge.
- Opciones de despliegue: ONNX Runtime (CPU, Mobile, Web), posible conversión a Core ML o TFLite; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (estos requieren formatos GGUF/safetensors, no disponibles aquí).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile-ONNX | ~350M | no disponible | ONNX | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,49B | 32K | safetensors, GGUF | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | 8K | safetensors, GGUF | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1,1B | 2K | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se ofrece como referencia de categoría (modelos pequeños para edge); no se dispone de datos de rendimiento del modelo KrynexAI para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre entrenamiento, datos, sesgos ni evaluación, lo que impide validar su calidad de forma objetiva.
- Licencia no declarada: no se puede confirmar el uso comercial; en producción esto es un bloqueo legal potencial.
- Riesgo elevado de alucinación y baja fiabilidad en razonamiento: esperable en modelos de ~350M, agravado por la falta de benchmarks.
- Idiomas soportados desconocidos: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto desconocido: imposible planificar casos de uso que requieran ventanas largas.
- Formato ONNX exclusivo: no es directamente compatible con ecosistemas populares (llama.cpp, vLLM, Ollama), lo que limita las opciones de despliegue y cuantización.
- Repositorio de 3,9 GB para un modelo de 350M: conviene inspeccionar qué artefactos contiene antes de descargarlo, ya que puede incluir binarios redundantes o de gran tamaño.
- Modelo con 0 descargas y 1 like: sin comunidad ni validación externa, lo que aumenta el riesgo de comportamiento no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile-ONNX
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
