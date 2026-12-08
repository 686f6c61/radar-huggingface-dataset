# DORLR/wirecraft-corl2026-sim-routing-act

## Resumen

WireCraft CoRL 2026 sim routing ACT es un checkpoint de politica robotica entrenado con el algoritmo ACT (Action Chunking with Transformers) para una tarea concreta de manipulacion de objetos deformables en simulacion: el enrutado de un clip sobre una pila de cuboides deformables con un brazo UR5. Lo publica el autor DORLR como material de reproduccion del articulo aceptado en CoRL 2026, y esta pensado exclusivamente para evaluar el benchmark de simulacion descrito en la Tabla 2 y el Apendice F de dicho articulo.

El modelo no es un LLM ni un modelo generativo de proposito general: es una politica de imitacion que mapea observaciones visuales y de estado a secuencias de acciones motoras, con un total de 51.670.663 parametros almacenados en safetensors y un repositorio de apenas 0,2 GB. Se distribuye a traves de la libreria LeRobot y depende del entorno de simulacion Isaac Lab junto con el framework WireCraft para poder ejecutarse.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para investigadores que trabajen en manipulacion de objetos deformables, comparacion de algoritmos de imitacion o replicacion de resultados de CoRL 2026. No debe confundirse con las politicas de enrutado en el mundo real sobre UR5 que el mismo autor publica bajo otros identificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), politica de imitacion |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion definida por el entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El checkpoint emplea ACT, un transformer encoder-decoder que predice trozos de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulacion en tareas de control fino. La configuracion de entrenamiento reportada incluye `chunk_size=100`, `n_action_steps=50`, batch size 64, learning rate `1e-5` y semilla 1000, con el checkpoint guardado en el paso 100.000. El preset de experimento es `scripts/wirecraft/experiments/corl2026_clip_routing.yaml` sobre la rama `corl2026-repro` del repositorio WireCraft.

El entrenamiento se realizo por imitacion supervisada sobre el dataset `DORLR/Deformable-1Clip-Routing-v0-Scripted-1600`, compuesto por 1.600 episodios generados por politica scripted a 30 FPS en el entorno de simulacion Isaac Lab. La tarea es `WireCraft-UR5-Deformable-StackedCuboid-1Clip-Routing-v0`, es decir, enrutado de un clip sobre cuboides deformables apilados con un UR5. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refinamiento posteriores; se trata de aprendizaje por imitacion puro.

## Capacidades

- Control motor de un brazo UR5 en simulacion para la tarea de enrutado de un clip sobre objetos deformables apilados.
- Prediccion de secuencias de acciones en bloques (action chunking) con horizonte de 100 pasos y ejecucion de 50 pasos por chunk.
- Procesamiento de observaciones visuales y de estado del entorno propias de Isaac Lab / WireCraft.
- Ejecucion paralela en multiples entornos (`--num_envs 16`) para evaluacion por lotes.
- Reproduccion de resultados del articulo CoRL 2026 bajo semillas fijas (1000, 2000, 3000).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni ninguna capacidad fuera del dominio robotico para el que fue entrenado.

## Casos de uso

- Replicacion de resultados de CoRL 2026: ejecutar el comando de evaluacion documentado con las semillas 1000, 2000 y 3000 para verificar el resultado reportado de 64,06 ± 11,16 % en la Tabla 2.
- Linea base en investigacion de imitacion: comparar nuevas politicas de manipulacion de objetos deformables contra este checkpoint ACT en la misma tarea y entorno.
- Estudio de action chunking: analizar el efecto de `chunk_size=100` y `n_action_steps=50` sobre la estabilidad del enrutado en objetos deformables.
- Validacion de pipelines de simulacion: usar el checkpoint como prueba de humo para verificar que Isaac Lab, WireCraft y LeRobot estan correctamente instalados y configurados.
- Analisis de robustez ante semillas: evaluar la varianza entre semillas de evaluacion (desviacion tipica reportada de 11,16 puntos porcentuales) para estudiar sensibilidad del control.
- Docencia y formacion: ejemplo reproducible de un flujo completo de entrenamiento por imitacion con LeRobot sobre una tarea de manipulacion deformable.
- No es adecuado para despliegue en robot real: el propio autor advierte que no debe confundirse con las politicas de enrutado UR5 del mundo real.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Contexto |
|---|---|---|---|
| WireCraft 1-Clip Routing (simulacion) | Tasa de exito | 64,06 ± 11,16 % | Tabla 2 del articulo, 3 semillas de evaluacion (1000, 2000, 3000) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que no es un modelo de lenguaje. Tampoco se aportan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,67 M de parametros en safetensors y un repositorio de 0,2 GB, el peso del modelo es inferior a 1 GB en precision de almacenamiento, por lo que la VRAM dominante proviene del renderizado de Isaac Lab y de los 16 entornos paralelos.
- GPU recomendadas: no disponibles en la informacion proporcionada; Isaac Lab requiere GPU compatible con CUDA y habitualmente se recomiendan tarjetas de gama alta para simulacion fotorrealista.
- Cabe en GPU de consumo: el modelo en si es ligero, pero el coste real lo impone el simulador; no se documenta una configuracion minima verificada.
- Opciones de despliegue: LeRobot con el script `scripts/wirecraft/eval_lerobot.py` del repositorio WireCraft (rama `corl2026-repro`), en modo `--headless`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WireCraft CoRL 2026 sim routing ACT (este) | 51,67 M | no aplica | 64,06 ± 11,16 % en 1-Clip Routing sim | no disponible | Hugging Face, 44 descargas |
| WireCraft CoRL 2026 real routing ACT (DORLR) | no disponible | no aplica | no disponible | no disponible | Hugging Face, variantes `real-routing-act-*` |
| Otros checkpoints ACT en LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de resultados numericos de modelos alternativos sobre la misma tarea, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Ambito de uso restringido: solo valido para evaluacion del benchmark de simulacion 1-Clip Routing; el autor advierte explicitamente de no confundirlo con las politicas de enrutado UR5 en el mundo real.
- Dependencia fuerte del entorno: requiere Isaac Lab, WireCraft en la rama `corl2026-repro` y LeRobot con su propio entorno virtual; no es portable a otros simuladores sin trabajo adicional.
- Entrenado solo con datos scripted: los 1.600 episodios provienen de una politica scripted, lo que puede limitar la diversidad de comportamientos y la generalizacion fuera de la distribucion de entrenamiento.
- Varianza alta entre semillas: la desviacion tipica reportada de 11,16 puntos porcentuales sobre una media de 64,06 % indica resultados sensibles a la semilla de evaluacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier uso productivo.
- Sin capacidades linguisticas ni de proposito general: no debe evaluarse con benchmarks de LLM ni usarse para tareas de texto, codigo o razonamiento.
- Riesgo de sobreajuste a la tarea: al ser una politica especifica para una unica tarea de manipulacion deformable, no se espera transferencia directa a otras tareas sin reentrenamiento.
- Sin datos de sesgos, alucinacion o seguridad: no aplican en el sentido habitual de modelos de lenguaje, pero tampoco se documentan evaluaciones de seguridad fisica del comportamiento aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DORLR/wirecraft-corl2026-sim-routing-act
- Dataset de entrenamiento: https://huggingface.co/datasets/DORLR/Deformable-1Clip-Routing-v0-Scripted-1600
- Repositorio WireCraft (rama de reproduccion): https://github.com/DORLR/WireCraft/tree/corl2026-repro
- Preset de experimento: `scripts/wirecraft/experiments/corl2026_clip_routing.yaml` dentro del repositorio WireCraft
- Script de evaluacion: `scripts/wirecraft/eval_lerobot.py` dentro del repositorio WireCraft
