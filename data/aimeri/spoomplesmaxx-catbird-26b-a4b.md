# aimeri/spoomplesmaxx-catbird-26B-A4B

## Resumen

SpoomplesMaxx Catbird 26B-A4B es un ajuste fino (fine-tune) del modelo base google/gemma-4-26B-A4B, desarrollado por el usuario aimeri y publicado en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) orientado especificamente a roleplay y escritura creativa, segun declara el autor en las etiquetas de la model card. El modelo cuenta con 25.805.936.206 parametros totales segun los pesos en safetensors, y su nombre sugiere unos 4B de parametros activos por token (A4B), aunque este dato no se confirma de forma explicita en la informacion disponible.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y esta pensado para generacion de texto conversacional en ingles. Su formato de prompt declarado es ChatML. La relevancia de esta ficha es limitada por la escasez de documentacion tecnica: la model card publicada no contiene especificaciones detalladas de entrenamiento, benchmarks ni instrucciones de uso mas alla de metadatos y una presentacion en HTML.

Es importante senalar que el modelo tiene 0 descargas y 0 likes en el momento de la consulta, fue creado y actualizado el 7 de diciembre de 2026, y no se han publicado resultados de evaluacion. Esta ficha se limita a reflejar los datos disponibles sin inferir informacion no confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), basado en google/gemma-4-26B-A4B |
| Parametros totales | 25.805.936.206 (segun safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-26B-A4B, un modelo de arquitectura Mixture of Experts de la familia Gemma 4. La nomenclatura "26B-A4B" indica aproximadamente 26 mil millones de parametros totales con unos 4 mil millones activos por token, si bien la model card no detalla la configuracion exacta de expertos ni el numero de capas. El ajuste fino realizado por aimeri esta orientado a roleplay y escritura creativa, segun las etiquetas declaradas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o similar. La model card no documenta innovaciones tecnicas adicionales ni cambios arquitectonicos respecto al modelo base. Toda la informacion de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en roleplay y escritura creativa.
- Formato de prompt ChatML, segun la etiqueta de la model card.
- Arquitectura MoE, que en teoria permite un equilibrio entre capacidad total y coste de inferencia por token.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Roleplay conversacional: el modelo esta ajustado especificamente para mantener personajes y conversaciones multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento y ficcion interactiva.
- Escritura creativa asistida: generacion de relatos, dialogos y narrativa en ingles, aprovechando el ajuste fino orientado a este dominio.
- Generacion de contenido para juegos de rol de mesa: el modelo puede interpretar personajes no jugadores y responder a las acciones del jugador en ingles.
- Prototipado de chatbots de ficcion: util para desarrolladores que quieran experimentar con un modelo afinado para estilo narrativo antes de invertir en soluciones comerciales.
- Investigacion sobre ajuste fino de modelos MoE: al ser un fine-tune de Gemma 4, sirve como caso de estudio de adaptacion de dominio sobre una arquitectura MoE.
- Generacion de dialogos para guiones o podcasts de ficcion: el enfoque en escritura creativa permite producir intercambios conversacionales con tono consistente.
- Experimentacion con prompts ChatML: util para probar formatos de conversacion estructurados en un modelo que declara ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 51,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se requiere un nodo multi-GPU.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas en el repo; el despliegue con cuantizacion requeriria convertir los safetensors manualmente.
- GPU recomendadas: para precision completa, multiples A100 80GB o H100 80GB; no cabe en una unica GPU consumer en fp16.
- Cabe en GPU consumer: no en precision completa; con cuantizacion agresiva (4 bits) podria aproximarse a los 13-15 GB, lo que permitiria su uso en RTX 4090 (24 GB) o similares, aunque no hay artefactos publicados que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados ni documentados para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aimeri/spoomplesmaxx-catbird-26B-A4B | 25,8B totales (MoE) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B (base) | ~26B totales (MoE) | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de roleplay de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos de roleplay equivalentes verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no incluye especificaciones de entrenamiento, contexto, benchmarks ni instrucciones de uso detalladas.
- Idioma limitado al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de evaluacion publicada.
- Sesgos desconocidos: al no documentarse el dataset de ajuste fino, no es posible evaluar sesgos de genero, raza u otros.
- Sin descargas ni validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta, lo que impide contrastar su calidad real.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede tener terminos adicionales que conviene revisar antes de produccion.
- No hay artefactos cuantizados publicados, lo que complica el despliegue en hardware modesto.
- El nombre del modelo y la presentacion en HTML de la model card sugieren un proyecto experimental mas que un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
