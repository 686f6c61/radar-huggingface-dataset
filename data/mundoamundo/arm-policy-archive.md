# mundoamundo/arm-policy-archive

## Resumen

`arm-policy-archive` es un repositorio de pesos y registros de entrenamiento publicado por el usuario `mundoamundo` en Hugging Face. No es un modelo de lenguaje, sino un archivo de politicas de control para un brazo robotico de bajo coste que realiza una tarea de pick-and-place de cables de protoboard. El pipeline declarado es `reinforcement-learning` y los tags cubren robotica, imitation learning, reinforcement learning, sim-to-real y MuJoCo.

El contenido incluye checkpoints en PyTorch (`.pt`), metricas de entrenamiento, logs, videos de test y 30 grabaciones reales teleoperadas del 9 de diciembre de 2026. El autor indica explicitamente que se trata de ramas secundarias y ejecuciones antiguas: "the main student/teacher are kept elsewhere", y que se comparte "as-is for reference" sin garantias.

El interes practico es acotado pero real: documenta el pipeline completo de un estudiante de vision tipo DINOv3 destilado de un profesor RL privilegiado, con adaptacion sim-to-real y ajustes por DAgger y action chunking sobre un actuador impreso. Para desarrolladores e investigadores en robotica de bajo coste puede servir como referencia metodologica, aunque no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de vision para control robotico (estudiante de vision destilado de profesor RL privilegiado); arquitectura de red exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt` en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` con diccionario `{"net": state_dict, ...}` |

## Arquitectura y entrenamiento

La model card describe un esquema de aprendizaje en dos niveles: un profesor de reinforcement learning con acceso a informacion privilegiada en simulacion MuJoCo, y un estudiante de vision basado en DINOv3 que aprende la politica observando solo camaras. El objetivo es la manipulacion de cables de protoboard ("breadboard wire pick-and-place") con un brazo robotico de bajo coste. Los checkpoints listados incluyen variantes `rl-and-real-v1` y `rl-and-real-v2` (estudiantes de vision con salida de 8 numeros, entrenados con RL en simulacion desordenada mas copia de grabaciones reales con pinzas de serie), versiones anteriores (`student-v5-choke-d8`, `choke-eyes-messy`, `choke-rl-real`), un ajuste `claw-student-ft` sobre una garra impresa mediante DAgger, un ajuste de action chunking con planes de 15 pasos (`claw-student-chunking`) y un intento de adaptacion por RL real (`claw-rl-real`).

No se especifican en la informacion disponible el numero de parametros de la red, el volumen de datos de entrenamiento, la composicion del dataset ni detalles de la funcion de recompensa. Si se documenta que el repositorio incluye 30 grabaciones reales teleoperadas con vistas de camara y estado del brazo (9 de diciembre de 2026), metricas en `metrics.jsonl` y `stats.jsonl`, logs, videos de test y algunos checkpoints, ademas de un conjunto congelado de ejecuciones en `final_2026-12-12/`.

## Capacidades

- Control de politica para una tarea concreta de pick-and-place de cables de protoboard en simulacion MuJoCo.
- Estudiante de vision que consume imagenes de camara y produce una accion de 8 numeros (representacion "choke").
- Aprendizaje por imitacion a partir de grabaciones reales teleoperadas, combinado con RL en simulacion.
- Adaptacion sim-to-real sobre un brazo de bajo coste.
- Ajuste fino mediante DAgger para transferir a una garra impresa en 3D.
- Action chunking con planes de 15 pasos para reducir frecuencia de decision.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Referencia metodologica para sim-to-real: el repositorio documenta el paso de un profesor RL privilegiado a un estudiante de vision DINOv3 con datos reales, util para equipos que disenan pipelines similares en robotica de bajo coste.
- Reentrenamiento de una politica de pick-and-place: los scripts y pesos en `saved/` permiten reproducir o ajustar la tarea de manipulacion de cables de protoboard en MuJoCo antes de desplegar en hardware.
- Adaptacion a un efector final nuevo: el checkpoint `claw-student-ft` sirve como ejemplo de transferencia a una garra impresa mediante DAgger, aplicable a otros efectores personalizados.
- Reduccion de latencia de control: el ajuste `claw-student-chunking` con planes de 15 pasos es un ejemplo util para politicas que necesitan emitir acciones a menor frecuencia.
- Analisis de datos de teleoperacion: las 30 grabaciones reales con vistas de camara y estado del brazo pueden reutilizarse para entrenar o validar otros modelos de imitacion en tareas de manipulacion.
- Auditoria de experimentos fallidos: las ramas secundarias y ejecuciones antiguas documentan intentos de adaptacion por RL real (`claw-rl-real`) y variantes de estudiante, utiles para estudiar que enfoques no funcionaron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 2,6 GB, pero incluye pesos de multiples checkpoints, logs, videos y grabaciones, por lo que no permite derivar la huella de un solo modelo.
- GPU recomendadas: no disponible. La inferencia de una politica de vision basada en DINOv3 suele requerir GPU con al menos varios GB de VRAM, pero no hay datos concretos en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: los pesos estan en PyTorch `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robotica). El entorno de simulacion es MuJoCo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- El autor indica explicitamente que se comparte "as-is for reference" y "No guarantees"; no hay garantia de funcionamiento ni soporte.
- Se trata de ramas secundarias y ejecuciones antiguas: "the main student/teacher are kept elsewhere", por lo que estos pesos no representan el mejor resultado del proyecto.
- La tarea es muy concreta (pick-and-place de cables de protoboard) y el hardware es un brazo de bajo coste; la transferencia a otras tareas o robots no esta demostrada.
- No se documentan parametros, datos de entrenamiento ni metricas de exito, lo que impide evaluar su rendimiento de forma objetiva.
- El repositorio ocupa 2,6 GB por la acumulacion de checkpoints, logs y videos; no es un artefacto ligero para despliegue.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia implicita ni responsabilidad del autor.
- Riesgo de sesgo y de alucinacion no aplica en el sentido habitual de modelos de lenguaje, pero si existe riesgo de fallo de politica fuera de la distribucion de entrenamiento (iluminacion, posiciones de cables, cambios de garra).
- No hay soporte multilingue ni de texto: cualquier uso fuera de robotica requiere otro tipo de modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mundoamundo/arm-policy-archive
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
