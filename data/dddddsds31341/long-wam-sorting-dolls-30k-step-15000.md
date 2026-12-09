# dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-15000

## Resumen

Long-WAM Sorting Dolls 30k Step 15000 es un checkpoint de inferencia para robótica derivado por fine-tuning del modelo base Efficient-Large-Model/Long-WAM-YAM. Lo publica el usuario dddddsds31341 y esta especializado en una unica tarea manipulativa: colocar cinco munecas rusas en fila, de menor a mayor y de izquierda a derecha. El repositorio contiene exclusivamente los pesos de evaluacion en el paso de optimizador 15.000 de una campana de 30.000 pasos, junto con la configuracion, las estadisticas del dataset y el codigo de evaluacion.

El modelo pertenece a la familia Long-WAM, un sistema de politica visuomotora (vision-language-action) construido sobre el codificador VAE de Wan2.2 y el text encoder UMT5. La ficha del autor no detalla la arquitectura interna del transformer ni el numero de parametros; solo consta que el repo pesa 12,0 GB en formato PyTorch (`model.pt`) y que la inferencia requiere assets externos del VAE y del tokenizer.

Su relevancia es acotada pero clara para quien investigue VLA aplicados a manipulación fina: sirve como referencia reproducible de un fine-tuning sobre 100 demostraciones y 168.126 frames, con instruccion en lenguaje natural, historial de 48 pasos y chunks de accion de 32 pasos. No es un modelo de proposito general ni se distribuye con garantias de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica visuomotora Long-WAM; VAE Wan2.2 + text encoder UMT5 como componentes externos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de observaciones P48 y chunk de accion de 32 pasos) |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun entrenamiento; `torch_dtype` declarado en `model.pt`) |
| Idiomas soportados | no disponible (instrucciones de tarea en ingles) |
| Licencia | other (sujeta a la licencia del modelo base Long-WAM-YAM) |
| Formato de pesos | `model.pt` (PyTorch), mas `config.yaml`, `dataset_stats.json`, `requirements-sip.txt` y `code.zip` |

## Arquitectura y entrenamiento

El checkpoint se inicializa desde Efficient-Large-Model/Long-WAM-YAM y se ajusta con fine-tuning supervisado sobre el dataset dddddsds31341/sorting-dolls-lerobot (revision ffca92aece12b85daac426b1b0474065e1ecf165), compuesto por 100 demostraciones y 168.126 frames. El entrenamiento se ejecuto en cuatro GPU A100 con batch de 12 por GPU y acumulacion 1, lo que da un batch global de 48. Se uso AdamW con weight decay 0,01, learning rate constante de 1e-5, semilla 42, precision BF16 y ZeRO-1.

La representacion de acciones es de 14 dimensiones absolutas de articulacion y pinza en unidades originales del gripper: seis articulaciones mas gripper del brazo izquierdo y seis mas gripper del brazo derecho. La normalizacion es z-score especifica de la tarea, sin recorte de valores normalizados, y debe aplicarse con las estadisticas incluidas en `dataset_stats.json`. Las camaras utilizadas son top_head, hand_left y hand_right, con layout procesado de 384 x 320. La politica consume un historial P48 y emite chunks de 32 pasos de accion. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Manipulacion robotica bimanual de precision: el modelo genera comandos de 14 dimensiones para dos brazos con pinzas.
- Ejecucion de una instruccion de tarea en lenguaje natural: "Arrange the five Russian dolls upright in a row from smallest to largest, from left to right".
- Politica visuomotora con fusion de tres vistas de camara (top_head, hand_left, hand_right) y contexto temporal de 48 pasos.
- Prediccion de chunks de accion de 32 pasos, lo que reduce la frecuencia de replanificacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; la instruccion de entrenamiento esta en ingles.
- No se declara ninguna capacidad de generacion de texto libre ni de codigo.

## Casos de uso

- Evaluacion reproducible de VLA en laboratorio: cargar `model.pt` con `longwam.inference.load_run_config` y `load_model` (con `expected_step=15000`) para reproducir el punto de control en un banco de pruebas con las tres camaras y el robot de dos brazos.
- Benchmark interno de fine-tuning: comparar este checkpoint de 15.000 pasos con otros pasos de la misma campana de 30.000 para estudiar la curva de aprendizaje sobre 100 demostraciones.
- Investigacion en imitacion de bajo dato: servir de referencia de cuanto aprende una politica con 168.126 frames y batch global 48 en una tarea de ordenacion.
- Desarrollo de pipelines de inferencia SIP: validar la integracion de `requirements-sip.txt`, la carga de estadisticas y el formateo de observaciones antes de desplegar en hardware real.
- Pruebas de robustez ante variaciones de iluminacion y posicion de las munecas, manteniendo fija la instruccion de tarea y midiendo la tasa de exito en banco propio.
- Estudio de representaciones de accion: analizar el efecto de usar objetivos absolutos de articulacion con normalizacion z-score sin recorte frente a otras parametrizaciones.
- Base para un nuevo fine-tuning: partir de este checkpoint para una tarea de ordenacion distinta, reutilizando la configuracion y el codigo de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se reclama ninguna tasa de exito en robot ni rendimiento en conjunto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 12,0 GB y los pesos se entrenaron en BF16, por lo que se necesita al menos esa magnitud mas los assets del VAE Wan2.2 y del text encoder UMT5.
- GPU de entrenamiento documentadas: 4 x A100 con batch 12 por GPU, BF16 y ZeRO-1.
- GPU recomendadas para inferencia: A100 o H100 por margen de memoria; no hay datos de ejecucion en RTX 4090 ni en otras consumer.
- No se confirma que quepa en GPU de consumo; la necesidad de cargar VAE y text encoder adicionales hace probable que no sea viable en tarjetas de 8-16 GB.
- Opciones de despliegue: el codigo propio de Long-WAM (`long-wam-sip-sorting-eval-20261105-v47-code.zip`) con `longwam.inference`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Long-WAM Sorting Dolls 30k Step 15000 | no disponible | no disponible (P48, chunk 32) | Ordenacion de munecas rusas, bimanual | other | Hugging Face, 9 descargas |
| Efficient-Large-Model/Long-WAM-YAM (base) | no disponible | no disponible | Politica VLA generalista | ver model card del base | Hugging Face |
| Otros checkpoints de la misma campana (pasos intermedios) | no disponible | no disponible | Misma tarea | other | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El checkpoint no contiene estado completo de reanudacion de entrenamiento: `model.pt` incluye `mot`, `proprio_encoder`, `step` y `torch_dtype`, pero no optimizer, scheduler ni estado RNG.
- No se declara tasa de exito ni rendimiento en conjunto reservado; cualquier uso en produccion exige validacion propia.
- Especializacion extrema: la politica esta entrenada para una unica instruccion y un unico conjunto de objetos; no se espera generalizacion a otras tareas sin nuevo fine-tuning.
- Dependencia de assets externos (VAE Wan2.2, text encoder UMT5 y tokenizer) que no se incluyen en el repositorio.
- Las rutas de modelo, estadisticas y cache del codigo SIP deben adaptarse a la maquina de evaluacion.
- La normalizacion z-score es especifica de la ejecucion y sin recorte; usar otras estadisticas invalida las predicciones.
- Licencia "other" sujeta a la del modelo base Long-WAM-YAM; es obligatorio revisar las condiciones antes de cualquier uso comercial.
- Sesgos conocidos y riesgo de alucinacion en el sentido de generacion de texto: no aplicables directamente, al ser una politica de accion; no obstante, no se documenta comportamiento ante escenas fuera de distribucion.
- El ZIP de codigo excluye datasets, checkpoints, assets de modelo, entornos, caches, logs y secretos, por lo que la reproducibilidad completa requiere pasos adicionales.
- Idiomas: no se declaran; la instruccion esta en ingles y no hay evidencia de soporte en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dddddsds31341/Long-WAM-Sorting-Dolls-30k-Step-15000
- Modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM
- Dataset: https://huggingface.co/datasets/dddddsds31341/sorting-dolls-lerobot
- Licencia del modelo base: https://huggingface.co/Efficient-Large-Model/Long-WAM-YAM (seccion de licencia)
