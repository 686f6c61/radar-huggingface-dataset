# learner1119/gr00t-n1.7-posco-real10-round-eef29-50k

## Resumen

`gr00t-n1.7-posco-real10-round-eef29-50k` es un checkpoint de política robótica (policy) afinado a partir de GR00T N1.7 de NVIDIA (concretamente del modelo base `nvidia/GR00T-N1.7-3B`), publicado por el usuario `learner1119` en Hugging Face. No se trata de un modelo de lenguaje generalista, sino de un modelo visión-lenguaje-acción (VLA) especializado en una única tarea de manipulación con brazo robótico real: coger con el brazo y la mano izquierda el saggar redondo y depositarlo en la bandeja izquierda, en un entorno de teleoperación FFW SH5.

El modelo parte de la arquitectura GR00T N1.7 de NVIDIA (aproximadamente 3 000 millones de parámetros, según el identificador del modelo base), con el VLM congelado durante el entrenamiento y un cabezal de acciones entrenado sobre datos reales de teleoperación a 10 fps. La representación de estado y acción es `eef29`: pose del palm site de trabajo (lpalm/rpalm) en `arm_base_link` como xyz más las dos primeras filas de la matriz de rotación (9 valores), más las 20 articulaciones de la mano de trabajo; los objetivos articulares se recuperan mediante IK `rim_v6` en inferencia.

Su relevancia es acotada pero clara para quien trabaja en robótica de manipulación: es un ejemplo reproducible de cómo se adapta un VLA fundacional a una tarea concreta con datos reales, con detalles de entrenamiento explícitos (horizonte de acción 30, lr 1e-4, batch 32, semilla 42, 50 000 pasos, checkpoint cada 10 000, entrenado en una NVIDIA B200). El repo ocupa 12,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo visión-lenguaje-acción, VLM congelado + cabezal de acciones) |
| Parametros totales | aproximadamente 3B (según el modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de acción | 30 pasos |
| Representación estado/acción | eef29 (xyz + 2 primeras filas de R + 20 articulaciones de mano) |
| Frecuencia de datos de entrenamiento | 10 fps |
| Pasos de entrenamiento | 50 000 (checkpoint cada 10 000) |
| Semilla | 42 |
| Tamaño del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en GR00T N1.7 de NVIDIA, un modelo visión-lenguaje-acción que combina un VLM (congelado durante este ajuste) con un cabezal de predicción de acciones. La política genera acciones con un horizonte de 30 pasos, representadas como `eef29`: la pose del palm site de trabajo (lpalm o rpalm) en el frame `arm_base_link` codificada como xyz más las dos primeras filas de la matriz de rotación (9 valores), junto con las 20 articulaciones de la mano de trabajo. En inferencia, los objetivos articulares se obtienen a través de la cinemática inversa (IK) `rim_v6` sobre el modelo `ffw_sh5`.

El entrenamiento se realizó sobre las episodios redondos del dataset `learner1119/261209-POSCO-merge-10fps-sim-text` a 10 fps, excluyendo 8 episodios reservados (cada décimo episodio de la tarea) para seleccionar el checkpoint por error de acción. Se usaron las cámaras de cabeza y de muñeca de trabajo. Hiperparámetros: learning rate 1e-4, batch 32, VLM congelado, semilla 42, 50 000 pasos con checkpoint cada 10 000, entrenado en una NVIDIA B200. La configuración se define en `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` y `modality.json` (colocado en el `meta/` del dataset). No se detalla la composición completa del dataset ni si hubo RLHF/DPO (no aplicable en el sentido habitual a políticas robóticas).

## Capacidades

- Control robótico de manipulación: ejecuta una tarea concreta de pick-and-place (saggar redondo con brazo y mano izquierdos hacia la bandeja izquierda).
- Predicción de acciones con horizonte de 30 pasos a partir de observaciones visuales (cámara de cabeza y cámara de muñeca).
- Representación de estado/acción en espacio de efector final (`eef29`) con conversión a objetivos articulares mediante IK en inferencia.
- Condicionamiento por lenguaje de tarea (propio de la arquitectura VLA GR00T N1.7), aunque la model card no detalla el prompt utilizado.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo thinking.

## Casos de uso

- Automatización de pick-and-place en línea de producción: el modelo traslada el saggar redondo a la bandeja izquierda con el brazo izquierdo, adecuado para tareas repetitivas de manipulación en entornos industriales controlados.
- Investigación en VLA: sirve como referencia reproducible de ajuste de GR00T N1.7 sobre datos reales de teleoperación, con hiperparámetros y configuración documentados.
- Evaluación de representaciones de efector final: permite estudiar el rendimiento de la codificación `eef29` frente a otras representaciones de acción en tareas de manipulación.
- Desarrollo de pipelines de teleoperación a real: útil para validar la cadena datos FFW SH5 → entrenamiento → IK `rim_v6` → ejecución en robot real.
- Benchmark interno de políticas de una sola tarea: al estar entrenado sobre un dataset acotado con 8 episodios de validación, sirve para comparar variantes de checkpoint por error de acción.
- Prototipado de control de mano de 20 articulaciones: el modelo predice las 20 articulaciones de la mano de trabajo, útil para estudiar agarre fino en manipulación con dedos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la selección de checkpoint por error de acción sobre 8 episodios reservados, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo pesa 12,6 GB en safetensors, lo que da una cota inferior orientativa del espacio de pesos.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican modelos.
- ¿Cabe en GPU de consumo? No disponible; con 12,6 GB de pesos en precisión original, cabría potencialmente en GPUs de 16-24 GB si se usa una precisión adecuada, pero no se confirma.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica, el despliegue habitual sería mediante el stack de GR00T/Isaac).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-real10-round-eef29-50k | ~3B (base) | no disponible | Pick-and-place de una tarea | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3B | no disponible | VLA generalista | no disponible en la informacion | Hugging Face (modelo base citado) |
| Otras políticas VLA de manipulación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación fuera del pick-and-place del saggar redondo a la bandeja izquierda.
- Entrenado sobre un dataset concreto (`261209-POSCO-merge-10fps-sim-text`) y un setup físico específico (FFW SH5, IK `rim_v6`); el rendimiento fuera de ese entorno no está garantizado.
- Dependencia de la cadena de IK `rim_v6` y del modelo `ffw_sh5` en inferencia; errores en esa cadena afectan directamente a la ejecución.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Riesgo de alucinación/fallo de política: como toda política aprendida, puede producir acciones erróneas ante cambios de iluminación, oclusiones o posiciones no vistas.
- Sin datos publicados de benchmarks, sesgos ni evaluaciones de robustez.
- Repo con 0 descargas y 0 likes: sin validación comunitaria conocida.
- Idiomas no aplicables; no es un modelo de texto generalista.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-real10-round-eef29-50k
- Modelo base citado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset citado: `learner1119/261209-POSCO-merge-10fps-sim-text` (referencia en la model card; no se proporciona URL directa)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
