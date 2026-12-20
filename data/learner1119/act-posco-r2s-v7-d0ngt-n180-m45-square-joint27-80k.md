# learner1119/act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-80k` es un modelo de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking Transformer) de LeRobot 0.4.4. Lo publica el usuario `learner1119` y resuelve una tarea de manipulación concreta: colocar un saggar cuadrado (bandeja refractaria) en la bandeja derecha usando el brazo y la mano derechos de un robot simulado en MuJoCo.

El modelo se ha entrenado sobre 180 demostraciones (45 layouts reales, cada uno con 4 trayectorias de la escalera de datos POSCO v7) y predice objetivos de articulación absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha), con un horizonte de predicción (chunk) de 30 pasos. Es relevante como ejemplo de política de imitación entrenada en simulación con modelo real2sim y como referencia de escalado de datos en la escalera v7 de POSCO.

El repositorio ocupa 0,8 GB y contiene checkpoints de `model.pt` con pesos y estadísticas de normalización, generados cada 10.000 pasos hasta 80.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantización publicada) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de LeRobot con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer): un transformer con codificador visual que procesa dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) y un decodificador que predice un chunk de 30 pasos de acción. La entrada de estado y la salida de acción son objetivos de articulación absolutos de 27 dimensiones (brazo derecho 7 + mano derecha 20). Las imágenes se normalizan con media y desviación estándar calculadas sobre el conjunto de entrenamiento.

El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80.000 pasos en una única NVIDIA B200, guardando un checkpoint cada 10.000 pasos. Los datos provienen de la escalera POSCO v7: 45 layouts reales, cada uno con 4 trayectorias que comparten tiempos de fase (180 demostraciones en total), sobre un modelo MuJoCo real2sim con la pantalla derecha como pared de colisión y un saggar de 400 g. No se indica el número de tokens ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Política de imitación de una sola tarea: colocar un saggar cuadrado en la bandeja derecha con el brazo y la mano derechos.
- Predicción de chunks de acción de 30 pasos con objetivos de articulación absolutos de 27 dimensiones.
- Percepción visual a partir de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Ejecución en el simulador MuJoCo con el modelo real2sim descrito (pantalla derecha como pared de colisión, saggar de 400 g).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo de control robótico.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el checkpoint permite reproducir la tarea de colocación del saggar en MuJoCo y medir tasa de éxito frente a los checkpoints intermedios (cada 10.000 pasos).
- Estudio del escalado de datos en la escalera POSCO v7: al estar entrenado con 180 demostraciones (45 layouts x 4 trayectorias), sirve como punto de comparación frente a otros niveles de la escalera.
- Validación de modelos real2sim: la inclusión de la pantalla derecha como pared de colisión y del peso del saggar (400 g) permite comprobar la transferencia de la política a condiciones físicas más realistas.
- Desarrollo de pipelines de entrenamiento con LeRobot 0.4.4: el repositorio incluye el script `posco_act_task_train.py` y checkpoints cada 10.000 pasos, útil como plantilla reproducible (semilla 42, AdamW 5e-5, batch 32).
- Benchmarking de arquitecturas ACT: el modelo puede compararse con otras variantes de ACT o de políticas de chunking en la misma tarea para evaluar el efecto del horizonte de 30 pasos.
- Análisis de precisión de control articular: al predecir objetivos de articulación absolutos de 27 dimensiones, permite estudiar el error de seguimiento del brazo y la mano derecha en la tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB y contiene varios checkpoints de `model.pt`; el tamaño por checkpoint no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se especifican requisitos de inferencia.
- Cabe en GPU consumer: no disponible (no se indica el tamaño de los pesos ni el consumo de memoria en inferencia).
- Opciones de despliegue: LeRobot 0.4.4 con `model.pt` (checkpoint de LeRobot) y ejecución en MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, otras políticas de imitación de una sola tarea entrenadas con ACT en LeRobot o con arquitecturas de chunking de acción podrían ser alternativas, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia para comparar.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo cubre la colocación del saggar cuadrado en la bandeja derecha con el brazo y la mano derechos; no generaliza a otras tareas ni a otros objetos.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está validado en la información disponible.
- Dependencia de dos cámaras renderizadas (cabeza y muñeca derecha): cambios en la configuración de cámaras o en la iluminación pueden degradar la política.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin datos de benchmarks ni de tasa de éxito: no hay evidencia publicada del rendimiento del checkpoint final frente a los intermedios.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, ya que no es un modelo de lenguaje.
- Requisitos de hardware y latencia no disponibles: la viabilidad de despliegue en producción no puede evaluarse con los datos aportados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-n180-m45-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
