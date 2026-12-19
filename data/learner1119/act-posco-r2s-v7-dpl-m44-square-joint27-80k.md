# learner1119/act-posco-r2s-v7-dpl-m44-square-joint27-80k

## Resumen

`act-posco-r2s-v7-dpl-m44-square-joint27-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4, publicado por el usuario `learner1119`. El modelo resuelve una tarea concreta de manipulación: trasladar un saggar cuadrado (bandeja refractaria de 400 g) con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado con MuJoCo real2sim que incluye una pantalla derecha como muro de colisión.

El interés técnico del checkpoint está en su pipeline de datos: la variante DPL (DP + loose pin) aplica una perturbación aleatoria de la pose de agarre de N(0, 1 cm) por eje y N(0, 5 grados) por eje en cada episodio, conservando únicamente las extracciones exitosas, sobre un conjunto de 44 layouts reales. El resultado es una política entrenada con 80.000 pasos en una NVIDIA B200, con checkpoints cada 10.000 pasos, pensada para evaluar robustez frente a variaciones de pose en una tarea de precisión.

No es un modelo de lenguaje ni un modelo fundacional: es una política de imitación específica de tarea, con entradas de cámara (cabeza y muñeca derecha) y estado/acción en espacio de articulaciones `joint27` (7 del brazo derecho + 20 de la mano derecha, objetivos absolutos). La relevancia es acotada al ámbito de investigación en robótica y aprendizaje por imitación; no hay información pública sobre licencia, idiomas ni benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch; incluye pesos y estadísticas de normalización) |
| Tarea | Una sola tarea: saggar cuadrado con brazo y mano derechos hacia la bandeja derecha |
| Entradas | Cámara de cabeza + cámara de muñeca derecha (render MuJoCo), imágenes 192 x 336 |
| Estado / acción | `joint27` = brazo derecho 7 + mano derecha 20, objetivos absolutos de articulación |
| Normalización | media / desviación estándar |
| Entrenamiento | AdamW, lr 5e-5, batch 32, 80.000 pasos, semilla 42, checkpoints cada 10.000 pasos |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Conjunto de datos | `posco_r2s_v7_dpl_m44_square_joint27` (44 layouts reales; DPL con perturbación N(0, 1 cm) y N(0, 5 grados) por eje) |
| Simulador | MuJoCo real2sim, saggar de 400 g, pantalla derecha como muro de colisión |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), un transformer de imitación que predice un bloque de acciones futuras (chunk de 30 pasos) a partir de observaciones visuales y del estado de articulaciones. La política consume dos vistas de cámara renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, junto con el vector de estado `joint27`, y emite objetivos absolutos de articulación para el brazo derecho (7) y la mano derecha (20). La normalización de entradas y salidas se realiza con media y desviación estándar almacenadas junto a los pesos en el `model.pt`.

El entrenamiento se realizó con AdamW a tasa de aprendizaje 5e-5 y batch de 32 durante 80.000 pasos, con semilla 42 y checkpoints cada 10.000 pasos, sobre una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_dpl_m44_square_joint27` corresponde a la escalera de datos POSCO v7 y emplea la variante DPL (DP + loose pin): en cada episodio se desplaza la pose de agarre una vez con ruido gaussiano de 1 cm por eje y 5 grados por eje, descartando los intentos fallidos y conservando 44 layouts reales (los 45 emparejados menos el layout 140). El escenario simulado incluye un saggar de 400 g y una pantalla derecha modelada como muro de colisión. No se documenta en la información disponible el número total de tokens o episodios, la composición detallada del dataset ni el uso de RLHF o DPO (no aplica a una política de imitación).

## Capacidades

- Ejecución de una única tarea de manipulación: transporte de un saggar cuadrado de 400 g con el brazo y la mano derechos hasta la bandeja derecha.
- Control de articulaciones en espacio `joint27` (7 del brazo derecho + 20 de la mano derecha) con objetivos absolutos.
- Predicción de chunks de acción de 30 pasos, lo que reduce el error de acumulación típico de políticas paso a paso.
- Percepción visual desde dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo.
- Robustez ante perturbaciones de la pose de agarre inducidas durante el entrenamiento (N(0, 1 cm) y N(0, 5 grados) por eje).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: no es un modelo de lenguaje.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en aprendizaje por imitación: el checkpoint sirve como referencia reproducible de una política ACT entrenada con la variante DPL, útil para comparar la robustez frente a perturbaciones de agarre con otras variantes de la escalera de datos POSCO v7.
- Evaluación de sim2real en manipulación de precisión: al estar entrenado sobre un modelo MuJoCo real2sim con saggar de 400 g y muro de colisión, permite medir la brecha entre simulación y realidad antes de desplegar en un brazo físico.
- Benchmark interno de políticas de una sola tarea: con 8 checkpoints (cada 10.000 pasos hasta 80.000) se puede trazar la curva de éxito frente al número de pasos y seleccionar el punto de parada óptimo.
- Estudio de sensibilidad a la resolución de entrada: las imágenes de 192 x 336 permiten analizar el impacto de la resolución en tareas de agarre fino con mano de 20 articulaciones.
- Generación de datos sintéticos de agarre: la política puede ejecutarse en bucle en MuJoCo para producir trayectorias exitosas adicionales que alimenten iteraciones posteriores del dataset DPL.
- Validación de pipelines LeRobot 0.4.4: el formato `checkpoint-<step>/model.pt` con pesos y estadísticas integradas facilita probar cargas, normalización y reproducción de inferencia dentro del ecosistema LeRobot.
- Análisis de fallos en agarre con ruido: al haberse entrenado con perturbaciones gaussianas controladas, es adecuado para estudiar modos de fallo (deslizamiento, colisión con la pantalla) bajo condiciones conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,4 GB, por lo que un checkpoint individual de `model.pt` debería caber holgadamente en GPUs de consumo, pero no se publica el desglose por checkpoint.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, lo que no implica requisitos equivalentes para inferencia.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otras políticas ACT, variantes de la escalera POSCO v7 ni modelos comparables con métricas públicas.

## Limitaciones y advertencias

- Ámbito muy restringido: el modelo resuelve una única tarea (saggar cuadrado, brazo y mano derechos, bandeja derecha) y no generaliza a otras tareas, objetos ni configuraciones de brazo.
- Dependencia del simulador: las observaciones son renders de MuJoCo con un modelo real2sim concreto; el rendimiento en un robot físico no está documentado.
- Sesgo de datos: el dataset DPL conserva solo extracciones exitosas tras perturbaciones gaussianas, lo que puede infrarrepresentar modos de fallo y condiciones fuera de la distribución de ruido entrenada (más allá de 1 cm y 5 grados por eje).
- Layout excluido: el conjunto emplea 44 de 45 layouts (falta el 140), por lo que ese caso no está cubierto.
- Licencia no disponible: no se especifica término de uso, lo que impide confirmar si se permite uso comercial o redistribución.
- Sin métricas públicas: no hay tasas de éxito ni benchmarks que permitan evaluar su calidad antes de desplegarlo.
- Riesgo de sobreajuste a la tarea y al entorno simulado: 80.000 pasos sobre una sola tarea pueden producir una política muy especializada con poca tolerancia a cambios de cámara, iluminación o fricción.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, código, razonamiento ni atención al cliente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dpl-m44-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
