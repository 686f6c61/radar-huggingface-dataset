# kiel2/kiel-3-Omni

## Resumen

kiel-3-Omni es un modelo multimodal conversacional publicado por KielTech (bajo el identificador de usuario `kiel2`) que se presenta como una versión unificada en cinco fases de entrenamiento sobre Kiel-2.1-Omni, a su vez derivado del modelo base `deepseek-ai/Janus-Pro-1B`. El repositorio agrupa en un único conjunto de pesos las capacidades de voz (mediante la expansión del vocabulario con 2048 tokens de audio EnCodec), ajuste supervisado de texto, comprensión visual con codificadores SigLIP/ViT, generación nativa de imágenes con libros de códigos VQ discretos y un modo de razonamiento interno tipo Chain-of-Thought.

El modelo se distribuye en formato safetensors para la librería `transformers`, con licencia MIT y soporte declarado únicamente para inglés. Su relevancia radica en que propone un único backbone multimodal que cubre texto, visión, voz y generación de imágenes, con adaptadores LoRA/QLoRA fusionados sin pérdida en los pesos principales para eliminar sobrecoste en inferencia. El tamaño del repositorio es de 16,8 GB y el recuento de parámetros aparece sin verificar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal causal (MultiModalityCausalLM de Janus), con codificadores visuales SigLIP/ViT, libros de codigos VQ para generacion de imagen y tokens de audio EnCodec |
| Parametros totales | No disponible (recuento sin verificar; el modelo base Janus-Pro-1B indica 1B en su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona entrenamiento con QLoRA/PEFT, no cuantizaciones de inferencia publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/Janus-Pro-1B`, un backbone multimodal que desacopla la comprensión visual (codificadores SigLIP/ViT que proyectan la imagen al espacio de embeddings del transformer) y la generación de imágenes (muestreo autorregresivo de tokens visuales discretos mediante libros de códigos VQ y Classifier-Free Guidance). Sobre esa base, KielTech aplica un pipeline escalonado de cinco fases: expansión del vocabulario con 2048 tokens de audio EnCodec en el rango de índices 102400 a 104448 y entrenamiento de adaptadores de voz; SFT de texto sobre `ultrachat_200k`; conexión de codificadores visuales para VQA; activación de los libros de códigos VQ para generación de imagen; y una fase final de razonamiento interno con etiquetas think y enrutamiento multimodal unificado.

Los adaptadores se entrenan con QLoRA/PEFT de forma independiente por modalidad y se fusionan de manera sin pérdida en los pesos principales, de modo que la inferencia no requiere cargar adaptadores adicionales. La model card no detalla el número total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente se cita `ultrachat_200k` para la fase de SFT textual. Tampoco se documenta la longitud de contexto soportada.

## Capacidades

- Generación de texto conversacional multi-turno con alineación de instrucciones mediante SFT.
- Comprensión visual: ingestión de imágenes, análisis de gráficas, parsing de documentos y respuesta a preguntas visuales (VQA).
- Generación nativa de imágenes a partir de texto mediante muestreo autorregresivo de tokens visuales con CFG.
- Procesamiento de voz a nivel de tokens: el vocabulario incluye 2048 tokens de audio EnCodec integrados en los embeddings nativos.
- Razonamiento interno con etiquetas think (modo Chain-of-Thought) y enrutamiento entre dominios (texto, voz, visión, generación de imagen).
- Identidad de asistente alineada como asistente de KielTech.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el modo CoT, sin detalles de orquestación de herramientas.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar diálogos multi-turno combinando texto e imagen de entrada, útil en interfaces donde el usuario adjunta capturas o documentos y espera respuestas contextualizadas.
- Análisis de gráficas y documentos: la conexión de codificadores SigLIP/ViT permite extraer información de gráficos e informes, adecuado para herramientas internas de extracción de datos visuales.
- Generación de activos visuales: la fase de generación de imagen con libros de códigos VQ y CFG permite sintetizar ilustraciones o prototipos a partir de descripciones textuales dentro del mismo modelo.
- Prototipado de asistentes por voz: los tokens EnCodec integrados en el vocabulario habilitan experimentos de conversión voz-texto dentro del mismo backbone, útil para validar pipelines de voz sin modelos separados.
- Razonamiento asistido con traza interna: el modo CoT con etiquetas think permite obtener cadenas de razonamiento antes de la respuesta final, aplicable a tareas de resolución de problemas donde se quiere auditar el proceso.
- Investigación en modelos multimodales unificados: al ser un modelo pequeño (base de 1B) con licencia MIT, es adecuado como banco de pruebas para estudiar fusión de adaptadores por modalidad y expansión de vocabulario con tokens de audio.
- Despliegue en entornos con recursos limitados: el tamaño reducido del backbone y la fusión sin pérdida de adaptadores facilitan la inferencia en una sola GPU consumer, útil para demos y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 16,8 GB en safetensors y la model card carga el modelo en `float16` sobre CUDA, por lo que se requiere una GPU con al menos ~16 GB de VRAM para pesos en fp16 (estimación basada en el tamaño del repo, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del backbone (base Janus-Pro-1B) cabría esperar compatibilidad con GPU consumer de gama alta, pero el autor no lo documenta.
- Cabe en consumer GPU: no confirmado; el snippet de la model card asume una GPU CUDA con capacidad para cargar los pesos en fp16.
- Opciones de despliegue: la model card solo documenta carga con `transformers` y `trust_remote_code=True` mediante `MultiModalityCausalLM` y `VLChatProcessor`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-3-Omni | No disponible (base Janus-Pro-1B) | No disponible | Texto, visión, voz (tokens EnCodec), generación de imagen | MIT | Hugging Face (`kiel2/kiel-3-Omni`) |
| deepseek-ai/Janus-Pro-1B | 1B (según nombre) | No disponible en esta ficha | Texto, visión, generación de imagen | No disponible en esta ficha | Hugging Face |
| Kiel-2.1-Omni (`kieltech-models/Kiel-2.1-Omni`) | No disponible | No disponible | Multimodal (predecesor) | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Idioma: solo se declara soporte de inglés; el rendimiento en castellano no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; el modo CoT con etiquetas think puede generar trazas de razonamiento que no reflejen la respuesta final.
- Longitud de contexto: no documentada, lo que impide planificar cargas de contexto largo en producción.
- Licencia MIT: permite uso comercial, pero el modelo base (`deepseek-ai/Janus-Pro-1B`) tiene su propia licencia que conviene verificar antes de redistribuir.
- Recuento de parámetros sin verificar: el tamaño real de los pesos no está confirmado y el repo de 16,8 GB sugiere más peso del que implicaría un backbone de 1B, probablemente por múltiples componentes (codificadores, libros de códigos, adaptadores fusionados).
- El snippet de la model card incluye un monkey-patch para PEFT/torchao y un parche de `all_tied_weights_keys`, lo que indica posibles incompatibilidades con versiones recientes de `transformers` y `peft`.
- El identificador del repositorio en la model card (`kieltech-models/kiel-3-Omni`) no coincide con el ID de Hugging Face (`kiel2/kiel-3-Omni`), lo que puede causar errores al cargar el modelo.
- No hay benchmarks publicados ni evaluación independiente, por lo que las capacidades declaradas no están verificadas.
- El modelo tiene 266 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3-Omni
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
- Predecesor citado en la model card: `kieltech-models/Kiel-2.1-Omni` (no se proporciona URL directa en la información disponible)
