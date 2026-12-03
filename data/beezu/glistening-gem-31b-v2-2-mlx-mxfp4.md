# beezu/Glistening-Gem-31B-v2.2-mlx-mxfp4

## Resumen

Glistening-Gem-31B-v2.2-mlx-mxfp4 es una conversión al formato MLX (cuantización mxfp4 de 4 bits) del modelo Glistening-Gem-31B-v2.2, un merge creativo de 31B parámetros desarrollado por sophosympatheia. La conversión la firma el usuario beezu mediante mlx-lm 0.32.2, y está pensada para ejecutarse en hardware Apple Silicon a través del framework MLX. El modelo base parte de google/gemma-4-31B-it y combina cinco ingredientes mediante mergekit.

El modelo resuelve el problema de disponer de un modelo conversacional de gran tamano con sesgo hacia la creatividad y la prosa, en lugar de hacia el razonamiento analítico o el modo thinking. Es relevante para quienes trabajan en generación creativa de texto (ficción, roleplay, escritura asistida) sobre Mac con memoria unificada, ya que la cuantización mxfp4 reduce el peso a unos 16,3 GB de repositorio.

Arquitectura transformer derivada de Gemma 4 con 30.697.345.280 parámetros totales, licencia Apache 2.0, idioma declarado inglés y pipeline de text-generation. No se documentan en la información disponible la longitud de contexto ni los detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it, merge con mergekit) |
| Parametros totales | 30.697.345.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp4 (4 bits), formato MLX; el modelo base original admite otras cuantizaciones no detalladas |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantización mxfp4 de 4 bits |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Según la model card, se construye con mergekit a partir de cinco ingredientes sobre la base google/gemma-4-31B-it: TheDrummer/Artemis-31B-v1.2, una build experimental de TheDrummer (Artemis-31B-v1p, no publicada en el Hub y recuperada desquantizando BeaverAI/Artemis-31B-v1p-GGUF a bf16), zerofata/G4-MeroMero-v2-31B, zerofata/G4-LuneLight-31B y llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic. La arquitectura subyacente es la de Gemma 4, un transformer decoder-only.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los ingredientes. La innovación técnica declarada es el propio proceso de merge orientado a maximizar creatividad y coherencia, con una advertencia explícita de que el modo thinking de Gemma 4 no funciona bien con este modelo. La conversión a MLX se realizó con mlx-lm 0.32.2, que aplica cuantización mxfp4 de 4 bits.

## Capacidades

- Generación de texto conversacional y creativo: ficción, prosa, roleplay y escritura asistida, que es el objetivo declarado del merge.
- Conversaciones multi-turno con formato chat (pipeline text-generation, conversacional).
- Capacidad de merge orientada a creatividad y coherencia, con mejoras incrementales declaradas respecto a releases previos de Glistening Gem.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-step: no disponible; el autor desaconseja el modo thinking.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades especiales: el modelo base Gemma 4 incluye modo thinking, pero el autor indica que no se espera que funcione bien en este merge.

## Casos de uso

- Escritura creativa asistida: el modelo está optimizado para prosa y ficción, por lo que encaja en herramientas de generación de relatos, borradores de novela y ejercicios de estilo donde prima la creatividad sobre la precisión factual.
- Roleplay y personajes conversacionales: su orientación a coherencia creativa y conversación multi-turno lo hace adecuado para chatbots de personaje en aplicaciones de ocio.
- Generación de contenido de marketing y copy creativo: variaciones de eslóganes, textos publicitarios y narrativas de marca que requieren tono expresivo.
- Asistencia de guion y diálogos: generación de diálogos para guiones o videojuegos, aprovechando su sesgo hacia la expresividad.
- Prototipado local en Mac: al estar en formato MLX mxfp4, permite probar un modelo de 31B en Apple Silicon con memoria unificada sin GPU dedicada.
- Experimentación con merges: sirve como referencia para estudiar el efecto de merges creativos frente al modelo base Gemma 4 en tareas de escritura.
- Generación de descripciones y textos largos en inglés: para pipelines de contenido donde el idioma de salida sea inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 16,3 GB en mxfp4 de 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada más overhead de inferencia; en la práctica, un Mac con 24 GB o más es un punto de partida razonable.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4); no es un formato pensado para GPU NVIDIA.
- Cabe en consumer hardware: sí, en equipos Apple Silicon con memoria unificada suficiente (orientativamente 24 GB o más), no en GPU de consumo NVIDIA con este formato.
- Opciones de despliegue: mlx-lm (librería declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no están soportadas para este formato concreto, aunque el modelo base en bf16 podría convertirse a otros formatos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Glistening-Gem-31B-v2.2-mlx-mxfp4 | 30,7B | no disponible | MLX mxfp4 | Apache 2.0 | Merge creativo, solo inglés, orientado a Apple Silicon |
| sophosympatheia/Glistening-Gem-31B-v2.2 | 31B | no disponible | safetensors bf16 | Apache 2.0 | Modelo base del que se convierte; requiere más memoria |
| google/gemma-4-31B-it | 31B | no disponible | safetensors | Gemma (términos propios) | Modelo original instruct; admite thinking, más generalista |
| TheDrummer/Artemis-31B-v1.2 | 31B | no disponible | safetensors | no disponible | Ingrediente del merge, orientación creativa |

## Limitaciones y advertencias

- El autor advierte que el modo thinking de Gemma 4 no funciona bien en este modelo y desaconseja su uso; el merge prioriza creatividad sobre coherencia analítica.
- Pueden aparecer artefactos en la generación; el autor recomienda subir Min-P y usar samplers más conservadores para estabilizar.
- Sesgos conocidos: no documentados en la información disponible; al ser un merge creativo sin evaluación publicada, no hay análisis de sesgos.
- Riesgo de alucinación: no cuantificado, pero esperable en un modelo orientado a creatividad y sin benchmarks publicados.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 para los pesos del merge, pero conviene verificar las licencias de los ingredientes (Gemma 4 tiene términos propios) antes de uso comercial.
- Etiqueta not-for-all-audiences: el modelo puede generar contenido no apto para todo público; requiere filtrado en producción.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Formato MLX exclusivo: no es portable directamente a ecosistemas CUDA sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/beezu/Glistening-Gem-31B-v2.2-mlx-mxfp4
- Modelo base: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Modelo original Gemma 4: https://huggingface.co/google/gemma-4-31B-it
- Ingrediente Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Ingrediente Artemis-31B-v1p (GGUF): https://huggingface.co/BeaverAI/Artemis-31B-v1p-GGUF
- Ingrediente G4-MeroMero-v2-31B: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Ingrediente G4-LuneLight-31B: https://huggingface.co/zerofata/G4-LuneLight-31B
- Ingrediente Ortenzya The Creative Wordsmith: https://huggingface.co/llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic
- Paper de referencia (arxiv:2406.11617): https://arxiv.org/abs/2406.11617
