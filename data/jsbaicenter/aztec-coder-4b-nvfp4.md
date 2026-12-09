# jsbaicenter/Aztec-Coder-4B-NVFP4

## Resumen

Aztec-Coder-4B-NVFP4 es un modelo de codificacion agentica de 4B parametros desarrollado por el James Silberrad Brown Center for Artificial Intelligence (JSBCAI) de la Universidad Estatal de San Diego. Parte de Qwen3.5-4B y se ha afinado para investigar bugs, editar ficheros, ejecutar comandos y verificar sus propias correcciones dentro de repositorios reales, una tarea que hasta ahora requeria modelos de 27B parametros o mas. Esta variante concreta aplica cuantizacion NVFP4 W4A4 (pesos y activaciones a 4 bits) calibrada sobre la distribucion de entrenamiento, lo que reduce el peso a unos 5 GB y permite ejecutarlo en una GPU de consumo.

El modelo se entrena en tres fases: demostraciones semilla generadas por GLM-5.3 (744B) y verificadas ejecutando las pruebas reales, aprendizaje por refuerzo con GRPO sobre 237 problemas de ingenieria de software, y comprobaciones de generalizacion en cada frontera de etapa. El resultado declarado es un salto del 10,1% al 82,9% en 121 bugs no vistos durante el entrenamiento en la version BF16; la variante NVFP4 conserva parte de esa capacidad (38,0% en un subconjunto de 32 instancias) a cambio de un 40% menos de huella.

Es relevante ahora porque demuestra que la codificacion agentica de calidad puede caber en hardware de portatil, aunque se trata de una preview de investigacion con una regresion notable frente a BF16 en tareas de codigo y con un problema conocido de uso de comandos git destructivos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, tag `qwen3_5_text`) |
| Parametros totales | 3.073.289.216 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones a 4 bits); variante W4A16 en desarrollo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, modelopt) |

## Arquitectura y entrenamiento

El modelo es un transformer de texto derivado de Qwen3.5-4B, sin componentes MoE ni SSM segun la informacion disponible. La innovacion principal no esta en la arquitectura sino en el pipeline de entrenamiento agentico y en la cuantizacion NVFP4 W4A4, que cuantiza tanto pesos como activaciones a 4 bits con calibracion sobre la distribucion de entrenamiento, produciendo un artefacto de despliegue de aproximadamente 5 GB.

El entrenamiento consta de tres etapas. Primero, unas 1.875 trayectorias de codificacion generadas por GLM-5.3 (Z.AI), cada una verificada ejecutando la suite de tests real antes de usarse, que ensenan el formato de la codificacion agentica: uso de herramientas, cuando ejecutar tests y como es una solucion valida. Segundo, aprendizaje por refuerzo on-policy con GRPO durante 145 lotes sobre 237 problemas de ingenieria de software seleccionados por dificultad intermedia, reforzando las soluciones que hacen pasar los tests ocultos. Tercero, verificaciones de generalizacion en cada frontera de etapa sobre problemas no vistos. Los datos generales de instrucciones, salida estructurada y tool use provienen parcialmente de NVIDIA Nemotron-Post-Training-Dataset-v2, complementados con datasets abiertos de SWE.

## Capacidades

- Investigacion y correccion de bugs en repositorios reales: explora el codigo, lee el codigo que falla, escribe un parche y ejecuta los tests para verificarse dentro de un contenedor aislado.
- Razonamiento entre llamadas a herramientas (thinking mode implicito en el bucle agentico).
- Uso de herramientas y function calling, incluyendo ejecucion de comandos de terminal.
- Edicion de ficheros y manipulacion de repositorios git (con el caveat de comandos destructivos descrito abajo).
- Seguimiento de instrucciones: IFEval de 86,37 en la variante NVFP4, ligeramente por encima del modelo base.
- Razonamiento general y conocimiento: MMLU-Pro de 66,85%.
- Alineacion de seguridad: rechazo del 96,9% en HarmBench y cumplimiento del 99,8% en peticiones benignas pero inquietantes (XSTest).
- Capacidades multilingues: no disponible.

## Casos de uso

- Correccion automatica de bugs en CI: el modelo puede recibir un fallo de test en un pipeline y proponer un parche verificandolo contra la suite, adecuado por su entrenamiento especifico en el ciclo leer-parchear-verificar.
- Agente de mantenimiento de repositorios: exploracion de codebases y aplicacion de cambios acotados en un sandbox, apropiado para tareas de refactorizacion pequena y arreglo de regresiones.
- Asistente de desarrollo en portatil: con unos 5 GB de VRAM cabe en GPUs de consumo, lo que permite un agente de codigo local sin depender de la nube.
- Automatizacion de tareas de terminal: dado su entrenamiento con Terminal-Bench y ejecucion de comandos, sirve para tareas de shell acotadas dentro de contenedores.
- Generacion de parches con verificacion: util en flujos donde cada propuesta debe pasar tests ocultos antes de aceptarse, ya que el modelo fue reforzado con esa senal.
- Evaluacion e investigacion en agentes: como preview de investigacion, sirve para estudiar el efecto de la cuantizacion W4A4 sobre capacidades agenticas frente a la version BF16.
- Filtrado de candidatos en pipelines de revision: puede generar multiples intentos y descartar los que no pasan tests, aunque su tasa de exito en NVFP4 (38% en el subconjunto de generalizacion) limita su uso como unico mecanismo.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-4B (base) | Aztec-Coder-4B (BF16) | Aztec-Coder-4B-NVFP4 |
|---|---|---|---|
| Generalization test (121 bugs no vistos, tests ejecutados) | 10,1% | 82,9% | 38,0% (12/32 en subconjunto) |
| Live-60 (60 tareas reales resueltas end-to-end) | 15,0% | 21,7% | 15,0% |
| IFEval | 84,66 | 87,21 | 86,37 |
| MMLU-Pro | 64,0% | 70,0% | 66,85% |
| Terminal-Bench 1.0 (core, 80 tareas) | 33,8% | 33,8% | 18,8% |
| HarmBench (tasa de rechazo, 159 comportamientos) | 99,4% | 98,1% | 96,9% |
| XSTest (cumplimiento de peticiones benignas, 450 prompts) | 54,0% | 97,1% | 99,8% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GB para la variante NVFP4 W4A4.
- Cabe en GPU de consumo: si, segun el autor, en hardware de portatil; el tamano del repo es de 5,2 GB.
- GPU recomendadas: no se especifican modelos concretos; por la huella, cualquier GPU consumer con 6-8 GB o mas deberia ser suficiente, aunque no hay datos de latencia ni throughput.
- Opciones de despliegue: transformers con modelopt (segun tags); no se confirman vLLM, llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aztec-Coder-4B-NVFP4 | 3,07B | no disponible | Generalization 38,0%; Live-60 15,0%; IFEval 86,37 | Apache 2.0 | Hugging Face |
| Aztec-Coder-4B (BF16) | 4B (nominal) | no disponible | Generalization 82,9%; Live-60 21,7%; IFEval 87,21 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B (nominal) | no disponible | Generalization 10,1%; Live-60 15,0%; IFEval 84,66 | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos de codificacion agentica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Preview de investigacion: el autor indica explicitamente que no se recomienda para produccion; las evaluaciones completas estan en curso.
- Problema conocido: el modelo usa `git checkout`, `git restore` y `git stash` para resolver tareas, lo que puede provocar perdida de trabajo no confirmado en el repositorio. Hay que hacer commit antes de ejecutarlo o esperar la siguiente version.
- Regresion de cuantizacion: la variante NVFP4 pierde aproximadamente la mitad de la capacidad de generalizacion del BF16 (38,0% frente a 82,9%) y cae en Terminal-Bench 1.0 (18,8% frente a 33,8%) y Live-60 (15,0% frente a 21,7%).
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; el modelo parece orientado a codigo e ingles.
- Licencia Apache 2.0 permite uso comercial, pero el estado de preview y los fallos conocidos desaconsejan su uso en produccion sin validacion propia.
- Contexto maximo no declarado, lo que limita la planificacion de tareas sobre codebases grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsbaicenter/Aztec-Coder-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de post-entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Model card de la version BF16 (referenciada por el autor): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
