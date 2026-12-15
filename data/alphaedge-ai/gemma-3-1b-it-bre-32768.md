# alphaedge-ai/gemma-3-1b-it-bre-32768

## Resumen

`alphaedge-ai/gemma-3-1b-bre-32768` es una version "trimmed" (poda de vocabulario) del modelo instructivo `google/gemma-3-1b-it` de Google, optimizada especificamente para el idioma breton. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Loick Bourdois y colaboradores, que consiste en reducir el vocabulario del tokenizador a los 32.768 tokens mas relevantes para un idioma concreto, eliminando el resto del vocabulario original de 262.144 tokens.

El resultado es un modelo un 26,43% mas pequeno en numero de parametros (735.644.800 frente a 999.885.952 del original) y con un footprint de memoria significativamente menor, manteniendo la misma arquitectura base Gemma 3 de 1B de parametros. El modelo esta pensado para despliegues en entornos con recursos limitados donde el breton es el idioma principal, aunque pierde capacidades multilingues al haber eliminado tokens de otros idiomas.

La relevancia actual radica en la tendencia de adaptar modelos fundacionales a idiomas de bajos recursos mediante tecnicas de compresion de vocabulario, lo que permite ejecutar modelos de calidad en hardware modesto (incluso consumer GPU) sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 735.644.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion via transformers/BitsAndBytes no confirmada) |
| Idiomas soportados | Breton (br) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con aproximadamente 1.000 millones de parametros en su version original. No se ha realizado un reentrenamiento completo: la adaptacion consiste en una reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens (una reduccion del 87,50%), lo que elimina los embeddings y las cabezas de salida asociados a los tokens descartados y reduce el total de parametros en un 26,43%.

La seleccion de tokens se realizo mediante mineria sobre 54.409 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens mas frecuentes en breton y conservando solo esos en el vocabulario final. No se dispone de informacion sobre datos de entrenamiento adicionales, proceso de RLHF/DPO ni innovaciones tecnicas especificas mas alla del propio metodo de trimming. El modelo base Gemma 3 fue entrenado por Google con datos multilingues y tecnicas de alineacion no detalladas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en breton (el modelo es instructivo, derivado de `gemma-3-1b-it`).
- Razonamiento basico y respuesta a instrucciones en breton.
- Capacidad multilingue muy limitada: al haber eliminado tokens de otros idiomas, el rendimiento fuera del breton puede degradarse significativamente.
- Soporte de chat mediante plantilla de conversacion (`apply_chat_template`).
- No se confirma soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.

## Casos de uso

- Generacion de texto en breton para aplicaciones locales: el modelo puede producir respuestas conversacionales en breton con un footprint reducido, adecuado para despliegues en servidores modestos o dispositivos con poca VRAM.
- Educacion y preservacion linguistica: generacion de contenido divulgativo, ejercicios o material didactico en breton, aprovechando que el vocabulario esta optimizado para ese idioma.
- Chatbots de atencion al ciudadano en breton: integracion en interfaces conversacionales para administraciones o servicios publicos en Bretaña, con la ventaja de un modelo ligero que puede ejecutarse en infraestructura local.
- Prototipado rapido en entornos con recursos limitados: al reducirse el tamano a 735M de parametros, permite iterar rapidamente en experimentos de NLP en breton sin necesidad de GPU de gama alta.
- Traduccion asistida breton-castellano o breton-frances (con reservas): aunque no es un modelo de traduccion dedicado, puede asistir en tareas de generacion y reformulacion en breton.
- Investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en idiomas de bajos recursos.
- Despliegue en edge o entornos sin conexion: su tamano reducido permite ejecutarlo en dispositivos con 2-4 GB de VRAM, util para aplicaciones offline en comunidades bretonoparlantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,5-2 GB para los pesos (735M parametros x 2 bytes) mas overhead de activaciones y KV cache; en la practica, 3-4 GB de VRAM son suficientes.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,8-1 GB de pesos; en 4 bits, alrededor de 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPUs de datacenter (A100, H100) aunque estan sobredimensionadas para este modelo.
- Cabe en GPU consumer de gama baja (GTX 1650 4GB, RTX 3050) y potencialmente en CPU con suficiente RAM.
- Opciones de despliegue: transformers (confirmado por la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-bre-32768 | 735.644.800 | no disponible | Breton | Gemma Terms of Use | Hugging Face (39 descargas) |
| google/gemma-3-1b-it | 999.885.952 | no disponible | Multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed para idiomas de bajos recursos | no disponible | no disponible | Variable | Variable | Hugging Face |

El modelo trimmed ofrece un 26,43% menos de parametros que el original de Google, a costa de perder cobertura multilingue. No se dispone de datos de benchmarks comparativos que permitan evaluar diferencias de rendimiento en breton.

## Limitaciones y advertencias

- El modelo pierde capacidades multilingues: los tokens no frecuentes en breton fueron eliminados del vocabulario, por lo que el rendimiento en otros idiomas (castellano, frances, ingles) puede ser deficiente o degradado.
- Riesgo de alucinacion: como todo modelo de 1B de parametros, tiende a generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3, entrenado con datos web multilingues; no se ha realizado un analisis especifico de sesgos en breton.
- Restricciones de licencia: el uso esta gobernado por los Gemma Terms of Use, que incluyen condiciones de uso aceptable y requisitos de atribucion; es necesario revisar los terminos antes de uso comercial.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- Longitud de contexto no confirmada en la informacion disponible; el nombre del modelo sugiere 32.768 tokens, pero no se detalla explicitamente en la documentacion proporcionada.
- No se confirma soporte de tool calling, vision ni modo de razonamiento extendido, por lo que no es adecuado para pipelines de agentes complejos sin validacion previa.
- El numero de descargas (39) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bre-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
