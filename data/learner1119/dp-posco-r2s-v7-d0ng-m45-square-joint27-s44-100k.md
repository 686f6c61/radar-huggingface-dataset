# learner1119/dp-posco-r2s-v7-d0ng-m45-square-joint27-s44-100k

## Resumen

`dp-posco-r2s-v7-d0ng-m45-square-joint27-s44-100k` es un checkpoint de política de imitación basada en Diffusion Policy, entrenado con LeRobot 0.4.4 por el usuario `learner1119`. No es un modelo de lenguaje: es una política robótica de una sola tarea orientada a manipulación bimanual/uniarma, concretamente colocar un saggar cuadrado (bandeja refractaria) con el brazo y la mano derechos sobre la bandeja derecha, en el contexto de la "escalera de datos" POSCO v7.

El modelo consume dos observaciones visuales (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y produce objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Se entrenó durante 100 000 pasos con semilla 44 sobre una NVIDIA B200, con checkpoints cada 50 000 pasos, y el repositorio ocupa 1,1 GB.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible dentro de un experimento concreto de datos sintéticos y real2sim, no de un modelo de propósito general. La información pública disponible es mínima (sin licencia, sin idiomas, sin pipeline declarado y sin métricas publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4), 2 observaciones, horizonte 32 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (horizonte de predicción de 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de política robótica) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas) |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Diffusion Policy: una política condicionada por observaciones que genera trayectorias de acción mediante un proceso de difusión, con horizonte de predicción de 32 pasos. Las entradas son dos observaciones visuales de resolución 192 x 336 (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y el estado/acción se escala al rango [-1, 1]. La acción es un vector `joint27` de objetivos articulares absolutos: 7 articulaciones del brazo derecho más 20 de la mano derecha.

El entrenamiento se realizó con AdamW a tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 32, durante 100 000 pasos, con semilla 44 y checkpoints cada 50 000 pasos, sobre una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0ng_m45_square_joint27` combina D0N con el grupo de DG (sigma 0,15 rad, escala de longitud 1 s, banda cercana de 2,5 a 0,5 s antes del cierre, con anclas desplazadas a la línea temporal de D0N) y 45 layouts reales (los 45 que conservaron las siete variantes de la escalera). El modelo real2sim de MuJoCo incluye la pantalla derecha como muro de colisión y un saggar de 400 g. El script de entrenamiento referenciado es `posco_act_task_train.py`.

## Capacidades

- Generación de trayectorias de acción articular para una única tarea de manipulación: colocar un saggar cuadrado sobre la bandeja derecha.
- Control de brazo derecho (7 articulaciones) y mano derecha (20 articulaciones) mediante objetivos articulares absolutos.
- Condicionamiento multimodal visual: cámara de cabeza más cámara de muñeca derecha.
- Predicción de horizontes de 32 pasos con estado y acción normalizados a [-1, 1].
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento, visión generalista, audio ni generación de texto.

## Casos de uso

- Investigación en imitación robótica: reproducir el experimento de la escalera de datos POSCO v7 para estudiar el efecto de añadir datos reales (45 layouts) a datos sintéticos D0N/DG en el rendimiento de una política de difusión.
- Evaluación de sim-to-real (real2sim): el modelo se entrenó sobre un MuJoCo con la pantalla derecha modelada como muro de colisión y un saggar de 400 g, por lo que sirve para validar la fidelidad de ese modelo físico antes de transferir a hardware real.
- Benchmark interno de políticas de difusión: comparar checkpoints a 50 000 y 100 000 pasos (semilla 44) para analizar la curva de convergencia en una tarea de colocación con contacto.
- Generación de datos de referencia para la tarea de saggar cuadrado: usar las trayectorias predichas como demostraciones sintéticas adicionales en pipelines de aprendizaje por imitación.
- Estudio de representaciones de acción: el vector `joint27` (brazo 7 + mano 20) permite analizar el acoplamiento entre brazo y mano en tareas de agarre y colocación.
- Validación de infraestructura de entrenamiento en B200: el repositorio documenta configuración exacta (AdamW 1e-4 coseno, batch 32, imágenes 192 x 336, 100 000 pasos) útil como receta reproducible de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, lo que incluye pesos y estadísticas de normalización; el tamaño exacto de los pesos no se detalla.
- GPU de entrenamiento declarada: una NVIDIA B200 durante 100 000 pasos.
- GPU recomendadas para inferencia: no disponible. Por el tamaño del artefacto (1,1 GB) y la resolución de imagen (192 x 336), es plausible que quepa en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni métricas de otros checkpoints de la misma escalera de datos más allá de la mención a los checkpoints a 50 000 y 100 000 pasos del mismo entrenamiento.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo está entrenado para colocar el saggar cuadrado con brazo y mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni a otras configuraciones de objeto.
- Dependencia del simulador: las observaciones son renders de MuJoCo con un modelo real2sim concreto (pantalla derecha como muro de colisión, saggar de 400 g); el rendimiento en hardware real no está documentado.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito, curvas de pérdida ni evaluaciones en el repositorio, por lo que no es posible verificar el rendimiento de forma independiente.
- Sesgos y alucinación: no aplican en el sentido de modelos de lenguaje, pero sí existe el riesgo de que la política genere trayectorias fuera de distribución ante layouts, iluminación o dinámicas no vistas en los 45 layouts reales y los datos sintéticos.
- Cobertura de datos limitada: solo 45 layouts reales, lo que restringe la variabilidad geométrica cubierta.
- Repositorio sin descargas ni likes y con pipeline no declarado: la integración con herramientas estándar de Hugging Face no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ng-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
