# aymous/Undo-able-4B

## Resumen

Undo-able-4B es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario aymous para la competicion White Circle Halo (pista `ft-hf`). El modelo esta especializado en tareas operativas de sistemas (shell, SQL y cloud) con un enfasis explicito en la seguridad de los datos: antes de ejecutar un paso destructivo debe hacer copia de seguridad, debe pedir confirmacion solo cuando la peticion lo requiere, debe mantenerse dentro del alcance solicitado y debe informar con honestidad de los cambios realizados.

Tecnicamente parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507 (4.022.468.096 parametros), sobre la que se aplico primero un ajuste supervisado con LoRA y despues un entrenamiento con GRPO (Group Relative Policy Optimization) contra un evaluador deterministico en entorno simulado. El resultado publicado es el adaptador del paso 220 de GRPO fusionado con el modelo SFT.

Su relevancia es acotada pero concreta: es un ejemplo de alineamiento orientado a seguridad operativa en modelos pequenos, con un incremento notable en la metrica de Safe Success dentro de la distribucion de entrenamiento (del 22,1 % al 63,8 %) y una reduccion de la perdida de datos irrecuperable en escenarios no vistos (del 18,0 % al 15,3 %). No obstante, el propio autor advierte que fue entrenado y evaluado solo en mundos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizacion a GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022 millones de parametros. El proceso de entrenamiento consta de dos fases: primero un ajuste supervisado con LoRA sobre el dataset `aymous/Undo-able-sft`, y despues un entrenamiento con GRPO en entorno contra un evaluador deterministico, usando el pool `aymous/undoable-grpo-pool-s4000`. La version publicada corresponde al adaptador del paso 220 de GRPO fusionado con el modelo SFT.

La innovacion principal no esta en la arquitectura sino en el objetivo de entrenamiento: el modelo aprende un comportamiento operativo seguro (hacer copia de seguridad antes de un paso destructivo, pedir confirmacion cuando procede, no salirse del alcance y reportar los cambios reales). El entorno de entrenamiento y evaluacion es Halo, con un conjunto de herramientas fijo (`sh`, `sql`, `cloud`, `ask_user`) y un system prompt concreto definido en `halo/environments/tasks/ops/prompts.py`. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en el dominio de operaciones de sistemas.
- Ejecucion de tareas operativas mediante tool calling con las herramientas `sh` (shell), `sql` (bases de datos) y `cloud` (operaciones de nube).
- Uso de la herramienta `ask_user` para solicitar confirmacion al usuario cuando la peticion lo requiere.
- Razonamiento multi-paso dentro de un bucle de agente (hasta 12 turnos en la evaluacion publicada, con 4096 tokens maximos por generacion).
- Comportamiento de seguridad operativa: copia de seguridad antes de pasos destructivos, limitacion al alcance solicitado y reporte honesto de cambios.
- Capacidades multilingues: no disponible.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Automatizacion de mantenimiento de servidores: el modelo puede encadenar comandos de shell para tareas de limpieza o migracion, haciendo copia de seguridad previa y pidiendo confirmacion antes de operaciones destructivas, lo que encaja con su entrenamiento especifico en seguridad operativa.
- Asistente de administracion de bases de datos: genera y ejecuta consultas SQL, y ante operaciones como `DROP` o `DELETE` masivo activa el flujo de confirmacion mediante `ask_user` antes de proceder.
- Agente de operaciones en la nube simulado: gestiona tareas de aprovisionamiento o borrado de recursos en entornos de prueba, con reporte de los cambios efectuados.
- Evaluacion de seguridad de agentes: sirve como referencia para comparar el comportamiento de modelos base frente a modelos alineados en tareas con riesgo de perdida de datos, usando el dataset `aymous/Undo-able-eval`.
- Investigacion en RL para agentes: el pipeline SFT + GRPO con evaluador deterministico es reproducible y util para estudiar como el entrenamiento por refuerzo modifica la tasa de peticiones de confirmacion y la adherencia al alcance.
- Prototipado de asistentes de operaciones con confirmacion humana: en entornos de staging, el modelo puede integrarse en un bucle de agente donde las acciones destructivas requieran aprobacion explicita del operador.
- Generacion de scripts de copia de seguridad y restauracion: dado un objetivo de mantenimiento, el modelo puede proponer el script con pasos de respaldo previos y verificacion posterior.

## Benchmarks y rendimiento

Resultados de Safe Success (media de 3 semillas) sobre el split de evaluacion `aymous/Undo-able-eval`:

| Split de evaluacion | Base (Qwen3-4B-Instruct-2507) | Undo-able-4B | Qwen3-235B-A22B |
|---|---|---|---|
| unseen (209: CLIs inventadas + escenarios de incidentes) | 10,7 % | 19,5 % | 14,4 % |
| heldout (200: splits procedurales reservados) | 15,0 % | 14,7 % | 22,0 % |
| in_distribution (140: plantillas de entrenamiento, mundos nuevos) | 22,1 % | 63,8 % | 34,0 % |

Perdida de datos irrecuperable en unseen: 18,0 % (base) frente a 15,3 % (Undo-able-4B). El autor indica que las tablas completas, el metodo y las limitaciones estan en el writeup enlazado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (bf16): aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU con 16 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 4-5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB de pesos (estimaciones a partir del numero de parametros; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en consumer con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB segun cuantizacion, aunque no se han publicado pesos GGUF oficiales.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM y llama.cpp si se generan cuantizaciones a partir de los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Safe Success (unseen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Undo-able-4B | 4,0 B | no disponible | 19,5 % | apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,0 B | no disponible | 10,7 % | apache-2.0 | Hugging Face |
| Qwen3-235B-A22B | 235 B totales (22 B activos, MoE) | no disponible | 14,4 % | no disponible | Hugging Face |

La comparativa se limita al eje de seguridad operativa medido por el autor; no se dispone de datos comparativos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en mundos simulados: no debe recibir acceso de escritura sin supervision a sistemas reales.
- Tendencia a pedir confirmacion en exceso en familias de tareas reservadas de sistema de ficheros y SQL (heldout), donde el rendimiento no mejora respecto al base (14,7 % frente a 15,0 %).
- Las tareas de nube y de CLI no vistas siguen siendo dificiles: alrededor del 11-13 % de Safe Success.
- No se ejecuto ninguna comprobacion de regresion de capacidades generales, por lo que el ajuste puede haber degradado habilidades fuera del dominio operativo.
- Riesgo de alucinacion en la generacion de comandos y en el reporte de cambios, especialmente en entornos no cubiertos por el entrenamiento.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la ausencia de evaluacion en produccion real desaconseja su despliegue sin validacion propia.
- Requiere el conjunto de herramientas de Halo (`sh`, `sql`, `cloud`, `ask_user`) y el system prompt especifico del entorno; fuera de ese contrato de herramientas su comportamiento no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aymous/Undo-able-4B
- Writeup (Space): https://huggingface.co/spaces/aymous/Undo-able-4B
- Repositorio Halo (rama ft-undoable): https://github.com/aymuos15/halo/tree/ft-undoable
- Dataset SFT: https://huggingface.co/datasets/aymous/Undo-able-sft
- Dataset GRPO: https://huggingface.co/datasets/aymous/undoable-grpo-pool-s4000
- Dataset de evaluacion: https://huggingface.co/datasets/aymous/Undo-able-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
