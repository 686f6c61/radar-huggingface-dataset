# Haodong082399/Fast-RUA-4B-SFT

## Resumen

Fast-RUA-4B-SFT es un checkpoint de ajuste fino supervisado (SFT) del modelo Qwen3.5-4B, desarrollado por Haodong082399 en el marco del proyecto Fast-RUA: Post-Training a Real-Time Robot-Use Agent. Está diseñado como agente de uso de robots (robot-use agent) en el ámbito de la robótica y la IA encarnada (embodied AI), es decir, para interpretar instrucciones y contexto visual y traducirlos en acciones sobre un robot en tiempo real.

El modelo parte de la arquitectura Qwen3.5 de 4B y se entrena con una mezcla de SFT y co-entrenamiento VQA en proporción 50:50, lo que busca preservar capacidades de comprensión visual mientras se especializa en la tarea de agente robótico. Su pipeline es image-text-to-text, por lo que acepta entradas multimodales de imagen y texto.

Es relevante porque aborda el despliegue de agentes robóticos con requisitos de baja latencia, sirviéndose de un modelo compacto (alrededor de 5.170 millones de parámetros reales en safetensors) que puede servirse con vLLM en una sola GPU (TP=1) y en modo de tool calling sin razonamiento extendido. La licencia Apache 2.0 facilita su uso comercial e integración en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5), pipeline image-text-to-text |
| Parametros totales | 5.174.964.736 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, adaptado mediante ajuste fino supervisado (SFT) para la tarea de robot-use agent. El autor indica una estrategia de co-entrenamiento SFT + VQA en proporción 50:50, orientada a mantener las capacidades de comprensión de imagen y texto mientras se especializa el comportamiento de agente. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

El checkpoint está pensado para servirse en modo de tool calling no-thinking, lo que sugiere que el modelo emite llamadas a herramientas (acciones) de forma directa, sin cadenas de razonamiento extendidas, para reducir latencia en entornos robóticos en tiempo real. El despliegue de referencia se realiza con vLLM en una sola GPU (TP=1), lo que encaja con un modelo de 4B orientado a inferencia de baja latencia. No se especifican innovaciones adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Comprensión multimodal image-text-to-text: interpreta imágenes junto con instrucciones textuales.
- Comportamiento de agente de uso de robot (robot-use agent): traduce instrucciones y observaciones en acciones sobre el robot.
- Soporte de tool calling / function calling en modo no-thinking, según el script de servicio con vLLM.
- Razonamiento multi-paso orientado a tareas encarnadas (ejecución de secuencias de acciones).
- Co-entrenamiento VQA que preserva capacidades de pregunta-respuesta visual.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: el despliegue de referencia usa modo no-thinking; no se detalla soporte de etiquetas think.

## Casos de uso

- Control de robots manipuladores en tiempo real: el modelo recibe la imagen de la escena y la instrucción del operador y emite llamadas a herramientas que corresponden a acciones del robot, aprovechando el modo no-thinking para minimizar la latencia.
- Automatización de tareas de pick-and-place: integrado en un bucle percepción-acción, interpreta la posición de objetos en la imagen y genera la secuencia de acciones de agarre y colocación.
- Asistencia a operarios en entornos industriales: dado un contexto visual de la línea de producción, responde preguntas y propone la siguiente acción, combinando sus capacidades VQA con el comportamiento de agente.
- Navegación asistida por instrucciones visuales: el modelo interpreta la escena y genera comandos de movimiento o consultas a herramientas de navegación en un pipeline de agente.
- Evaluación e investigación en embodied AI: sirve como checkpoint de referencia SFT para comparar estrategias de post-entrenamiento de agentes robóticos, dado que el paper y el código están publicados.
- Despliegue en producción con vLLM en una sola GPU: al servirse con TP=1 y tool calling no-thinking, encaja en infraestructura de inferencia compacta para prototipos y pilotos robóticos.
- Co-entrenamiento VQA para tareas de inspección visual: responde preguntas sobre imágenes en contextos de control de calidad, manteniendo la faceta conversacional del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.174.964.736 parámetros en safetensors, en precisión de 16 bits el peso ocupa aproximadamente 10,3 GB, por lo que se requiere una GPU con al menos ese margen más overhead de activaciones y caché KV.
- GPU recomendadas: el autor indica servir con vLLM en una sola GPU (TP=1); no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos, una GPU de 16 GB o superior sería el mínimo razonable en 16 bits, aunque no se aporta dato oficial.
- Opciones de despliegue: vLLM mediante el script serving/serve_vllm.sh con TP_SIZE=1 y puerto configurable; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-RUA-4B-SFT | 5.174.964.736 | no disponible | Agente robótico multimodal (SFT sobre Qwen3.5-4B) | Apache 2.0 | Hugging Face, código y paper publicados |
| Qwen3.5-4B (base) | no disponible en la información | no disponible | Modelo multimodal generalista | no disponible en la información | Hugging Face |
| Alternativas de agentes robóticos de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint SFT especializado en robot-use; su rendimiento fuera del dominio encarnado puede degradarse respecto al modelo base.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al proponer acciones sobre el robot; se recomienda validación y salvaguardas en el bucle de control.
- Idiomas soportados no especificados; no se garantiza un comportamiento multilingüe adecuado.
- Longitud de contexto no disponible, lo que limita la planificación de tareas que requieran historiales largos.
- El modo de despliegue de referencia es no-thinking; no se detalla el comportamiento en modo razonamiento extendido.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datasets de entrenamiento.
- No se detallan sesgos conocidos ni la composición del dataset, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Haodong082399/Fast-RUA-4B-SFT
- Paper: https://arxiv.org/abs/2612.06021
- Project page: https://roboterax.github.io/Fast-RUA/
- Código: https://github.com/roboterax/Fast-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
