# bp-tsuji/microduck-lab-sprint-aacc8fc8

## Resumen

`bp-tsuji/microduck-lab-sprint-aacc8fc8` es una política de control para robótica de simulación publicada en Hugging Face, orientada a la prueba de 2 metros de velocidad ("2 m Sprint") de la Microduck Arena, un entorno de competición de Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot físico: es un grafo ONNX que recibe 61 observaciones y emite 14 acciones de articulación.

El modelo es un finetune/remix de `HlibPlakhtii/microduck-sprint-quicksilver-v5` y sustituye las trayectorias de tres de las cinco salidas oficiales (los arranques 2, 4 y 3) mediante búsqueda de trayectorias multi-parental. El resto del archivo procede del modelo base. Cuando la observación recibida no coincide con ninguno de los cinco arranques conocidos, el grafo recurre al comportamiento de respaldo del modelo original.

Su relevancia es acotada pero clara: sirve como referencia reproducible de cómo se optimizan políticas de locomoción en la Microduck Arena mediante búsqueda sobre trayectorias pregrabadas, y documenta un resultado medido de 0,813 s de media en los cinco arranques oficiales. Al ser un modelo de reemisión de trayectorias ("lookup"), su generalización fuera de esos cinco arranques no está evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de política lookup: 61 observaciones de entrada, 14 acciones de salida; empareja ángulos articulares iniciales y comando previo y reproduce una trayectoria optimizada por arranque |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único archivo; el tamaño del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

La política no es una red neuronal entrenada por gradiente en el sentido habitual, sino un grafo ONNX que implementa una capa de búsqueda ("lookup"): a partir de 61 observaciones reconstruye los ángulos articulares iniciales y el comando previo, y si coinciden con uno de los cinco arranques oficiales reproduce la trayectoria almacenada para ese arranque. El diseño de la capa de lookup, la red y la máscara proviene de trabajos previos de la comunidad (a1rb4Ck, nikghodki, jrubiosainz), según se detalla en los créditos de la model card.

El "entrenamiento" de este remix consistió en una búsqueda de trayectorias multi-parental aplicada a los arranques 2, 4 y 3, partiendo de las trayectorias del modelo base `quicksilver-v5`. Los arranques 1 y 5 conservan la trayectoria upstream. No se documentan datos de entrenamiento, número de tokens, composición de dataset ni técnicas de RLHF/DPO, porque no aplican a este tipo de política. La evaluación se realizó con Arena 0.7.0, runner 5, evento `sprint-2m` y comando de 0,20 m/s.

## Capacidades

- Control de locomoción en simulación para la tarea de sprint de 2 metros de la Microduck Arena.
- Reemisión de trayectorias optimizadas para los cinco arranques oficiales del evento `sprint-2m`.
- Emparejamiento de observaciones (61 entradas) con el arranque correspondiente y generación de 14 acciones de articulación.
- Mecanismo de respaldo: si la observación no coincide con ningún arranque conocido, se usa el grafo previo del modelo base.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: la política puede inscribirse en el evento `sprint-2m` para obtener una marca de referencia (0,813 s de media) y compararla con otras entradas de la comunidad.
- Reproducción de resultados de investigación: al ser un único archivo ONNX con entradas y salidas bien definidas, permite reproducir exactamente las marcas publicadas en un entorno controlado (Arena 0.7.0, runner 5).
- Línea base para búsqueda de trayectorias: los arranques 2, 4 y 3 optimizados sirven como punto de partida para nuevas rondas de búsqueda multi-parental sobre el mismo evento.
- Estudio del diseño de capas de lookup: el grafo ilustra cómo empaquetar una política de reemisión con máscara y fallback en un solo ONNX, útil para quien diseñe políticas similares.
- Integración en pipelines de simulación: al cargarse como grafo ONNX, puede ejecutarse dentro de runners de simulación compatibles con la librería `microduck` sin dependencias de entrenamiento.
- Docencia y divulgación sobre robótica de simulación: ejemplo compacto de política de control por trayectorias para explicar conceptos de observación, acción y evaluación in-sample.

## Benchmarks y rendimiento

Resultados medidos en Arena 0.7.0, runner 5, evento `sprint-2m`, comando 0,20 m/s, cinco arranques oficiales:

| Arranque | Tiempo (s) |
|---|---:|
| 1 | 0.810 |
| 2 | 0.810 |
| 3 | 0.820 |
| 4 | 0.810 |
| 5 | 0.815 |
| Media | 0.813 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo. La evaluación es in-sample: la política solo reproduce estos cinco arranques y el rendimiento en otros arranques no está evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio figura como 0.0 GB y el modelo es un único archivo ONNX de política, por lo que la huella es mínima.
- GPU recomendadas: no disponible; al ser un grafo ONNX pequeño, puede ejecutarse en CPU o en cualquier GPU compatible con ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, aunque no se documentan requisitos específicos.
- Opciones de despliegue: ONNX Runtime dentro de la librería `microduck` y del runner de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / E/S | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bp-tsuji/microduck-lab-sprint-aacc8fc8` (este) | Política ONNX lookup, finetune de quicksilver-v5 | 61 obs. / 14 acciones | Media 0.813 s en 5 arranques | Apache-2.0 | Hugging Face |
| `HlibPlakhtii/microduck-sprint-quicksilver-v5` | Política base (upstream) | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| `nikghodki/microduck-sprint-lookup-v1` | Política lookup con capa seed-4 | No disponible | No disponible en la información proporcionada | Apache-2.0 (según créditos) | Hugging Face |
| `rumezhak/sprint-remix-leader6` | Remix que combina la mejor trayectoria de cada seed | No disponible | No disponible en la información proporcionada | Apache-2.0 (según créditos) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa más allá de la marca de 0,813 s de este modelo.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Evaluación in-sample: la política reemite únicamente los cinco arranques oficiales; el rendimiento en otros arranques no está evaluado.
- Generalización limitada: fuera de las observaciones coincidentes con los cinco arranques, el comportamiento se delega al grafo de respaldo del modelo base, con prestaciones no documentadas.
- Dependencia de versión: los resultados están medidos con Arena 0.7.0 y runner 5; otras versiones del entorno pueden alterar las marcas.
- Sin capacidades lingüísticas ni de razonamiento: no debe emplearse para tareas de texto, código, visión o agentes.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe el riesgo de que el emparejamiento de observaciones falle ante pequeñas variaciones de entrada y active el fallback sin aviso.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` con los créditos y cambios respecto a las obras upstream.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Modelo base (quicksilver-v5): https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Modelo base, revisión concreta: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5/tree/bf6707b17cfd27cbf60d2b2e08bd81e5e8d84cb3
- Model card del base: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5/blob/bf6707b17cfd27cbf60d2b2e08bd81e5e8d84cb3/BASE_MODEL_CARD.md
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- sprint-lookup-v1 (nikghodki): https://huggingface.co/nikghodki/microduck-sprint-lookup-v1
- Perfiles de créditos: https://huggingface.co/HlibPlakhtii, https://huggingface.co/nikghodki, https://huggingface.co/rumezhak, https://huggingface.co/a1rb4Ck, https://huggingface.co/suraj-phanindra, https://huggingface.co/jrubiosainz, https://huggingface.co/pollen-robotics
