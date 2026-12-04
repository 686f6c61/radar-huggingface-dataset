# bofang1227/LoopEngine-Pi05-LIBERO-Round-10

## Resumen

LoopEngine π0.5 LIBERO · Round 10 es un checkpoint de política robótica (vision-language-action, VLA) resultante de aplicar LoopEngine, un procedimiento de auto-mejora recursiva, sobre el modelo base π0.5 entrenado con supervisión fina (SFT) en el benchmark LIBERO. Lo desarrolla el grupo de Bofang Jia y colaboradores, y se publica junto al artículo "LoopEngine: Recursive Self-Improvement of Generalist Robot Policies from Deployment Rollouts" (arXiv:2612.06147). El modelo resuelve una tarea concreta: ejecutar políticas de manipulación robótica en los cuatro conjuntos de tareas de LIBERO (Spatial, Object, Goal y Long) con una única política compartida.

La relevancia del checkpoint está en el método, no en el tamaño: tras diez rondas de post-entrenamiento con rollouts de despliegue, alcanza un 99,7 % de éxito medio en la evaluación final reportada por el autor, con 100 % en tres de los cuatro conjuntos y 98,8 % en Long. El checkpoint publicado corresponde a la ronda 10, paso acumulado 66.475, y se distribuye en formato OpenPI (parámetros, estadísticas de normalización y estado de entrenamiento), con un tamaño de repositorio de 28,1 GB.

No es un modelo de lenguaje general: es un artefacto de investigación en robótica, pensado para reproducir el resultado del artículo y para su uso con el stack OpenPI/LIBERO. La información pública disponible no detalla arquitectura interna más allá de la referencia a π0.5 y a su "action expert".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA π0.5 (action expert sobre modelo base π0.5); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en precisión de entrenamiento, sin variantes GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint OpenPI: `params/` (parámetros), `assets/` (estadísticas de normalización), `train_state/` (estado de entrenamiento) |
| Tamano del repositorio | 28,1 GB |
| Punto de partida | Step 5.000 de Pi05 LIBERO SFT |
| Checkpoint publicado | Ronda 10, paso acumulado 66.475 |
| Hardware de post-entrenamiento | 2 × NVIDIA A100 80 GB |
| Rollouts por ronda | 8.000 en 40 tareas |
| Actualizaciones del optimizador (ronda 10) | 4.578 (3.726 en etapa 1, 852 en etapa 2) |

## Arquitectura y entrenamiento

El modelo parte de π0.5, una política vision-language-action que combina un modelo base con un "action expert" encargado de predecir acciones. LoopEngine no cambia la arquitectura: entrena de forma iterativa esa política mediante rollouts recogidos en despliegue. Cada ronda recoge cuatro rollouts por condición inicial (8.000 rollouts en 40 tareas por ronda) y aplica dos etapas: la etapa 1 entrena el action expert de π0.5 por imitación de los rollouts exitosos; la etapa 2 compara el resultado de cada rollout con los de otras ejecuciones de la misma condición inicial en la ronda actual y en las anteriores, lo que aporta una señal de preferencia relativa entre trayectorias. Para el despliegue se usa la media móvil exponencial (EMA) de la política actualizada.

El checkpoint publicado corresponde a la décima ronda, con 66.475 pasos acumulados desde el punto de partida (paso 5.000 del SFT de Pi05 LIBERO) y 4.578 actualizaciones del optimizador en esa ronda. El entrenamiento se realizó en 2 × A100 de 80 GB. La evaluación se hizo con el checkout de LIBERO incluido en OpenPI (`c23745b`), robosuite 1.4.0 y MuJoCo 2.3.7, con 50 estados iniciales por tarea (2.000 episodios en total) y ejecución de 5 de cada 10 acciones predichas antes de volver a observar el entorno.

## Capacidades

- Control robótico de manipulación en los cuatro conjuntos de LIBERO (Spatial, Object, Goal y Long) con una sola política.
- Predicción de secuencias de acciones (chunks de 10 acciones, ejecución de las 5 primeras antes de re-observar).
- Percepción visual y comprensión de instrucciones en lenguaje natural, heredadas del modelo base π0.5 (VLA).
- Aprendizaje por imitación de rollouts exitosos y por comparación de resultados entre rollouts (etapa 2 de LoopEngine).
- Ejecución multi-paso en tareas de horizonte largo (conjunto Long de LIBERO), con 98,8 % de éxito reportado.
- No se documentan capacidades de tool calling, agentes de software, generación de texto libre ni multilingüismo; no disponibles.

## Casos de uso

- Reproducción de resultados de investigación: cargar el checkpoint `66475/` con OpenPI y el checkout de LIBERO indicado para verificar el 99,7 % de éxito medio reportado, con la misma configuración de 50 estados iniciales por tarea.
- Punto de partida para nuevas rondas de LoopEngine: el estado de entrenamiento en `train_state/` permite continuar el bucle de auto-mejora desde la ronda 10 en lugar de reiniciar desde el SFT.
- Estudio del efecto de la auto-mejora: comparar este checkpoint con el SFT inicial (paso 5.000) para aislar la contribución de las diez rondas de rollouts y de la etapa 2 de comparación de resultados.
- Base para adaptación a un nuevo conjunto de tareas de manipulación: usar la política como inicialización y recolectar rollouts en el dominio objetivo, manteniendo el esquema de dos etapas.
- Evaluación comparativa de políticas VLA: servir como referencia fuerte (99,7 % medio en LIBERO) frente a otras políticas entrenadas con SFT o RL en el mismo benchmark.
- Análisis de robustez por conjunto de tareas: el desglose por suite (100 % en Spatial, Object y Goal; 98,8 % en Long) permite estudiar dónde falla la política en horizontes largos.

## Benchmarks y rendimiento

Evaluación final reportada por el autor (2000 episodios, 50 estados iniciales por tarea, 500 por suite):

| Metodo | Spatial | Object | Goal | Long | Media |
|---|---:|---:|---:|---:|---:|
| LoopEngine (ronda 10) | 100,0 % | 100,0 % | 100,0 % | 98,8 % | **99,7 %** |

No se han publicado en la información disponible resultados comparativos con otras políticas en la misma tabla, ni métricas de latencia o throughput.

## Requisitos de hardware

- Entrenamiento reportado: 2 × NVIDIA A100 de 80 GB para el post-entrenamiento de cada ronda.
- VRAM de inferencia: no disponible; el repositorio ocupa 28,1 GB (parámetros + assets + estado de entrenamiento), por lo que el peso de los parámetros es una fracción de esa cifra, pero no se detalla.
- GPU recomendadas: no disponible; por el hardware de entrenamiento, A100 80 GB es el entorno de referencia. No hay confirmación de que quepa en GPU de consumo.
- Despliegue: stack OpenPI con LIBERO (`c23745b`), robosuite 1.4.0 y MuJoCo 2.3.7. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otras políticas VLA (por ejemplo, π0.5 SFT sin LoopEngine u otras políticas de LIBERO) en términos de parámetros, contexto, rendimiento, licencia y disponibilidad. El único punto de comparación documentado es el propio punto de partida (Pi05 LIBERO SFT, paso 5.000), sin cifras de éxito publicadas en esta ficha.

## Limitaciones y advertencias

- Ámbito restringido: es una política para el benchmark LIBERO; no es un modelo de propósito general ni un asistente conversacional.
- Sesgos: no documentados; al entrenarse con rollouts de un simulador concreto, puede heredar sesgos de la distribución de tareas y de las condiciones iniciales de LIBERO.
- Riesgo de sobreajuste al benchmark: el 99,7 % se mide en el mismo entorno y protocolo usados para el post-entrenamiento; el rendimiento en un robot real o en otro simulador no está reportado.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y contexto: no disponibles; no se documenta soporte multilingüe ni longitud de contexto.
- Dependencia de versiones: la evaluación de referencia exige el checkout de LIBERO de OpenPI `c23745b`, robosuite 1.4.0 y MuJoCo 2.3.7; otras versiones pueden alterar los resultados.
- Reproducibilidad: el resultado del autor se obtuvo "en una máquina limpia"; no se detallan semillas ni variabilidad entre ejecuciones.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente, sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bofang1227/LoopEngine-Pi05-LIBERO-Round-10
- Checkpoint `66475/`: https://huggingface.co/bofang1227/LoopEngine-Pi05-LIBERO-Round-10/tree/main/66475
- Punto de partida SFT (paso 5.000): https://huggingface.co/bofang1227/Pi05-LIBERO-SFT/tree/main/5000
- Colección LoopEngine: https://huggingface.co/collections/bofang1227/loopengine-6b0bae6562edc30a0f2fd2b0
- Artículo: https://arxiv.org/abs/2612.06147
- Página del proyecto: https://bofangjia.github.io/LoopEngine/
- Código: https://github.com/BofangJia/LoopEngine
