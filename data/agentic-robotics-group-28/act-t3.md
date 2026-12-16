# Agentic-Robotics-Group-28/ACT-T3

## Resumen

ACT-T3 es un checkpoint de una política de robótica basada en Action Chunking Transformer (ACT), entrenada por el grupo Agentic-Robotics-Group-28 para una tarea de navegación simulada. El modelo controla un robot Magni en un entorno simulado y debe alcanzar una bandera a partir de tres modalidades de entrada: imagen de cámara, escaneo LiDAR y velocidad medida. No se trata de un modelo de lenguaje ni de un modelo fundacional multimodal, sino de una política de imitación específica para una tarea concreta de robótica.

La política se entrenó durante 10.000 pasos sobre los datasets 1, 2 y 8, y predice fragmentos (chunks) de 30 acciones, de las que ejecuta 15 antes de replanificar. El checkpoint seleccionado alcanzó la bandera en 15 de 17 inicios de validación registrados (88,2%), con una colisión y un timeout. El repositorio tiene un tamaño de 0,0 GB (pesos no publicados o no contabilizados), 0 descargas y 0 likes, y la licencia no está declarada.

Su relevancia es limitada fuera del contexto académico del que procede: es un artefacto de una asignatura o ejercicio, sin model card completa, sin licencia explícita y sin formatos estándar de despliegue. Resulta útil como referencia reproducible de entrenamiento de ACT con fusión de modalidades y como ejemplo de evaluación episódica en robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT), transformer con decodificador de acciones por chunks |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación y chunk de 30 acciones, ejecución de 15) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Action Chunking Transformer (ACT), un transformer que mapea observaciones (imagen de cámara, escaneo LiDAR y velocidad medida) a secuencias de acciones. En lugar de predecir una acción por paso, predice un chunk de 30 acciones y ejecuta las 15 primeras antes de replanificar, lo que reduce el error de acumulación típico de políticas de imitación y suaviza el control.

El entrenamiento se realizó durante 10.000 pasos sobre los datasets 1, 2 y 8. Se aplicó un 50% de dropout sobre la velocidad medida, un 10% de dropout en el transformer y un escalado de características LiDAR de 1,2. El checkpoint almacena la configuración de ejecución y el preprocesado necesarios para la inferencia, y se incluyen los ficheros `act.yaml` y `dataset.yaml` como referencia. No se especifican el número de tokens, la composición detallada de los datasets ni si hubo etapas de RLHF o DPO (no aplicables en este contexto de imitación).

## Capacidades

- Navegación simulada de un robot Magni hacia una bandera única.
- Fusión de tres modalidades de entrada: imagen de cámara, escaneo LiDAR y velocidad medida.
- Predicción de chunks de 30 acciones con ejecución de 15 antes de replanificar.
- Tolerancia a la ausencia de velocidad medida gracias al dropout del 50% durante el entrenamiento.
- Evaluación episódica sobre 17 inicios de validación registrados, con métricas de éxito, colisión y timeout.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento (thinking), visión general ni audio.

## Casos de uso

- Evaluación académica de políticas de imitación: el checkpoint sirve para reproducir la evaluación sobre los 17 inicios de validación y comparar configuraciones de ACT (dropout, escala LiDAR, tamaño de chunk) en un entorno simulado controlado.
- Control de navegación en simulación: se integra en el entorno de Exercise 2 mediante el cargador de políticas ACT del assignment, usando la configuración almacenada en el checkpoint para ejecutar la política sin reentrenamiento.
- Estudio de robustez ante pérdida de sensores: el dropout del 50% en velocidad medida permite analizar el comportamiento de la política cuando la odometría no está disponible o es ruidosa.
- Fusión de modalidades cámara-LiDAR: sirve como referencia para diseñar pipelines de percepción que combinen imagen y escaneo LiDAR en tareas de navegación punto a punto.
- Replanificación por chunks: el esquema de 30 acciones predichas y 15 ejecutadas es un caso práctico para estudiar el compromiso entre frecuencia de replanificación y estabilidad del control.
- Base para fine-tuning en tareas similares: al estar en formato PyTorch (`best.pt`) y con los YAML de configuración incluidos, puede reutilizarse como punto de partida en ejercicios de imitación con el mismo robot y espacio de observación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Inicios de validacion registrados | 17 |
| Exito (bandera alcanzada) | 15 (88,2%) |
| Colisiones | 1 |
| Timeouts | 1 |
| Pasos de entrenamiento | 10.000 |
| Chunk de acciones | 30 predichas, 15 ejecutadas |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y no se publican los pesos, por lo que no puede estimarse con fiabilidad.
- GPU recomendadas: no disponible; el entrenamiento y la inferencia se describen en el entorno de Exercise 2, sin especificar hardware.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el cargador de políticas ACT del assignment en el entorno de Exercise 2; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de robótica en PyTorch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACT-T3 | ACT para navegacion simulada | no disponible | no aplica | 88,2% exito en 17 inicios | no disponible | Hugging Face, pesos no contabilizados (0,0 GB) |
| ACT original (Zhao et al.) | ACT para manipulacion | no disponible | no aplica | no disponible | no disponible | Repositorio de investigacion |
| Otros checkpoints del mismo grupo | Politicas de imitacion | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial ni redistribución.
- Pesos no publicados en el repositorio (tamaño de 0,0 GB): la model card indica descargar `best.pt` desde `task3/best.pt`, pero no consta que el fichero esté disponible en el repo de Hugging Face.
- Evaluación limitada a 17 inicios de validación en un único entorno simulado; no hay evidencia de generalización a otros entornos, robots o condiciones.
- Riesgo de sobreajuste a los datasets 1, 2 y 8 y a la tarea concreta de alcanzar una única bandera.
- Dependencia de un cargador y un entorno específicos (Exercise 2), lo que dificulta su reutilización fuera de ese contexto.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de las métricas episódicas reportadas.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/Agentic-Robotics-Group-28/ACT-T3
- Informe de evaluación por episodio (referenciado en la model card): `task3/eval_val_recorded_receding15.json`
- Configuración ACT (referenciada): `task3/act.yaml`
- Configuración de dataset (referenciada): `task3/dataset.yaml`
- Checkpoint (referenciado): `task3/best.pt`
