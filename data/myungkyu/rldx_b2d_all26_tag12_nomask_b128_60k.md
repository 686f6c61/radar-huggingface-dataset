# Myungkyu/rldx_b2d_all26_tag12_nomask_b128_60k

## Resumen

rldx_b2d_all26_tag12_nomask_b128_60k es un modelo de visión-lenguaje-acción (VLA) para robótica, resultado de un ajuste fino del modelo base RLWRLD/RLDX-1-PT sobre el conjunto de datos Bench2Dex/teleopdata. Lo publica el usuario Myungkyu y su propósito es servir como ablación de referencia (baseline) dentro de la familia RLDX-1: concretamente, evalúa el efecto de desactivar el enmascaramiento de ruido en las dimensiones de padding de las acciones (`action_noise_mask_dim=0`) manteniendo un dropout de estado de 0.5.

El modelo consume tres vistas de cámara (cabeza y dos muñecas), un estado articular de 14 dimensiones y una instrucción de tarea en lenguaje natural, y produce como salida 14 objetivos articulares absolutos. Está entrenado para el escenario concreto ur5_rh56dfx_3 de Bench2Dex, con demostraciones de replay-generalization y orden articular canónico del registro.

Con 7.032 millones de parámetros y un repositorio de 14,1 GB, es un modelo de tamaño medio orientado a inferencia robótica de manipulación, no a generación de texto general. Su relevancia es acotada: interesa a investigadores que reproducen ablaciones sobre RLDX-1 o que trabajan con el benchmark Bench2Dex, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (VLA; video length 4 / stride 2, tres vistas de cámara, horizonte de acción 50) |
| Parametros totales | 7.032.139.840 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura RLDX-1-PT, un modelo de visión-lenguaje-acción que procesa secuencias de vídeo (longitud 4, stride 2) junto con tres flujos de imagen de cámara (cabeza y muñecas izquierda y derecha), un vector de estado articular de 14 dimensiones y una instrucción de tarea textual. La salida es un conjunto de 14 objetivos articulares absolutos con un horizonte de acción de 50 pasos. La model card referencia el backbone y el tokenizador del modelo base por identificador de Hub, en lugar de incluirlos en el repositorio.

El ajuste fino se realizó sobre el subconjunto Bench2Dex/teleopdata, en el escenario ur5_rh56dfx_3, con demostraciones de replay-generalization, cuatro vistas y orden articular canónico del registro. El entrenamiento usó un batch de 128 durante 60.000 pasos, con dropout de estado de 0,5 y sin enmascaramiento de ruido en las dimensiones de padding (`action_noise_mask_dim=0`), que es precisamente la variable de ablación frente a otras variantes de la familia. El checkpoint publicado es el final y no incluye el estado del optimizador. El código asociado está en RLWRLD/RLDX, rama myungkyu/jitter-patch, commit 21f674b4. No se detalla la composición completa del dataset, el número total de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación: genera trayectorias de 14 articulaciones absolutas a partir de observaciones visuales y estado articular.
- Percepción multivista: integra simultáneamente imagen de cabeza y de ambas muñecas.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante texto.
- Predicción con horizonte de acción de 50 pasos, útil para control con ejecución por bloques.
- Procesamiento de secuencias de vídeo cortas (longitud 4, stride 2) como contexto temporal.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en ablaciones de VLA: replicar el efecto de desactivar el enmascaramiento de ruido en dimensiones de padding comparando este checkpoint con las variantes enmascaradas de RLDX-1 sobre el mismo escenario.
- Manipulación con robot UR5 y pinza RH56DFX: el modelo está entrenado específicamente para esta combinación y produce directamente consignas articulares de 14 dimensiones, por lo que sirve como política de control en ese montaje.
- Evaluación sobre Bench2Dex: usar el modelo como baseline en el escenario ur5_rh56dfx_3 con las demostraciones de replay-generalization del benchmark.
- Tareas que requieren realimentación visual de muñeca: al incorporar vistas de ambas muñecas, es adecuado para agarres y manipulaciones finas donde la cámara de cabeza no ve el contacto.
- Control con ejecución por bloques: el horizonte de 50 pasos permite ejecutar secuencias de acciones antes de recalcular, reduciendo la frecuencia de inferencia.
- Punto de partida para ajuste fino propio: al derivar de RLWRLD/RLDX-1-PT y publicarse en safetensors, puede servir como inicialización para nuevos escenarios con instrucciones en lenguaje natural.
- Reproducción de experimentos: el commit de código y los hiperparámetros están documentados, lo que facilita la reproducibilidad del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia de orden de magnitud, 7.032 millones de parámetros en safetensors ocupan aproximadamente 14 GB en precisión de 16 bits, a lo que hay que sumar el backbone y el tokenizador referenciados por Hub y el coste de las tres vistas de imagen.
- GPU recomendadas: no disponibles. Por tamaño, un modelo de este orden requiere GPUs de datacenter (A100, H100) o tarjetas consumer de gama alta con suficiente VRAM para pesos y activaciones.
- Cabe en GPU consumer: no confirmado; depende de la cuantización, que no está documentada.
- Opciones de despliegue: no disponibles; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo VLA de robótica el pipeline habitual sería el código de RLWRLD/RLDX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_b2d_all26_tag12_nomask_b128_60k | 7.032 M | no disponible | VLA robótica (Bench2Dex, ur5_rh56dfx_3) | no disponible | Hugging Face |
| RLWRLD/RLDX-1-PT | no disponible | no disponible | VLA robótica (modelo base) | no disponible | Hugging Face |
| Otras variantes de ablación RLDX-1 | no disponible | no disponible | VLA robótica | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de ablación: su finalidad es comparativa dentro de la familia RLDX-1; no debe interpretarse como la variante de mejor rendimiento.
- Especialización estrecha: entrenado para el escenario ur5_rh56dfx_3 de Bench2Dex, con un robot y una pinza concretos y un orden articular canónico; no es transferible sin ajuste a otros montajes.
- Sin enmascaramiento de ruido en dimensiones de padding (`action_noise_mask_dim=0`), lo que puede afectar a la estabilidad del entrenamiento y a la calidad de las acciones en dimensiones no utilizadas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y al modelo base.
- Idiomas no disponibles: no se especifica qué lenguas admiten las instrucciones de tarea.
- Riesgo de alucinación y sesgos: no documentados; en modelos VLA el fallo típico es la generación de trayectorias inviables ante observaciones fuera de distribución.
- Checkpoint final sin estado del optimizador: no permite reanudar el entrenamiento exactamente, solo reinicializar o ajustar de nuevo.
- Fecha de creación indicada como 2026-10-12, posterior a la de actualización, lo que conviene verificar en el Hub.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_b2d_all26_tag12_nomask_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset: https://huggingface.co/datasets/Bench2Dex/teleopdata
- Código: RLWRLD/RLDX, rama myungkyu/jitter-patch, commit 21f674b4 (sin URL directa en la información disponible)
