# HuggingFaceSwarms/SmolSwarm-9B

## Resumen

SmolSwarm-9B es un modelo de lenguaje de 9.409.813.744 parámetros desarrollado por HuggingFaceSwarms, obtenido por ajuste fino (SFT) a partir de Qwen/Qwen3.5-9B. Su rasgo diferencial es que está entrenado para colaborar con copias de sí mismo en enjambres multiagente: varios agentes reciben el mismo problema y trabajan en paralelo sobre un tablero de mensajes compartido, publicando planes y resultados parciales y verificando el trabajo de los demás con código. No existe un orquestador; los agentes se organizan solos en el tablero.

El entrenamiento se realizó por autodestilación: el modelo base Qwen3.5-9B se ejecutó en equipos de cuatro agentes sobre 4.703 problemas de matemáticas de competición y se conservaron los 4.119 transcripts en los que el equipo acertaba y los agentes colaboraban realmente (102,4 millones de tokens, 52,6 millones de tokens de pérdida de asistente). No se empleó un profesor más fuerte ni demostraciones humanas.

Es relevante porque demuestra que un modelo de 9B puede mejorar la eficiencia en tokens de enjambres pequeños: cuatro agentes SmolSwarm-9B alcanzan una precisión similar a dieciséis agentes Qwen3.5-9B con 4,7 veces menos tokens de salida. Conserva la arquitectura híbrida de Qwen3.5, con atención lineal Gated DeltaNet intercalada con atención completa en proporción 3:1, y el codificador de visión original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet de atención lineal intercalada con atención completa en proporción 3:1) más codificador de visión original |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de despliegue con vLLM; no se especifica en la model card como máximo oficial) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se sugiere bfloat16 en los ejemplos) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 18,8 GB) |

## Arquitectura y entrenamiento

SmolSwarm-9B parte de Qwen3.5-9B y mantiene su arquitectura híbrida: intercala capas de atención lineal Gated DeltaNet con capas de atención completa en una proporción 3:1, e incluye el codificador de visión original del modelo base. El modelo se entrenó y evaluó con las etiquetas think desactivadas (`enable_thinking=False`), y la model card recomienda mantener esa configuración.

El ajuste fino se hizo por autodestilación sobre el dataset FineSwarms-Math: se ejecutó Qwen3.5-9B en equipos de cuatro agentes sobre 4.703 problemas de matemáticas de competición y se filtraron los transcripts en los que el equipo llegaba a la respuesta correcta y los agentes colaboraban de forma efectiva, obteniendo 4.119 transcripts (102,4 millones de tokens, de los cuales 52,6 millones son tokens de pérdida de asistente). El entrenamiento utiliza SFT con TRL y un template de chat que preserva el prefijo: a diferencia del template original de Qwen3.5, mantiene los turnos anteriores tal como se renderizaron, de modo que una trayectoria multi-turno larga reutiliza la caché KV entre turnos. Los agentes interactúan con un tablero asíncrono (`post`, `read`, `wait`) y un sandbox con shell e intérprete de Python.

## Capacidades

- Generación de texto conversacional y razonamiento matemático de competición, con especial énfasis en problemas de tipo AoPS.
- Colaboración multiagente en enjambres: los agentes se coordinan mediante un tablero de mensajes compartido sin orquestador, publicando planes y resultados parciales.
- Verificación cruzada con código: los agentes pueden ejecutar Python en un sandbox para comprobar el trabajo propio y el de los compañeros.
- Soporte de tool calling y function calling: los agentes invocan el tablero y el intérprete como herramientas; en vLLM se habilita con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Capacidad multimodal heredada del modelo base: pipeline `image-text-to-text` y carga con `AutoModelForImageTextToText`, aunque el entrenamiento se centra en texto y matemáticas.
- Modo de pensamiento desactivado por defecto (`enable_thinking=False`), que es la configuración usada en entrenamiento y evaluación.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Resolución de problemas matemáticos de competición en equipo: se lanzan cuatro o más instancias del modelo sobre el mismo problema en un tablero compartido; cada agente propone un plan, verifica con Python y corrige solo cuando otro señala un error concreto. En AoPS-400, cuatro agentes alcanzan un 76,0% (Team@4) frente al 67,7% de cuatro agentes base.
- Enjambres escalables con presupuesto de tokens ajustado: el modelo está entrenado con equipos de cuatro pero las ganancias se mantienen en equipos de 8 y 16; cuatro agentes SmolSwarm-9B igualan la precisión de dieciséis agentes Qwen3.5-9B con 4,7 veces menos tokens de salida, lo que reduce coste en despliegues con muchos agentes.
- Pipelines de razonamiento verificado en producción: al integrar el intérprete de Python como herramienta, el modelo puede comprobar cálculos antes de responder, lo que resulta útil en tareas donde un error numérico es costoso.
- Evaluación y benchmarking de sistemas multiagente: el recetario completo (generación de datos, filtrado, entrenamiento y evaluación) está abierto en huggingface/smol-swarm, por lo que el modelo sirve como referencia reproducible para estudiar coordinación entre agentes.
- Asistentes de análisis con contexto largo: el template de chat que preserva el prefijo permite reutilizar la caché KV entre turnos en trayectorias agénticas largas, adecuado para sesiones multi-turno con historial extenso.
- Investigación en autodestilación: el dataset FineSwarms-Math y el modelo permiten estudiar cómo el filtrado de transcripts de colaboración exitosa mejora la eficiencia de enjambres pequeños sin profesor externo.

## Benchmarks y rendimiento

| Benchmark | SmolSwarm-9B | Qwen3.5-9B (equipo base) | Notas |
|---|---|---|---|
| AoPS-400 (Team@4) | 76,0% | 67,7% | Equipos de 4 agentes |
| AoPS-400 (agente único, mismo presupuesto de tokens) | 65,0% | no disponible | Comparación con un solo agente y el mismo total de tokens |
| SmallMath-600 (Team@4) | 85,2% | 80,5% | Benchmark no usado en entrenamiento |
| Latencia crítica derivada en AoPS-400 | ~2,5× más rápida que el agente único | no disponible | Respecto al agente único con el mismo presupuesto de tokens |

Además, en el barrido de tamaño de enjambre (figura de la model card), cuatro agentes SmolSwarm-9B alcanzan una precisión similar a dieciséis agentes Qwen3.5-9B con 4,7 veces menos tokens de salida por tarea. Las ganancias se mantienen en equipos de 8 y 16 agentes sobre AoPS. Los puntos de 4 agentes de ese barrido difieren ligeramente de los resultados Team@4 de la tabla porque provienen de un experimento separado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 19 GB solo para los pesos (9,41 mil millones de parámetros × 2 bytes), más la caché KV; el repositorio completo ocupa 18,8 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para el contexto completo de 262.144 tokens; en consumer, una RTX 4090 (24 GB) puede alojar los pesos en bfloat16 con margen reducido para la caché KV, y una RTX 3090 (24 GB) queda en el límite.
- Opciones de despliegue: Transformers v5 (requerido, con `AutoModelForImageTextToText`), vLLM (ejemplo oficial con `--max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras absolutas; la model card indica que cuatro agentes SmolSwarm-9B son aproximadamente 2,5 veces más rápidos en latencia crítica derivada que un agente único con el mismo presupuesto de tokens en AoPS-400.
- Ajustes de generación recomendados: los valores por defecto de `generation_config.json` (temperatura 1,0, top-p 1,0, top-k 40), que son los usados en todos los resultados reportados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B | 9,41B | 262.144 tokens (configuración de despliegue) | Ajuste fino para enjambres multiagente y matemáticas | Apache 2.0 | Hugging Face (5 descargas, 0 likes en el momento de la consulta) |
| Qwen3.5-9B (base) | 9B | no disponible en la información | Modelo base multimodal híbrido | no disponible en la información | Hugging Face |
| Otros modelos de 9B orientados a matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es con Qwen3.5-9B: mismo tamaño y arquitectura, pero SmolSwarm-9B mejora el rendimiento en equipo (76,0% frente a 67,7% en AoPS-400 con Team@4) y en un benchmark no visto (85,2% frente a 80,5% en SmallMath-600). No se han identificado en la información proporcionada otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3.5-9B, hereda los del modelo base, que no se detallan.
- Riesgo de alucinación: no se cuantifica; el diseño mitiga errores mediante verificación cruzada con código y la regla de cambiar la respuesta solo ante un error concreto señalado por otro agente.
- Limitaciones de idioma: el modelo está etiquetado solo para inglés; no se garantiza rendimiento en otros idiomas.
- Limitaciones de contexto: la longitud máxima oficial no se especifica en la model card; el valor de 262.144 tokens aparece únicamente como parámetro de despliegue en el ejemplo de vLLM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información proporcionada.
- Caveats para producción: requiere Transformers v5; se recomienda mantener `enable_thinking=False`, ya que el modelo se entrenó y evaluó así; el tool calling debe habilitarse explícitamente al servir con vLLM; el modelo está diseñado para funcionar en enjambres con tablero compartido y sandbox de Python, por lo que el rendimiento en modo agente único es inferior (65,0% frente a 76,0% en equipo en AoPS-400); el número de descargas y likes es muy bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Código del recetario: https://github.com/huggingface/smol-swarm
- Repositorio Legion: https://github.com/huggingface/legion
- Repositorio pi-swarm: https://github.com/huggingface/pi-swarm
- Blog (Space de vista previa): https://huggingface.co/spaces/HuggingFaceSwarms/smol-swarm-blog-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
