# microsoft/Sico-GUI-9B

## Resumen

Sico-GUI-9B es un agente multimodal de interfaz gráfica (GUI agent) especializado en Android, desarrollado por Microsoft Sico. Observa la pantalla del teléfono mediante capturas (screenshots) y emite acciones estructuradas —pulsar, escribir, desplazar, navegar o responder— para completar tareas de extremo a extremo en nombre del usuario. Es un modelo decoder-only multimodal (imagen y texto a texto) afinado a partir de Qwen3.5-9B.

El modelo forma parte de la familia Sico-GUI, publicada en cuatro tamaños (0,8B, 2B, 4B y 9B), y se entrenó mediante siete rondas de "co-evolución datos-modelo": las interacciones del modelo generan nuevas trayectorias que enriquecen el grafo de máquina de estados (SMG) de cada aplicación, produciendo a su vez más tareas y datos de entrenamiento para la siguiente ronda. Con 9.000 millones de parámetros y una ventana de contexto de 262.144 tokens, está pensado para gestionar historiales largos de pasos previos junto con la captura actual.

La relevancia del modelo reside en su enfoque de entrenamiento cerrado y en su rendimiento medido sobre AndroidWorld, donde alcanza una tasa de éxito del 61,5 % frente al 45,4 % de la base Qwen3.5-9B, con una mejora de +16,1 puntos. Se publica bajo licencia MIT, lo que facilita su integración en productos y pipelines propios.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (los resultados reportados usan bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de transformers; no se indica GGUF) |

## Arquitectura y entrenamiento

Sico-GUI-9B es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resúmenes de los pasos anteriores. Genera como salida un bloque de razonamiento y un resumen del paso, seguido de un bloque de llamada a herramienta con una acción JSON etiquetada en XML (por ejemplo, `{"action_type": "click", "coordinate": [500, 411]}`). Está afinado a partir de Qwen3.5-9B.

El entrenamiento se realizó entre octubre y noviembre de 2026 mediante siete rondas de co-evolución datos-modelo, con un coste computacional de 6–8 GPU NVIDIA H20 durante 4,5 días en total. En cada ronda, un modelo más fuerte explora trayectorias adicionales que enriquecen el grafo de máquina de estados (SMG) de cada aplicación, generando tareas de corrección y cobertura, así como datos sintéticos de capacidades para la ronda siguiente. El modelo se entrena contra un system prompt específico del harness de Sico-GUI, renderizado con `scale_factor=1000` por defecto, y requiere ese prompt para obtener los mejores resultados. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de acciones GUI estructuradas sobre Android: pulsar, escribir, desplazar, navegar y responder.
- Razonamiento previo a la acción: cada respuesta incluye un bloque de razonamiento y un resumen del paso antes de la llamada a herramienta.
- Comprensión de capturas de pantalla (visión) combinada con la tarea en texto e historial de pasos.
- Soporte de tool calling / function calling mediante bloques de acción JSON etiquetados en XML.
- Ejecución de tareas de varios pasos de extremo a extremo (agente multi-step).
- Modo thinking activable mediante `enable_thinking` en el chat template.
- Gestión de contexto largo para historiales de interacción extensos (hasta 262.144 tokens).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas en Android de extremo a extremo: el agente recibe una tarea en lenguaje natural y ejecuta la secuencia de pulsaciones y escritura necesaria sobre las aplicaciones del dispositivo, adecuado por su entrenamiento específico en AndroidWorld.
- Pruebas de regresión de aplicaciones móviles: se puede usar para recorrer flujos de usuario de forma automática y detectar fallos de interfaz, aprovechando su capacidad de razonar sobre capturas y emitir acciones reproducibles con temperatura 0.
- Asistencia a usuarios con movilidad reducida: el modelo traduce instrucciones verbales o escritas en acciones concretas sobre el teléfono, actuando en nombre del usuario.
- Agentes de atención al cliente en móvil: gestión de conversaciones multi-turno con contexto largo gracias a su ventana de 262.144 tokens, manteniendo el historial de pasos y el estado de la pantalla.
- Generación de datos de interacción para entrenamiento: el propio bucle de co-evolución permite que las trayectorias generadas por el modelo se reutilicen para refinar versiones posteriores, integrándose en pipelines de mejora continua.
- Investigación en agentes computer-use: sirve como referencia reproducible para experimentos de co-evolución datos-modelo y evaluación sobre AndroidWorld, con pesos abiertos y licencia MIT.
- Integración en orquestadores de agentes vía API compatible con OpenAI: el despliegue con vLLM expone un endpoint que puede conectarse a frameworks de agentes existentes.

## Benchmarks y rendimiento

Tasa de éxito (%) en AndroidWorld (116 tareas); media de tres ejecuciones del checkpoint final y de la base.

| Modelo | Qwen3.5 (base) | Sico-GUI | Δ |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

La model card incluye además una gráfica de la tasa de éxito de Sico-GUI-9B a lo largo de las siete rondas de entrenamiento (checkpoint seleccionado de cada ronda), pero no se proporcionan los valores numéricos de cada ronda en el texto disponible. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; en bf16 un modelo de 9B requiere del orden de 18 GB solo para pesos, más memoria para el contexto y las imágenes.
- GPU recomendadas: los resultados reportados se obtuvieron con vLLM 0.24.0 y Transformers 5.12.1; el entrenamiento usó 6–8 NVIDIA H20. No se especifican GPU de inferencia concretas.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; dependería de la cuantización, que no está documentada.
- Opciones de despliegue: vLLM 0.24.0 (`vllm serve microsoft/Sico-GUI-9B`), con endpoint compatible con OpenAI; descarga vía `hf download`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B | 9B | 262.144 | 61,5 % | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 % | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0 % | MIT | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | 45,4 % | no disponible | Hugging Face |

No se dispone en la información proporcionada de comparaciones con agentes GUI de otros desarrolladores.

## Limitaciones y advertencias

- Entrenado exclusivamente para Android; no se indica soporte para escritorio, iOS u otras plataformas.
- Idioma limitado al inglés según la model card; el rendimiento en otros idiomas no está garantizado.
- Requiere un system prompt específico del harness de Sico-GUI (renderizado con `scale_factor=1000`) para obtener los resultados reportados; usarlo sin ese prompt puede degradar el rendimiento.
- Riesgo de alucinación en la selección de acciones o coordenadas, con posibles pulsaciones erróneas sobre la interfaz.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales de uso responsable.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente y poca validación externa.
- No se documentan tipos de cuantización ni formatos GGUF, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.
- El tamaño del repo aparece como 0.0 GB, dato probablemente transitorio; conviene verificar la integridad de los pesos al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/Sico-GUI-9B
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- System prompt template: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Publicación de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
