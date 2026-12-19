# learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0n-m45-square-joint27-s43-80k` es una política robótica de tarea única entrenada con la arquitectura ACT (Action Chunking Transformer) dentro del ecosistema LeRobot 0.4.4, publicada por el usuario `learner1119`. El modelo aprende una única tarea de manipulación: trasladar un saggar cuadrado (un recipiente refractario de 400 g) con el brazo y la mano derechos hasta una bandeja situada a la derecha, en un entorno simulado con MuJoCo como parte de la escalera de datos "POSCO v7".

El entrenamiento se realizó sobre 45 disposiciones reales del entorno (las 45 que conservaron los siete conjuntos de la escalera), con el modelo real2sim de MuJoCo que incluye la pantalla derecha como pared de colisión. La política consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y predice objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho más 20 de la mano derecha), con un horizonte de predicción (chunk) de 30 pasos.

Su relevancia es acotada pero clara: es un artefacto de investigación reproducible para evaluar el efecto de la eliminación de esperas en las trayectorias de demostración (la variante D0N) sobre el aprendizaje de políticas visuomotoras, y sirve como referencia para quien trabaje con ACT, LeRobot y entrenamiento en simulación con MuJoCo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos; entrada de imágenes 192 x 336) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de política robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` por checkpoint (contiene pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice bloques de acciones futuras (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación. En esta configuración el chunk es de 30 pasos, con normalización mean/std de las observaciones y acciones. La entrada visual son imágenes de 192 x 336 píxeles procedentes de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo, y la salida son 27 objetivos articulares absolutos: 7 del brazo derecho y 20 de la mano derecha.

El entrenamiento se realizó con AdamW a una tasa de aprendizaje de 5e-5, batch de 32 y 80.000 pasos, con semilla 43 y un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0n_m45_square_joint27` corresponde a la variante D0N: la versión D0 con todas las esperas eliminadas (inicio, cierre y apertura de mano, uniones y final), manteniendo los ticks en movimiento a la velocidad de D0 y pasando las esperas a la velocidad de sus vecinos en movimiento, sin retención en el cierre y sin ticks de D1. Se emplearon 45 disposiciones reales y un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g.

## Capacidades

- Generación de trayectorias de acción para una tarea única de manipulación: coger un saggar cuadrado con el brazo y la mano derechos y colocarlo en la bandeja derecha.
- Predicción de chunks de 30 pasos de objetivos articulares absolutos (27 grados de libertad).
- Procesamiento de observaciones visuales de dos cámaras (cabeza y muñeca derecha) a 192 x 336 píxeles.
- Control de una mano derecha de 20 grados de libertad y un brazo derecho de 7 grados de libertad.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es una política visuomotora, no un modelo de lenguaje.
- No dispone de capacidades de visión general ni de audio.

## Casos de uso

- Evaluación de políticas de imitación en simulación: usar el checkpoint para medir la tasa de éxito de la tarea del saggar en MuJoCo y comparar la variante D0N frente a D0 u otras variantes de la escalera POSCO v7.
- Estudio del efecto de la eliminación de esperas en demostraciones: analizar cómo afecta al aprendizaje de ACT sustituir las pausas de las trayectorias por movimiento continuo a la velocidad de los tramos vecinos.
- Referencia reproducible para LeRobot 0.4.4: servir como ejemplo funcional de entrenamiento de ACT con normalización mean/std, chunk de 30 y checkpoints cada 10.000 pasos.
- Transferencia sim-to-real en robótica de manipulación: emplear el modelo real2sim de MuJoCo (con la pantalla derecha como pared de colisión y saggar de 400 g) como punto de partida para experimentos de transferencia a un brazo y mano reales.
- Benchmark interno de entrenamiento en hardware concreto: reproducir el pipeline con semilla 43, AdamW 5e-5 y batch 32 para validar el rendimiento de una NVIDIA B200 en cargas de ACT.
- Análisis de robustez ante variación de disposiciones: evaluar el comportamiento de la política sobre las 45 disposiciones reales conservadas por los siete conjuntos de la escalera, midiendo generalización entre layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB, lo que da una cota superior del tamaño de los checkpoints almacenados, pero no se especifica la VRAM necesaria para ejecutar la política.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se indican requisitos mínimos para inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el formato de pesos es `model.pt` por checkpoint, propio de LeRobot 0.4.4; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, la arquitectura ACT de LeRobot es la base de otras políticas de imitación de tarea única, pero no se han aportado datos de parámetros, contexto, rendimiento ni licencia de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0n-m45-square-joint27-s43-80k | no disponible | no disponible (chunk 30) | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: solo ejecuta la tarea del saggar cuadrado con el brazo y la mano derechos; no generaliza a otras tareas ni a otros objetos.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está validado en la información disponible.
- Dominio de observación restringido: dos cámaras renderizadas a 192 x 336 píxeles; no se documenta robustez ante cambios de iluminación, cámara o texturas reales.
- Dependencia de 45 disposiciones reales concretas: la generalización a layouts no vistos no está cuantificada.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito, curvas de entrenamiento ni benchmarks que permitan evaluar la calidad del checkpoint.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Sin soporte de lenguaje, tool calling ni razonamiento: no debe emplearse fuera de su ámbito de política visuomotora.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-s43-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
