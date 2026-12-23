# EXAiStudio/EX-AI-3.88B-Gemma3

## Resumen

EX-AI-3.88B-Gemma3 es un ajuste fino mediante LoRA del modelo google/gemma-3-4b-it, desarrollado por EXAiStudio con datos curados por NT Ai (aproximadamente 2.700 muestras). El objetivo principal es mejorar la fluidez en persa (farsi), el seguimiento de instrucciones, la conciencia cultural iraní de nivel intermedio y la reducción de alucinaciones, manteniendo las capacidades multilingües heredadas de Gemma 3.

El modelo se distribuye únicamente en formato GGUF con cuantización Q4_K_M, lo que facilita su despliegue en llama.cpp y Ollama sobre hardware de consumo, incluidas GPU de gama media y sistemas Apple Silicon. El nombre "3.88B" refleja el recuento efectivo de parámetros del modelo base, que Google comercializa como "4B".

Su relevancia radica en ofrecer una alternativa ligera y especializada para aplicaciones en persa y contextos multilingües, con una ventana de contexto de 128.000 tokens heredada del modelo base y una licencia Gemma que permite uso comercial bajo condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, GQA, RoPE) |
| Parametros totales | 3,88B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unica disponible) |
| Idiomas soportados | Multilingue; foco principal en persa (fa), ingles (en) y chino (zh); etiquetas de hasta 60+ idiomas heredados de Gemma 3 |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only con atención de consultas agrupadas (GQA) y embeddings rotatorios (RoPE). El ajuste se realizó mediante LoRA sobre un conjunto de datos propietario y curado de aproximadamente 2.700 muestras, desarrollado por NT Ai por encargo de EXAiStudio.

El entrenamiento se centró en cinco objetivos: reforzar la calidad y fluidez del persa, mejorar el seguimiento de instrucciones en tareas estructuradas, introducir conciencia cultural iraní de nivel intermedio (costumbres, expresiones y referencias culturales), reducir alucinaciones y preservar las capacidades multilingües del modelo base. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en persa, inglés y otros idiomas heredados de Gemma 3.
- Seguimiento de instrucciones estructuradas.
- Conciencia cultural iraní de nivel intermedio (costumbres, expresiones, referencias).
- Capacidades multilingües amplias, con más de 60 idiomas etiquetados en la model card.
- Reducción de alucinaciones como objetivo de entrenamiento (no garantizada en todos los casos).
- Generación de contenido y reescritura en persa.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Asistentes conversacionales en persa: el modelo puede gestionar diálogos multi-turno con contexto de hasta 128.000 tokens, adecuado para atención al cliente o soporte en farsi con historial largo.
- Generación de contenido culturalmente consciente en persa: redacción de artículos, publicaciones o material divulgativo que requiera referencias a costumbres y expresiones iraníes.
- Reescritura y corrección de textos en persa: mejora de fluidez y estilo en documentos existentes gracias al ajuste específico en farsi.
- Traducción y comunicación multilingüe: al heredar el multilingüismo de Gemma 3, puede usarse en flujos de traducción entre persa, inglés y otros idiomas, aunque con calidad variable según el par de idiomas.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M permite ejecutar el modelo en GPU de gama media o Apple Silicon, útil para prototipos y aplicaciones locales.
- Chatbots de instrucciones estructuradas: el ajuste en instruction-following lo hace adecuado para tareas de formato de salida controlado, como resúmenes o extracción de información en persa.
- Educación y divulgación en persa: generación de explicaciones y material didáctico con conciencia cultural iraní.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con cuantización Q4_K_M y 3,88B parámetros, el tamaño del repo es de 2,5 GB, lo que sugiere un requisito de VRAM en torno a 3-4 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; la model card indica compatibilidad con GPU de gama media y sistemas Apple Silicon.
- Cabe en GPU de consumo: sí, según la model card, en GPU de gama media y Apple Silicon compatibles.
- Opciones de despliegue: llama.cpp y Ollama (etiquetados explícitamente); también compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EX-AI-3.88B-Gemma3 | 3,88B | 128.000 | Gemma Terms of Use | GGUF Q4_K_M | Ajuste LoRA en persa y cultura iraní |
| google/gemma-3-4b-it | ~3,88B | 128.000 | Gemma Terms of Use | safetensors, GGUF | Modelo base sin ajuste específico en persa |
| No disponible | - | - | - | - | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Gemma 3, puede heredar sesgos del modelo base.
- Riesgo de alucinación: la reducción de alucinaciones es un objetivo de entrenamiento, pero la model card advierte explícitamente de que el modelo no está libre de alucinaciones ni garantiza respuestas correctas.
- Limitaciones de contexto o idioma: la cobertura lingüística no equivale a calidad uniforme; el rendimiento puede variar según idioma, dialecto, sistema de escritura y tarea. El foco principal es el persa; no se garantiza igual rendimiento en todos los idiomas etiquetados.
- Restricciones de licencia: licencia Gemma Terms of Use, que impone condiciones para uso comercial y redistribución; es necesario revisar los términos antes de desplegar en producción.
- Caveats para producción: solo se ofrece cuantización Q4_K_M, lo que limita la precisión frente a versiones sin cuantizar; el dataset de ajuste es pequeño (~2.700 muestras) y propietario, lo que dificulta la reproducibilidad; el modelo se creó en octubre de 2026 y se actualizó en diciembre de 2026, sin historial de versiones detallado.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-3.88B-Gemma3
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
