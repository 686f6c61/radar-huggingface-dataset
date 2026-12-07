# AtomRecur/VimRobo-9B

## Resumen

VimRobo-9B es un ajuste fino supervisado (SFT) del modelo Qwen3.5-9B, desarrollado por AtomRecur y orientado al razonamiento sobre grabaciones de robots en el ámbito de la IA encarnada (embodied AI). El modelo no procesa imágenes directamente: utiliza un modelo separado de embeddings visuales para la recuperación de memoria, y VimRobo-9B se encarga de razonar sobre el contexto recuperado. Sus pesos LoRA están fusionados en el checkpoint final, por lo que se distribuye como un modelo denso de 9.409.813.744 parámetros listo para servir.

La relevancia del modelo radica en su enfoque de "memory-retrieval" aplicado a robótica: en lugar de depender de una ventana de contexto enorme para recordar episodios pasados, el sistema recupera fragmentos visuales relevantes de grabaciones previas y los inyecta en el contexto del modelo de lenguaje. Esto permite razonar sobre experiencias acumuladas de un robot con un coste computacional acotado. El modelo se publica bajo licencia Apache 2.0 y está pensado para servir con vLLM con una longitud máxima de contexto de 131.072 tokens.

El checkpoint se publicó el 24 de noviembre de 2026 y se actualizó el 30 de noviembre de 2026. Cuenta con 53 descargas y ningún "like" en Hugging Face en el momento de redactar esta ficha, lo que indica que es un modelo muy reciente y con poca adopción todavía. El repositorio ocupa 18,8 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B), con pipeline de recuperación visual externo |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de servicio con `--max-model-len 131072`) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VimRobo-9B es un transformer denso construido sobre Qwen3.5-9B. El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre grabaciones de robots, con pesos LoRA que posteriormente se fusionaron en el checkpoint. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

La innovación técnica principal es la separación entre percepción y razonamiento: un modelo de embeddings visuales independiente se encarga de la recuperación de memoria a partir de grabaciones, y VimRobo-9B razona sobre los fragmentos recuperados. Este diseño de "memory retrieval" evita tener que mantener todo el historial visual en el contexto del LLM y es el núcleo del framework descrito en el paper (arXiv:2611.37268). No se dispone de detalles sobre mecanismos de atención lineal, decodificación especulativa u otras optimizaciones internas.

## Capacidades

- Razonamiento sobre grabaciones de robots y episodios de memoria recuperados por el modelo visual externo.
- Generación de texto y razonamiento de propósito general heredado de Qwen3.5-9B.
- Comprensión de contexto largo: hasta 131.072 tokens, útil para concatenar múltiples fragmentos de memoria recuperada.
- Integración en pipelines de IA encarnada mediante el framework VimRobo (código y quick start en GitHub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente; el caso de uso principal es el razonamiento sobre memoria de robot.
- Modo thinking, visión o audio nativos: no disponible; la visión se delega al modelo de embeddings externo.

## Casos de uso

- Razonamiento sobre episodios pasados de un robot: el sistema recupera fragmentos visuales de grabaciones previas con el modelo de embeddings y VimRobo-9B razona sobre ellos para responder preguntas del tipo "¿qué hizo el robot la última vez que encontró este objeto?". Es adecuado por su contexto de 131k tokens para concatenar varios fragmentos.
- Planificación de tareas a partir de experiencia acumulada: dado un objetivo nuevo, se recuperan episodios similares y el modelo genera un plan de acción basado en lo aprendido, aprovechando el ajuste SFT sobre grabaciones reales.
- Depuración de fallos en ejecuciones de robot: se introducen las grabaciones del episodio fallido y episodios exitosos comparables, y el modelo identifica discrepancias y posibles causas.
- Asistente para operadores de flotas de robots: consultas en lenguaje natural sobre el historial de un robot concreto, con recuperación de memoria visual para fundamentar las respuestas.
- Anotación y resumen de grabaciones: generación de descripciones textuales de episodios largos para su indexación posterior o para informes operativos.
- Investigación en IA encarnada: banco de pruebas para estudiar cómo el razonamiento sobre memoria recuperada mejora la toma de decisiones de un agente, sirviendo con vLLM en un puerto dedicado (`--port 8001`) junto al servicio de embeddings.
- Evaluación de políticas de manipulación: el modelo puede razonar sobre trayectorias y resultados de episodios para comparar políticas antes de desplegarlas en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 19 GB solo para los pesos, más overhead de KV cache; se recomienda al menos 24 GB para contextos moderados y bastante más para contextos cercanos a 131k tokens.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización o con contextos reducidos; en BF16 con 24 GB el margen es ajustado.
- Opciones de despliegue: vLLM es la opción documentada por el autor (`vllm serve AtomRecur/VimRobo-9B --max-model-len 131072 --port 8001`); otras opciones como llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VimRobo-9B | 9,41 B | 131.072 | Razonamiento sobre grabaciones de robot con recuperación visual externa | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9 B | no disponible | LLM de propósito general | no disponible | Hugging Face |
| Alternativas específicas de robótica de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks comparativos ni sobre otros modelos de robótica con memoria-retrieval del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- El modelo no procesa imágenes por sí mismo: requiere un modelo de embeddings visuales separado para la recuperación de memoria, lo que añade complejidad de despliegue y un segundo servicio en producción.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, que no se detallan en la información.
- Riesgo de alucinación: inherente a los LLM; en este caso, el modelo puede razonar sobre fragmentos de memoria recuperados incorrectamente o inventar detalles de episodios no presentes en el contexto.
- Limitaciones de idioma: no se especifican los idiomas soportados; el ajuste SFT sobre grabaciones de robot podría degradar el rendimiento multilingüe respecto al modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del modelo de embeddings visuales utilizado en el pipeline.
- Adopción muy baja (53 descargas, 0 likes) y publicación reciente: no hay validación independiente ni informes de terceros sobre su rendimiento en producción.
- El contexto de 131k tokens exige una gestión cuidadosa de la KV cache; servir con esa longitud máxima puede requerir hardware significativamente superior al mínimo para contextos cortos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomRecur/VimRobo-9B
- Paper: https://arxiv.org/abs/2611.37268
- Página del proyecto: https://atomrecur.github.io/VimRobo/
- Código y quick start: https://github.com/AtomRecur/VimRobo#quick-start
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
