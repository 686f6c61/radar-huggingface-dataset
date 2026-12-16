# learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-isaacphys-square-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-grp-loose-isaacphys-square-joint27-50k` es una política robótica especializada ("one-task policy") derivada de GR00T N1.7 de NVIDIA (modelo base `nvidia/GR00T-N1.7-3B`). Su tarea es llevar el "square saggar" con el brazo y la mano derechos hasta la bandeja derecha. Se trata de un ajuste fino (fine-tuning) del VLM congelado de GR00T N1.7 sobre un conjunto de datos sintético generado en Isaac Sim PhysX e Isaac Lab con domain randomization, no de un modelo de lenguaje generalista.

El autor (`learner1119`) entrenó la política durante 50.000 pasos con un horizonte de acción de 30, learning rate 1e-4, batch 32 y semilla 42, sobre una única NVIDIA B200, guardando un checkpoint cada 10.000 pasos. El espacio de estado y acción es `joint27` (7 articulaciones del brazo operativo más 20 articulaciones de la mano operativa, con objetivos articulares absolutos). El repositorio ocupa 20,2 GB en formato safetensors.

Se trata de un modelo de nicho con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados. Su relevancia es únicamente como referencia técnica para pipelines de sim-to-real en robótica de manipulación con GR00T N1.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado + cabeza de acción; política robótica) |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de accion | joint27 (7 brazo + 20 mano, objetivos articulares absolutos) |
| Horizonte de accion | 30 |
| Tamano del repositorio | 20,2 GB |
| Entrenamiento | 50.000 pasos, lr 1e-4, batch 32, seed 42, 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo se construye sobre `nvidia/GR00T-N1.7-3B`, un modelo base de robótica de NVIDIA que combina un VLM (visión-lenguaje) con una cabeza de política de acciones. En este ajuste, el VLM permanece congelado y solo se entrena la cabeza de acción, con la configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` colocado en `meta/` del dataset. El horizonte de predicción de acciones es de 30 pasos.

Los datos provienen de la variante "MP_Isaac_DR_GRP loose v6": episodios MP v6 ejecutados con una banda de trayectoria aleatoria gaussiana (sigma 0,15 rad, escala de longitud 1 s) aplicada a todo el episodio salvo durante el cierre y la apertura de la mano. La pose de agarre varía por episodio (apertura de palma medida en el agarre de aproximadamente 1 a 2 cm), y solo se conservan episodios con éxito limpio. La etiqueta es el comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_isaacphys_dr_v6`). Los comandos se ejecutan de nuevo en Isaac Sim PhysX (de donde salen las poses de estado y de objeto) y se renderizan en Isaac Lab con domain randomization. Los layouts v6 se definen en `layout_real_v6.json` (sha256 `961b7a1b...`), con bandejas y el saggar recogido en el marco del brazo. Se incluyen los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`), con 10 layouts reales por tarea reservados como held-out. Las cámaras son la de cabeza y la de la muñeca operativa (render con domain randomization de Isaac).

## Capacidades

- Política de manipulación robótica de una sola tarea: llevar el square saggar con brazo y mano derechos a la bandeja derecha.
- Control articular absoluto sobre 27 articulaciones (7 del brazo + 20 de la mano).
- Predicción de acciones con horizonte de 30 pasos.
- Entrada multimodal de visión: cámara de cabeza y cámara de muñeca operativa.
- Generalización a variaciones de trayectoria y pose de agarre inducidas por domain randomization (banda gaussiana sigma 0,15 rad, apertura de palma 1-2 cm).
- No es un modelo de lenguaje generalista: no se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Sim-to-real de manipulación con brazo y mano antropomórficos: la política se entrena en Isaac Sim PhysX con domain randomization y puede desplegarse como controlador de referencia para validar transferencia a un robot real con espacio articular joint27, gracias a que las poses de objeto y estado provienen de PhysX y a que se reservan 10 layouts reales por tarea para evaluación held-out.
- Benchmark de políticas de una sola tarea: sirve como línea base reproducible (seed 42, 50.000 pasos, checkpoint cada 10.000) para comparar variantes de domain randomization (banda gaussiana, apertura de palma) en tareas de pick-and-place.
- Generación de datos sintéticos para entrenamiento: los episodios etiquetados con el comando ejecutado y los layouts v6 permiten reutilizar la política como generador de trayectorias en Isaac Lab para aumentar datasets de manipulación.
- Evaluación de robustez a variaciones de agarre: al variar la apertura de palma entre 1 y 2 cm por episodio, se puede medir la sensibilidad de la política a la pose de agarre en el saggar cuadrado.
- Integración en pipelines de robótica con GR00T N1.7: al ser un checkpoint del modelo base de NVIDIA, puede cargarse con la configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y el `modality.json` correspondiente para sustituir la cabeza de acción en un stack GR00T existente.
- Investigación en control articular de manos de 20 articulaciones: el espacio joint27 con objetivos absolutos es útil para estudiar el control fino de manos antropomórficas en tareas de agarre y colocación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 20,2 GB en safetensors, lo que da una cota inferior del orden de 20 GB de pesos; el modelo base es de 3B parámetros, por lo que la VRAM real de inferencia depende de la precisión y del stack de despliegue, datos no documentados.
- GPU recomendadas: el autor entrenó sobre una NVIDIA B200; no se documentan GPU de inferencia recomendadas.
- Cabe en consumer GPU: no disponible; con 20,2 GB de pesos en safetensors no cabe en GPUs de 16 GB sin cuantización, y no se documentan cuantizaciones.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI; el modelo es una política robótica de GR00T N1.7, no un LLM de chat).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-loose-isaacphys-square-joint27-50k | 3B (base GR00T N1.7) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face (modelo base citado) |
| Otras variantes de política de una sola tarea sobre GR00T N1.7 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base citado en la model card; no se dispone de datos de benchmarks ni de licencia de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta "square saggar con brazo y mano derechos a la bandeja derecha"; no es un modelo generalista ni de lenguaje.
- Sesgos conocidos: no documentados; el dataset es sintético (Isaac Sim PhysX + Isaac Lab con domain randomization) y puede no reflejar la distribución real de objetos, iluminación o fricción.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede producir acciones inválidas fuera de la distribución de entrenamiento (layouts, poses de agarre o comandos distintos).
- Limitaciones de contexto o idioma: no aplica; no se documentan idiomas ni ventana de contexto.
- Restricciones de licencia para uso comercial: la licencia no está declarada en la información disponible, por lo que no puede asumirse uso comercial; debe consultarse el repositorio y la licencia del modelo base `nvidia/GR00T-N1.7-3B`.
- Caveats para producción: 0 descargas y 0 likes; sin benchmarks publicados; sin pipeline declarado; sin documentación de cuantizaciones; el entrenamiento se realizó en una sola B200 durante 50.000 pasos, sin información sobre convergencia ni métricas de éxito; los 10 layouts reales por tarea reservados como held-out no tienen resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-isaacphys-square-joint27-50k
- Modelo base citado: https://huggingface.co/nvidia/GR00T-N1.7-3B
