# benANONYMOUS/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, según se desprende de la nomenclatura y de las etiquetas del repositorio. La variante aquí documentada es una cuantización GGUF publicada por el usuario benANONYMOUS bajo el nombre "I Can't Even" Edition, que parte de los pesos FP16 del modelo original y aplica una cuantización dinámica Q3_K_XL mediante el pipeline de Unsloth, conservando precisión Q5 en capas críticas de atención y proyección.

El modelo está orientado a razonamiento, generación de código y flujos agénticos, con soporte declarado para tool calling y para las etiquetas think de razonamiento. La versión publicada incorpora además una eliminación declarada del 99 % de los mecanismos de rechazo (abliteration), lo que la convierte en una variante "uncensored" pensada para escritura creativa sin restricciones y para agentes sin bloqueos moralizantes.

Es relevante ahora porque comprime un modelo de 35B en un único archivo GGUF pensado para caber en GPUs de 16 GB de VRAM, manteniendo supuestamente la inteligencia de la clase 27B. Conviene advertir, no obstante, que los metadatos del repositorio son internamente inconsistentes: el campo de parámetros reales en safetensors indica 446.571.248 (unos 0,45B), lo que no concuerda con la denominación 35B-A3B de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 35B según la model card; 446.571.248 según metadatos safetensors del repo (dato inconsistente, no disponible con certeza) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de llama.cpp; contexto nativo no confirmado) |
| Tipos de cuantizacion | Q3_K_XL (Q3 base con capas críticas en Q5), GGUF |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (único archivo publicado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la denominación Qwen4-35B-A3B, que implica un diseño Mixture of Experts con 35B parámetros totales y 3B activos por token. La model card menciona que el modelo base es Qwen4-35B-A3B-MTP, sin especificar el significado de MTP ni la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacable de esta publicación no está en el entrenamiento sino en la cuantización: se emplea el pipeline dinámico de Unsloth para generar un Q3_K_XL que combina compresión de 3 bits en los pesos feed-forward con precisión Q5 en tensores sensibles (atención, embeddings de tokens y proyecciones), con el objetivo declarado de preservar la consistencia lógica y el formato estructurado del modelo FP16 original. Adicionalmente, se ha aplicado abliteration sobre los vectores de rechazo, reduciéndolos según el autor en aproximadamente un 99 %.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de etiquetas think para modos de pensamiento.
- Generación de código y uso como agente de programación (la model card lo posiciona explícitamente como coding agent).
- Tool calling y function calling, reforzado por la retención de precisión Q5 en capas de formato estructurado.
- Flujos agénticos sin restricciones de rechazo, orientados a automatización multi-paso.
- Capacidades multilingües limitadas a inglés, chino y japonés.
- Escritura creativa sin filtros moralizantes, gracias a la abliteration aplicada.
- Ejecución local en llama.cpp, LM Studio, KoboldCpp, Ollama y Open WebUI.

## Casos de uso

- Agente de código en local: el modelo puede integrarse en un IDE o en un pipeline de CI/CD para generar, revisar y refactorizar código, aprovechando su orientación a coding y su soporte de tool calling sin depender de APIs externas.
- Asistente de programación para Xcode: la etiqueta Xcode sugiere uso en entornos de desarrollo Apple; puede desplegarse en LM Studio y conectarse a herramientas de edición para autocompletado y explicación de código.
- Automatización agéntica multi-paso: con 3B parámetros activos por token, el coste de inferencia por paso es bajo, lo que lo hace adecuado para bucles de razonamiento y llamadas encadenadas a herramientas.
- Escritura creativa sin restricciones: la eliminación de guardrails permite generar narrativa, guiones o contenido de ficción sin rechazos por temática sensible, un caso de uso declarado por el autor.
- Razonamiento sobre documentos en inglés, chino o japonés: útil para tareas de análisis y resumen en esos tres idiomas, aunque no cubre castellano.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: al caber en GPUs de consumo con margen para KV cache, permite prototipar agentes localmente sin infraestructura cloud.
- Experimentación en investigación sobre alineación y abliteration: sirve como caso de estudio de cómo la eliminación de vectores de rechazo afecta al comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el archivo Q3_K_XL cabe en GPUs de 16 GB con margen para KV cache; el repositorio ocupa 2,2 GB, aunque el tamaño real del GGUF no se detalla.
- GPU recomendadas: tarjetas de 16 GB o más (RTX 4080, RTX 4090, A100, H100 para mayor throughput); no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, según el autor, en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp, Ollama y Open WebUI.
- Latencia y throughput: no disponibles. El comando de ejemplo usa contexto de 32.768 tokens, temperatura 0,6 y top-p 0,95.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones verificables de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, la propia model card sitúa al modelo en la clase de inteligencia de un 27B y lo compara implícitamente con su versión FP16 de origen, de la que afirma preservar el razonamiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta variante GGUF) | 35B totales / 3B activos (según card) | 32.768 (ejemplo) | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (FP16 base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors en HF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Inconsistencia de metadatos: el campo de parámetros safetensors del repo (446.571.248) contradice la denominación 35B de la model card; conviene verificar el tamaño real del GGUF antes de desplegar.
- La abliteration elimina aproximadamente el 99 % de los rechazos, lo que implica riesgo de generar contenido dañino, sesgado o inapropiado sin salvaguardas; no es apto para producción orientada al usuario final sin filtros externos.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Idiomas limitados a inglés, chino y japonés; no hay soporte declarado de castellano.
- La cuantización a 3 bits, aunque preserve capas críticas en Q5, puede degradar el razonamiento multi-paso y el seguimiento de instrucciones complejas frente al FP16 original.
- Licencia Apache 2.0 permite uso comercial, pero la variante abliterated puede incumplir políticas de plataformas o requisitos regulatorios según el contexto de despliegue.
- Repositorio sin descargas ni likes y creado recientemente: no hay validación comunitaria de la calidad de la cuantización.
- El contexto de 32.768 tokens aparece solo como ejemplo de comando; el contexto nativo real no está confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF abliterated de orcarouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Canal de YouTube del autor: https://www.youtube.com/@frozennorthproductions
