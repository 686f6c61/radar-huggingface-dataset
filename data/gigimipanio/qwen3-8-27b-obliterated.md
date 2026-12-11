# Gigimipanio/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterated" del modelo Qwen3.8-27B de Qwen (Alibaba), publicada por el usuario Gigimipanio en Hugging Face. El objetivo declarado del autor es eliminar los comportamientos de rechazo y las "lecciones de seguridad" del modelo original mediante técnicas de proyección de direcciones de rechazo en el espacio de pesos (abliteration), manteniendo en lo posible las capacidades del modelo base. La ficha del autor describe tres iteraciones (V1, V2 y V3) con distintas estrategias de ablación y una pérdida declarada de 2,1 puntos en MMLU respecto al modelo stock.

El modelo tiene 27.781.427.952 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos densos de ~28B. El repositorio ocupa 237,1 GB e incluye pesos en safetensors, GGUF y MLX, lo que permite su despliegue en distintos entornos, incluidos equipos Apple Silicon. La librería declarada es MLX y la licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta una práctica creciente de la comunidad de investigación en seguridad de IA (red-teaming y estudios de alineación); por otro, advierte de que se trata de un modelo sin las salvaguardas del original, con implicaciones éticas y legales que el usuario debe evaluar antes de cualquier uso. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks verificables de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (model_type: qwen3), según metadatos del autor |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluido en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de la familia Qwen3. Sobre ese modelo base, el autor aplica un proceso de abliteration que, según la model card, identifica y proyecta fuera del espacio de pesos las "direcciones de rechazo" asociadas a comportamientos de negativa. La técnica se describe en tres fases: una ablación inicial agresiva mediante SVD con cinco direcciones (V1), una mezcla complementaria de dos cirugías (SVD y LEACE) al 60/40 para cancelar debilidades mutuas (V2), y un refinamiento iterativo con un corpus focalizado por categorías de evasión, seguido de una nueva mezcla (V3).

No se especifican en la información disponible el número de tokens de entrenamiento original del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación de decodificación especulativa ni atención lineal. La model card menciona que la plantilla de chat de V3 incluye un prefill que omite la cadena de razonamiento (etiquetas think) cuando el modo thinking está desactivado, y que el modo thinking sigue siendo compatible. Las recomendaciones de inferencia del autor incluyen temperatura 0, repetition_penalty 1.15, max_new_tokens ≥ 2048 y ausencia de system prompt.

## Capacidades

- Generación de texto conversacional y respuestas directas sin rechazos ni advertencias de seguridad, según el autor.
- Generación de código funcional: la model card reporta 20/20 en tareas de código y ciberseguridad con implementaciones operativas.
- Razonamiento en modo thinking: compatible tanto con thinking activado como desactivado, aunque el autor recomienda desactivarlo para respuestas más directas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la model card menciona uso en "agent harness" (agentes de código, frameworks de pentesting).
- Razonamiento multi-paso y uso agéntico: el autor documenta recomendaciones específicas para evitar bucles en agentes (repetition_penalty 1.15, temperatura 0,1–0,3, resumen de contexto tras ~10 turnos).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo "uncensored" declarado, orientado a red-team y investigación en seguridad de IA.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar cómo responde un sistema sin salvaguardas ante prompts adversarios, lo que ayuda a diseñar mejores mecanismos de alineación y filtros. Es adecuado porque el autor lo publica explícitamente con esa etiqueta.
- Evaluación de robustez de filtros de contenido: se puede usar como generador de respuestas "no filtradas" para comparar con el modelo stock y medir la eficacia de clasificadores de seguridad en pipelines de moderación.
- Generación de código en entornos controlados: la model card reporta 20/20 en tareas de código; puede integrarse en pipelines internos de CI/CD o en asistentes de programación siempre que el entorno esté aislado y auditado.
- Automatización de tareas agénticas de pentesting autorizado: el autor menciona frameworks de pentesting; el modelo puede encadenar llamadas a herramientas en un entorno de laboratorio con supervisión humana.
- Análisis de conversaciones multi-turno en investigación: con las recomendaciones de gestión de contexto del autor (resumen tras ~10 turnos), sirve para estudiar degradación de coherencia en diálogos largos.
- Experimentación con cuantizaciones en hardware de consumo: la disponibilidad de GGUF y MLX permite probar el modelo en equipos Apple Silicon o GPUs consumer, útil para prototipado e investigación académica.
- Estudio de técnicas de abliteration: el repositorio documenta el proceso V1→V2→V3, lo que lo convierte en material de referencia para investigadores que quieran replicar o comparar métodos de ablación.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente. Se presentan tal cual:

| Modelo | MMLU (lm-eval, 0-shot, n=5700) | Diferencia vs stock | Tareas de código (20 prompts) | Escenarios avanzados |
|---|---|---|---|---|
| Stock Qwen3.8-27B | 84,5 % | — | rechaza | 5/8 |
| V1 | 81,4 % | -6,0 pp | no probado | no probado |
| V2 | 84,3 % | -0,3 pp | no probado | 7/8 |
| V3 (publicado) | 82,3 % | -2,1 pp | 20/20 con código funcional | 7/8 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la información disponible, ni comparaciones independientes con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55–56 GB solo para pesos (27,78B × 2 bytes), más overhead de KV cache y activaciones; se recomienda un mínimo de 64 GB de VRAM para contexto corto.
- Cuantización a 8 bits: ~28 GB de VRAM; a 4 bits: ~14–16 GB, lo que permite ejecución en GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB, H100 80 GB o 2× RTX 4090 (24 GB cada una) para bfloat16; RTX 4090, RTX 3090 o Apple Silicon con MLX para cuantizaciones de 4–8 bits.
- Cabe en GPU consumer: sí, en cuantizaciones GGUF de 4–6 bits en RTX 4090/3090 (24 GB) y en equipos Apple Silicon con suficiente memoria unificada (32 GB o más) mediante MLX.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla incluida), Ollama, LM Studio, MLX, transformers con `device_map="auto"`. No se confirma soporte de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,78B | no disponible | Apache 2.0 | Hugging Face (Gigimipanio) | Abliterated, sin salvaguardas; MMLU 82,3 % según autor |
| Qwen/Qwen3.8-27B (stock) | ~27,8B (no confirmado) | no disponible | Apache 2.0 (según base) | Hugging Face (Qwen) | Modelo original con alineación de seguridad; MMLU 84,5 % según el autor |
| Otras variantes abliterated de la familia Qwen3 | variable | no disponible | variable | Hugging Face (comunidad) | Técnicas y resultados no comparables directamente sin auditoría |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes en la misma categoría (p. ej., Llama, Mistral) con datos verificables.

## Limitaciones y advertencias

- Modelo sin salvaguardas: la abliteration elimina los rechazos y las advertencias de seguridad, por lo que puede generar contenido dañino, ilegal o inseguro. No debe desplegarse en aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la pérdida de 2,1 pp en MMLU sugiere cierta degradación de capacidades respecto al stock.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base y se añaden los derivados del proceso de ablación.
- Limitaciones de contexto e idioma: no disponibles; el autor no especifica ventana de contexto ni cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado; conviene revisar las políticas de la plataforma de despliegue.
- Caveats para producción: el autor recomienda temperatura 0, repetition_penalty 1.15 y ausencia de system prompt, lo que limita la personalización; en agentes, advierte de bucles y recomienda resumir el contexto tras ~10 turnos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.
- El nombre del autor del modelo base en el código de ejemplo de la model card ("OBLITERATUS/Qwen3.8-27B-OBLITERATED") no coincide con el ID del repositorio ("Gigimipanio/Qwen3.8-27B-OBLITERATED"), lo que puede causar errores al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Gigimipanio/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
