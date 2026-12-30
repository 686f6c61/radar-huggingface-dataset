# Dexverse-CSI/DexJoCo-X_combined_OPFA_smolvla_held-out

## Resumen

DexJoCo-X_combined_OPFA_smolvla_held-out es un checkpoint de política robótica de manipulación diestra desarrollado por Dexverse-CSI, construido sobre la arquitectura SmolVLA (visión-lenguaje-acción) y publicado en formato LeRobot. El modelo integra en una sola política tareas de brazo único y bimanuales del entorno DexJoCo-X, abarcando 36 de las 42 celdas (tarea, mano) disponibles, con un total de 450.097.062 parámetros de pesos y un repositorio de 0,9 GB en safetensors.

El problema que aborda es la generalización composicional *cross-embodiment*: una única política que debe operar con tres manos diestras distintas (xhand, allegro, wuji) en tareas de agarre y manipulación. Para ello actúa en las 32 coordenadas principales de un latente OPFA en lugar del latente bruto de 1024 dimensiones, lo que constituye una desviación explícita respecto al artículo original.

Su relevancia ahora es más metodológica que práctica: los resultados publicados muestran 0/150 (0,0 %) en las celdas *held-out* tanto en brazo único como bimanual, frente a 454/900 (50,4 %) y 127/900 (14,1 %) en las celdas entrenadas. Es, por tanto, un artefacto útil para estudiar los límites de la generalización composicional en políticas VLA diestras, no un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción); espacio de acción en 32 coordenadas principales del latente OPFA |
| Parametros totales | 450.097.062 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica; sin datos de cobertura lingüística) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`), acompañado de `settings.json` y `CONVENTION.md` |

## Arquitectura y entrenamiento

El modelo se basa en SmolVLA, una arquitectura VLA de ~450 M de parámetros que combina un codificador visual, un modelo de lenguaje pequeño y un cabezal de acciones. En esta variante, la política no predice directamente sobre el latente OPFA completo de 1024 dimensiones, sino que actúa en sus 32 coordenadas principales (componentes principales del espacio latente OPFA), tal y como se indica en la model card. El espacio de manos asociado está definido por los repositorios `DexJoCo-X_OPFA_space_combined_right_held-out` y `DexJoCo-X_OPFA_space_combined_left_held-out`.

El entrenamiento cubre 36 de las 42 celdas (tarea, mano) del conjunto DexJoCo-X, con un total de 30.000 pasos. Las 6 celdas *held-out* son: `hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`, `bimanual_microwave_cook:xhand`, `bimanual_photograph:allegro` y `bimanual_unlock_ipad:wuji`. No se proporcionan datos sobre número de tokens, composición del dataset ni si hubo ajuste por RLHF o DPO; tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones de manipulación diestra para control robótico en tareas de brazo único y bimanual.
- Política única multi-embodiment: misma red para las manos xhand, allegro y wuji.
- Ejecución de tareas discretas específicas del benchmark DexJoCo-X (entre ellas martilleo, recogida de cubo, torre de Hanói, cocina en microondas bimanual, fotografía bimanual y desbloqueo de tableta).
- Inferencia en espacio latente reducido (32 coordenadas OPFA) en lugar del latente bruto de 1024 dimensiones.
- No hay evidencia en la información disponible de soporte de *tool calling*, razonamiento multi-paso, capacidades multilingües, visión generalista, audio ni modo de razonamiento.

## Casos de uso

- Investigación en generalización composicional: el checkpoint sirve como línea base para medir cuánto generaliza una política SmolVLA a combinaciones (tarea, mano) no vistas durante el entrenamiento, usando `eval/metrics.json` como referencia reproducible.
- Estudio de espacios latentes OPFA: al operar en 32 componentes principales, permite analizar la pérdida de información frente al latente de 1024 dimensiones y su efecto en el éxito de la tarea.
- Comparación de políticas *cross-embodiment*: útil para contrastar el rendimiento de una política única multifunción frente a políticas por tarea o por mano.
- Reproducción de experimentos LeRobot: el formato de checkpoint (`pretrained_model`, `settings.json`, `CONVENTION.md`) permite cargarlo directamente en el ecosistema LeRobot para repetir las evaluaciones publicadas.
- Diagnóstico de fallos en manipulación diestra: las celdas entrenadas con éxito parcial (50,4 % en brazo único, 14,1 % en bimanual) permiten caracterizar modos de fallo en agarres y tareas bimanuales.
- Evaluación de bimanualidad: comparar la brecha de rendimiento brazo único frente a bimanual (50,4 % vs 14,1 %) para guiar el diseño de datos y currículos de entrenamiento.
- No se recomienda su uso en producción ni en aplicaciones de cliente: el rendimiento en celdas no vistas es 0,0 %.

## Benchmarks y rendimiento

| Celdas | Brazo único | Bimanual |
|---|---|---|
| Held-out (3 + 3) | 0/150 (0,0 %) | 0/150 (0,0 %) |
| Entrenadas (18 + 18) | 454/900 (50,4 %) | 127/900 (14,1 %) |

Cada celda se evaluó con 50 episodios. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), al no tratarse de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450.097.062 parámetros, una estimación orientativa en fp16 ronda los 0,9 GB de pesos, más el codificador visual y el búfer de activaciones; el tamaño del repositorio (0,9 GB) es coherente con pesos en precisión de 16 bits.
- GPU recomendadas: no disponibles. Por tamaño, el modelo es compatible con GPU de consumo tipo RTX 4090 o incluso inferiores, pero no hay datos públicos de despliegue.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, aunque no se especifica en la documentación.
- Opciones de despliegue: LeRobot (`pretrained_model`, `settings.json`, `CONVENTION.md`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_OPFA_smolvla_held-out | 450,1 M | no disponible | 0,0 % held-out; 50,4 % / 14,1 % en celdas entrenadas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base, Hugging Face) | no disponible en esta información | no disponible | no disponible | no disponible | Hugging Face |
| Políticas específicas por tarea/mano de DexJoCo-X | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible alternativas directamente comparables con métricas publicadas para este mismo benchmark; la comparativa cuantitativa queda por tanto no disponible.

## Limitaciones y advertencias

- Generalización nula en las 6 celdas *held-out*: 0/150 episodios en brazo único y 0/150 en bimanual. No usar como política generalista.
- Rendimiento bajo incluso en celdas entrenadas: 50,4 % en brazo único y 14,1 % en bimanual, con 50 episodios por celda.
- La actuación en 32 coordenadas principales del latente OPFA es una desviación explícita respecto al artículo, por lo que los resultados no son directamente comparables con los del trabajo original.
- Licencia no disponible: no puede asumirse permiso para uso comercial ni para redistribución.
- Idiomas no disponibles: no hay cobertura lingüística documentada.
- Sin información sobre sesgos, riesgos de alucinación en el componente de lenguaje, ni sobre seguridad física en entornos reales de robótica.
- Modelo con 0 descargas y 0 likes en el Hub y creado el 2026-12-30: no existe validación externa de la comunidad.
- El checkpoint depende de los espacios de manos auxiliares `DexJoCo-X_OPFA_space_combined_right_held-out` y `DexJoCo-X_OPFA_space_combined_left_held-out`; sin ellos la política no es utilizable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_OPFA_smolvla_held-out
- Espacio de mano derecha: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_held-out
- Espacio de mano izquierda: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_held-out
- Perfil del autor: https://huggingface.co/Dexverse-CSI
