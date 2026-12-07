# harness-hub/Inkling-2-Mini-opencode-adapted

## Resumen

Inkling-2-Mini-opencode-adapted es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario harness-hub. El adaptador se ha entrenado con aprendizaje por refuerzo (GRPO asincrono, via TRL) para funcionar especificamente como el modelo que hay detras del agente de codigo OpenCode. No es un modelo independiente: es un conjunto de pesos delta (0,1 GB) que debe cargarse o fusionarse sobre el modelo base para tener efecto.

El problema que aborda es la brecha entre un modelo multimodal de proposito general y un agente de ingenieria de software que opera en terminal y repositorios reales. Segun la model card, el adaptador mejora el pass@1 en SWE-bench Pro (hard 51) del 47,1 % al 64,7 % con el mismo presupuesto de 2 horas por tarea, y reduce el trabajo necesario por tarea resuelta en Terminal-Bench 2.1 (19 % menos llamadas a herramientas, 30 % menos tokens de salida, 28 % menos tiempo).

Es relevante ahora porque demuestra que un ajuste LoRA ligero con RL, orientado a un harness concreto (OpenCode), puede aportar una mejora sustancial en tareas agénticas de codigo sin reentrenar el modelo base ni cambiar su licencia Apache 2.0. La ficha se centra en el adaptador; los datos del modelo base que no aparecen en la informacion proporcionada se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en safetensors; el base no reporta cifra en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.000 tokens (contexto usado en la evaluacion) |
| Tipos de cuantizacion | No disponible en la model card; existe una version GGUF en el repo hermano para llama.cpp |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con TRL mediante GRPO y GRPO asincrono (async-grpo), un esquema de RL que genera trayectorias de agente de forma paralela y las usa para optimizar la politica. El pipeline declarado es image-text-to-text, heredado del modelo base multimodal, aunque la evaluacion publicada se ha hecho en un entorno solo texto (OpenCode headless). El entrenamiento esta orientado a un harness concreto: OpenCode 2.2.7 como proveedor compatible con OpenAI, con las herramientas de busqueda web, fetch, subagentes y preguntas desactivadas, razonamiento por defecto, temperatura 1.0, contexto de 131k tokens y un maximo de 100 turnos del modelo.

La innovacion principal no esta en la arquitectura del transformer subyacente (no documentada aqui), sino en el enfoque de adaptacion: RL sobre trayectorias reales de un agente de codigo para reducir turnos, tokens y tiempo por tarea resuelta, ademas de mejorar la tasa de exito. El adaptador se sirve como LoRA en tiempo de ejecucion en vLLM o se fusiona con PEFT; tambien hay una version GGUF para llama.cpp. Los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo DPO adicional) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de codigo y resolucion de tareas de ingenieria de software en repositorios reales (parches, correccion de bugs, edicion multiarchivo).
- Operacion como agente en terminal: ejecucion de comandos, lectura y escritura de ficheros, iteracion multi-paso.
- Tool calling / function calling dentro del ecosistema OpenCode (herramientas de edicion, shell y lectura).
- Razonamiento multi-paso con un maximo configurable de turnos (100 en la evaluacion).
- Capacidad multimodal heredada del base (pipeline image-text-to-text), aunque no evaluada en esta ficha.
- Modo de razonamiento con esfuerzo por defecto configurable por el harness.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el adaptador resuelve el 64,7 % de las tareas de SWE-bench Pro (hard 51) con 2 horas por tarea, lo que lo hace adecuado para pipelines de triaje y parcheo de issues en proyectos con tests automatizados.
- Agente de terminal para tareas de administracion y depuracion: en Terminal-Bench 2.1 mantiene el 57,3 % de exito con un 28 % menos de tiempo por tarea resuelta (18,1 a 13,0 minutos), util para automatizar tareas de shell repetitivas.
- Integracion en CI/CD como agente de correccion: al reducir un 30 % los tokens de salida por tarea resuelta en Terminal-Bench 2.1, baja el coste por ejecucion en pipelines que lanzan el agente sobre fallos de build.
- Asistente de desarrollo dentro de OpenCode: el adaptador esta entrenado contra ese harness concreto, por lo que es la opcion natural para equipos que ya usan OpenCode como CLI de codigo.
- Migracion y refactorizacion guiadas por tests: las mejoras por repositorio en SWE-bench Pro (openlibrary 12,5 % a 50 %, qutebrowser 50 % a 100 %, webclients 40 % a 80 %) indican buen comportamiento en bases de codigo con suite de pruebas clara.
- Despliegue economico en produccion: al ser un LoRA de 0,1 GB, se puede cargar en tiempo de ejecucion sobre el base en vLLM y servir varias variantes del adaptador sin duplicar el modelo completo en VRAM.
- Ejecucion local con llama.cpp: la version GGUF permite probar el adaptador en entornos sin GPU de datacenter, aunque el rendimiento alli no esta documentado.

## Benchmarks y rendimiento

| Benchmark | Presupuesto | Inkling-2-Mini (base) | Adaptador | Diferencia (puntos) |
|---|---|---|---|---|
| SWE-bench Pro (hard 51), pass@1 | 2 h | 47,1 % | 64,7 % | +17,6 ± 13,1 |
| Terminal-Bench 2.1, pass@1 | 1 h | 56,1 % | 57,3 % | +1,2 ± 7,2 |

Trabajo por tarea resuelta (medias sobre las tareas que ambos resuelven):

| Benchmark | Tareas | Llamadas a herramientas | Tokens de salida | Minutos |
|---|---|---|---|---|
| SWE-bench Pro (hard 51) | 22 | 53,4 a 53,4 (0 %) | 35,9k a 30,9k (−14 %) | 29,1 a 25,7 (−12 %) |
| Terminal-Bench 2.1 | 42 | 28,6 a 23,2 (−19 %) | 19,1k a 13,3k (−30 %) | 18,1 a 13,0 (−28 %) |

Detalles de la evaluacion: OpenCode 2.2.7 headless, sin busqueda ni fetch web, temperatura 1.0, contexto de 131k tokens, maximo 100 turnos, vLLM nightly con LoRA en tiempo de ejecucion, sandboxes de Hugging Face, un intento por tarea. En SWE-bench Pro el adaptador gana 11 tareas y pierde 2 (test de signos p = 0,02); en Terminal-Bench 2.1 gana 5 y pierde 4. Una de las resoluciones de Terminal-Bench 2.1 (fix-ocaml-gc) uso codigo fuente upstream descargado durante la tarea; sin ella, ambos modelos resuelven el mismo numero de tareas.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Inkling-2-Mini, cuyo tamano no se detalla en la informacion proporcionada. El adaptador en si ocupa 0,1 GB.
- GPU recomendadas: no disponibles; la evaluacion se hizo en sandboxes de Hugging Face con vLLM nightly, sin especificar GPU.
- Compatibilidad con GPU de consumo: no confirmada; la existencia de una version GGUF sugiere que puede ejecutarse en llama.cpp, pero no hay cifras de VRAM ni de velocidad.
- Opciones de despliegue: vLLM (LoRA en tiempo de ejecucion), llama.cpp (via GGUF), fusion con PEFT para generar un modelo completo. TGI, Ollama y otros no se mencionan.
- Latencia y throughput: no disponibles como metricas absolutas; la model card reporta reducciones relativas de tiempo por tarea resuelta (28 % menos en Terminal-Bench 2.1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Pro (hard 51) | Terminal-Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini-opencode-adapted | No disponible (LoRA sobre Inkling-2-Mini) | 131k | 64,7 % | 57,3 % | Apache 2.0 |
| Inkling-2-Mini (base) | No disponible | 131k | 47,1 % | 56,1 % | No disponible en esta ficha |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada; la comparativa se limita al par base/adaptador evaluado en la propia model card.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar thinkingmachines/Inkling-2-Mini y aplicar el LoRA o fusionarlo con PEFT.
- Los resultados estan medidos exclusivamente bajo OpenCode 2.2.7 con un conjunto concreto de herramientas desactivadas; el comportamiento puede degradarse en otros harnesses o con busqueda web activa.
- La mejora en Terminal-Bench 2.1 (+1,2 puntos) no es estadisticamente significativa (intervalo ±7,2); solo SWE-bench Pro muestra una mejora clara (+17,6 ± 13,1, p = 0,02).
- El intervalo de confianza de SWE-bench Pro es amplio (±13,1 puntos) sobre 51 tareas y un solo intento por tarea; conviene tratarlo como estimacion, no como valor exacto.
- Una de las tareas resueltas en Terminal-Bench 2.1 uso codigo fuente upstream descargado durante la ejecucion; sin ese acceso, la ventaja sobre el base desaparece en ese benchmark.
- En Terminal-Bench 2.1 el adaptador baja del 100 % al 75 % en las tareas faciles (4 tareas), lo que sugiere posibles regresiones en casos simples.
- El pipeline declarado es image-text-to-text, pero la evaluacion publicada es solo texto; el rendimiento multimodal del adaptador no esta medido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; aplican los del modelo base.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por separado (su licencia no aparece en esta informacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted-GGUF
- OpenCode: https://opencode.ai
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
- Dataset SWE-bench Pro (hard 51): https://huggingface.co/datasets/harness-hub/swebench-pro-v2-hard
