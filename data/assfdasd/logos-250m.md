# assFDASD/logos-250m

## Resumen

Logos 250M es un modelo de lenguaje de aproximadamente 250 millones de parámetros con arquitectura Llama, entrenado desde inicialización aleatoria (from scratch) por el usuario assFDASD. No se trata de un fine-tuning ni de una destilación de un modelo mayor, sino de un entrenamiento propio con un tokenizador BPE a nivel de byte de 16.384 tokens y una ventana de contexto de 2.048 tokens. El modelo se publica en formato safetensors y GGUF y está etiquetado como conversacional e inglés.

La relevancia de este tipo de publicaciones es doble: por un lado, sirve como referencia reproducible de entrenamiento de un transformer pequeño desde cero; por otro, su tamaño reducido (250M parámetros, repo de 2,5 GB) permite experimentar con inferencia en hardware modesto. Sin embargo, la información publicada es mínima: la model card apenas ocupa una línea y no hay datos de entrenamiento, benchmarks ni detalles de licencia.

Por su escala y contexto, Logos 250M debe considerarse un modelo experimental o de investigación más que un modelo listo para producción. Cualquier evaluación de calidad, sesgos o capacidades reales queda pendiente de validación empírica por parte de quien lo despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parametros totales | 250.385.408 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF disponible; niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con el diseño Llama, entrenado desde inicialización aleatoria. El tokenizador es un BPE a nivel de byte con un vocabulario de 16.384 tokens, personalizado por el autor, y la ventana de contexto es de 2.048 tokens. El modelo está etiquetado como conversacional, lo que sugiere un ajuste orientado a diálogo, aunque la model card no detalla si hubo fases de instrucción, RLHF o DPO.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la mezcla de datos ni las técnicas de optimización empleadas. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o variantes híbridas. Todo lo relativo al proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés con arquitectura Llama.
- Formato conversacional declarado por el autor, apto para diálogos de varios turnos dentro de la ventana de 2.048 tokens.
- Tokenizador BPE a nivel de byte de 16.384 tokens, que cubre cualquier secuencia de bytes y evita tokens fuera de vocabulario.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la metadata.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación educativa con transformers pequeños: sirve para estudiar el comportamiento de un modelo de 250M parámetros entrenado desde cero, comparar curvas de pérdida o analizar el efecto del tokenizador byte-level en la tokenización de texto real.
- Prototipado rápido de chatbots en inglés: por su tamaño, puede desplegarse en una sola GPU consumer para validar flujos conversacionales antes de migrar a un modelo mayor.
- Generación de texto de bajo coste en local: tareas de completado, resúmenes cortos o reformulación de frases dentro de los 2.048 tokens de contexto, sin dependencia de APIs externas.
- Investigación sobre tokenizadores: el vocabulario personalizado de 16.384 tokens permite analizar cómo afecta el tamaño del vocabulario a la eficiencia y a la calidad en modelos pequeños.
- Pruebas de pipelines de despliegue: al ofrecer safetensors y GGUF, es útil para validar integraciones con llama.cpp, Ollama o vLLM en entornos de CI antes de pasar a modelos de producción.
- Base para fine-tuning ligero: al ser un modelo pequeño, se puede adaptar con LoRA a dominios concretos (soporte técnico, FAQ) en hardware de gama media, siempre que se valide previamente su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 0,5 GB para los pesos (250M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 1-2 GB según batch y longitud de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 0,25-0,5 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 0,15-0,3 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja e incluso en CPU para inferencia con llama.cpp.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: llama.cpp y Ollama por la disponibilidad de GGUF; vLLM y TGI para safetensors si se confirma compatibilidad con la arquitectura; transformers como opción de referencia.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 250M parámetros se espera una latencia muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Logos 250M | 250M | 2.048 | No disponible | Hugging Face (safetensors, GGUF) |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32.768 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Hugging Face |

La comparativa se basa en datos públicos de esos modelos; para Logos 250M no hay benchmarks que permitan comparar rendimiento real. Frente a SmolLM2-135M y Qwen2.5-0.5B, Logos 250M ofrece un contexto mucho menor y carece de licencia declarada, lo que limita su adopción frente a alternativas con licencias permisivas y documentación completa.

## Limitaciones y advertencias

- La model card es prácticamente inexistente: no hay información sobre datos de entrenamiento, por lo que no se pueden evaluar sesgos ni calidad.
- Riesgo elevado de alucinación y de respuestas incoherentes por el tamaño reducido y la falta de benchmarks publicados.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de documento largo o conversaciones extensas.
- Solo inglés declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin validación por parte de la comunidad.
- No hay evidencia de tool calling, agentes ni modo de razonamiento; no debe asumirse su disponibilidad en producción.
- El identificador del autor y el nombre del modelo no proceden de una organización reconocida; conviene auditar los pesos antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assFDASD/logos-250m
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
