# DAVIAN-Robotics/PointmapVLA-Longer-Pretrained

## Resumen

PointmapVLA-Longer-Pretrained es un modelo de vision-language-action (VLA) para robótica desarrollado por DAVIAN-Robotics, aceptado en ICLR 2027 y publicado con el paper arXiv:2612.43639. Construye sobre el backbone vision-language Qwen3.5-4B y añade dos componentes: un codificador de pointmaps que consume nubes de puntos métricas XYZ en el marco base del robot, y un experto de acciones DiT de 32 capas con flow-matching que predice trozos de acciones normalizadas. El modelo total tiene 5,44 mil millones de parámetros en bf16.

Este checkpoint concreto es una versión del mismo entrenamiento que PointmapVLA-Pretrained pero con una segunda etapa más larga: 150.000 pasos en lugar de 50.000, con los mismos datos, tamaño de lote, pérdidas y tasas de aprendizaje. No está pensado para ejecutarse tal cual: es una inicialización para fine-tuning sobre un robot y un esquema de acciones concretos. Su relevancia radica en que mejora las métricas de los fine-tunes derivados en RoboCasa kitchen-24 (79,4 frente a 78,2) y LIBERO (99,2 frente a 99,0), aunque empeora en LIBERO-Plus (91,0 frente a 92,4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA sobre Qwen3.5-4B con codificador de pointmaps y experto de acciones DiT de 32 capas con flow-matching |
| Parametros totales | 5,44 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (3 ficheros, ~11 GB en bf16) |

## Arquitectura y entrenamiento

PointmapVLA se compone de tres bloques principales. Primero, el backbone Qwen3.5-4B vision-language, que procesa las vistas RGB y la instrucción en lenguaje natural. Segundo, un codificador de pointmaps que es una copia de la torre de visión y consume pointmaps XYZ métricos en el marco base del robot (construidos a partir de profundidad, parámetros intrínsecos, extrínsecos cámara-mundo y pose de la base); sus características se suman patch a patch a los tokens RGB. Tercero, un experto de acciones DiT de 32 capas con flow-matching que lee los estados ocultos del backbone en cada capa mediante proyecciones por capa y predice un chunk de acciones normalizadas, con 4 pasos de Euler en inferencia.

El preentrenamiento tiene dos etapas sobre 76,3 millones de frames de robot enriquecidos con pointmaps y 10,7 millones de muestras de VQA espacial 3D emparejadas con pointmaps, con lote global de 368. La etapa 1 (50.000 pasos) hace predicción de siguiente token sobre los datos de VQA y predicción discreta (tokenizada) de acciones sobre los datos de robot. La etapa 2 (150.000 pasos en este checkpoint) hace predicción de acciones por flow-matching con el experto DiT, co-entrenada con los datos de VQA. La cabeza de acciones liberada es genérica de 32 dimensiones (17 reales: posición del efector final 3, rotación 6-D 6, pinza 1, articulaciones 7, más relleno) y la cabeza de estado es de 17 dimensiones.

## Capacidades

- Generación de acciones robóticas en chunks mediante flow-matching con 4 pasos de Euler en inferencia.
- Comprensión de instrucciones en lenguaje natural combinadas con observaciones visuales RGB.
- Razonamiento espacial 3D gracias al codificador de pointmaps métricos en el marco base del robot.
- Respuesta a VQA espacial 3D (capacidad entrenada en la etapa de preentrenamiento).
- Integración de estado propioceptivo del robot como entrada (cabeza de estado de 17 dimensiones).
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Investigación en modelos VLA con conciencia 3D: sirve como punto de partida para estudiar cómo la información métrica de pointmaps mejora el control robótico frente a modelos solo RGB.
- Inicialización para fine-tuning en robots manipuladores: el checkpoint se carga y se ajusta sobre un robot y un esquema de acciones concretos, aprovechando que las cuatro cabezas dependientes del layout se remapean automáticamente al cargar.
- Manipulación en cocinas simuladas: los fine-tunes derivados alcanzan 79,4 ± 0,7 en RoboCasa kitchen-24, lo que lo hace adecuado para tareas de manipulación de objetos en entornos de cocina.
- Benchmarking de manipulación en LIBERO: los fine-tunes derivados alcanzan 99,2 ± 0,1 en las cuatro suites de LIBERO, útil como referencia para comparar métodos de VLA.
- Evaluación de robustez ante perturbaciones: LIBERO-Plus con 91,0 ± 0,3 permite medir el comportamiento bajo condiciones fuera de distribución.
- Desarrollo de pipelines de entrenamiento reproducible: el repositorio PointmapVLA incluye recetas de fine-tuning y arnés de evaluación para reproducir los resultados del paper.
- Investigación sobre flow-matching en acción continua: el experto DiT de 32 capas con proyecciones por capa es un componente reutilizable para estudiar alternativas a la predicción discreta de acciones.

## Benchmarks y rendimiento

Este checkpoint no se evalúa directamente; los resultados corresponden a los fine-tunes derivados de él, comparados con los fine-tunes del modelo de 50.000 pasos (números del paper):

| Benchmark | Fine-tune desde este modelo | Fine-tune desde el modelo de 50.000 pasos |
|---|---|---|
| RoboCasa kitchen-24 | 79,4 ± 0,7 | 78,2 ± 0,9 |
| LIBERO (4 suites) | 99,2 ± 0,1 | 99,0 ± 0,1 |
| LIBERO-Plus | 91,0 ± 0,3 | 92,4 ± 0,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,44 B parámetros en bf16 los pesos ocupan ~11 GB, por lo que se necesita al menos ~12-16 GB de VRAM para cargar el modelo completo en bf16.
- GPU recomendadas: no disponible en la documentación; para fine-tuning se indica un mínimo de 4 GPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de pesos (~11 GB) sugiere que podría caber en GPUs de 16 GB o más en bf16, pero no se documenta.
- Opciones de despliegue: la librería propia `pointmapvla` con `PointmapVLA.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-Longer-Pretrained | 5,44 B | no disponible | RoboCasa 79,4; LIBERO 99,2; LIBERO-Plus 91,0 (fine-tunes) | MIT | Hugging Face |
| PointmapVLA-Pretrained | no disponible | no disponible | RoboCasa 78,2; LIBERO 99,0; LIBERO-Plus 92,4 (fine-tunes) | MIT | Hugging Face |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No está pensado para ejecutarse tal cual: requiere fine-tuning sobre el robot y el esquema de acciones objetivo antes de cualquier uso.
- Sin profundidad no hay pointmap, y el modelo fue entrenado con pointmaps presentes, por lo que la ausencia de profundidad degrada su funcionamiento esperado.
- El layout de cabeza de 32 D / 17 D es una conveniencia de preentrenamiento; al cargar en un config de fine-tuning, las cuatro cabezas dependientes del layout se remapean y el resto se inicializa de nuevo.
- Empeora respecto al modelo de 50.000 pasos en LIBERO-Plus (91,0 frente a 92,4), lo que sugiere menor robustez ante condiciones fuera de distribución pese a mejorar en los otros benchmarks.
- El código de preentrenamiento no forma parte de esta release.
- No se documentan sesgos conocidos ni idiomas soportados.
- Licencia MIT: permite uso comercial, pero el modelo es de investigación y requiere fine-tuning previo.

## Enlaces

- Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-Pretrained
- Paper: https://arxiv.org/abs/2612.43639
- Repositorio de código: https://github.com/DAVIAN-Robotics/PointmapVLA
- Modelo de 50.000 pasos: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- Fine-tune RoboCasa: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-RoboCasa
- Fine-tune LIBERO: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-LIBERO
- Fine-tune RoboCasa (50k): https://huggingface.co/DAVIAN-Robotics/PointmapVLA-RoboCasa
- Fine-tune LIBERO (50k): https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO
- Colección PointmapVLA: https://huggingface.co/collections/DAVIAN-Robotics/pointmapvla-6ad5c4aca150e48c97576ffd
