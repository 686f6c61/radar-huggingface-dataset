# Morris0401/act-toyblocks-l1t-40

## Resumen

ACT for Toy Blocks Collection: L1-T-40 es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) entrenado con la librería LeRobot 0.4.4. Lo publica el usuario Morris0401 como parte de un proyecto académico de IA física, y resuelve una tarea concreta de manipulación: la recogida de bloques de juguete en un entorno simulado. El modelo se entrenó desde cero durante 40.000 pasos con un batch size de 32, usando un backbone ResNet18 y un horizonte de acción (*action chunk*) de 100.

El checkpoint corresponde a una rama experimental ("L1-T-40") con 40 demostraciones: las 20 iniciales más 20 adicionales grabadas para cubrir todas las celdas de una especificación de cobertura. Se publica explícitamente para reproducir las comparativas de un informe, no como política principal del proyecto (que es L2-T-60, con 96/100 de éxito). Su interés es doble: sirve como referencia reproducible en experimentos de aprendizaje por imitación con pocos datos y como ejemplo de pipeline completo LeRobot (dataset, entrenamiento, evaluación en simulación y publicación en el Hub).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18 |
| Parámetros totales | 51.673.736 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizonte de acción de 100 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot (LeRobot 0.4.4) |
| Pipeline | robotics |
| Tamaño del repositorio | 0,2 GB |
| Dataset de entrenamiento | Morris0401/toyblocks-l1t-40 (40 demostraciones) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una política de imitación basada en transformer que predice bloques de acciones futuras en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación de precisión. En este checkpoint el backbone visual es una ResNet18 y el horizonte de predicción (*action chunk*) es de 100 pasos. El modelo se entrenó desde cero durante 40.000 pasos con batch size 32 sobre 40 demostraciones del dataset `Morris0401/toyblocks-l1t-40`.

La rama L1-T-40 corresponde a la "ronda 1" de una rama dirigida del proyecto: las 20 demostraciones iniciales más 20 grabadas específicamente para rellenar todas las celdas de una especificación de cobertura. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de refinamiento posteriores al entrenamiento supervisado; cada política del proyecto proviene de una única ejecución de entrenamiento. No se detallan innovaciones técnicas adicionales más allá del propio esquema de action chunking de ACT.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (chunks de 100 pasos) a partir de observaciones visuales para la tarea de recogida de bloques de juguete.
- Percepción visual: procesa imágenes mediante un backbone ResNet18 integrado en la política.
- Ejecución en simulación: evaluado formalmente en escenarios simulados con semillas fijas (101 y 202).
- Reproducibilidad: el checkpoint está pensado para reproducir las comparativas de un informe académico.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.
- No se documentan capacidades de visión general, audio ni modos de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos de aprendizaje por imitación: el checkpoint permite replicar exactamente las métricas del informe (80/100 de éxito) ejecutando la evaluación en simulación con las semillas 101 y 202, lo que resulta útil para validar pipelines de investigación.
- Estudio de curvas de datos en robótica: al compararse con L2-T-60 (96/100), sirve para analizar cuánto mejora la política al pasar de 40 a 60 demostraciones y de una rama L1 a L2.
- Línea base (*baseline*) en proyectos de IA física: se puede usar como referencia de rendimiento para nuevas políticas entrenadas sobre el mismo dataset `toyblocks-l1t-40`.
- Validación de pipelines LeRobot: al estar publicado con `library_name: lerobot`, permite probar la carga de checkpoints ACT, la integración con el Hub y el flujo de evaluación en simulación de LeRobot 0.4.4.
- Docencia y formación: ejemplo completo y ligero (0,2 GB) de un flujo de trabajo que va del dataset al entrenamiento, la evaluación y la publicación de un modelo de robótica.
- Benchmarking de hardware de inferencia para políticas pequeñas: con ~51,7 M de parámetros, es adecuado para medir latencia de inferencia de políticas ACT en distintas GPUs.

## Benchmarks y rendimiento

| Evaluación formal en simulación | Éxitos |
|---|---|
| Semilla 101 | 39/50 |
| Semilla 202 | 41/50 |
| Total | 80/100 |

La política principal del proyecto, L2-T-60, obtiene 96/100 en las mismas escenas. No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repo de 0,2 GB, la huella en memoria es pequeña y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,2 GB de repositorio), aunque no se documenta una lista oficial de GPUs compatibles.
- Opciones de despliegue: LeRobot 0.4.4 (librería nativa del checkpoint); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Dataset | Evaluación en simulación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Morris0401/act-toyblocks-l1t-40 | 51.673.736 | 40 demostraciones | 80/100 (semillas 101 y 202) | no disponible | Hugging Face (LeRobot) |
| Morris0401/act-toyblocks-l2t-60 | no disponible | 60 demostraciones (según la model card) | 96/100 en las mismas escenas | no disponible | Hugging Face (LeRobot), política principal del proyecto |

No se dispone de información sobre otros modelos comparables de la misma categoría (políticas ACT para la tarea de recogida de bloques) en la información proporcionada. La única alternativa documentada es L2-T-60 del mismo autor, que supera a L1-T-40 en 16 puntos porcentuales de éxito (96/100 frente a 80/100).

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada exclusivamente para la tarea de recogida de bloques de juguete en simulación; no se documenta su transferencia a entornos reales.
- Evaluación limitada: solo se reportan resultados en dos semillas (101 y 202), sin intervalos de confianza ni evaluación en hardware físico.
- Datos escasos: entrenada con 40 demostraciones, lo que puede limitar la generalización a variaciones no cubiertas por la especificación de cobertura.
- Licencia no disponible: no se especifica licencia, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo de robótica el riesgo relevante es el de fallos de manipulación en escenarios fuera de distribución.
- Riesgo de alucinación: no aplica en el sentido lingüístico; el riesgo equivalente es la generación de acciones incorrectas o inseguras fuera de las condiciones de entrenamiento.
- Cada política proviene de una única ejecución de entrenamiento, sin datos sobre varianza entre semillas de entrenamiento.
- No se documentan limitaciones de idioma ni de contexto, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morris0401/act-toyblocks-l1t-40
- Dataset de entrenamiento: https://huggingface.co/datasets/Morris0401/toyblocks-l1t-40
- Política principal del proyecto (L2-T-60): https://huggingface.co/Morris0401/act-toyblocks-l2t-60
- Código y pasos de reproducción: https://github.com/morris0401/physical-ai26-course-project/tree/main/experiments/lowdata
