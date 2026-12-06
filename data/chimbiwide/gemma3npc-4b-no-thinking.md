# chimbiwide/Gemma3NPC-4B-no-thinking

## Resumen

Gemma3NPC-4B-no-thinking es un ajuste fino (fine-tune) del modelo multimodal google/gemma-3-4b-pt, desarrollado por el autor chimbiwide (Keegan Carey) en el contexto de una investigación académica aceptada en la conferencia AIIDE-2026. El modelo está especializado en interpretación de roles (roleplay) para personajes no jugadores (NPC) en videojuegos, y forma parte de un estudio comparativo sobre el efecto del razonamiento explícito en este tipo de tareas. La variante "no-thinking" produce respuestas directas sin etiquetas think ni cadenas de razonamiento visibles, lo que simplifica su integración en motores de diálogo.

Arquitectura basada en Gemma 3, un transformer multimodal con capacidad de procesamiento de imagen y texto. Cuenta con 4.300.079.472 parámetros totales (aproximadamente 4,3 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 8,6 GB, lo que sugiere pesos en precisión bf16. El modelo base es la versión preentrenada (pt) de Gemma 3 4B, sobre la que se aplicó un ajuste fino supervisado utilizando el dataset propietario NPC-RP-No-Thinking.

Su relevancia radica en dos factores: por un lado, ofrece una alternativa ligera y de licencia Gemma para la creación de NPC conversacionales con personalidad definida mediante system prompt; por otro, sirve como artefacto de investigación reproducible para estudiar si el razonamiento explícito mejora o perjudica la calidad del roleplay en modelos pequeños. El modelo está orientado exclusivamente a inglés y su uso comercial queda sujeto a los términos de la licencia Gemma de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), basada en google/gemma-3-4b-pt |
| Parámetros totales | 4.300.079.472 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GGUF disponible en repositorio separado (chimbiwide/Gemma3NPC-4B-no-thinking-GGUF); safetensors en bf16 en el repo principal |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (licencia de uso de Google Gemma) |
| Formato de pesos | safetensors (repo principal), GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B, un transformer decoder-only con capacidades multimodales (procesamiento conjunto de imagen y texto), tal como indica su pipeline_tag image-text-to-text. El ajuste fino se realizó sobre la versión preentrenada google/gemma-3-4b-pt, no sobre la versión instruct, lo que implica que el autor aplicó su propio proceso de alineación o ajuste supervisado con el dataset NPC-RP-No-Thinking. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal del modelo no es arquitectónica sino metodológica: forma parte de un estudio comparativo entre variantes "con razonamiento" y "sin razonamiento" para roleplay. La variante no-thinking elimina las etiquetas think y genera respuestas conversacionales directas, lo que reduce la latencia y simplifica el parseo en producción. El modelo incluye un system prompt recomendado con marcadores de plantilla para nombre, trasfondo y localización del personaje, lo que sugiere que el dataset de ajuste fino se construyó con ese formato estructurado. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con estilo de roleplay e interpretación de personaje.
- Procesamiento de imagen y texto (pipeline image-text-to-text heredado de Gemma 3), aunque el ajuste fino se centra en diálogo.
- Respuestas sin etiquetas de razonamiento: no emite etiquetas think, lo que facilita su integración en motores de diálogo de videojuegos.
- Personalización mediante system prompt con campos de nombre, trasfondo y localización del personaje.
- Reactividad al contexto del jugador: el prompt recomienda reaccionar a las palabras e intenciones del jugador.
- Soporte de conversación multi-turno (conversational en los tags).
- Compatible con text-generation-inference y endpoints_compatible, lo que permite despliegue en infraestructura estándar de HF.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso explícito.

## Casos de uso

- NPC conversacional en videojuegos: el modelo está entrenado específicamente para interpretar personajes con trasfondo y localización definidos mediante system prompt, lo que permite crear NPC con personalidad consistente sin ingeniería de prompts compleja.
- Prototipado rápido de diálogos en estudios indie: al ser un modelo de 4B con cuantizaciones GGUF disponibles, puede ejecutarse en hardware de consumo y acelerar la iteración sobre guiones y personalidades de personajes.
- Investigación académica sobre razonamiento en modelos pequeños: el modelo sirve como artefacto reproducible para comparar variantes con y sin razonamiento en tareas de roleplay, tal como documenta el paper de AIIDE-2026.
- Sistemas de tutoría o acompañamiento conversacional con personaje: el formato de system prompt permite definir un rol (mentor, guía) con trasfondo y tono controlados.
- Generación de contenido narrativo asistida: útil para redactar diálogos de personajes con voz consistente en herramientas de escritura de guiones.
- Evaluación comparativa de fine-tunes: al compartir base con Gemma 3 4B, permite medir el impacto del ajuste fino específico frente al modelo original en tareas de roleplay.
- Despliegue en entornos con recursos limitados: la versión GGUF posibilita ejecución local con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card hace referencia a un paper aceptado en AIIDE-2026 (DOI: 10.1609/aiide.v22i1.43599) que presumiblemente contiene evaluaciones, pero los datos numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 12 GB para contexto corto.
- VRAM estimada en cuantización GGUF Q4: aproximadamente 2,5-3 GB para pesos, más overhead; viable en GPUs de 6-8 GB.
- GPUs recomendadas: RTX 4090, RTX 3090, A100 o H100 para bf16 sin cuantizar; RTX 3060, RTX 4060 Ti o superiores para GGUF cuantizado.
- Cabe en GPU de consumo: sí, especialmente en formato GGUF cuantizado; en bf16 requiere GPUs con 12 GB o más.
- Opciones de despliegue: transformers (nativo), text-generation-inference (soportado según tags), llama.cpp y Ollama mediante los GGUF del repositorio secundario, vLLM (previa verificación de compatibilidad con Gemma 3).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3NPC-4B-no-thinking | 4,3B | no disponible | gemma | Roleplay NPC sin razonamiento | HF (safetensors + GGUF) |
| google/gemma-3-4b-pt | 4,3B | no disponible | gemma | Base multimodal preentrenada | HF |
| google/gemma-3-4b-it | 4,3B | no disponible | gemma | Instruct multimodal generalista | HF |

La comparación con alternativas de roleplay de otros autores no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es el ajuste fino con el dataset NPC-RP-No-Thinking y la eliminación de etiquetas de razonamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 3, puede heredar sesgos del corpus de preentrenamiento de Google.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en roleplay puede inventar detalles del trasfondo o de la localización no especificados en el system prompt.
- Limitación de idioma: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto: no documentada en la información disponible; conviene verificar la configuración del tokenizer y el máximo de posiciones antes de desplegar en producción.
- Restricciones de licencia: la licencia Gemma de Google impone condiciones de uso, incluida la aceptación del acuerdo de acceso en Hugging Face y restricciones de uso comercial que deben revisarse antes de integrar el modelo en un producto.
- Modelo de investigación: entrenado para un paper académico, sin garantías de robustez en producción ni documentación de evaluación exhaustiva.
- Formato de prompt específico: requiere el system prompt recomendado con marcadores de plantilla; fuera de ese formato el rendimiento puede degradarse.
- Sin soporte documentado de tool calling ni agentes multi-paso, lo que limita su uso en pipelines que requieran invocación de funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimbiwide/Gemma3NPC-4B-no-thinking
- Cuantizaciones GGUF: https://huggingface.co/chimbiwide/Gemma3NPC-4B-no-thinking-GGUF
- Repositorio del proyecto: https://github.com/KeeganCarey/Post-Thinking-AIIDE
- Paper (DOI): https://doi.org/10.1609/aiide.v22i1.43599
- Conferencia AIIDE-2026: https://sites.google.com/view/aiide2026/home
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
