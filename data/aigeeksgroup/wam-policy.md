# AIGeeksGroup/WAM-Policy

## Resumen

WAM-Policy es un modelo de politica robotica (world-action model) desarrollado por AIGeeksGroup que convierte un modelo de accion condicionado por lenguaje, originalmente disenado para brazos roboticos, en una politica de loco-manipulacion para cuadrupedos. Resuelve un problema concreto: los cuadrupedos sin brazos pueden caminar sobre tres patas mientras manipulan con una pata delantera, pero ninguna politica existente para esta tarea seguia instrucciones en lenguaje natural. El modelo parte de la base LingBot-VA y la adapta mediante un proceso en dos etapas que combina adaptacion cross-morphology, destilacion on-policy (OPSD) y aprendizaje por refuerzo con fusion multi-profesor (M-OPD).

La arquitectura es un transformer de difusion (world-action model) con aproximadamente 18,9 GiB de pesos en su version completa (teacher de la etapa 1.1), que genera video y acciones de forma conjunta. El estudiante final opera con 1 paso de difusion para video y 2 para accion (NFE 1/2), lo que supone un muestreo 14 veces mas rapido que el profesor con NFE 25/50. Sobre QLM-Bench, un conjunto de diez tareas simuladas con 1.000 demostraciones anotadas en lenguaje, el estudiante alcanza un 85,0% de exito global.

El modelo es relevante ahora porque demuestra que se puede transferir un WAM preentrenado para brazos a una morfologia distinta (cuadrupedo) y acelerar la inferencia hasta hacerla viable en un robot real (Unitree Go2 Air), sin datos de robot real durante el entrenamiento. Se publica bajo licencia Apache 2.0, con pesos en safetensors y adaptadores LoRA, lo que facilita su reutilizacion e inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model basado en transformer de difusion (video + accion), adaptado de LingBot-VA |
| Parametros totales | no disponible (pesos del transformer completo ~18,9 GiB en el teacher de etapa 1.1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y adaptadores .pt) |
| Idiomas soportados | no disponible (condicionado por instrucciones en lenguaje natural; idioma de entrenamiento no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformer completo) y .pt (adaptadores student_adapter.pt / adapter.pt) |

## Arquitectura y entrenamiento

WAM-Policy se construye sobre un world-action model preentrenado para brazos roboticos (LingBot-VA). La etapa 1, "Cross-Morphology Policy Adaptation and Acceleration", sustituye unicamente las interfaces visuales y de accion del WAM original, lo afina sobre demostraciones de cuadrupedo y lo acelera mediante on-policy self-distillation (OPSD): la misma red, con mas pasos de muestreo, etiqueta las muestras generadas por el estudiante de pocos pasos. La etapa 2, "Task-Specific Improvement and Merging", ajusta profesores especialistas por tarea con aprendizaje por refuerzo y los fusiona en un unico estudiante de pocos pasos mediante multi-teacher on-policy distillation (M-OPD), que enruta cada contexto al profesor de su tarea.

El entrenamiento se apoya en QLM-Bench, un conjunto de diez tareas simuladas de loco-manipulacion con 1.000 demostraciones anotadas en lenguaje, sintetizadas sin teleoperacion. Los checkpoints publicados incluyen el teacher completo (NFE 25/50), el estudiante OPSD (NFE 1/2), especialistas por tarea (push_box, open_room_door), el estudiante M-OPD final y un estudiante OPSD para brazo sobre la base LIBERO-Long. Los adaptadores de cuadrupedo se cargan sin fusionar sobre el teacher de la etapa 1.1. La innovacion tecnica central es la combinacion de destilacion on-policy con fusion multi-profesor para reducir el coste de muestreo manteniendo el rendimiento.

## Capacidades

- Generacion conjunta de video y acciones (world-action model) condicionada por instrucciones en lenguaje natural.
- Loco-manipulacion cuadrupeda: caminar sobre tres patas y manipular con una pata delantera.
- Control de politica de pocos pasos: 1 NFE para video y 2 para accion en los estudiantes destilados.
- Adaptacion cross-morphology desde politicas de brazo a cuadrupedo.
- Aprendizaje por refuerzo por tarea y fusion multi-profesor (M-OPD).
- Ejecucion en robot real (Unitree Go2 Air) sin datos de robot real durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso de proposito general: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de muestreo acelerado (few-step), adaptadores LoRA por tarea.

## Casos de uso

- Manipulacion cuadrupeda en simulacion: usar el estudiante M-OPD (NFE 1/2) para ejecutar tareas como empujar una caja o abrir una puerta en entornos MuJoCo, aprovechando su 85,0% de exito global y su bajo coste de inferencia.
- Despliegue en robot real: el estudiante OPSD corre en un Unitree Go2 Air sin datos reales de entrenamiento, adecuado para prototipos de loco-manipulacion en laboratorio.
- Investigacion en transferencia cross-morphology: reutilizar el pipeline de adaptacion de interfaces visuales y de accion para trasladar politicas de brazo a otras morfologias.
- Benchmarking de politicas de manipulacion: emplear QLM-Bench y sus checkpoints como referencia reproducible para comparar metodos de destilacion y RL.
- Aceleracion de inferencia en robotica: aplicar OPSD para reducir pasos de difusion de 25/50 a 1/2 con perdida minima (76,7% frente a 77,0% en el estudiante OPSD).
- Fusion de especialistas: usar M-OPD para combinar profesores entrenados por RL en distintas tareas en un unico estudiante de pocos pasos, util cuando se quiere un solo modelo para multiples tareas.
- Estudio de destilacion on-policy: el codigo y los checkpoints permiten analizar el efecto de la autodestilacion frente al baseline sin destilacion (69,3% con 1/2 NFE).

## Benchmarks y rendimiento

Resultados sobre QLM-Bench (diez tareas simuladas, 1.000 demostraciones):

| Metodo / checkpoint | Exito global | NFE (video/accion) | Notas |
|---|---|---|---|
| Politica transferida (etapa 1) | 77,0% | 25 / 50 | Adaptacion cross-morphology |
| Estudiante OPSD | 76,7% | 1 / 2 | 14x mas rapido que el profesor |
| Baseline sin destilacion | 69,3% | 1 / 2 | Mismos pesos del teacher |
| Especialista push_box | 100% de episodios | 25 / 50 | Frente al 47% del teacher OPSD |
| Especialista open_room_door | 100% de episodios | 25 / 50 | Frente al 53% del teacher OPSD |
| Estudiante M-OPD (push_box) | 90% | 1 / 2 | Fusion multi-profesor |
| Estudiante M-OPD (open_room_door) | 87% | 1 / 2 | Fusion multi-profesor |
| Estudiante M-OPD (global) | 85,0% | 1 / 2 | Por encima del teacher OPSD (77,0%) |

## Requisitos de hardware

- VRAM estimada: el transformer completo del teacher ocupa ~18,9 GiB en pesos; en fp16 requeriria del orden de 38 GiB solo para pesos, mas memoria de activaciones. Los estudiantes con adaptadores son mucho mas ligeros al cargarse sobre el teacher sin fusionar.
- GPU recomendadas: para el teacher completo, A100 80 GB o H100; para los estudiantes de pocos pasos, GPU con suficiente memoria para alojar el transformer base.
- Cabe en GPU de consumo: no disponible con certeza; el transformer base de ~18,9 GiB no cabe en GPUs consumer de 24 GB en fp16 sin cuantizacion, y no se documentan cuantizaciones.
- Opciones de despliegue: libreria diffusers; el codigo del proyecto incluye loaders propios (wam_policy.json, arm_libero.json). Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible (no es un modelo de lenguaje).
- Latencia y throughput: el estudiante OPSD muestrea 14 veces mas rapido que el teacher (NFE 1/2 frente a 25/50); no se publican latencias absolutas en milisegundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| WAM-Policy | World-action model para cuadrupedos | ~18,9 GiB (teacher) | no disponible | 85,0% en QLM-Bench (M-OPD) | Apache 2.0 |
| LingBot-VA (base) | World-action model para brazos | no disponible | no disponible | no disponible en QLM-Bench | no disponible |
| Politicas de manipulacion para brazos (p. ej. basadas en LIBERO) | Politicas de manipulacion | no disponible | no disponible | no comparable directamente (otra morfologia) | variable |

No se dispone de datos publicados de modelos comparables de loco-manipulacion cuadrupeda condicionados por lenguaje en la informacion proporcionada.

## Limitaciones y advertencias

- El estudiante esta acotado por su teacher en la etapa 1, que solo imita demostraciones; la mejora requiere RL y fusion multi-profesor.
- El rendimiento se mide en QLM-Bench, un benchmark simulado con demostraciones sintetizadas sin teleoperacion; la generalizacion a escenarios reales diversos no esta cuantificada.
- El despliegue en robot real se demuestra solo en un Unitree Go2 Air y sin datos reales de entrenamiento, lo que puede limitar la robustez ante variaciones fisicas.
- Los adaptadores de cuadrupedo deben cargarse sin fusionar sobre el teacher de la etapa 1.1; un uso incorrecto de los checkpoints puede degradar el rendimiento.
- Riesgo de alucinacion en la generacion de video/acciones no documentado; no se reportan sesgos conocidos.
- Idiomas soportados no especificados; el condicionamiento por lenguaje depende del idioma de las instrucciones de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de QLM-Bench.
- No se publican requisitos de cuantizacion ni latencias absolutas, lo que dificulta planificar despliegues en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/AIGeeksGroup/WAM-Policy
- Paper: https://arxiv.org/abs/2611.24011
- Web del proyecto: https://aigeeksgroup.github.io/WAM-Policy/
- Codigo WAM-Policy: https://github.com/AIGeeksGroup/WAM-Policy
- Codigo QLM-Bench: https://github.com/AIGeeksGroup/WAM-Policy/tree/qlm-bench
- Dataset QLM-Bench: https://huggingface.co/datasets/AIGeeksGroup/QLM-Bench
