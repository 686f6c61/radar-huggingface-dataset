# harness-hub/Inkling-2-Mini-dsh-adapted

## Resumen

Inkling-2-Mini-dsh-adapted es un adaptador LoRA sobre el modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por harness-hub. No es un modelo base, sino un ajuste fino orientado a un arnés de agentes concreto: DeepSeek Harness (dsh), en su versión 0.2.2-rc.1 y con esfuerzo de razonamiento alto. El adaptador se entrena mediante aprendizaje por refuerzo (GRPO asíncrono) con TRL, y su objetivo declarado no es mejorar la precisión del modelo base, sino reducir el coste computacional y el tiempo hasta resolver tareas de ingeniería de software.

La relevancia del artefacto está en su enfoque: el autor mide el rendimiento con presupuestos de tiempo reales sobre SWE-bench Pro (las 51 tareas más difíciles) y Terminal-Bench 2.1, y reporta que el adaptador resuelve el mismo número de tareas que el modelo base en menos tiempo (36,6 frente a 47,2 minutos en las tareas que ambos resuelven) y con menos tokens de salida (un 15 % menos en SWE-bench Pro y un 20 % menos en Terminal-Bench 2.1). Las diferencias de precisión (+2,0 y +1,1 puntos) no son estadísticamente significativas según los propios intervalos publicados.

El modelo base es multimodal (pipeline image-text-to-text), por lo que hereda capacidades de visión, y el adaptador se distribuye bajo licencia Apache 2.0. El repositorio es pequeño (0,1 GB), coherente con un adaptador LoRA, y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base multimodal thinkingmachines/Inkling-2-Mini (arquitectura del base no disponible) |
| Parametros totales | no disponible (el repositorio ocupa 0,1 GB; el tamaño del adaptador no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | 131k tokens en la configuración de evaluación (contexto del modelo base no disponible) |
| Tipos de cuantizacion | no disponible en la model card; existe un repositorio GGUF asociado para llama.cpp |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); también se ofrece GGUF en un repositorio aparte |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Librería | peft (entrenado con TRL) |
| Pipeline | image-text-to-text |
| Técnica de entrenamiento | RL con GRPO asíncrono |
| Salida máxima por turno (evaluación) | 32k tokens |
| Esfuerzo de razonamiento | high |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se entrena con TRL empleando GRPO asíncrono (async-grpo), una variante de aprendizaje por refuerzo con preferencias que optimiza recompensas sobre trayectorias de agente en lugar de sobre respuestas aisladas. El entrenamiento está específicamente orientado a que el modelo funcione como backend de DeepSeek Harness (dsh), un arnés de agentes distribuido como paquete npm, con esfuerzo de razonamiento alto. La model card incluye una sección de receta de entrenamiento y un bucket de trayectorias, aunque los detalles numéricos (número de pasos, tamaño del dataset, hiperparámetros del LoRA) no se exponen en el texto disponible.

La innovación técnica declarada no está en la arquitectura del adaptador, sino en el objetivo de optimización: reducir el trabajo por tarea resuelta. Los resultados indican que el adaptador escribe menos tokens por turno en lugar de dar menos turnos: las llamadas al modelo caen un 9 % en SWE-bench Pro y un 3 % en Terminal-Bench 2.1, mientras que los tokens de salida bajan un 15 % y un 20 % respectivamente. La evaluación se realizó con vLLM nightly (commit b976fff86af82c559b19aa676f52ea193eb0c188) cargando el adaptador como LoRA en tiempo de ejecución, sobre sandboxes de Hugging Face, con temperatura 1,0 y un máximo de 100 turnos de modelo.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo alto, heredado del modelo base.
- Capacidades multimodales de entrada imagen-texto, según el pipeline declarado (image-text-to-text).
- Ejecución de tareas de agente multi-paso dentro de un arnés (DeepSeek Harness), incluyendo uso de herramientas y edición de código.
- Resolución de tareas de ingeniería de software sobre repositorios reales (parches, tests, depuración).
- Operación en terminal y entornos de línea de comandos (Terminal-Bench 2.1).
- Acceso a red durante la evaluación: web fetch activado y búsqueda web desactivada; el adaptador llegó a descargar código fuente upstream para resolver una tarea de Terminal-Bench.
- Soporte de tool calling y function calling a través del proveedor compatible con OpenAI del arnés (openai-completions).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reparación automática de bugs en repositorios: el adaptador está entrenado para trabajar sobre tareas tipo SWE-bench, por lo que encaja en pipelines que reciben un issue, localizan el código relevante y generan un parche verificable con los tests del proyecto.
- Agentes de terminal para tareas de sistemas: con Terminal-Bench 2.1 como referencia, puede ejecutar comandos, inspeccionar entornos y depurar fallos en contenedores, lo que lo hace adecuado para automatizar tareas de administración y diagnóstico.
- Integración en CI/CD como agente de corrección: al reducir un 15 % los tokens de salida por tarea resuelta, baja el coste por ejecución en pipelines que lanzan agentes sobre cada pull request.
- Despliegue con vLLM como LoRA en tiempo de ejecución: permite servir el modelo base y cargar este adaptador dinámicamente, útil para alternar entre el comportamiento base y el adaptado sin duplicar pesos.
- Ejecución local con llama.cpp u Ollama mediante el repositorio GGUF asociado, para equipos que necesitan un agente de código sin depender de una API externa.
- Investigación en RL para agentes: la receta GRPO asíncrona y las trayectorias publicadas sirven como referencia para entrenar adaptadores sobre otros arneses o dominios.
- Evaluación comparativa de arneses: al estar medido bajo una configuración reproducible (dsh 0.2.2-rc.1, temperatura 1,0, 131k de contexto), es útil como punto de partida para comparar variantes de arnés o de presupuesto de tiempo.

## Benchmarks y rendimiento

| Benchmark | Presupuesto | Inkling-2-Mini | Inkling-2-Mini-dsh-adapted | Diferencia (puntos) |
|---|---|---|---|---|
| SWE-bench Pro (hard 51), pass@1 | 2 h | 66,0 % | 68,0 % | +2,0 ± 11,9 |
| Terminal-Bench 2.1, pass@1 | 1 h | 50,6 % | 51,7 % | +1,1 ± 8,8 |

| Trabajo por tarea resuelta | Tareas | Llamadas a herramienta | Tokens de salida | Minutos |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 29 | 74,9 → 68,8 (−8 %) | 46,4k → 39,5k (−15 %) | 47,2 → 36,6 (−23 %) |
| Terminal-Bench 2.1 | 37 | 27,1 → 26,2 (−3 %) | 19,9k → 15,9k (−20 %) | 17,7 → 15,7 (−11 %) |

Los intervalos son del 95 % sobre la diferencia pareada por tarea. Ninguna de las dos mejoras de precisión es significativa; la ganancia declarada es de eficiencia. En SWE-bench Pro, 5 tareas las resuelve solo el adaptador y 4 solo el base; en Terminal-Bench 2.1, 8 y 7 respectivamente. Por repositorio en SWE-bench Pro, mejoran openlibrary (37,5 % → 50,0 %), webclients (60 % → 80 %) y qutebrowser (75 % → 100 %), y empeoran flipt (42,9 % → 28,6 %) y navidrome (100 % → 67 %). En Terminal-Bench 2.1 por dificultad: fácil 75 % → 100 %, medio 58,5 % → 62,3 %, difícil 33,3 % → 26,7 %. Una de las resoluciones de Terminal-Bench usó código fuente upstream descargado de internet; sin esa tarea, ambos modelos resuelven el mismo número de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Inkling-2-Mini y de la cuantización elegida.
- GPU recomendadas: no disponibles. La evaluación se realizó en sandboxes de Hugging Face con vLLM nightly, sin especificar el hardware.
- Compatibilidad con GPU de consumo: no confirmada; existe un repositorio GGUF que sugiere viabilidad con llama.cpp, pero no se detallan requisitos.
- Opciones de despliegue: vLLM (carga del adaptador como LoRA en tiempo de ejecución), llama.cpp y GGUF, y fusión de pesos con PEFT para obtener un modelo completo.
- Latencia y throughput: la model card reporta tiempos por tarea bajo el arnés (36,6 minutos de media en las tareas resueltas de SWE-bench Pro y 15,7 en Terminal-Bench 2.1), pero no throughput de tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | no disponible | 131k en evaluación | 66,0 % | 50,6 % | no disponible |
| Inkling-2-Mini-dsh-adapted | adaptador LoRA | 131k en evaluación | 68,0 % | 51,7 % | Apache 2.0 |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada; la comparación solo es válida entre el modelo base y este adaptador bajo la misma configuración de evaluación.

## Limitaciones y advertencias

- Las mejoras de precisión (+2,0 y +1,1 puntos) no son estadísticamente significativas según los intervalos publicados; el beneficio real es de eficiencia, no de capacidad.
- Los resultados están medidos con una configuración muy concreta (dsh 0.2.2-rc.1, esfuerzo alto, temperatura 1,0, 131k de contexto, 32k de salida, una sola intento por tarea); no son extrapolables a otros arneses o temperaturas.
- El adaptador está especializado en el arnés DeepSeek Harness; su comportamiento fuera de él no está evaluado.
- El rendimiento empeora en algunos repositorios concretos (flipt, navidrome) y en tareas difíciles de Terminal-Bench 2.1 (33,3 % → 26,7 %).
- Una de las resoluciones de Terminal-Bench dependió de descargar código fuente de internet; con acceso a red restringido el resultado puede variar.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base ni del adaptador.
- El repositorio no registra descargas ni interacciones, lo que limita la validación independiente de los resultados.
- La licencia Apache 2.0 del adaptador no necesariamente cubre los términos del modelo base; conviene verificar la licencia de thinkingmachines/Inkling-2-Mini antes de uso comercial.
- El tamaño del adaptador (0,1 GB) y la falta de detalles de entrenamiento impiden reproducir la receta sin consultar el bucket de trayectorias y la sección de training de la model card.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted-GGUF
- Paquete DeepSeek Harness (npm): https://www.npmjs.com/package/@deepseek-ai/dsh
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Dataset SWE-bench Pro (hard 51): https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard51-harbor
