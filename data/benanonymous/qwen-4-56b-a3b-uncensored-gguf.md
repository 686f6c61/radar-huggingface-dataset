# benANONYMOUS/Qwen-4-56B-A3B-Uncensored-GGUF

## Resumen

Qwen-4-56B-A3B-Uncensored-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta la publica el usuario benANONYMOUS bajo una filosofía de "single-release": un único fichero `Q3_K_XL` que combina cuantización de 3 bits en la mayoría de pesos con precisión Q5 en capas críticas (atención, embeddings y proyecciones), con el objetivo de caber en GPUs de 16 GB de VRAM sin degradar en exceso el razonamiento multi-paso.

El modelo base cuenta con 35.896.231.808 parámetros totales y una arquitectura MoE con aproximadamente 3B de parámetros activos por token (de ahí el sufijo A3B), lo que le permite mantener una latencia de inferencia propia de un modelo mucho más pequeño. La versión publicada aquí ha sido "abliterated": se han eliminado aproximadamente el 99% de los mecanismos de rechazo y guardarraíles de alineación del modelo original, orientándolo a escritura creativa sin filtros, resolución de problemas complejos y flujos agénticos sin restricciones moralizantes.

Es relevante ahora porque ofrece, en un solo fichero de aproximadamente 54,5 GB de repositorio, un modelo de razonamiento de clase 35B con capacidades de agente y coding que puede ejecutarse en hardware de consumo, algo que normalmente requiere configuraciones multi-GPU o GPUs de datacenter. La licencia Apache 2.0 facilita su integración en productos comerciales, aunque la eliminación de guardarraíles introduce consideraciones éticas y de cumplimiento importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), arquitectura Qwen4 |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B por token (sufijo A3B) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en la documentación de uso; no se especifica el máximo nativo) |
| Tipos de cuantizacion | GGUF Q3_K_XL (base Q3 con capas críticas en Q5), generado con pipeline dinámico de Unsloth; pesos originales en FP16 |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `Qwen4-35B-A3B-Uncensored-Q3_K_XL.gguf`) |
| Tamano del repositorio | 54,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (y variantes GGUF de unsloth y orcarouter abliterated) |
| Descargas | 720 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture of Experts de la familia Qwen4, con 35,9B parámetros totales y aproximadamente 3B activos por token. Esta configuración reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño, manteniendo una capacidad de representación propia de un modelo de 35B. El modelo base fue entrenado por el equipo Qwen de Alibaba; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO aplicadas al modelo original.

La modificación principal de esta release es doble. Por un lado, la cuantización `Q3_K_XL` generada con el pipeline de Unsloth aplica 3 bits a la mayoría de pesos feed-forward pero preserva precisión Q5 en tensores de atención, embeddings de tokens y proyecciones, lo que según el autor mantiene la consistencia lógica y la eficiencia de razonamiento del modelo FP16 original. Por otro, el proceso de "abliteration" reduce en aproximadamente un 99% los vectores de rechazo y bloques de alineación, eliminando bloqueos falsos positivos y advertencias moralizantes en prompts ambiguos o complejos. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multi-paso, con énfasis en mantener coherencia lógica tras la cuantización agresiva.
- Generación de código y uso como agente de programación (el autor lo posiciona explícitamente como "coding agent").
- Soporte de tool calling y formato estructurado, preservado mediante precisión Q5 en las capas críticas.
- Flujos agénticos sin restricciones: llamadas a herramientas encadenadas y razonamiento multi-turno sin bloqueos por guardarraíles.
- Capacidades multilingües limitadas a inglés, chino y japonés.
- Escritura creativa sin filtros y respuesta directa a prompts borderline o complejos.
- Compatibilidad con endpoints y clientes tipo OpenWebUI, LM Studio, KoboldCpp y Xcode.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- Agente de programación en local: el modelo puede integrarse en flujos de edición de código y generación de parches ejecutándose en una GPU de 16 GB, gracias a su cuantización Q3_K_XL y a los ~3B parámetros activos que reducen la latencia por token.
- Asistente de razonamiento en estación de trabajo: con 32.768 tokens de contexto configurados, puede mantener conversaciones multi-turno largas y resolver problemas de lógica o matemáticas sin depender de la nube.
- Escritura creativa sin restricciones: la eliminación del 99% de los guardarraíles lo hace adecuado para ficción, guiones y contenido que los modelos alineados rechazarían por falsos positivos.
- Automatización de tareas agénticas con tool calling: pipelines que encadenan llamadas a APIs o herramientas locales, aprovechando la preservación de precisión Q5 en capas de formato estructurado.
- Despliegue en entornos con privacidad estricta: al ejecutarse en GGUF sobre llama.cpp u Ollama en hardware local, los datos no salen del equipo, útil para sectores regulados.
- Prototipado rápido con Open WebUI o LM Studio: un único fichero facilita pruebas de concepto sin gestionar múltiples variantes de cuantización.
- Investigación sobre alineación y abliteration: sirve como caso de estudio de cómo la eliminación de vectores de rechazo afecta al comportamiento en dominios sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el fichero Q3_K_XL está diseñado para caber en GPUs de 16 GB de VRAM con margen para la caché KV; el repositorio completo ocupa 54,5 GB, pero el fichero único de inferencia es sustancialmente menor.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 (40/80 GB) y H100 para despliegues de mayor throughput; el objetivo declarado es funcionar en tarjetas de 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (RTX 4080, 4090, 4060 Ti de 16 GB) con contexto moderado; en 8-12 GB requeriría reducir contexto o usar offload a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, KoboldCpp, Ollama y Open WebUI; también compatible con endpoints tipo OpenAI.
- Parámetros de muestreo sugeridos por el autor: `--temp 0.6 --top-p 0.95`, contexto de 32768.
- Latencia y throughput: no se proporcionan cifras medidas; los ~3B parámetros activos por token sugieren una velocidad de decodificación notablemente superior a la de un modelo denso de 35B, pero no hay datos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen-4-56B-A3B-Uncensored (esta ficha) | ~35,9B | ~3B | 32.768 (config.) | Apache 2.0 | GGUF Q3_K_XL | Abliterated, single-file, orientado a 16 GB VRAM |
| Qwen/Qwen4-35B-A3B (base) | ~35,9B | ~3B | no disponible | Apache 2.0 | safetensors/FP16 | Modelo original alineado, sin abliteration |
| unsloth/Qwen4-35B-A3B-GGUF | ~35,9B | ~3B | no disponible | Apache 2.0 | GGUF (múltiples quants) | Cuantizaciones estándar sin eliminar guardarraíles |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | ~35,9B | ~3B | no disponible | Apache 2.0 | GGUF | Variante abliterated previa, base de esta release |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La eliminación del ~99% de los guardarraíles implica que el modelo puede generar contenido dañino, ofensivo o legalmente problemático sin filtros; no es apto para aplicaciones de cara al público sin moderación externa.
- La cuantización a 3 bits, aun con capas críticas en Q5, puede degradar el razonamiento multi-paso y el seguimiento de instrucciones complejas frente al modelo FP16 original.
- Riesgo de alucinación inherente a los modelos de lenguaje; la eliminación de mecanismos de rechazo no reduce este riesgo y puede aumentar la confianza en respuestas incorrectas.
- Cobertura lingüística limitada a inglés, chino y japonés; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto de 32.768 tokens es un valor de configuración de ejemplo, no necesariamente el máximo nativo del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin alineación puede incumplir normativas de contenido en determinadas jurisdicciones (por ejemplo, la Ley de Servicios Digitales de la UE).
- Modelo con muy poca tracción (720 descargas, 1 like) y publicado por un autor individual; no hay garantías de mantenimiento, soporte ni validación independiente de la calidad de la cuantización.
- El nombre del repositorio ("56B") no coincide con los parámetros reales (35,9B), lo que puede generar confusión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwen-4-56B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante abliterated de referencia: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Canal del autor (YouTube): https://www.youtube.com/@frozennorthproductions
