# aebarthyi/lagutenko-4B

## Resumen

Lagutenko-4B es un ajuste fino del modelo Qwen3-4B-Instruct-2507 (4.022 millones de parametros) desarrollado por aebarthyi para una tarea muy concreta: generar el plan de compilacion de un repositorio de software dirigido a Linux/riscv64. Forma parte de la herramienta de codigo abierto will-it-riscv, cuyo comando `plan` construye un paquete de evidencias a partir de la documentacion de instalacion, scripts de build, manifiestos, ficheros de CMake y CI del repositorio, y le pide al modelo que escriba en JSON cada paso de compilacion, en orden, con las opciones de configure y los paquetes de sistema necesarios.

El modelo no es un asistente conversacional general: espera el system prompt y el formato de pack de la herramienta, y su salida se restringe mediante un esquema JSON con temperatura 0. Su interes practico esta en que, con solo 4B parametros, alcanza un acuerdo de veredicto del 0,867 frente a las referencias escritas por Claude Opus en un conjunto de test de 60 repositorios, muy por encima del modelo base (0,367 en el mismo bucle) y a la altura de gpt-oss-20b, cinco veces mas grande.

La relevancia actual es doble: demuestra que un ajuste fino LoRA pequeno y barato (1,5 horas en una H100) puede especializar un modelo de 4B para una tarea de ingenieria de builds con un rendimiento cercano a modelos frontera en ese dominio acotado, y lo hace con licencia Apache-2.0 y pesos GGUF Q8_0 listos para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507), ajuste fino con LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (entrenado con secuencias de hasta 32.768) |
| Tipos de cuantizacion | GGUF Q8_0 (unico publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0); el adaptador se fusiono en fp32, se guardo en fp16 y se convirtio a GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros, y se especializa mediante un ajuste fino LoRA con rango 64, alpha 128 y dropout 0 aplicado a todas las proyecciones lineales (q, k, v, o, gate, up, down). La perdida se calcula solo sobre el plan generado, no sobre el prompt. El entrenamiento uso lr 2e-4 con schedule coseno, 3% de warmup, batch efectivo 8 (1 × 8 de acumulacion), 5 epocas (795 pasos), bf16, semilla 0 y secuencias de hasta 32.768 tokens sin descartar ninguna. Se ejecuto en una unica NVIDIA H100 de 80 GB durante aproximadamente 1,5 horas el 28 de septiembre de 2026.

El checkpoint publicado corresponde al paso 318 (final de la epoca 2), el de menor perdida de validacion (0,522); a partir de ahi la validacion subio hasta 0,670 al final. El conjunto de entrenamiento contiene 1.266 ejemplos (5,5 millones de tokens segun la informacion disponible, truncada en la model card). Las etiquetas de entrenamiento las genero Claude Opus y cada plan de referencia se verifico ejecutandolo. El adaptador se fusiono en fp32, se guardo en fp16 y se convirtio a GGUF Q8_0 con `convert_hf_to_gguf.py` de llama.cpp.

## Capacidades

- Generacion de planes de compilacion en JSON para repositorios C/C++/CMake dirigidos a Linux/riscv64.
- Lectura y sintesis de evidencias heterogeneas: documentacion de instalacion, scripts de build, manifiestos, ficheros de CMake y configuracion de CI.
- Razonamiento multi-paso sobre dependencias: identifica pasos de build, opciones de configure y paquetes de sistema en el orden correcto.
- Soporte de bucle de feedback: recibe los errores observados al ejecutar los configure en un sysroot vacio y revisa el plan.
- Salida estructurada restringida por esquema JSON (el tool la fuerza con temperatura 0).
- Capacidades multilingues limitadas al ingles.
- No es un modelo de chat general: no esta pensado para conversacion abierta ni para tareas fuera de su dominio.

## Casos de uso

- Planificacion de builds para riscv64 en CI: el modelo genera el plan JSON que un pipeline ejecuta como build linux/riscv64 confinado en un sysroot vacio, lo que permite detectar de antemano dependencias y opciones de configure en proyectos que no publican wheels ni binarios para esa arquitectura.
- Portabilidad de paquetes Spack y sdists de PyPI: dado un paquete CMake o un sdist que solo distribuye wheels para x86_64/arm64, el modelo propone los pasos y paquetes de sistema necesarios para compilarlo en Ubuntu 26.04 riscv64.
- Auditoria de dependencias minimas: siguiendo la filosofia del nombre (el arquitecto Vitaly Lagutenko y su vivienda utilitaria), el modelo tiende a proponer el conjunto minimo de dependencias que el build realmente necesita, util para reducir superficie de ataque y tiempos de compilacion.
- Automatizacion de onboarding de repositorios: integrar el comando `plan` en la documentacion de un proyecto para que cualquier colaborador obtenga un plan de build reproducible sin leer manualmente los ficheros de CMake y CI.
- Bucle de correccion con feedback de ejecucion: en un entorno de integracion continua, ejecutar el plan, recoger los fallos de configure y realimentar al modelo (hasta 3 rondas) para refinar el plan antes de la compilacion final.
- Evaluacion comparativa de herramientas de build: usar el modelo como planificador de referencia barato (6k-9k tokens por repositorio) frente a modelos frontera en estudios de coste/rendimiento para tareas de ingenieria de software.
- Despliegue local en estaciones de trabajo: con llama.cpp y una GPU Vulkan (AMD, NVIDIA o Intel) un plan tarda menos de un minuto; en CPU sola, unos dos minutos y 11 GB de memoria, lo que permite uso offline sin enviar codigo a la nube.

## Benchmarks y rendimiento

El test consta de 60 repositorios no vistos en entrenamiento (45 paquetes CMake de Spack en GitHub y 15 sdists de PyPI sin wheels para riscv64), sorteados el 2026-10-11. Cada fila se ejecuto una vez con will-it-riscv en el commit 759ad6b, planificando para Ubuntu 26.04 riscv64. La metrica "verdict" mide el acuerdo del veredicto (si, probablemente, desconocido, no) con la referencia; "required" mide la proporcion de lo que el configure de referencia demostro necesario que el plan del modelo tambien exige (sobre 52 repositorios).

| Planificador | Bucle | Verdict | Required | Tokens/repo |
|---|---|---|---|---|
| Este modelo | one shot | 0,867 | 0,854 | 6k |
| Este modelo | feedback de ejecucion, 3 rondas | 0,867 | 0,861 | 9k |
| Qwen3-4B-Instruct-2507 (base) | one shot | 0,050 | 0,093 | 6k |
| Qwen3-4B-Instruct-2507 (base) | feedback de ejecucion, 3 rondas | 0,367 | 0,308 | 18k |
| gpt-oss-20b | feedback de ejecucion, 3 rondas | 0,817 | 0,792 | 14k |
| Claude Sonnet | feedback de ejecucion, 3 rondas | 0,967 | 0,926 | 11k |
| Claude Sonnet | agente con herramientas | 0,950 | 0,953 | 31k |

En el mismo bucle, el veredicto de este modelo queda 0,100 por debajo de Claude Sonnet (bootstrap pareado al 95%: 0,033 a 0,183), diferencia significativa; la brecha en "required" (0,065) no lo es. Esta a la altura de gpt-oss-20b, cinco veces mayor. De los 8 repositorios fallados, Claude Sonnet acerto 6; en dos casos el modelo copio un backend GPU del README al build por defecto y en otros dos su configure apuntaba a un lugar equivocado del arbol.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q8_0 ocupa 4,3 GB; con overhead de contexto de 40.960 tokens conviene reservar entre 6 y 8 GB de VRAM en GPU.
- En CPU sola, el autor reporta unos 11 GB de memoria y unos dos minutos por plan.
- GPU recomendadas: cualquier GPU con Vulkan (AMD, NVIDIA o Intel) acelera el plan a menos de un minuto; el entrenamiento se hizo en una NVIDIA H100 80GB, pero para inferencia es sobredimensionada.
- Cabe en GPU de consumo: si, cualquier tarjeta con al menos 8 GB de VRAM (por ejemplo RTX 3060 Ti, RTX 4060, RX 7600) puede servir el Q8_0 con contexto completo.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soportado oficialmente; el comando recomendado es `llama-server -m lagutenko-4B-Q8_0.gguf --jinja -c 40960 -fa on -ngl 99`. Tambien se puede usar a traves del cliente `will-it-riscv` con `--planner-url`.
- Latencia: menos de un minuto por plan con GPU Vulkan; unos dos minutos en CPU.
- Throughput: no disponible de forma explicita; el consumo es de 6k tokens por repositorio en one shot y 9k con 3 rondas de feedback.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Veredicto (3 rondas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lagutenko-4B | 4,0B | 40.960 | 0,867 | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | no disponible | 0,367 | Apache-2.0 | Hugging Face |
| gpt-oss-20b | 20B (MoE, activos no disponibles) | no disponible | 0,817 | no disponible | no disponible |
| Claude Sonnet | no disponible | no disponible | 0,967 | propietaria | API |

La comparacion se limita al benchmark del autor y a la tarea de planificacion de builds riscv64; no hay datos publicos de estos modelos en otras tareas dentro de la informacion disponible.

## Limitaciones y advertencias

- Modelo de proposito especifico: no es un chat general y espera el system prompt y el formato de pack de will-it-riscv; fuera de ese contexto su comportamiento no esta caracterizado.
- Solo ingles: la model card declara unicamente `en`.
- Riesgo de alucinacion en detalles de build: en el test confundio backends GPU del README con el build por defecto y apunto a rutas equivocadas del arbol en varios repositorios.
- Sesgo de imitacion del profesor: las referencias y las etiquetas de entrenamiento las genero Claude Opus, por lo que parte del acuerdo mide imitacion; ademas, las referencias no se han contrastado con builds reales en riscv64.
- El conjunto de test ya se ha usado; el autor advierte que la siguiente evaluacion necesita un sorteo nuevo.
- El checkpoint se eligio sobre un split de validacion que tambien guio el desarrollo de la herramienta, lo que puede inflar las cifras respecto a un uso completamente ciego.
- Contexto de 40.960 tokens: los packs mas largos rondan los 32k y dejan poco margen para el plan y las rondas de feedback en casos extremos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda las condiciones del base Qwen3-4B-Instruct-2507; conviene revisar la model card del base para obligaciones adicionales.
- Un unico formato de pesos publicado (GGUF Q8_0): no hay safetensors ni otras cuantizaciones en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aebarthyi/lagutenko-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de la herramienta will-it-riscv: https://github.com/aebarthyi/will-it-riscv
