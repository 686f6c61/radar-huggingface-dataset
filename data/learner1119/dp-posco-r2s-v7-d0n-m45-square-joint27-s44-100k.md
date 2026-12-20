# learner1119/dp-posco-r2s-v7-d0n-m45-square-joint27-s44-100k

## Resumen

`dp-posco-r2s-v7-d0n-m45-square-joint27-s44-100k` es una política robótica de una sola tarea entrenada con Diffusion Policy sobre el framework LeRobot 0.4.4, publicada por el usuario `learner1119`. No es un modelo de lenguaje: es un checkpoint de control motor que genera trayectorias de articulaciones para un brazo y una mano diestros (27 grados de libertad en total) en una tarea concreta de manipulación industrial: colocar un saggar cuadrado (una bandeja refractaria de 400 g) con el brazo y la mano derechos sobre la bandeja derecha.

El modelo pertenece a la escalera de datos `posco_r2s_v7_d0n_m45_square_joint27`, un conjunto de variantes experimentales donde esta versión concreta (`d0n`) elimina todas las pausas de la trayectoria D0 (inicio, cierre y apertura de mano, uniones y final) y la sustituye por ticks en movimiento a velocidad D0 o a la velocidad de los vecinos en movimiento, sin ticks de D1. Se entrenó sobre 45 layouts reales (los 45 que conservaron las siete variantes de la escalera) con un modelo real2sim de MuJoCo en el que la pantalla derecha actúa como muro de colisión.

Su relevancia es acotada y de nicho: sirve como referencia reproducible de entrenamiento de Diffusion Policy con observaciones multimodales (cámara de cabeza y cámara de muñeca derecha renderizadas en MuJoCo), estado/acción en espacio articular absoluto y una receta de hiperparámetros documentada (AdamW 1e-4 con decaimiento coseno, batch 32, imágenes 192 x 336, 100 000 pasos en una NVIDIA B200). No tiene descargas ni likes, y no se ha publicado información sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |
| Tarea | Política de una sola tarea: colocar saggar cuadrado sobre la bandeja derecha |
| Observaciones | 2 cámaras (cabeza + muñeca derecha, render MuJoCo) |
| Estado / acción | `joint27`: brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Resolución de imagen | 192 x 336 |
| Escalado de estado/acción | [-1, 1] |
| Semilla | 44 |
| Pasos de entrenamiento | 100 000 (checkpoint cada 50 000) |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Tamaño del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un método de imitación que aprende a generar secuencias de acciones mediante un proceso de difusión condicionado por observaciones (en este caso, dos vistas de cámara y el estado articular). La salida es un horizonte de 32 pasos de objetivos articulares absolutos en el espacio `joint27`, que combina los 7 grados de libertad del brazo derecho con los 20 de la mano derecha.

El entrenamiento se realizó con LeRobot 0.4.4, optimizador AdamW con tasa de aprendizaje 1e-4 y planificación coseno, batch de 32, imágenes de 192 x 336 y 100 000 pasos sobre una única NVIDIA B200, con semilla 44 y checkpoints cada 50 000 pasos. Los datos provienen del conjunto `posco_r2s_v7_d0n_m45_square_joint27`, que parte de la trayectoria D0 con todas las esperas eliminadas (inicio, cierre y apertura de mano, uniones y final): los ticks en movimiento conservan la velocidad D0, las pausas se recorren a la velocidad de sus vecinos en movimiento, no hay retención en el cierre y no se incluyen ticks de D1. Se usaron 45 layouts reales, los mismos 45 que mantuvieron las siete variantes de la escalera, simulados en MuJoCo con un modelo real2sim donde la pantalla derecha es un muro de colisión y el saggar pesa 400 g.

## Capacidades

- Generación de trayectorias de control motor para una tarea de manipulación concreta: colocar un saggar cuadrado sobre la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (brazo derecho 7 + mano derecha 20).
- Condicionamiento multimodal con dos cámaras: vista de cabeza y vista de muñeca derecha.
- Predicción de secuencias de acciones con horizonte de 32 pasos.
- Generalización limitada a los 45 layouts reales incluidos en el conjunto de entrenamiento.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Recogida de saggar en línea de producción: la política recibe la vista de cabeza y la de muñeca y emite objetivos articulares para aproximar, cerrar la mano, elevar y depositar el saggar en la bandeja derecha, aprovechando que el entrenamiento cubre los 45 layouts reales de la escalera.
- Evaluación de recetas de datos en robótica: al ser una variante `d0n` de la escalera `posco_r2s_v7`, sirve para comparar el efecto de eliminar las pausas de la trayectoria frente a otras variantes de la misma familia con idéntico conjunto de layouts.
- Validación real2sim: el checkpoint se entrenó con un modelo MuJoCo que trata la pantalla derecha como muro de colisión, por lo que es adecuado para probar la transferencia de políticas entrenadas en simulación a una celda física con esa geometría.
- Benchmark de Diffusion Policy en LeRobot: la receta está completamente documentada (AdamW 1e-4 coseno, batch 32, 192 x 336, 100 000 pasos, semilla 44), lo que permite reproducir el entrenamiento y usarlo como línea base interna.
- Investigación en manipulación con manos articuladas: el espacio de acción `joint27` con 20 grados de libertad en la mano derecha lo hace útil para estudiar el control de manos diestras en tareas de agarre y colocación.
- Integración en pipelines de imitación: el formato `model.pt` con pesos y estadísticas de normalización se carga directamente en LeRobot 0.4.4, lo que facilita su uso como componente de un bucle de control supervisado en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1.1 GB, lo que da una cota superior del tamaño de los pesos y estadísticas almacenados, pero no se detalla el desglose por checkpoint.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se especifica hardware de inferencia.
- Cabe en GPU de consumo: no disponible, aunque el tamaño del repositorio (1.1 GB) sugiere que la inferencia es viable en GPUs de gama media, sin confirmación del autor.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/dp-posco-r2s-v7-d0n-m45-square-joint27-s44-100k` | Diffusion Policy (LeRobot 0.4.4) | no disponible | Horizonte 32 | no disponible | Hugging Face, 0 descargas |
| Otras variantes de la escalera `posco_r2s_v7` | Diffusion Policy | no disponible | no disponible | no disponible | no identificadas en la información proporcionada |
| Otras políticas Diffusion Policy en LeRobot | Diffusion Policy | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la política puede producir trayectorias fuera de distribución ante layouts, iluminación o geometrías distintas de los 45 layouts de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; su "contexto" es el horizonte de 32 pasos y las dos observaciones de cámara a 192 x 336.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Caveats para producción: es una política de una sola tarea, entrenada sobre 45 layouts y con un modelo real2sim concreto (pantalla derecha como muro de colisión, saggar de 400 g); no hay métricas publicadas de éxito, latencia ni robustez, y el repositorio no registra descargas ni likes.
- El checkpoint debe cargarse con la versión de LeRobot indicada (0.4.4) para respetar el formato de pesos y estadísticas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0n-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
