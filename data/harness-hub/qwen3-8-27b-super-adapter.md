# harness-hub/Qwen3.8-27B-super-adapter

## Resumen

El super-adapter de Qwen3.8-27B es un adaptador LoRA publicado por harness-hub que se monta sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo entrenado desde cero: es el resultado de fusionar (merge, sin entrenamiento adicional) tres adaptadores especializados, cada uno entrenado con aprendizaje por refuerzo (GRPO asincrono mediante TRL) dentro de un harness de agente de codigo distinto: pi, Hermes Agent y OpenCode. El objetivo es disponer de un unico adaptador que funcione razonablemente bien en los tres entornos, en lugar de tener que elegir un especialista por harness.

El modelo resuelve un problema practico de despliegue: los adaptadores especializados rinden muy bien en su propio harness pero pierden capacidad en los demas, mientras que el super-adapter busca un rendimiento equilibrado. Segun la model card, con el modo thinking activado supera al modelo base en cinco de las seis parejas harness-benchmark y empata en la sexta, con una media de pass@1 que pasa del 55,5% al 63,5% en SWE-bench Pro y Terminal-Bench 2.1, y ademas reduce entre un 19% y un 48% el numero de llamadas a herramientas por tarea.

La relevancia actual reside en que demuestra que el RL dentro de harnesses reales de agentes (con entorno de terminal y edicion de codigo) produce ganancias transferibles entre herramientas, y que el merge de adaptadores es una via viable para consolidar especialistas. El repositorio pesa 1,9 GB y se distribuye bajo licencia Apache 2.0. El modelo base es multimodal (pipeline image-text-to-text), aunque en los experimentos publicados la torre de vision no se sirve y las evaluaciones son solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; merge de tres adaptadores |
| Parametros totales | no disponible (el adaptador pesa 1,9 GB; el modelo base es de 27B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 131.072 tokens en las evaluaciones publicadas |
| Tipos de cuantizacion | no disponible en la model card (existe repositorio GGUF asociado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA compatible con PEFT que se aplica sobre Qwen3.8-27B. Cada uno de los tres adaptadores que se fusionan se entreno con aprendizaje por refuerzo GRPO asincrono usando TRL, dentro de un harness concreto (pi, Hermes Agent, OpenCode) y sobre tareas de ingenieria de software y de terminal. Los datasets citados son harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. El merge final no implica entrenamiento adicional: es una combinacion de pesos de los tres adaptadores especializados.

La innovacion principal es metodologica: entrenar con RL dentro del harness real de agente (con acceso a terminal, herramientas y bucles multi-paso) y luego consolidar los especialistas en un unico adaptador. Las evaluaciones se realizaron con un presupuesto de 100 pasos, ventana de contexto de 131.072 tokens, solo texto (sin torre de vision), temperatura 0,8 y top-p 1,0, bajo el modo thinking por defecto (esfuerzo `xhigh`). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta de los datasets.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think) con esfuerzo de razonamiento configurable.
- Resolucion de tareas de ingenieria de software: edicion de codigo, parcheo de repositorios y comprension de bases de codigo, evaluado en SWE-bench Pro.
- Ejecucion de tareas de terminal y linea de comandos, evaluado en Terminal-Bench 2.1.
- Uso de herramientas (tool calling) dentro de harnesses de agente, con reduccion del numero de llamadas por tarea respecto al modelo base.
- Razonamiento multi-paso y comportamiento agentico en bucles largos (hasta 100 pasos en las evaluaciones).
- Compatibilidad con tres harnesses distintos de forma simultanea (pi, Hermes Agent, OpenCode).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no se sirve ni se evalua en los resultados publicados.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo en produccion sobre OpenCode: el adaptador mejora el pass@1 en SWE-bench Pro del 47,1% al 66,7% con thinking activado y reduce un 31% las llamadas a herramientas, lo que abarata cada tarea en tokens y latencia.
- Automatizacion de tareas de terminal y DevOps: con Terminal-Bench 2.1 como referencia, el adaptador sube del 54,7% al 58,1% en OpenCode y del 52,9% al 57,6% en pi, adecuado para pipelines que ejecutan comandos y corrigen errores de forma autonoma.
- Despliegue multi-harness con un unico adaptador: equipos que alternan entre pi, Hermes Agent y OpenCode pueden mantener una sola version del adaptador en lugar de tres especialistas, simplificando el versionado y el almacenamiento.
- Reparacion automatizada de issues en repositorios: el modelo puede recibir un fallo, inspeccionar el codigo, aplicar un parche y verificar con tests, aprovechando la ventana de 131.072 tokens para contexto de repositorio amplio.
- Integracion en CI/CD como agente de correccion: ante un test roto, el agente lee los logs, localiza el archivo afectado y propone un parche, con menos llamadas a herramientas que el modelo base (entre un 19% y un 48% menos).
- Investigacion sobre RL y agentes: sirve como punto de partida reproducible para estudiar la transferencia de adaptadores entre harnesses y el efecto del merge de especialistas.
- Evaluacion comparativa de harnesses: util para medir como un mismo modelo se comporta en pi, Hermes Agent y OpenCode bajo condiciones identicas.

## Benchmarks y rendimiento

Resultados publicados en la model card. Modo thinking activado (esfuerzo `xhigh`), una tentativa por tarea, presupuesto de 100 pasos, contexto de 131.072 tokens, solo texto.

| Harness | Benchmark | Base (thinking) | Super-adapter (thinking) | Diferencia (puntos) | Cambio en llamadas a herramientas |
|---|---|---|---|---|---|
| pi | SWE-bench Pro (hard 51) | 74,5% | 74,5% | +0,0 ± 13,4 | −48% |
| Hermes Agent | SWE-bench Pro (hard 51) | 45,1% | 60,8% | +15,7 ± 15,9 | −36% |
| OpenCode | SWE-bench Pro (hard 51) | 47,1% | 66,7% | +19,6 ± 16,5 | −31% |
| pi | Terminal-Bench 2.1 | 52,9% | 57,6% | +4,7 ± 9,8 | −25% |
| Hermes Agent | Terminal-Bench 2.1 | 58,6% | 64,4% | +5,7 ± 10,8 | −19% |
| OpenCode | Terminal-Bench 2.1 | 54,7% | 58,1% | +3,5 ± 8,2 | −22% |

Media de pass@1 en las seis parejas: 55,5% (base) frente a 63,5% (super-adapter). En el computo conjunto de las seis parejas, 67 tareas resueltas de nuevo frente a 37 perdidas (p = 0,004).

Modo thinking desactivado (frente al modelo base sin thinking):

| Harness | Benchmark | Base | Super-adapter | Diferencia (puntos) |
|---|---|---|---|---|
| pi | SWE-bench Pro (hard 51) | 40,0% | 46,0% | +6,0 ± 14,2 |
| Hermes Agent | SWE-bench Pro (hard 51) | 29,4% | 47,1% | +17,6 ± 15,2 |
| OpenCode | SWE-bench Pro (hard 51) | 35,3% | 45,1% | +9,8 (dato parcial en la informacion) |
| pi | Terminal-Bench 2.1 | 40,0% | 48,2% | +8,2 |
| Hermes Agent | Terminal-Bench 2.1 | 44,7% | 55,3% | +10,6 |
| OpenCode | Terminal-Bench 2.1 | 47,6% | 52,4% | +4,8 |

Media sin thinking: 39,5% (base) frente a 49,0% (super-adapter); 71 tareas resueltas de nuevo frente a 34 perdidas (p < 0,001). Nota: los autores advierten que estas cifras no son comparables con las de la model card de Qwen3.8-27B, que usa otros harnesses (Terminus, Claude Code), presupuestos mayores y el SWE-bench Pro completo.

## Requisitos de hardware

- El adaptador ocupa 1,9 GB, pero la inferencia requiere cargar el modelo base Qwen3.8-27B completo.
- VRAM estimada para el modelo base: aproximadamente 54 GB en FP16/BF16; en torno a 16-20 GB en cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o similar para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) solo con cuantizacion agresiva y contexto reducido; el contexto de 131.072 tokens exige bastante mas memoria.
- Despliegue: vLLM (recomendado en la model card), llama.cpp y Ollama mediante el repositorio GGUF asociado; TGI no se menciona.
- Latencia y throughput: no disponibles. La model card si reporta una reduccion de llamadas a herramientas por tarea (19-48% con thinking, 53-73% sin thinking), lo que reduce el coste total por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter | 27B (base) + LoRA | 131.072 tokens (evaluacion) | Media pass@1 63,5% con thinking en seis parejas harness-benchmark | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.8-27B (base) | 27B | 131.072 tokens (evaluacion) | Media pass@1 55,5% con thinking | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B-pi-adapted (especialista) | 27B + LoRA | no disponible | 64,0% en SWE-bench Pro bajo pi (sin thinking); pierde rendimiento fuera de pi | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-hermes-adapted (especialista) | 27B + LoRA | no disponible | 43,1% en SWE-bench Pro bajo Hermes Agent (sin thinking) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-opencode-adapted (especialista) | 27B + LoRA | no disponible | 51,0% en SWE-bench Pro bajo OpenCode (sin thinking) | Apache 2.0 | Hugging Face |

Los especialistas superan al super-adapter en su propio harness con thinking desactivado, pero el super-adapter es la mejor opcion cuando se usa mas de un harness o el modo thinking.

## Limitaciones y advertencias

- El super-adapter no supera a los especialistas en su harness nativo con thinking desactivado; si se usa un unico harness, el especialista correspondiente es mejor opcion.
- Las evaluaciones usan solo texto: la torre de vision del modelo base no se sirve, por lo que el rendimiento multimodal no esta validado.
- Los resultados se obtuvieron con presupuestos y harnesses concretos (100 pasos, temperatura 0,8, top-p 1,0) y no son directamente comparables con otras cifras publicadas del modelo base.
- Varias diferencias por pareja no alcanzan significacion estadistica individual (p > 0,05); la evidencia fuerte es el agregado de las seis parejas.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el entrenamiento se centra en tareas de codigo y terminal, predominantemente en ingles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- El adaptador requiere cargar el modelo base completo; no es un modelo autonomo y no reduce los requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter-GGUF
- Blog de publicacion: https://huggingface.co/blog/harness-hub/harness-adapters-at-scale
- Especialista pi: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Especialista Hermes Agent: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Especialista OpenCode: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Harness pi: https://github.com/earendil-works/pi
- Harness Hermes Agent: https://github.com/NousResearch/hermes-agent
- Harness OpenCode: https://opencode.ai
