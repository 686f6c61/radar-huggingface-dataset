# Myungkyu/rldx_robodojo_vanilla_b128_60k

## Resumen

rldx_robodojo_vanilla_b128_60k es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario Myungkyu y derivado por ajuste fino del modelo base RLWRLD/RLDX-1-PT. Se trata de un baseline "vanilla" entrenado sobre el conjunto RoboDojo-Benchmark/RoboDojo en el denominado "Sim co-train setting", con 35 tareas y 100 episodios por tarea, sobre un robot dual ARX X5 y con exportación oficial de LeRobot. El modelo recibe imágenes de tres cámaras (cabeza y muñecas izquierda y derecha), un estado articular de 14 dimensiones y una instrucción de tarea, y produce como salida objetivos articulares absolutos de 14 dimensiones.

El interés de esta ficha es fundamentalmente metodológico: sirve como referencia reproducible para evaluar variantes posteriores sobre el mismo benchmark. No es un modelo de propósito general ni un asistente conversacional, sino un componente de control robótico que traduce instrucciones en lenguaje natural e imágenes en comandos de articulaciones. Su relevancia actual radica en el auge de los modelos VLA como interfaz unificada entre percepción, lenguaje y control motor, y en la necesidad de baselines públicos y bien documentados para comparar arquitecturas y estrategias de entrenamiento.

El checkpoint pesa 13,8 GB y contiene 6.912.896.320 parámetros en formato safetensors. La model card no especifica licencia ni idiomas soportados, y el repositorio tiene un uso muy reducido (32 descargas y 1 like en la fecha de consulta), lo que sugiere que se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (modelo visión-lenguaje-acción; video length 4 / stride 2, tres vistas de cámara, horizonte de acción 50) |
| Parámetros totales | 6.912.896.320 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | RLWRLD/RLDX-1-PT |
| Dataset de entrenamiento | RoboDojo-Benchmark/RoboDojo (35 tareas x 100 episodios) |
| Entradas | imágenes de cabeza + muñeca izquierda + muñeca derecha, estado articular 14-d, instrucción de tarea |
| Salidas | objetivos articulares absolutos 14-d |
| Configuración de entrenamiento | batch 128, 60.000 pasos, checkpoint final (sin estado del optimizador) |
| Técnicas de regularización | padding-dimension noise masking (action_noise_mask_dim=14), state dropout 0.5 |
| Código | RLWRLD/RLDX en rama myungkyu/jitter-patch, commit 21f674b4 |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura RLDX-1-PT, un VLA que combina un backbone de video y lenguaje con un cabezal de predicción de acciones. La configuración declarada en la model card especifica video length 4 con stride 2, tres vistas de cámara y un horizonte de acción de 50 pasos, lo que implica que el modelo predice secuencias de acciones a futuro en lugar de un único comando. La entrada de estado es un vector de 14 dimensiones correspondiente a las articulaciones del robot dual ARX X5, y la salida son objetivos articulares absolutos de la misma dimensionalidad.

El ajuste fino se realizó con batch de 128 durante 60.000 pasos sobre el conjunto RoboDojo en configuración de co-entrenamiento en simulación (35 tareas, 100 episodios por tarea, exportación oficial de LeRobot). Se aplicaron dos técnicas de regularización relevantes: enmascarado de ruido en la dimensión de padding (action_noise_mask_dim=14) y dropout de estado con probabilidad 0,5. El checkpoint publicado es el final del entrenamiento y no incluye el estado del optimizador. Las configuraciones referencian el backbone y el tokenizer base por identificador de Hub, por lo que la reproducibilidad depende de la disponibilidad de RLWRLD/RLDX-1-PT. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Control robótico guiado por instrucciones en lenguaje natural: traduce una instrucción de tarea junto con observaciones visuales en objetivos articulares de 14 dimensiones.
- Percepción multivista: consume simultáneamente imágenes de cabeza y de ambas muñecas, lo que permite razonar sobre la escena y sobre la configuración de las pinzas.
- Predicción de secuencias de acción con horizonte de 50 pasos.
- Fusión de estado propioceptivo (14-d) con observaciones visuales y texto.
- Operación sobre robot bimanual dual ARX X5 en entornos simulados del benchmark RoboDojo.
- Uso como baseline de referencia para comparar variantes de entrenamiento sobre el mismo conjunto de tareas.
- Soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, modo thinking, visión general o audio: no disponible (no se declara ninguna de estas capacidades en la información proporcionada).

## Casos de uso

- Baseline de investigación en benchmarks VLA: emplear el checkpoint como referencia "vanilla" contra la que medir variantes de arquitectura, aumentación de datos o estrategias de regularización sobre RoboDojo, gracias a que su configuración de entrenamiento está documentada de forma explícita.
- Evaluación de manipulación bimanual en simulación: el modelo está entrenado sobre 35 tareas con robot dual ARX X5, por lo que sirve para reproducir experimentos de coordinación de dos brazos en el simulador antes de transferir a hardware.
- Estudio de robustez ante dropout de estado: al haberse entrenado con state dropout 0,5, es un punto de partida adecuado para analizar cómo afecta la ausencia parcial de propiocepción al control, un escenario habitual cuando fallan sensores.
- Análisis de enmascarado de ruido en acciones: la técnica action_noise_mask_dim=14 permite investigar cómo el modelo maneja dimensiones de acción con distinto nivel de ruido, útil para diseñar esquemas de augmentación en robótica.
- Punto de partida para ajuste fino en tareas propias: al estar publicado como safetensors con configuraciones que referencian el backbone por Hub ID, puede reutilizarse como inicialización para nuevos conjuntos de tareas con el mismo formato de entradas y salidas.
- Docencia y divulgación sobre VLA: su tamaño contenido (6,9 mil millones de parámetros) y su naturaleza de baseline lo hacen apropiado para ilustrar el pipeline completo de un modelo visión-lenguaje-acción en cursos y talleres.
- Reproducción de experimentos con LeRobot: la exportación oficial de LeRobot facilita integrar el modelo en flujos de entrenamiento y evaluación ya existentes en ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de 16 bits: en torno a 14 GB solo para pesos, más el coste de activaciones y del procesamiento de tres flujos de vídeo, por lo que se recomienda un mínimo de 24 GB para operar con holgura.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para despliegue de referencia; RTX 4090 (24 GB) puede ser suficiente en fp16 con lotes pequeños, aunque el margen es ajustado.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090) si se reduce el tamaño de lote; en tarjetas de 16 GB requeriría cuantización, para la que no se documentan recetas en la información disponible.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo de robótica con salidas de acción y no un modelo de chat, los servidores de inferencia de texto habituales (vLLM, TGI) no son directamente aplicables sin adaptación. El código de referencia está en el repositorio RLWRLD/RLDX, rama myungkyu/jitter-patch, commit 21f674b4.
- Latencia y throughput: no disponibles. El horizonte de acción de 50 pasos y la ventana de vídeo de 4 fotogramas condicionan el coste por inferencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_robodojo_vanilla_b128_60k | 6.912.896.320 | no disponible | VLA robótico (baseline RoboDojo) | no disponible | Hugging Face, 32 descargas |
| RLWRLD/RLDX-1-PT | no disponible | no disponible | VLA robótico (modelo base) | no disponible | Hugging Face |
| Otras variantes sobre RoboDojo | no disponible | no disponible | VLA robótico | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: la ausencia de licencia explícita impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Ámbito restringido: el modelo está entrenado para 35 tareas concretas del benchmark RoboDojo sobre robot dual ARX X5; no se espera generalización a otros robots, morfologías o tareas fuera de esa distribución.
- Entrenamiento en simulación: el co-entrenamiento se realizó en el simulador, por lo que la transferencia a hardware real (sim-to-real gap) no está validada en la información disponible.
- Idiomas no especificados: se desconoce qué lenguas entienden las instrucciones de tarea, lo que limita su uso fuera del conjunto de instrucciones del benchmark.
- Riesgo de alucinación de acciones: como todo modelo generativo de acciones, puede producir trayectorias plausibles pero incorrectas; en robótica esto se traduce en colisiones o manipulaciones fallidas, por lo que requiere capas de seguridad y validación en tiempo de ejecución.
- Checkpoint final sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este punto sin reproducir la configuración previa.
- Dependencia de identificadores de Hub: las configuraciones referencian el backbone y el tokenizer por ID, de modo que cambios o retiradas del modelo base pueden romper la reproducibilidad.
- Adopción muy baja: 32 descargas y 1 like indican que el modelo no ha sido validado por la comunidad; no hay evidencia externa de su comportamiento.
- Sin datos de benchmarks: no hay métricas publicadas de éxito en tareas, lo que impide estimar su rendimiento real frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_robodojo_vanilla_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Repositorio de código RLWRLD/RLDX (rama myungkyu/jitter-patch, commit 21f674b4): https://github.com/RLWRLD/RLDX/tree/myungkyu/jitter-patch
- LeRobot (ecosistema de exportación citado): https://github.com/huggingface/lerobot
