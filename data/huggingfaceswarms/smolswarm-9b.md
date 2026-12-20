# HuggingFaceSwarms/SmolSwarm-9B

## Resumen

SmolSwarm-9B es un modelo de lenguaje de 9.409.813.744 parámetros desarrollado por HuggingFaceSwarms, obtenido por ajuste fino (SFT) de Qwen/Qwen3.5-9B. Su propósito no es resolver tareas en solitario, sino actuar como miembro de un enjambre multiagente: varias copias del modelo reciben el mismo problema, publican planes y resultados parciales en un tablero de mensajes asíncrono y verifican el trabajo de los demás ejecutando código en un sandbox con shell e intérprete de Python. No existe un orquestador: los agentes se organizan entre sí.

El entrenamiento se realizó por autodestilación. El modelo base Qwen3.5-9B se ejecutó en equipos de cuatro agentes sobre 4.703 problemas de matemáticas de competición, y se conservaron los 4.119 transcripts en los que el equipo acertó y los agentes colaboraron realmente (102,4 millones de tokens, 52,6 millones de ellos con pérdida de asistente). No se empleó un profesor más potente ni demostraciones humanas.

La relevancia práctica está en la eficiencia: en AoPS-400, cuatro agentes SmolSwarm-9B alcanzan un 76,0 % (Team@4) frente al 67,7 % de cuatro agentes base, y superan a un agente único con el mismo presupuesto de tokens (65,0 %), con una latencia de camino crítico aproximadamente 2,5 veces menor. La mejora se mantiene en enjambres de 8 y 16 agentes aunque el entrenamiento se hizo solo con equipos de cuatro, y se transfiere a SmallMath-600 (85,2 % frente a 80,5 % del equipo base), un benchmark no visto durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida: Gated DeltaNet (atención lineal) intercalada con atención completa con compuertas en proporción 3:1, más el codificador de visión original |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (según la configuración de servicio con vLLM; no se especifica en la model card un valor formal distinto) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 18,8 GB) |

## Arquitectura y entrenamiento

El modelo conserva íntegramente la arquitectura híbrida de Qwen3.5-9B, que combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención completa con compuertas en una proporción 3:1, además del codificador de visión original que permite entrada de imagen y texto. El checkpoint mantiene la plantilla de chat con preservación de prefijo usada en el entrenamiento con TRL: a diferencia de la plantilla original de Qwen3.5, conserva los turnos anteriores tal como se renderizaron, de modo que una trayectoria multi-turno larga puede reutilizar la caché KV de un turno al siguiente.

El entrenamiento es de tipo SFT por autodistilación. Se ejecutó Qwen3.5-9B base en equipos de cuatro agentes sobre 4.703 problemas de matemáticas de competición; se filtraron los transcripts en los que el equipo llegó a la respuesta correcta y hubo colaboración efectiva, quedando 4.119 transcripts (102,4 millones de tokens, 52,6 millones de tokens con pérdida de asistente). No hubo RLHF ni DPO documentados. El modelo se entrenó y evaluó con las etiquetas think desactivadas (`enable_thinking=False`), y se recomienda mantener esa configuración. Los agentes interactúan con el tablero mediante las operaciones `post`, `read` y `wait`, y con el entorno mediante herramientas de shell e intérprete de Python.

## Capacidades

- Generación de texto y razonamiento matemático de competición (nivel AoPS), con verificación cruzada entre agentes.
- Colaboración multiagente en tablero asíncrono: publicación de planes, resultados parciales y revisión del trabajo ajeno.
- Uso de herramientas (tool calling / function calling) para el tablero y el intérprete de Python; el servicio con vLLM requiere `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Ejecución de código en sandbox con shell e intérprete de Python para comprobar cálculos.
- Razonamiento multi-paso dentro de trayectorias de agente largas, con reutilización de caché KV entre turnos gracias a la plantilla con preservación de prefijo.
- Capacidad de visión heredada del codificador de Qwen3.5-9B (pipeline `image-text-to-text`).
- Modo de razonamiento desactivado por defecto (`enable_thinking=False`), que es el régimen de entrenamiento y evaluación recomendado.
- Multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Resolución colaborativa de problemas matemáticos de competición: lanzar un enjambre de 4 agentes sobre un problema de AoPS y dejar que publiquen planes, comprueben con Python y corrijan errores concretos; el modelo está entrenado exactamente para ese protocolo y obtiene 76,0 % Team@4 en AoPS-400.
- Verificación de cálculos en pipelines de datos: usar el agente como revisor que ejecuta código en sandbox para validar derivaciones o resultados numéricos antes de publicarlos, aprovechando que cada agente solo cambia su respuesta ante un error concreto señalado por otro.
- Sistemas de tutoría o generación de soluciones paso a paso: desplegar un agente único con `enable_thinking=False` para producir explicaciones matemáticas verificadas, con la opción de escalar a equipo de cuatro cuando la precisión importa más que el coste.
- Orquestación sin orquestador en entornos de agentes: integrar el modelo como trabajador en frameworks de enjambre (smol-swarm, legion, pi-swarm) donde los agentes se coordinan mediante un tablero compartido en lugar de un planificador central.
- Evaluación comparativa de estrategias de escalado: usar el checkpoint como referencia para medir la relación precisión/tokens entre 1, 4, 8 y 16 agentes, dado que el modelo mantiene las ganancias hasta 16 agentes pese a entrenarse con 4.
- Servicio de inferencia compatible con OpenAI: desplegar con vLLM (`--max-model-len 262144`, parser de razonamiento `qwen3`) y consumir desde clientes OpenAI para tareas de razonamiento con tool calling en producción.
- Procesamiento de entradas con imagen y texto: aprovechar el codificador de visión heredado para tareas que combinen diagramas o figuras con razonamiento textual, aunque no se documenta entrenamiento específico en visión.

## Benchmarks y rendimiento

| Benchmark | Configuracion | SmolSwarm-9B | Qwen3.5-9B base | Notas |
|---|---|---|---|---|
| AoPS-400 | Team@4 | 76,0 % | 67,7 % | Mejora de +8,3 puntos con 4 agentes |
| AoPS-400 | Agente unico, mismo presupuesto de tokens | no disponible | 65,0 % | SmolSwarm-9B Team@4 lo supera y es ~2,5x más rápido en latencia de camino crítico |
| SmallMath-600 | Team@4 | 85,2 % | 80,5 % | Benchmark no visto en entrenamiento |
| AoPS Bench (barrido de tamano de enjambre) | 4 vs 16 agentes | 4 agentes SmolSwarm-9B ≈ 16 agentes Qwen3.5-9B | — | Con 4,7x menos tokens de salida por tarea; figura de un barrido separado, los puntos de 4 agentes difieren ligeramente de Team@4 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Con 9,41 mil millones de parámetros en bfloat16, los pesos ocupan aproximadamente 18,8 GB, por lo que se necesita al menos ese margen más la caché KV para el contexto configurado (hasta 262.144 tokens en vLLM).
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo oficial usa `dtype=torch.bfloat16` en CUDA y el servicio con vLLM.
- Cabe en GPU de consumo: no disponible; no se documenta soporte ni rendimiento en GPU de consumo.
- Opciones de despliegue: Transformers v5 (`AutoModelForImageTextToText`, `AutoTokenizer`) y vLLM (`vllm serve HuggingFaceSwarms/SmolSwarm-9B --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; se indica que el Team@4 de SmolSwarm-9B tiene una latencia de camino crítico aproximadamente 2,5 veces menor que un agente único con el mismo presupuesto de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AoPS-400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B | 9,41 B | 262.144 tokens (config. vLLM) | 76,0 % Team@4 | Apache 2.0 | Hugging Face, safetensors |
| Qwen3.5-9B (base) | 9 B | no disponible | 67,7 % Team@4; 65,0 % agente único con mismo presupuesto | no disponible en la información | Hugging Face |
| Otros modelos de 9 B orientados a matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es únicamente con su modelo base Qwen3.5-9B, del que hereda arquitectura, codificador de visión y plantilla de chat (modificada para preservar prefijos). No se han proporcionado datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; el diseño mitiga errores mediante verificación cruzada con código entre agentes, pero no elimina el riesgo en uso de agente único.
- Limitaciones de idioma: el modelo declara únicamente inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse.
- Modo de razonamiento: entrenado y evaluado con `enable_thinking=False`; se recomienda no activarlo, y los resultados publicados usan temperatura 1.0, top-p 1.0 y top-k 40.
- Dependencia de versión: requiere una versión reciente de Transformers v5 por la arquitectura Qwen3.5.
- Entrenamiento restringido a matemáticas de competición y a equipos de cuatro agentes; el rendimiento fuera de ese dominio y en enjambres de otro tamano no está garantizado, aunque se reporta que las ganancias se mantienen en 8 y 16 agentes en AoPS.
- Para uso multiagente en producción es imprescindible habilitar tool calling en el servidor (vLLM con `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`), ya que los agentes llaman al tablero y al intérprete como herramientas.
- El ejemplo de la model card usa un contexto de servicio de 262.144 tokens, pero no se especifica el contexto máximo de entrenamiento ni el comportamiento más allá de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Blog: https://huggingface.co/blog/smolswarm
- Código de receta (generación de datos, filtrado, entrenamiento y evaluación): https://github.com/huggingface/smol-swarm
- Legion: https://github.com/huggingface/legion
- pi-swarm: https://github.com/huggingface/pi-swarm
