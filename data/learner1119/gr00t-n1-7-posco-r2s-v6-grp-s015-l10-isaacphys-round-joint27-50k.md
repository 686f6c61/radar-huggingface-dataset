# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-round-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-round-joint27-50k` es un checkpoint de política robótica de una sola tarea, construido sobre el modelo base GR00T N1.7 de NVIDIA (`nvidia/GR00T-N1.7-3B`). La tarea consiste en transportar con el brazo y la mano izquierdos un saggar redondo (recipiente cerámico usado en procesos siderúrgicos) hasta la bandeja izquierda. El autor, `learner1119`, publica el checkpoint tras 50.000 pasos de ajuste supervisado con el VLM congelado.

El entrenamiento parte del conjunto de datos sintético MP_MuJoCo_GRP v6: episodios de movimiento planificado ejecutados en MuJoCo con una banda gaussiana de ruido sobre la trayectoria planificada (sigma de 0,15 rad, longitud de correlación de 1,0 s), con etiqueta igual al comando ejecutado. Se añaden episodios reales de los layouts de entrenamiento compartidos y se reservan 10 layouts reales por tarea para evaluación. Las observaciones son dos cámaras (cabeza y muñeca activa) renderizadas en MuJoCo.

Es relevante porque documenta un flujo completo de ajuste de GR00T N1.7 en espacio articular de 27 grados de libertad (7 del brazo y 20 de la mano), con horizonte de acción de 30 pasos, y porque el repo pesa 12,6 GB en formato safetensors, lo que permite inspeccionar el coste real de almacenar un checkpoint de este tipo. No obstante, no hay licencia declarada, ni idiomas, ni pipeline, ni resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), VLM congelado durante el ajuste |
| Parametros totales | no disponible (modelo base de 3B según su nombre; el repo ocupa 12,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica; la salida es acción, no texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado y acción | joint27: 7 articulaciones del brazo activo + 20 de la mano activa, objetivos articulares absolutos |
| Horizonte de accion | 30 pasos |
| Entradas | Cámaras de cabeza y muñeca activa (render MuJoCo) |
| Hiperparametros de ajuste | lr 1e-4, batch 32, semilla 42, 50.000 pasos, checkpoint cada 10.000 |
| Hardware de entrenamiento | 1 NVIDIA B200 |
| Configuracion | `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` + `modality.json` en `meta/` del dataset |

## Arquitectura y entrenamiento

El checkpoint se obtiene ajustando el modelo base GR00T N1.7 de NVIDIA (identificado como `nvidia/GR00T-N1.7-3B`) con el VLM congelado, es decir, solo se entrenan los módulos de acción. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, con `modality.json` copiado al directorio `meta/` del dataset. El espacio de acción es articular puro de 27 dimensiones: 7 articulaciones del brazo izquierdo y 20 de la mano izquierda, expresadas como objetivos absolutos, con horizonte de acción de 30 pasos.

Los datos proceden de MP_MuJoCo_GRP v6: episodios del planificador de movimiento (MP) ejecutados en MuJoCo con una banda gaussiana de perturbación alrededor de la trayectoria planificada, con sigma de 0,15 rad, longitud de escala de 1,0 s y bandas separadas lejana y cercana al agarre. La etiqueta es el comando efectivamente ejecutado. Se incorporan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el saggar recogido expresados en el marco del brazo, además de los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, campo `real_episode`). Se reservan 10 layouts reales por tarea. El entrenamiento duró 50.000 pasos con semilla 42, guardando checkpoint cada 10.000, en una única NVIDIA B200.

## Capacidades

- Política de manipulación robótica de una sola tarea: transporte del saggar redondo con brazo y mano izquierdos hasta la bandeja izquierda.
- Control articular de 27 grados de libertad (7 del brazo + 20 de la mano) con objetivos absolutos.
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Consumo de observaciones visuales de dos cámaras (cabeza y muñeca activa).
- Generalización dentro de la banda de perturbación entrenada (sigma 0,15 rad, escala 1,0 s) y sobre los layouts v6 del conjunto de datos.
- No dispone de tool calling, ni modo de razonamiento explícito, ni capacidades multilingües, ni visión generalista fuera del bucle de control robótico.

## Casos de uso

- Control de brazo y mano en simulación MuJoCo: el checkpoint genera objetivos articulares absolutos de 27 dimensiones a partir de las cámaras de cabeza y muñeca, adecuado para cerrar el bucle en el mismo entorno de render con el que se entrenó.
- Investigación en ajuste de GR00T N1.7: sirve como referencia reproducible de una receta concreta (lr 1e-4, batch 32, 50.000 pasos, VLM congelado, semilla 42) para comparar configuraciones de ajuste en tareas de manipulación.
- Estudio de aumento de datos con ruido gaussiano: permite evaluar cómo afecta una banda de sigma 0,15 rad y escala 1,0 s a la robustez de la política frente a desviaciones de la trayectoria planificada.
- Evaluación de generalización a layouts: los 10 layouts reales reservados por tarea permiten medir la transferencia de simulación a configuraciones no vistas con un protocolo definido por el autor.
- Benchmark de manipulación diestra: el espacio de 20 articulaciones de mano lo hace útil para comparar políticas que controlan manos articuladas completas en lugar de pinzas de dos dedos.
- Punto de partida para ajuste adicional: al estar en safetensors y sobre un modelo base de 3B, puede reajustarse a otras tareas de una sola mano cambiando la configuración de modalidad y el conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 12,6 GB en safetensors; el modelo base se identifica como de 3B, pero no se detalla el desglose de pesos ni el coste en inferencia.
- GPU recomendadas: no disponible. El único dato de hardware es el de entrenamiento: una NVIDIA B200 durante 50.000 pasos.
- Cabe en GPU de consumo: no disponible; no hay datos de cuantización ni de despliegue en GPUs consumer.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al tratarse de una política robótica, el despliegue esperado es el runtime de GR00T N1.7, aunque el autor no lo especifica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gr00t-n1.7-posco-...-joint27-50k`) | no disponible (base 3B) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B según su nombre | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | referenciado como base del ajuste |
| Otras políticas de manipulación de una sola tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Entrenado para una única tarea (saggar redondo a bandeja izquierda con brazo y mano izquierdos); fuera de ese dominio no hay garantía de comportamiento.
- Dependencia del render de MuJoCo y de las dos cámaras (cabeza y muñeca activa): cambios de cámara, iluminación o motor de simulación pueden degradar el rendimiento.
- La generalización está acotada a la banda gaussiana de entrenamiento (sigma 0,15 rad, escala 1,0 s) y a los layouts v6; desviaciones mayores no están cubiertas.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de la tasa de acierto en los 10 layouts reales reservados.
- Checkpoint publicado con 0 descargas y 0 likes, creado y actualizado el mismo día (15 de diciembre de 2026): no hay validación por parte de la comunidad.
- El ajuste congela el VLM, por lo que la política hereda las limitaciones de representación del modelo base sin adaptación visual específica.
- No hay información sobre sesgos, alucinación en el sentido lingüístico ni soporte multilingüe, dado que la salida es acción articular y no texto.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Resultado de búsqueda web sin relación con el modelo: https://www.wikipedia.org/
