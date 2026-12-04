# harness-hub/Qwen3.8-27B-hermes-adapted

## Resumen

Qwen3.8-27B-hermes-adapted es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por harness-hub y entrenado con aprendizaje por refuerzo (GRPO asíncrono) para funcionar como el modelo subyacente del agente Hermes Agent de Nous Research en tareas de ingeniería de software y terminal. No es un modelo completo: el repositorio (0,7 GB) contiene únicamente los pesos del adaptador en formato PEFT/safetensors, que deben combinarse con el modelo base de 27.000 millones de parámetros para su uso.

El objetivo del adaptador es reducir el coste de inferencia manteniendo la precisión en tareas agénticas de resolución de incidencias y operación de terminal. Según la model card, con el modo de razonamiento desactivado iguala el rendimiento del modelo base con razonamiento máximo (xhigh) en el mismo entorno de evaluación: 43,1 % frente a 45,1 % en SWE-bench Pro (hard 51) y 58,8 % frente a 58,8 % en Terminal-Bench 2.1, generando entre 3,5 y 4,4 veces menos tokens por tarea.

Es relevante porque demuestra una vía práctica de especialización de un modelo generalista de 27B mediante RL sobre trayectorias de agente, con licencia Apache 2.0 y disponibilidad de pesos GGUF para despliegue local. La evaluación se realizó con una ventana de contexto de 131.072 tokens, pensamiento desactivado y muestreo a temperatura 0,8 con top-p 1,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; el adaptador no define arquitectura propia |
| Parametros totales | 27.000 millones en el modelo base; el adaptador LoRA ocupa 0,7 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en la evaluacion; el limite nativo depende del modelo base (no disponible) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (harness-hub/Qwen3.8-27B-hermes-adapted-GGUF); niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros con torre de visión (el pipeline declarado es image-text-to-text, aunque la evaluación se hizo solo con texto y la torre de visión no se sirve). El adaptador en sí es un LoRA entrenado con TRL y GRPO asíncrono (async-grpo), una variante de optimización por política proximal con recompensas verificables agrupadas que permite generar trayectorias de agente en paralelo y actualizar el modelo de forma asíncrona.

Los datos de entrenamiento provienen de cuatro conjuntos publicados por el propio autor: harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. No se especifica el número de tokens ni la composición exacta del dataset. La innovación principal es el enfoque de "harness adapter": especializar el modelo para un arnés de agente concreto (Hermes Agent, con sus herramientas execute_code, terminal, read_file) mediante RL sobre tareas de software reales, priorizando la eficiencia en turnos y tokens frente al razonamiento extendido.

## Capacidades

- Generación de texto y razonamiento multi-paso en tareas de ingeniería de software: localización de fallos, edición de código y verificación de parches.
- Operación de terminal: ejecución de comandos de shell, inspección de ficheros y depuración iterativa dentro del bucle del agente.
- Uso de herramientas (tool calling) integrado con el conjunto de herramientas de Hermes Agent (execute_code, terminal, read_file).
- Comportamiento agéntico eficiente: resuelve tareas en menos turnos y con aproximadamente la mitad de tokens generados que el modelo base en las tareas que ambos resuelven.
- Modo de razonamiento (thinking) disponible a través de la plantilla de chat del modelo base, con nivel de esfuerzo xhigh; la recomendación del autor es mantenerlo desactivado bajo Hermes Agent.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el pipeline declara image-text-to-text, pero la torre de visión no se sirve en la evaluación descrita.

## Casos de uso

- Resolución automática de incidencias en repositorios: el adaptador puede recibir un issue, explorar el código con herramientas de lectura y ejecución, aplicar un parche y validarlo contra los tests del proyecto, con un presupuesto de 100 pasos por tarea como el usado en SWE-bench Pro.
- Agente de terminal para tareas de administración y depuración: ejecuta comandos, interpreta la salida y corrige su rumbo en bucles cortos (mediana de 8 turnos frente a 21 del base en Terminal-Bench 2.1), lo que reduce el coste por tarea.
- Integración en pipelines de CI/CD: como componente de un agente que reproduce fallos de build, propone parches y los verifica antes de abrir una pull request, aprovechando la licencia Apache 2.0 para uso comercial.
- Asistente de desarrollo en IDE o CLI: al mantener precisión con pensamiento desactivado, encaja en entornos interactivos donde la latencia y el gasto de tokens importan más que el razonamiento extendido.
- Automatización de tareas de mantenimiento de código (refactors acotados, actualización de dependencias, corrección de tests rotos) mediante el arnés Hermes Agent y su conjunto de herramientas.
- Evaluación e investigación en RL para agentes: el adaptador y sus datasets asociados sirven como punto de partida para reproducir el recetario de "harness adapters" y experimentar con GRPO asíncrono sobre tareas verificables.
- Despliegue local con llama.cpp u Ollama usando los pesos GGUF, para equipos que necesiten un agente de código sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados bajo el arnés Hermes Agent, un intento por tarea, presupuesto de 100 pasos, contexto de 131.072 tokens, pensamiento desactivado salvo indicación, muestreo a temperatura 0,8 y top-p 1,0.

| Benchmark | Qwen3.8-27B | Qwen3.8-27B, thinking | hermes-adapted | hermes-adapted, thinking |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 45,1 % | 43,1 % | 51,0 % |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % | 58,8 % | 57,6 % |

Resultados aparcados frente al modelo base, pensamiento desactivado:

| Benchmark | Tareas | Base | Adaptador (paso 160) | Diferencia (puntos) | Nuevas resueltas / perdidas |
|---|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 51 | 29,4 % | 43,1 % | +13,7 ± 13,3 | 10 / 3 (p = 0,092) |
| Terminal-Bench 2.1 | 85 | 44,7 % | 58,8 % | +14,1 ± 11,4 | 19 / 7 (p = 0,029) |

El autor advierte que estas cifras no son comparables con las publicadas en la model card de Qwen3.8-27B, que emplea otros arneses (Terminus, Claude Code), razonamiento a máximo esfuerzo y presupuestos mayores.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,7 GB, pero la inferencia requiere cargar el modelo base Qwen3.8-27B completo.
- VRAM estimada para el modelo base en BF16: en torno a 54 GB de pesos más caché KV; en cuantización de 8 bits, aproximadamente 27-30 GB; en 4 bits, aproximadamente 14-16 GB (estimaciones según el tamaño, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) viable con cuantización de 8 o 4 bits y contexto reducido.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) solo con cuantización agresiva y ventanas de contexto moderadas.
- Opciones de despliegue: vLLM, transformers con PEFT, llama.cpp y pesos GGUF; el autor documenta el uso con Hermes Agent, transformers, llama.cpp y la fusión del adaptador con PEFT.
- Latencia y throughput: no disponibles de forma explícita; la model card destaca una reducción de 3,5 a 4,4 veces en tokens generados por tarea, lo que se traduce directamente en menor coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted (pensamiento off) | 27B (LoRA) | 131.072 en evaluación | 43,1 % | 58,8 % | Apache 2.0 |
| Qwen3.8-27B (base, pensamiento off) | 27B | 131.072 en evaluación | 29,4 % | 44,7 % | Apache 2.0 |
| Qwen3.8-27B (base, pensamiento xhigh) | 27B | 131.072 en evaluación | 45,1 % | 58,8 % | Apache 2.0 |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar Qwen3.8-27B, con el coste de almacenamiento y VRAM asociado.
- Los resultados están medidos exclusivamente bajo el arnés Hermes Agent; el rendimiento puede degradarse con otras herramientas, plantillas o formatos de prompt.
- La mejora en SWE-bench Pro no alcanza significación estadística en la prueba de signos aparcada (p = 0,092); la de Terminal-Bench 2.1 sí (p = 0,029).
- Con pensamiento activado, el rendimiento bajo Hermes Agent se ve limitado por la ventana de contexto: muchas sesiones se quedaron sin contexto según el autor.
- La torre de visión no se sirve en la evaluación; no hay evidencia de rendimiento multimodal.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de ingeniería de software y terminal.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la interpretación de salidas de comandos y APIs poco comunes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B por separado.
- Las cifras de la model card no son comparables con las de la model card del modelo base, que usa otros arneses y presupuestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Pesos GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de Hermes Agent: https://github.com/NousResearch/hermes-agent
- Blog de recetario (harness adapters): https://huggingface.co/blog/harness-adapters-at-scale
- Dataset SWE-bench Pro hard 51: https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset de adaptadores: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
