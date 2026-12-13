# blackhuchu/rby1-smolvla-chunk100

## Resumen

RB-Y1 SmolVLA chunk100 es un ajuste fino (fine-tuning) del modelo base `lerobot/smolvla_base` de Hugging Face, especializado en tareas de manipulación robótica sobre el robot Lightwheel RB-Y1. Lo desarrolla el usuario blackhuchu como proyecto final de equipo, y resuelve un problema muy concreto: mejorar la tasa de éxito en diez tareas de transferencia (T1–T10) frente a la línea base del curso. El único cambio respecto a esa línea base es el tamaño de chunk de acciones, que pasa de 50 a 100 (`chunk_size = n_action_steps = 100`).

SmolVLA es un modelo de visión-lenguaje-acción (VLA) compacto que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones continuas, entrenado sobre demostraciones robóticas en formato LeRobot. Este ajuste se ha entrenado con 1.000 demostraciones oracle (100 por tarea) durante 50.000 pasos, y reporta un 73,4 % de éxito en evaluación pública frente al 64,5 % de la línea base, con un pico de VRAM de 7,8 GB en entrenamiento y 5,4 GB en evaluación.

Es relevante ahora porque demuestra que un VLA pequeño puede ejecutarse y ajustarse en una GPU de consumo, y porque publica un protocolo de evaluación reproducible con semillas concretas. El repositorio solo contiene los pesos en `pretrained_model/`, sin estado del optimizador ni del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion sobre LeRobot) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,9 GB) |
| Modelo base | lerobot/smolvla_base |
| Tarea | Manipulacion robotica Lightwheel RB-Y1 (T1-T10) |
| Chunk de acciones | 100 (chunk_size = n_action_steps = 100) |
| Pasos de entrenamiento | 50.000, batch 16, semilla 1000, ultimo checkpoint |
| Demostraciones | 1.000 (100 por tarea, semillas 0-9999) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de vision-lenguaje-accion pensada para control robótico de bajo coste computacional: procesa observaciones visuales junto con instrucciones en lenguaje natural y emite secuencias de acciones continuas. La innovación de este ajuste es puramente de configuración: se amplía el horizonte de predicción de acciones de 50 a 100 pasos (`chunk_size = n_action_steps = 100`), lo que permite planificar secuencias de acción más largas por inferencia y reduce la frecuencia de recálculo del modelo durante la ejecución.

El entrenamiento se realizó durante 50.000 pasos con batch de 16 y semilla 1000, sobre 1.000 demostraciones oracle (100 por tarea, T1–T10, semillas 0–9999). No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; al tratarse de un ajuste de imitación sobre demostraciones, lo esperable es aprendizaje supervisado por comportamiento (behavior cloning), aunque no se confirma explícitamente. Se conserva únicamente el último checkpoint y solo se publican los pesos de `pretrained_model/`, sin estado del optimizador.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones continuas para el robot Lightwheel RB-Y1 en diez tareas de transferencia (T1–T10).
- Predicción de chunks de acción largos: 100 pasos por inferencia, frente a los 50 de la línea base.
- Condicionamiento por lenguaje: acepta instrucciones en lenguaje natural junto con observaciones visuales (propio de la familia SmolVLA).
- Ejecución en hardware modesto: pico de 5,4 GB de VRAM en evaluación y 7,8 GB en entrenamiento.
- Evaluación reproducible: protocolo público con semillas 100000–100049 sobre 500 episodios.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general ni modos de razonamiento extendido; es un modelo especializado en acción robótica.

## Casos de uso

- Manipulación robótica en laboratorio: ejecutar las tareas T1–T10 del banco Lightwheel RB-Y1 con un 73,4 % de éxito reportado, útil como referencia para comparar variantes de SmolVLA.
- Investigación en aprendizaje por imitación: servir de punto de partida reproducible (semilla 1000, 50k pasos) para estudiar el efecto del tamaño de chunk de acciones en políticas VLA.
- Prototipado en GPU de consumo: con 5,4 GB de VRAM en evaluación, cabe en tarjetas de gama media para experimentar con políticas robóticas sin clúster.
- Docencia y proyectos de curso: el repositorio de código incluye `TEAM_PROJECT.md` y `EVAL_COMMAND.txt`, lo que facilita reproducir el entrenamiento y la evaluación paso a paso.
- Benchmark interno de políticas VLA: usar el 73,4 ± 0,0 % como línea base frente a la que medir nuevos ajustes sobre `lerobot/smolvla_base`.
- Despliegue en banco de pruebas físico: al reducir la frecuencia de recálculo gracias al chunk de 100, encaja en bucles de control con cómputo limitado.

## Benchmarks y rendimiento

| Metrica | RB-Y1 SmolVLA chunk100 | Linea base (chunk 50) |
|---|---|---|
| Exito en evaluacion publica (500 episodios, semillas 100000-100049, 2 ejecuciones) | 73,4 ± 0,0 % | 64,5 ± 1,6 % |
| Pico de VRAM en entrenamiento | 7,8 GB | no disponible |
| Pico de VRAM en evaluacion | 5,4 GB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas reportadas son específicas de la tarea robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,4 GB de pico según el autor (medido con nvidia-smi en evaluación).
- VRAM para entrenamiento: 7,8 GB de pico con batch 16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para evaluación; para reentrenar, se requiere margen por encima de 7,8 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: la librería indicada es LeRobot; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RB-Y1 SmolVLA chunk100 | no disponible | no disponible | 73,4 % exito en T1-T10 (RB-Y1) | no disponible | Hugging Face (0,9 GB) |
| lerobot/smolvla_base (linea base) | no disponible | no disponible | 64,5 % exito en T1-T10 (RB-Y1) | no disponible | Hugging Face |
| Otros VLA roboticos (p. ej. OpenVLA, pi0) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparación directa más fiable es contra el propio modelo base, del que este ajuste mejora en 8,9 puntos porcentuales el éxito reportado. No se dispone de datos de otros VLA en la información proporcionada para una comparativa más amplia.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que contactar con el autor o revisar el modelo base antes de producción.
- Especialización estrecha: el modelo está ajustado a las tareas T1–T10 del robot RB-Y1; no se espera que generalice a otros robots, entornos o instrucciones fuera de ese dominio.
- Evaluación limitada: solo 500 episodios y dos ejecuciones, con desviación de ± 0,0 %, lo que sugiere baja varianza pero también un protocolo acotado; no hay validación independiente.
- Riesgo de sobreajuste a las demostraciones oracle: 100 demostraciones por tarea y un único checkpoint final sin estado de entrenamiento dificultan auditar la curva de aprendizaje.
- Sin datos de sesgos, alucinación o cobertura idiomática: al ser un modelo de acción, estos riesgos se traducen en fallos de ejecución física, no en texto.
- Repositorio mínimo: solo incluye `pretrained_model/`, sin código de entrenamiento ni configuración de datos; la reproducibilidad depende del repositorio de GitHub del autor.
- Fecha de creación futura (2026-12-13): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackhuchu/rby1-smolvla-chunk100
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio de código y reproducción: https://github.com/qkrwnduf1997/lightwheel_rby1_transfer
- Documentación del proyecto: `vla_lab/TEAM_PROJECT.md` y `EVAL_COMMAND.txt` dentro del repositorio anterior.
