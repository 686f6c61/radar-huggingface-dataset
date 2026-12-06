# chimbiwide/Gemma3NPC-4B-pre-thinking

## Resumen

Gemma3NPC-4B-pre-thinking es un ajuste fino del modelo base google/gemma-3-4b-pt desarrollado por el usuario chimbiwide, orientado a la interpretación de personajes no jugadores (NPC) en entornos de rol conversacional. El modelo forma parte del material experimental de un artículo aceptado en la conferencia AIIDE-2026, centrado en la técnica de "pre-thinking" aplicada a agentes conversacionales. Su propósito es que el modelo planifique brevemente su intención antes de responder, generando un bloque de planificación y después la réplica en personaje.

Arquitectura basada en Gemma 3, un transformer multimodal con capacidad de entrada de imagen y texto, con 4.300.079.472 parámetros totales según los pesos en safetensors. El modelo conserva la ventana de contexto del Gemma 3 de 4B (128.000 tokens según la familia Gemma 3, aunque la model card no lo especifica explícitamente) y está afinado sobre el dataset chimbiwide/NPC-RP-Pre-Thinking, compuesto por diálogos de rol en inglés.

Su relevancia actual reside en que ejemplifica una línea de investigación aplicada: el uso de modelos pequeños (4B) con planificación explícita previa a la respuesta para mejorar la coherencia de personajes en videojuegos y simulaciones, un caso de uso donde el coste de inferencia y la latencia importan tanto como la calidad. La licencia es Gemma, con acceso condicionado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3), vision-lenguaje |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la familia Gemma 3 4B declara 128.000 tokens) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (chimbiwide/Gemma3NPC-4B-pre-thinking-GGUF); safetensors en BF16/FP16 |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use, acceso condicionado) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-pt, un transformer decoder-only multimodal de la familia Gemma 3 que acepta entradas de imagen y texto (pipeline image-text-to-text). El ajuste fino se realiza sobre el dataset chimbiwide/NPC-RP-Pre-Thinking, un corpus de diálogos de rol en inglés diseñado para que el modelo aprenda a producir un bloque de planificación (etiquetas think) antes de cada réplica en personaje. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el esquema de "pre-thinking": el modelo genera primero un bloque de planificación interno donde decide intención y tono de la respuesta, y a continuación emite la réplica conversacional. Este patrón se entrena de forma supervisada sobre el dataset de rol y se documenta en el artículo de AIIDE-2026. No se dispone de información sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia específicas de este ajuste.

## Capacidades

- Generación de texto conversacional en inglés con mantenimiento de personaje y coherencia de trasfondo.
- Planificación previa a la respuesta mediante un bloque de razonamiento delimitado por etiquetas think.
- Entrada multimodal imagen-texto heredada del modelo base Gemma 3 (pipeline image-text-to-text).
- Seguimiento de instrucciones de rol mediante system prompt con marcadores de nombre, trasfondo y localización.
- Conversación multi-turno orientada a interacción jugador-NPC.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso más allá del patrón pre-thinking.

## Casos de uso

- NPCs en videojuegos: el modelo puede encarnar personajes con trasfondo y localización definidos en el system prompt, generando réplicas coherentes turno a turno; su tamaño de 4B permite ejecución local en estaciones de trabajo de desarrollo.
- Prototipado rápido de diálogos de rol: investigadores pueden evaluar variantes de personaje modificando únicamente el system prompt, sin reentrenar, gracias al formato de marcadores documentado.
- Simulaciones de entrenamiento conversacional: el bloque de planificación previa permite inspeccionar la intención del modelo antes de la respuesta, útil para depurar y auditar el comportamiento del personaje.
- Investigación en técnicas de razonamiento previo: el modelo sirve como referencia reproducible del esquema pre-thinking descrito en el artículo de AIIDE-2026, con demo incluida en el repositorio del autor.
- Modding y experiencias narrativas interactivas: al existir cuantizaciones GGUF, puede desplegarse en llama.cpp u Ollama para integrarse en motores de juego o herramientas de escritura interactiva.
- Evaluación comparativa de ajustes finos: al estar basado en Gemma 3 4B, permite comparar directamente contra el modelo base y otros ajustes del mismo tamaño en tareas de rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contexto moderado.
- Cuantización GGUF: las versiones Q4/Q5 reducen los pesos a unos 2,5-3 GB, permitiendo ejecución en GPUs consumer de 8 GB.
- GPU recomendadas: A100 o H100 para despliegue en producción con contexto largo; RTX 4090, RTX 3090 o RTX 4070 Ti para desarrollo; GPUs de 8 GB con cuantización Q4.
- Cabe en GPU consumer: sí, especialmente con las cuantizaciones GGUF publicadas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), llama.cpp u Ollama mediante los GGUF del repositorio chimbiwide/Gemma3NPC-4B-pre-thinking-GGUF; vLLM es compatible con la arquitectura Gemma 3 aunque no se documenta explícitamente para este ajuste.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma3NPC-4B-pre-thinking | 4,3B | no disponible (familia Gemma 3 4B: 128k) | gemma | Ajuste fino para rol con pre-thinking; solo inglés |
| google/gemma-3-4b-pt | 4,3B | 128k (familia Gemma 3) | gemma | Modelo base; sin ajuste específico de rol ni pre-thinking |
| google/gemma-3-4b-it | 4,3B | 128k (familia Gemma 3) | gemma | Variante instruida multilingüe; sin planificación previa explícita |
| Meta Llama 3.2 3B Instruct | 3,2B | 128k | Llama 3.2 Community License | Alternativa de tamaño similar; requiere ajuste propio para rol |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en la coherencia del trasfondo del personaje cuando el system prompt es ambiguo.
- El bloque de planificación previa incrementa el número de tokens generados por turno, lo que aumenta la latencia frente a un modelo sin pre-thinking.
- La licencia Gemma impone restricciones de uso comercial y requiere aceptación de los términos de Google; el acceso al repositorio está condicionado (gated).
- El dataset de ajuste es específico de rol conversacional; el rendimiento en tareas generales de código, matemáticas o razonamiento puede degradarse respecto al modelo base.
- No se documentan evaluaciones de sesgo ni de seguridad para este ajuste concreto.
- El número de descargas (71) y la ausencia de likes indican una adopción muy limitada; no hay validación comunitaria independiente del comportamiento en producción.
- El modelo se presenta como material de investigación de un artículo; no está pensado como producto listo para producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/chimbiwide/Gemma3NPC-4B-pre-thinking
- Cuantizaciones GGUF: https://huggingface.co/chimbiwide/Gemma3NPC-4B-pre-thinking-GGUF
- Repositorio del proyecto: https://github.com/KeeganCarey/Post-Thinking-AIIDE
- Artículo (DOI): https://doi.org/10.1609/aiide.v22i1.43599
- Conferencia AIIDE-2026: https://sites.google.com/view/aiide2026/home
- Dataset: https://huggingface.co/datasets/chimbiwide/NPC-RP-Pre-Thinking
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
