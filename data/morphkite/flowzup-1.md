# Morphkite/Flowzup-1

## Resumen

Flowzup 1 es un modelo de lenguaje conversacional especializado en indonesio, desarrollado por Morphkite bajo la marca Flowzup. Está diseñado específicamente para atención al cliente y conversaciones naturales con usuarios indonesios, con un tono cercano y relajado pero educado, imitando el estilo de conversación de WhatsApp. Se distribuye únicamente en formato GGUF cuantizado Q4_K_M, lo que lo orienta a despliegue local mediante llama.cpp.

El modelo cuenta con aproximadamente 4.650 millones de parámetros (4,647.450.147 según los safetensors de referencia) y una ventana de contexto declarada de 131.072 tokens, lo que permite gestionar conversaciones multi-turno prolongadas y documentos extensos. Soporta indonesio como idioma principal e inglés como secundario, según los metadatos del repositorio.

Es relevante por su enfoque vertical: en lugar de competir como modelo generalista, se posiciona como un asistente de servicio al cliente empaquetado y listo para usar, con instrucciones explícitas de desactivar el modo de razonamiento (flag `--reasoning off`) para obtener respuestas directas y de baja latencia. La información pública disponible es escasa: no se detallan benchmarks, licencia ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 4.647.450.147 (~4,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según model card) |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna ni el proceso de entrenamiento. El recuento de parámetros (unos 4,65 mil millones) es coherente con la familia de modelos de tamaño 3B a 7B, pero no se confirma la familia base ni si se trata de un fine-tuning sobre un modelo preexistente o de un entrenamiento desde cero. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

El único detalle técnico explícito es la recomendación de ejecutar con el flag `--reasoning off`, lo que sugiere que el modelo incorpora un modo de razonamiento (posiblemente con etiquetas think) que el autor aconseja desactivar para uso conversacional. No se aportan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en indonesio con registro informal y educado, orientado a chat estilo WhatsApp.
- Atención al cliente y soporte de primera línea en indonesio.
- Conversaciones multi-turno con ventana de contexto amplia (131.072 tokens declarados).
- Comprensión y generación en inglés como idioma secundario.
- Modo de razonamiento integrado, desactivable mediante flag de ejecución.
- Compatibilidad con llama.cpp y endpoints compatibles (según tags del repositorio).
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Atención al cliente automatizada en indonesio: el modelo puede gestionar conversaciones multi-turno con clientes de comercio electrónico o servicios, manteniendo un tono cercano y educado gracias a su especialización y a la ventana de 131.072 tokens.
- Chatbot de WhatsApp para pymes indonesias: su estilo conversacional informal encaja con la mensajería instantánea, y el formato GGUF permite desplegarlo en servidores modestos o incluso en local.
- Soporte de primer nivel en e-commerce: resolución de preguntas frecuentes sobre pedidos, envíos y devoluciones en indonesio, derivando a agentes humanos cuando sea necesario.
- Asistente de FAQ y onboarding: respuestas directas sobre productos o servicios con el modo de razonamiento desactivado para minimizar latencia.
- Despliegue en local o edge: al pesar 3,43 GB en Q4_K_M, puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp, útil para entornos con requisitos de privacidad.
- Prototipado rápido de asistentes conversacionales: integración vía endpoints compatibles con OpenAI para pruebas de concepto en indonesio sin depender de APIs externas.
- Traducción y adaptación de tono entre indonesio e inglés en contextos de atención al cliente bilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 a 5 GB con la cuantización Q4_K_M (archivo de 3,43 GB más overhead de contexto y caché KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; en el ámbito profesional, A10G, L4 o A100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con endpoints de OpenAI; no se publican pesos en safetensors para vLLM o TGI.
- Latencia y throughput: no disponibles. La recomendación de desactivar el razonamiento sugiere que el modo activo incrementa notablemente la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Flowzup 1 | ~4,65B | 131.072 | id, en | no disponible | GGUF Q4_K_M |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | multilingüe | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B Instruct | 3,21B | 131.072 | multilingüe | Llama 3.2 Community | safetensors, GGUF |
| Gemma 2 2B IT | 2,61B | 8.192 | multilingüe | Gemma Terms | safetensors, GGUF |

Flowzup 1 ofrece un contexto comparable al de Llama 3.2 3B, pero con menor transparencia en licencia y entrenamiento. Su ventaja es la especialización en indonesio conversacional; su desventaja, la ausencia de benchmarks y de pesos sin cuantizar.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin contactar con el autor.
- Ausencia total de benchmarks: el rendimiento real frente a modelos generalistas es desconocido.
- Solo se publica una cuantización Q4_K_M, lo que limita el ajuste de precisión y el despliegue en infraestructuras que requieren safetensors (vLLM, TGI).
- Riesgo de alucinación inherente a modelos de este tamaño, agravado en dominios especializados como atención al cliente.
- Idiomas limitados a indonesio e inglés; el rendimiento en castellano no está garantizado.
- El modo de razonamiento debe desactivarse manualmente para uso conversacional; una configuración incorrecta puede degradar la latencia y la calidad de respuesta.
- No se documentan sesgos conocidos ni filtros de seguridad; conviene aplicar moderación externa en producción.
- Popularidad muy baja (181 descargas, 0 likes) y fecha de creación futura en los metadatos, lo que reduce la validación comunitaria.

## Enlaces

- [Hugging Face: Morphkite/Flowzup-1](https://huggingface.co/Morphkite/Flowzup-1)
