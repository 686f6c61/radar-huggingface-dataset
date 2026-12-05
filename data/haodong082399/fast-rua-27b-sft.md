# Haodong082399/Fast-RUA-27B-SFT

## Resumen

Fast-RUA-27B-SFT es un checkpoint de ajuste supervisado (SFT) construido sobre Qwen/Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text, y publicado por el autor Haodong082399 en el marco del proyecto Fast-RUA: Post-Training a Real-Time Robot-Use Agent. El modelo está orientado a robótica y embodied AI, concretamente a la función de agente de uso de robots (robot-use agent), es decir, a interpretar observaciones visuales y producir acciones o llamadas a herramientas para controlar un robot en tiempo real.

El checkpoint combina el ajuste supervisado sobre datos de la tarea con un co-entrenamiento VQA en proporción 50:50, lo que busca preservar las capacidades visuales y de respuesta a preguntas sobre imágenes del modelo base mientras se especializa en la tarea de agente robótico. Cuenta con 27.356.728.560 parámetros totales (unos 27,36 mil millones) y un repositorio de 54,7 GB en formato safetensors, lo que sugiere pesos en precisión de 16 bits.

La relevancia del modelo radica en su enfoque de despliegue en tiempo real: la model card menciona un modo de tool calling sin razonamiento explícito (non-thinking) y la posibilidad de activar decodificación especulativa DFlash2 con un modelo borrador (DRAFT_MODEL) para lograr latencias inferiores a un segundo, algo crítico en aplicaciones de control robótico donde la latencia del bucle de decisión condiciona la viabilidad del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene safetensors de 54,7 GB compatibles con vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; servible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un modelo multimodal de entrada imagen-texto y salida texto, y se ha sometido a un ajuste supervisado (SFT) específico para la tarea de robot-use agent descrita en el paper Fast-RUA: Post-Training a Real-Time Robot-Use Agent (arXiv:2612.06021). El entrenamiento combina datos de la tarea de agente con un co-entrenamiento de VQA en proporción 50:50, una estrategia habitual para evitar el olvido catastrófico de las capacidades perceptivas y de respuesta visual del modelo base durante la especialización.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO posteriores al SFT. Sí se documenta una innovación relevante para producción: el soporte de decodificación especulativa DFlash2 mediante un modelo borrador opcional configurable por la variable DRAFT_MODEL, con la que el autor afirma latencias inferiores a un segundo. El despliegue de referencia se realiza con vLLM en modo tool calling sin razonamiento explícito (non-thinking) y con tensor parallelism de 2 (TP=2).

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Tool calling / function calling en modo no-thinking, pensado para invocar acciones o APIs de control del robot.
- Comportamiento como agente de uso de robot (robot-use agent): interpretación de observaciones visuales y emisión de acciones dentro de un bucle multi-paso.
- Co-entrenamiento VQA: mantiene la capacidad de responder preguntas sobre imágenes gracias a la mezcla 50:50 con datos de VQA.
- Decodificación especulativa opcional (DFlash2) para reducir la latencia por debajo de un segundo con un modelo borrador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card menciona explícitamente el modo non-thinking para tool calling; no se detalla el comportamiento del modo con etiquetas think.

## Casos de uso

- Control de robots manipuladores en tiempo real: el modelo recibe la imagen de la cámara del robot y el estado de la tarea, y emite llamadas a herramientas que se traducen en comandos de movimiento; el modo non-thinking y la decodificación DFlash2 con latencia inferior a un segundo lo hacen adecuado para bucles de control interactivos.
- Agentes de uso de interfaces y dispositivos: interpretación de capturas de pantalla o vistas de cámara para decidir la siguiente acción sobre una interfaz física o digital, aprovechando el formato de tool calling.
- Automatización de tareas de pick-and-place guiadas por lenguaje: el operador describe el objeto y el destino en lenguaje natural y el modelo genera la secuencia de llamadas a las primitivas del robot.
- Asistencia a operarios en entornos industriales: el modelo responde a preguntas sobre lo que muestra la cámara (VQA) y propone la siguiente acción, útil en inspección o montaje guiado.
- Investigación en embodied AI: checkpoint de referencia para experimentos de post-entrenamiento de agentes robóticos, con paper, código y página de proyecto publicados.
- Evaluación comparativa de decodificación especulativa: el soporte de DFlash2 con modelo borrador permite medir el impacto de la decodificación especulativa en latencia y calidad dentro de pipelines de agentes multimodales.
- Prototipado de pipelines de agente con vLLM: el script serving/serve_vllm.sh con TP=2 facilita el despliegue en dos GPU para pruebas de integración con frameworks de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 mil millones de parámetros en safetensors de 54,7 GB, los pesos en FP16/BF16 requieren aproximadamente 55 GB de VRAM solo para pesos; el despliegue de referencia usa TP=2, es decir, dos GPU.
- GPU recomendadas: el script de serving asume dos GPU (CUDA_VISIBLE_DEVICES=0,1); por capacidad de memoria, encajan A100 80 GB, H100 80 GB o GPUs de 48 GB o más por unidad en configuración de dos tarjetas.
- GPU de consumo: no cabe en una única GPU de consumo de 24 GB en FP16; sería necesario cuantizar (por ejemplo, a 8 o 4 bits) para acercarse a ese rango, aunque no se documentan cuantizaciones oficiales en la información disponible.
- Opciones de despliegue: vLLM es el backend documentado (TP=2, modo non-thinking tool calling, DFlash2 opcional). No se mencionan llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: el autor afirma latencias inferiores a un segundo con decodificación especulativa DFlash2 activada; no se proporcionan cifras de throughput ni de latencia sin decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-RUA-27B-SFT | ~27,36 mil millones | no disponible | Agente robotico multimodal (SFT + VQA 50:50) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (modelo base) | ~27 mil millones (segun denominacion) | no disponible | Multimodal image-text-to-text generalista | no disponible en la informacion | Hugging Face |
| Alternativas especificas de robot-use agent | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo muy reciente y con nula tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente conocida.
- Es un checkpoint SFT: no se documenta RLHF, DPO ni evaluaciones de seguridad; el riesgo de alucinación en la planificación de acciones robóticas es relevante y exige salvaguardas externas en producción.
- El modo de tool calling documentado es non-thinking; no se detalla el comportamiento en modo razonamiento con etiquetas think.
- No se especifican idiomas soportados, longitud de contexto ni composición del dataset de entrenamiento, lo que dificulta evaluar sesgos y cobertura lingüística.
- En robótica, un error de acción puede tener consecuencias físicas: se recomienda validación, límites de seguridad y supervisión humana en el bucle.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de redistribuir o desplegar comercialmente.
- Los requisitos de memoria (unos 55 GB en FP16) excluyen el despliegue en una sola GPU de consumo sin cuantización, y no se ofrecen cuantizaciones oficiales.
- La latencia inferior a un segundo depende de activar DFlash2 con un modelo borrador; sin él, el rendimiento en tiempo real no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Haodong082399/Fast-RUA-27B-SFT
- Paper: https://arxiv.org/abs/2612.06021
- Página de proyecto: https://roboterax.github.io/Fast-RUA/
- Código: https://github.com/roboterax/Fast-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
