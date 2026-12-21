# cagataydev/microduck-arena-windup

## Resumen

MicroDuck Arena Wind-Up es una política de control robótico exportada a ONNX para el simulador MicroDuck Arena de Pollen Robotics. Deriva del modelo base `cagataydev/microduck-027-wind-up-toy`, un controlador entrenado para el caminante VelStand de Pollen Robotics, y ha sido adaptado específicamente para la prueba de sprint de 2 metros del evento `sprint-2m`. El autor es el usuario de Hugging Face `cagataydev`.

El modelo no es un modelo de lenguaje: es una política de control (controller) que mapea 61 entradas de observación del simulador a 14 comandos de articulación. La adaptación desde el controlador original (65 entradas, 15 salidas) elimina la acción del pico (beak), que queda cerrado y estacionario, y deja la red entrenada congelada. El resultado oficial registrado en la Arena es de 4,290 s de media con 5/5 finalizaciones.

Su relevancia es acotada: se trata de una entrada de competición para un benchmark de simulación de robótica con locomoción, no de un modelo de propósito general. El repositorio pesa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (controller) exportada a ONNX; arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (exportación ONNX; el modelo base aparece como cuantizado en los tags) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Entradas | 61 valores de observación del simulador |
| Salidas | 14 comandos de articulación |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una red neuronal de política entrenada con el stack de control de Pollen Robotics (`pollen-robotics/microduck-training`) sobre el caminante VelStand. El controlador original tenía 65 entradas y 15 salidas; el exportador (`arena_export.py`) lo adapta a las 61 entradas y 14 articulaciones de la Arena, forzando un pico cerrado y estacionario y eliminando la acción correspondiente. La red entrenada permanece congelada durante la exportación y los 13 valores de comando restantes provienen de la Arena.

No se dispone de datos sobre el número de tokens, composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El modelo base está etiquetado como cuantizado, pero no se detalla el esquema de cuantización aplicado.

## Capacidades

- Control de locomoción en simulación: genera comandos de articulación para un caminante VelStand en el simulador MicroDuck Arena.
- Ejecución de la prueba `sprint-2m`: sprint recto de 2 metros con comando de avance de 1,04 m/s.
- Ajuste de marcha aprendido (learned gait adjustment) sobre el controlador base.
- Consistencia entre arranques: las cinco ejecuciones oficiales finalizan en un margen de 0,150 s entre sí.
- Exportación a ONNX para inferencia portable.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación en competición de simulación: la política se somete al evento `sprint-2m` de MicroDuck Arena mediante `uv run arena score policy.onnx --event sprint-2m`, lo que permite comparar su rendimiento (4,290 s de media, 5/5 finalizaciones) con otras entradas en la clasificación en vivo.
- Reproducción local de resultados: el repositorio incluye `local.json` con una media local de 4,285 s a 1,04 m/s, útil para validar que el pipeline de evaluación reproduce las cifras oficiales antes de enviar una entrada.
- Estudio de adaptación de políticas: el exportador `arena_export.py` sirve como referencia para adaptar controladores de 65 entradas y 15 salidas al formato de 61 entradas y 14 articulaciones de la Arena sin reentrenar la red.
- Análisis de robustez entre arranques: los cinco tiempos oficiales (4,235 s, 4,385 s, 4,325 s, 4,270 s y 4,235 s) permiten estudiar la varianza de la política bajo condiciones de inicio ligeramente distintas.
- Base para experimentos de locomoción en simulación: al estar congelada la red y ser el formato ONNX portable, se puede integrar en pipelines de simulación propios para probar variaciones de comando de avance o de escenario.
- Referencia para el desarrollo de controladores VelStand: el modelo base `microduck-027-wind-up-toy` y este export comparten stack de control, por lo que sirven como punto de partida documentado para quien trabaje con el caminante VelStand en simulación.

## Benchmarks y rendimiento

Resultados oficiales de la prueba `sprint-2m` en MicroDuck Arena (comando de avance 1,04 m/s):

| Métrica | Valor |
|---|---|
| Media oficial | 4,290 s |
| Finalizaciones | 5/5 |
| Dispersión entre arranques | 0,150 s |
| Media local (rehearsal) | 4,285 s |
| Finalizaciones locales | 5/5 |

Tiempos por arranque (resultado oficial):

| Start 1 | Start 2 | Start 3 | Start 4 | Start 5 |
|---|---|---|---|---|
| 4,235 s | 4,385 s | 4,325 s | 4,270 s | 4,235 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a una política de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es una política de control de tamaño reducido, pero no se especifica el consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo ONNX de política, es probable que quepa en hardware modesto, pero no hay datos confirmados.
- Opciones de despliegue: inferencia ONNX mediante el stack `microduck` y el comando `uv run arena score policy.onnx --event sprint-2m` del checkout de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría (políticas de control para el simulador MicroDuck Arena) con los que comparar parámetros, contexto, rendimiento o licencia. El único modelo relacionado citado es el base `cagataydev/microduck-027-wind-up-toy`, del que este export deriva y cuya revisión original se enlaza en el repositorio.

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente que no se use este export para controlar un robot físico.
- Los comandos de la competición difieren de la rutina original del dashboard, por lo que el comportamiento no es transferible sin más al controlador base.
- El pico queda cerrado y estacionario y su acción se elimina; no reproduce la rutina completa del modelo base.
- Los resultados pueden variar por diferencias de hardware y numéricas entre el servidor oficial de la Arena y la ejecución local.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles (no aplica).
- No hay datos sobre sesgos, riesgo de alucinación ni limitaciones de contexto, ya que no es un modelo de lenguaje.
- El repositorio no registra descargas ni likes, y el tamaño es de 0,0 GB, lo que sugiere un artefacto muy pequeño y de nicho.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-windup
- Modelo base: https://huggingface.co/cagataydev/microduck-027-wind-up-toy
- Revisión original de la política: https://huggingface.co/cagataydev/microduck-027-wind-up-toy/tree/90527f17c1e04e02233d7462c28b7165a3939565
- MicroDuck Arena (Space): https://pollen-robotics-microduck-arena.hf.space
- Repetición en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB544VY45H1VR460YFR
- Checkout de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena/tree/a49419a8911052d75628072a38fd3acf1b37abeb
- Stack de entrenamiento de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-training
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-windup/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-windup/blob/main/manifest.json
- Exportador: https://huggingface.co/cagataydev/microduck-arena-windup/blob/main/arena_export.py
- Datos de resultado oficial: https://huggingface.co/cagataydev/microduck-arena-windup/blob/main/result.json
- Mediciones locales: https://huggingface.co/cagataydev/microduck-arena-windup/blob/main/local.json
- Revisión de la política fuente y digests: https://huggingface.co/cagataydev/microduck-arena-windup/blob/main/source.json
- Revisión enviada: https://huggingface.co/cagataydev/microduck-arena-windup/tree/c76a63f9a7ae62c142d8eae0de779e5925a827d4
- Repetición en vídeo: https://huggingface.co/cagataydev/microduck-arena-windup/blob/main/replay.mp4
