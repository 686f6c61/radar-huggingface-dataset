# HorizonRobotics/WAX

## Resumen

WAX es un modelo accion-mundo (world-action model) para aprendizaje robótico entre encarnaciones, desarrollado por HorizonRobotics. Aprende una representación compartida del movimiento del efector final a partir de demostraciones humanas y de robots, y después se adapta a los controles articulares específicos de cada robot. Utiliza el contexto visual para predecir cómo cambiará la escena y usa esas predicciones para guiar sus acciones.

El modelo se publica en formato safetensors como un checkpoint de robótica (pipeline `robotics`) orientado a tareas de manipulación. El repositorio ocupa 286,9 GB e incluye checkpoints y scripts de evaluación para seis benchmarks: RoboDojo, Bench2Dex, HandsOn, Mind2Act, DexJoCo y LocoMan.

Es relevante ahora porque propone una arquitectura que unifica la predicción de dinámica visual con la generación de acciones, lo que permite transferir habilidades entre distintos robots y humanos sin reentrenar desde cero. La model card no detalla parámetros, contexto ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | World-action model (predicción visual + generación de acciones); no disponible el detalle interno |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WAX combina un modelo de mundo visual, que anticipa la evolución de la escena a partir de la observación, con un decodificador de acciones. La interfaz entre ambos es una representación compartida del movimiento del efector final aprendida de demostraciones humanas y robóticas; esa representación se mapea después a los controles articulares propios de cada robot. La model card no especifica el backbone (transformer, difusión o híbrido), el número de parámetros ni la longitud de contexto.

Tampoco se detallan la composición del dataset, el número de tokens o pasos de entrenamiento, ni el uso de RLHF o DPO. La información disponible se limita a los benchmarks evaluados (RoboDojo, Bench2Dex, HandsOn, Mind2Act, DexJoCo y LocoMan) y a la referencia al paper arXiv:2612.06185.

## Capacidades

- Predicción de dinámica visual: anticipa cómo cambiará una escena a partir de contexto visual.
- Generación de acciones para manipulación robótica, guiada por las predicciones visuales.
- Aprendizaje entre encarnaciones: representación compartida de movimiento del efector final para humanos y robots.
- Adaptación a controles articulares específicos de cada robot.
- Evaluación integrada en seis benchmarks de manipulación (RoboDojo, Bench2Dex, HandsOn, Mind2Act, DexJoCo, LocoMan).
- Soporte de tool calling, agentes, multilingüismo, thinking mode, visión generalista y audio: no disponible.

## Casos de uso

- Manipulación robótica de propósito general: el modelo predice la evolución de la escena y genera acciones del efector final para tareas de picking, colocación y ensamblaje.
- Transferencia entre robots: al usar una representación compartida del movimiento del efector final, permite reutilizar demostraciones de un robot o de un humano en otro robot con distinta cinemática.
- Aprendizaje a partir de vídeo humano: aprovecha demostraciones humanas para inicializar políticas robóticas sin necesidad de teleoperación costosa.
- Evaluación en simulación: los checkpoints específicos de RoboDojo, Bench2Dex, Mind2Act, DexJoCo y LocoMan permiten reproducir resultados en entornos simulados antes de desplegar en hardware.
- Investigación en world models: sirve como referencia para estudiar la relación entre predicción visual y planificación de acciones en entornos manipulativos.
- Benchmarking comparativo de políticas robóticas: los scripts de evaluación incluidos en el repositorio facilitan comparar WAX frente a otras políticas en los mismos conjuntos de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo enlaza a instrucciones de descarga y evaluación para RoboDojo, Bench2Dex, HandsOn, Mind2Act, DexJoCo y LocoMan, sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 286,9 GB, por lo que el checkpoint completo no cabe en GPUs de consumo.
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en GPU de consumo: no es viable con el tamaño de pesos indicado; no se indica ninguna cuantización.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son stacks típicos para modelos robóticos de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de parámetros, contexto, rendimiento ni licencia de WAX, ni referencias a modelos comparables.

## Limitaciones y advertencias

- No se publica la licencia, por lo que no puede asumirse uso comercial sin consultar al autor.
- No se detallan sesgos, riesgos de alucinación ni limitaciones de idioma.
- No se especifica la arquitectura interna ni el número de parámetros, lo que dificulta estimar coste de entrenamiento e inferencia.
- El tamaño del repositorio (286,9 GB) implica requisitos de almacenamiento y ancho de banda elevados.
- Al ser un modelo orientado a robótica, cualquier despliegue en hardware físico requiere validación de seguridad independiente.
- No hay cifras publicadas de benchmarks en la información disponible, por lo que no puede verificarse su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/WAX
- Proyecto: https://sunzhihao18.github.io/WAX/
- Paper: https://arxiv.org/abs/2612.06185
- Instrucciones RoboDojo: https://huggingface.co/HorizonRobotics/WAX/blob/main/RoboDojo/README.md
- Instrucciones Bench2Dex: https://huggingface.co/HorizonRobotics/WAX/blob/main/Bench2Dex/README.md
- Instrucciones HandsOn: https://huggingface.co/HorizonRobotics/WAX/blob/main/HandsOn/README.md
- Instrucciones Mind2Act: https://huggingface.co/HorizonRobotics/WAX/blob/main/Mind2Act/README.md
- Instrucciones DexJoCo: https://huggingface.co/HorizonRobotics/WAX/blob/main/DexJoCo/README.md
- Instrucciones LocoMan: https://huggingface.co/HorizonRobotics/WAX/blob/main/LocoMan/README.md
