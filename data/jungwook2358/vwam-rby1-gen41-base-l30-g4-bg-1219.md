# jungwook2358/vwam-rby1-gen41-base-l30-g4-bg-1219

## Resumen

`vwam-rby1-gen41-base-l30-g4-bg-1219` es un checkpoint de mid-training para robótica del autor `jungwook2358`, asociado a la línea de trabajo VWAM (Vision-World-Action Model) sobre el robot RB-Y1. El modelo se etiqueta con el pipeline `robotics` y se publica bajo una licencia `other`, con un tamaño de repositorio de 95,8 GB, lo que indica que contiene pesos y artefactos de entrenamiento de un modelo de gran tamaño orientado a percepción y acción robótica.

El checkpoint parte de los pesos EMA del preentrenamiento "C1 HumanMix PT 100K" y se ha sometido a 50K iteraciones de mid-training conjunto (joint MT) con PF (probablemente *policy flow* o *predictive flow*, no especificado) sobre los bloques 0-29, reduciendo la profundidad de 36 a 30 capas. Los datos de entrenamiento combinan vídeos humanos y datos de robots, restringidos a las tareas DexBench h3/l1/l3/l4 sobre un lienzo T320. El entrenamiento se realizó con 4 GPU, batch de 32 por GPU y acumulación de gradiente 2, es decir, 256 clips por paso del optimizador.

Es relevante porque documenta un experimento reproducible de mid-training robótico con recorte de capas y mezcla de datos humanos y de robot, e incluye registros completos de lanzamiento, contrato de acciones y logs, lo que facilita auditar el procedimiento aunque no se publiquen métricas de rendimiento ni detalles de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de robótica VWAM; profundidad reducida de 36 a 30 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint distribuido del trainer (`checkpoints/iter_*/model`, pesos regulares y EMA) |
| Pipeline | robotics |
| Tamaño del repositorio | 95,8 GB |
| Preentrenamiento base | C1 HumanMix PT 100K (pesos EMA) |
| Iteraciones de mid-training | 50K joint MT con PF sobre bloques 0-29 |
| Datos de entrenamiento | vídeos humanos + datos de robot, tareas DexBench h3/l1/l3/l4, lienzo T320 |
| Configuración de entrenamiento | 4 GPU x 32 x acumulación de gradiente 2 = 256 clips por paso del optimizador |
| Estado del optimizador | no subido |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de indicar que pertenece a la familia VWAM y que el mid-training recorta la red de 36 a 30 capas, actuando sobre los bloques 0-29. El checkpoint se inicializa desde los pesos EMA de un preentrenamiento previo denominado C1 HumanMix PT 100K, y se somete a 50K iteraciones de entrenamiento conjunto con PF sobre un lienzo T320 que mezcla vídeos humanos con datos de robot, limitados a las tareas DexBench h3, l1, l3 y l4.

El procedimiento se ejecuta con 4 GPU, un batch de 32 por GPU y acumulación de gradiente 2, lo que resulta en 256 clips por paso del optimizador. El repositorio incluye argumentos de lanzamiento, preflight de datos, contrato de acciones, logs de entrenamiento y, para la ejecución de warm-up, el fichero `pf-warm/motion_init.pt` con el flujo PF tras 10K iteraciones de calentamiento. El código asociado se encuentra en la rama `jungwook/gen41-pfexp` (commit ccbc2c2c) del proyecto RLDX-2-VWAM, lanzado mediante `vwam/rby1_midtrain/train_gen4_study.sh`. No se especifica si hubo RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Modelo orientado a robótica (pipeline `robotics`) para el robot RB-Y1.
- Entrenamiento con mezcla de vídeos humanos y datos de robot, lo que sugiere capacidad de transferencia de demostraciones humanas a control robótico.
- Cobertura de las tareas DexBench h3, l1, l3 y l4 en el conjunto de mid-training.
- Contrato de acciones documentado en el repositorio (`records/`), lo que implica una interfaz de acción definida para el control del robot.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta soporte de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigación en aprendizaje por imitación robótica: el checkpoint sirve como punto de partida para fine-tuning en tareas de manipulación del robot RB-Y1, aprovechando la mezcla de vídeos humanos y datos de robot del mid-training.
- Reproducción de experimentos de recorte de profundidad: al reducir de 36 a 30 capas y publicar los registros de lanzamiento, permite estudiar el impacto del pruning de bloques en el rendimiento de políticas robóticas.
- Evaluación en el benchmark DexBench: las tareas h3, l1, l3 y l4 están explícitamente cubiertas en el entrenamiento, por lo que el checkpoint es candidato directo para medir rendimiento en esas tareas.
- Estudio de transferencia humano-robot: el uso de vídeos humanos junto con datos de robot en el lienzo T320 permite analizar hasta qué punto las demostraciones humanas mejoran la política resultante.
- Base para mid-training adicional: al incluir el estado del scheduler y del trainer en formato de checkpoint distribuido, se puede reanudar o extender el entrenamiento con nuevos datos o tareas.
- Auditoría de contratos de acción: el repositorio incluye el contrato de acciones y el preflight de datos, útil para validar la interfaz de control antes de desplegar el modelo en un robot real o simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 95,8 GB, lo que da una cota inferior del almacenamiento necesario para descargar los pesos y artefactos.
- El entrenamiento documentado se realizó con 4 GPU, batch de 32 por GPU y acumulación de gradiente 2; no se especifica el modelo de GPU utilizado.
- No se dispone de estimaciones de VRAM para inferencia ni de GPU recomendadas (A100, H100, RTX 4090 u otras).
- No se indica si el modelo cabe en GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI u otras); el formato de checkpoint es el del trainer distribuido, no un formato de inferencia estándar.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas VWAM o modelos de robótica con mezcla de vídeos humanos y datos de robot) con parámetros, contexto, rendimiento ni licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es `other` y no se detallan sus términos en la información disponible; es necesario revisar el fichero de licencia del repositorio antes de cualquier uso comercial.
- No se publican métricas de rendimiento, por lo que no hay evidencia cuantitativa de la calidad del checkpoint en las tareas DexBench cubiertas.
- El modelo está restringido a las tareas DexBench h3, l1, l3 y l4 en el mid-training; su comportamiento fuera de ese conjunto no está documentado.
- El estado del optimizador no se ha subido, lo que limita la reanudación exacta del entrenamiento.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de idioma o contexto.
- El formato de pesos es el checkpoint distribuido del trainer, no un formato estándar de inferencia, lo que añade fricción para el despliegue.
- El repositorio es de gran tamaño (95,8 GB) y no tiene descargas ni likes registrados, lo que sugiere que no ha sido validado por la comunidad.
- No se documenta el modelo de GPU empleado en el entrenamiento ni requisitos de hardware para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/vwam-rby1-gen41-base-l30-g4-bg-1219
- Código: rama `jungwook/gen41-pfexp` (commit ccbc2c2c) del proyecto RLDX-2-VWAM
- Script de lanzamiento: `vwam/rby1_midtrain/train_gen4_study.sh`
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
