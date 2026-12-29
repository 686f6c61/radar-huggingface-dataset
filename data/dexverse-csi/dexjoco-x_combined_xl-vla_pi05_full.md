# Dexverse-CSI/DexJoCo-X_combined_XL-VLA_pi05_full

## Resumen

DexJoCo-X_combined_XL-VLA_pi05_full es un checkpoint de politica VLA (Vision-Language-Action) para manipulacion robotica diestra, publicado por Dexverse-CSI sobre la base de pi0.5. Integra en una sola politica tareas de un brazo y de dos brazos del banco DexJoCo-X, cubriendo las 42 celdas (tarea, mano) del conjunto combinado y entrenado durante 40.000 pasos. El modelo se distribuye en formato LeRobot (`pretrained_model`) con pesos safetensors y un total de 3.616.769.814 parametros segun los metadatos del Hub.

El modelo resuelve el problema de generalizar entre distintas morfologias de mano y configuraciones de brazo (cross-embodiment): en lugar de entrenar una politica por mano o por tarea, se ofrece un unico checkpoint que consume espacios de accion compartidos (`space_combined_right_full` y `space_combined_left_full`). Su relevancia ahora es que el ecosistema de manipulacion diestra esta pasando de demos por tarea a politicas unificadas evaluables, y este checkpoint incluye resultados por celda en `eval/metrics.json`.

El rendimiento reportado en la model card es de 451/1050 (43,0%) en las 21 celdas de un brazo y 281/1050 (26,8%) en las 21 celdas bimanuales, con 50 episodios por celda. No se han publicado datos sobre licencia, idiomas ni cuantizacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) sobre pi0.5; no disponible el detalle interno |
| Parametros totales | 3.616.769.814 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El checkpoint se define como un modelo VLA basado en pi0.5, orientado a manipulacion diestra y cross-embodiment. La informacion proporcionada no detalla la arquitectura interna (backbone vision, encoder de lenguaje, cabezal de acciones), el numero de tokens de entrenamiento ni la composicion del dataset. El entrenamiento se realizo sobre el conjunto combinado de DexJoCo-X, con las 42 celdas de (tarea, mano) en una sola politica, durante 40.000 pasos.

Un elemento tecnico destacable es el uso de dos espacios de accion compartidos, uno para la mano derecha y otro para la izquierda (`DexJoCo-X_XL-VLA_space_combined_right_full` y `DexJoCo-X_XL-VLA_space_combined_left_full`), lo que permite cubrir morfologias de mano distintas sin cambiar de checkpoint. El repositorio incluye `settings.json` y `CONVENTION.md` para fijar las convenciones de entrada y salida de observaciones y acciones. No consta informacion sobre RLHF, DPO ni otras tecnicas de ajuste.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales y consignas de tarea (vision-lenguaje-accion).
- Manipulacion diestra con espacio de accion para mano derecha e izquierda.
- Ejecucion de tareas de un brazo (21 celdas del banco DexJoCo-X).
- Ejecucion de tareas bimanuales (21 celdas del banco DexJoCo-X).
- Politica cross-embodiment: una unica politica cubre todas las combinaciones de tarea y mano del banco.
- Soporte de tool calling, agentes, razonamiento multi-paso y conversacion multilingue: no disponible en la informacion proporcionada.
- Vision general mas alla de la observacion de manipulacion, thinking mode, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de politicas diestras: usar el checkpoint junto con `eval/metrics.json` como linea base de referencia para un brazo y bimanual, midiendo mejoras de nuevos metodos sobre 50 episodios por celda.
- Despliegue en un banco robotico de un solo brazo: el modelo cubre 21 celdas con una sola politica, lo que simplifica el stack de control al no requerir checkpoints por tarea.
- Investigacion en cross-embodiment: el uso de espacios de accion combinados permite estudiar transferencia entre morfologias de mano sin reentrenar, comparando el rendimiento por celda con las dos variantes de espacio (derecha e izquierda).
- Prototipos de manipulacion bimanual: aunque el rendimiento es mas bajo (26,8%), el checkpoint sirve para validar pipelines de datos y evaluacion bimanual antes de invertir en entrenamiento propio.
- Integracion en LeRobot: al estar en formato `pretrained_model`, se carga directamente en el ecosistema LeRobot para reproduccion de episodios y evaluacion en simulacion o laboratorio.
- Linea base para ablaciones de datos: al estar entrenado con las 42 celdas durante 40.000 pasos, sirve como control para medir el efecto de ampliar datos, cambiar el backbone o ajustar el espacio de accion.
- Filtrado de celdas para produccion: las metricas por celda permiten seleccionar solo las tareas donde el modelo supera un umbral de exito y desplegarlo con alcance restringido.

## Benchmarks y rendimiento

Resultados reportados en la model card (50 episodios por celda):

| Tarea | Celdas | Exito | Tasa |
|---|---|---|---|
| Un brazo | 21 | 451/1050 | 43,0% |
| Bimanual | 21 | 281/1050 | 26,8% |

No hay comparacion publicada frente a otros modelos ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 14,5 GB, lo que corresponde aproximadamente a 14,5 GB de VRAM en precision de almacenamiento (3,62 B de parametros mas estado de optimizador u otros tensores no discernibles); el detalle de cuantizacion no esta disponible.
- GPU: no disponible una recomendacion del autor; por tamano y huella de memoria, caben con holgura en A100/H100 de 40-80 GB y son posibles en GPU de consumo de 24 GB solo si se reduce la huella de los pesos.
- Consultar la model card del backbone pi0.5 para los requisitos reales de inferencia, no incluidos aqui.
- Opciones de despliegue: pila LeRobot (`pretrained_model`), con `settings.json` y `CONVENTION.md` en la raiz; no disponible informacion sobre vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar este checkpoint con alternativas. Dentro del propio conjunto de Dexverse-CSI si existen las variantes de espacio de accion, que se comparan a continuacion por disponibilidad:

| Variante | Funcion | Parametros | Licencia |
|---|---|---|---|
| DexJoCo-X_combined_XL-VLA_pi05_full (este) | Politica combinada, 42 celdas | 3.616.769.814 | no disponible |
| DexJoCo-X_XL-VLA_space_combined_right_full | Espacio de accion de mano derecha | no disponible | no disponible |
| DexJoCo-X_XL-VLA_space_combined_left_full | Espacio de accion de mano izquierda | no disponible | no disponible |

No disponible una comparativa de rendimiento con pi0.5 sin fine-tuning ni con otros modelos VLA.

## Limitaciones y advertencias

- Tasa de exito moderada a baja: 43,0% en un brazo y 26,8% en bimanual, insuficiente para despliegue autonomo sin supervision o sin seleccion de tareas.
- La brecha de 16,2 puntos entre un brazo y bimanual indica que la coordinacion de dos brazos es el punto debil de esta politica.
- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor.
- Idiomas, contexto y cuantizacion no documentados; el uso de la politica con consignas en lenguaje natural de idiomas distintos del ingles no esta garantizado.
- Riesgo de alucinacion entendido como ejecucion de acciones plausibles pero incorrectas: no hay informacion sobre mecanismos de rechazo o incertidumbre.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-29: no hay validacion externa ni evidencia de robustez fuera de las 42 celdas evaluadas.
- Las metricas son agregadas del banco; no se publican fallos por tipo ni por morfologia de mano.
- No disponible informacion sobre sesgos, condiciones de seguridad en robot real ni limites de velocidad o fuerza de los espacios de accion.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_XL-VLA_pi05_full
- Espacio de accion combinado derecho: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_full
- Espacio de accion combinado izquierdo: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_full
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
