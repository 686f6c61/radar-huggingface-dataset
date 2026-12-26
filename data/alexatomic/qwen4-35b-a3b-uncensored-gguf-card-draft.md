# AlexAtomic/Qwen4-35B-A3B-Uncensored-GGUF-card-draft

## Resumen
Qwen4-35B-A3B Uncensored es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por AlexAtomic y cuantizada por AtomicChat para su uso con llama.cpp. La variante "Uncensored" aplica técnicas de abliteration (eliminación de direcciones de rechazo en los pesos) sobre el modelo base para reducir el comportamiento de negativa ante solicitudes, junto con calibración mediante imatrix. El modelo reporta el pipeline image-text-to-text, lo que indica capacidades multimodales de imagen y texto.

Por su nomenclatura, el modelo base es un Mixture of Experts (MoE) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, aunque estos datos provienen únicamente del nombre del repositorio y no de una especificación detallada. Está distribuido bajo licencia Apache 2.0 y orientado a ejecución local con llama.cpp. Se trata de un repositorio de escasa tracción (0 descargas, 0 likes en la fecha de la ficha), por lo que debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts, inferida por la nomenclatura A3B; no disponible en detalle |
| Parametros totales | 35B (inferidos por nomenclatura) |
| Parametros activos | ~3B (inferidos por nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; cuantizaciones concretas (Q4, Q5, Q8, etc.) no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
No hay información detallada sobre la arquitectura interna más allá de que el modelo base es Qwen/Qwen4-35B-A3B. Por la convención de nombres de la familia Qwen, se trata de un transformer con mezcla de expertos, con 35B de parámetros totales y ~3B activos por token. El pipeline declarado es image-text-to-text, lo que sugiere un componente multimodal que acepta imágenes junto con texto.

El proceso de ajuste es el de una cuantización a GGUF realizada con imatrix y una modificación de tipo abliteration para reducir el rechazo. No se informa del número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales.

## Capacidades
- Generación de texto y razonamiento conversacional, con prompt de chat estilo Qwen.
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- Conversación multi-turno con formato de chat, sin uso de etiquetas think literales en esta ficha: la model card no menciona modo razonamiento explícito; no disponible.
- Comportamiento "uncensored": se han eliminado parcialmente las direcciones de rechazo; el modelo tiende a responder a solicitudes que en la versión base activarían negativas.
- Ejecución local con llama.cpp y formato GGUF.
- Soporte de tool calling y agentes: no disponible.
- Idiomas: no disponible.

## Casos de uso
- Ejecución local de chat multimodal: el modelo puede recibir una imagen y texto en un entorno de escritorio con llama.cpp, útil para asistencia de imagen a texto sin conexión.
- Prototipado de asistentes sin filtros: adecuado para investigación sobre comportamiento de modelos, evaluación de sesgos y experimentos de seguridad con contenido que el modelo base rechazaría.
- Generación de descripciones y anotaciones de imágenes: por su soporte image-text-to-text, puede utilizarse para etiquetado automático de datasets en pipelines de visión.
- Asistencia individual offline en hardware de consumo: al ser MoE con ~3B activos y GGUF, puede desplegarse en GPU de gama alta o incluso Mac Apple Silicon con suficiente RAM unificada una vez disponibles las cuantizaciones concretas.
- Investigación en jailbreaks y robustez: útil para estudiar hasta qué punto la abliteration elimina negativas y cómo afecta a la calidad general.
- Evaluación comparativa de cuantizaciones: al existir variantes MLX, Basalt, GSQ-RCO, Unlooped y Strata, permite comparar el impacto de la cuantización en tareas multimodales.
- Aplicaciones creativas o generación de contenido sin restricciones en entornos controlados; requiere supervisión y cumplimiento legal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Con 35B totales y ~3B activos, la inferencia MoE con GGUF suele requerir mantener los pesos del modelo cargados: con cuantización de 4 bits se estiman del orden de 18-22 GB de memoria totales (estimación aproximada, no confirmada), más caché KV que depende del contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 24 GB, RTX 5090 si está disponible; placas con 24 GB o más pueden ejecutar cuantizaciones de 4 bits.
- En consumer GPU: posible en RTX 4090 24 GB con cuantizaciones Q3/Q4 y contexto moderado, según implementación de llama.cpp.
- Apple Silicon: existe variante MLX-4bit para Macs con memoria unificada; 32 GB o 64 GB recomendables según longitud de contexto.
- Opciones de despliegue: llama.cpp y Ollama (al ser GGUF); vLLM y TGI no soportan GGUF de forma nativa sin transformación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (esta ficha) | 35B totales / ~3B activos (inferido) | no disponible | no disponible | Apache 2.0 | GGUF, MLX, Basalt, Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B / ~3B (inferido) | no disponible | no disponible | Apache 2.0 | Hugging Face oficial |
| Otros 30-35B MoE abliterados (p. ej. series Qwen anteriores) | ~30-40B | 32K-128K según versión | no disponible | Apache 2.0 / MIT | GGUF en HF |

No se dispone de datos específicos para construir una comparativa numérica validada.

## Limitaciones y advertencias
- Alucinación: como cualquier modelo de tamaño medio, puede inventar datos; la abliteration no reduce este riesgo.
- La eliminación de negativas (abliteration) puede degradar calidad, coherencia y seguridad; no hay evaluación pública que cuantifique el impacto.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" traslada al operador la responsabilidad legal y de seguridad del contenido generado.
- No hay información sobre idiomas soportados; el multilingüismo es no disponible.
- Longitud de contexto y tamaño de la ventana no especificados; el despliegue en producción debe validarse empíricamente.
- Repositorio sin tracción (0 descargas, 0 likes) y cuantizador con marca comercial (AtomicChat); la procedencia debe investigarse antes de uso productivo.
- Ficha en borrador (card-draft) y con etiquetas de diferentes formatos (MLX, GSQ-RCO, Unlooped, Strata) que pueden no estar disponibles o estar incompletas.
- No hay benchmarks ni evaluaciones independientes.
- No constan restricciones adicionales, pero el uso en aplicaciones sensibles requiere auditoría de seguridad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AlexAtomic/Qwen4-35B-A3B-Uncensored-GGUF-card-draft
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- App Atomic Chat: https://atomic.chat/
- Código GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API para ejecución sin GPU: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Comunidad Discord: https://discord.gg/8wGSsvmg4V
- Cuenta X/Twitter: https://x.com/atomic_chat_hq
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
