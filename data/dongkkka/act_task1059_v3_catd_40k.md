# Dongkkka/act_task1059_v3_catd_40k

## Resumen

Dongkkka/act_task1059_v3_catd_40k es un checkpoint de politica robotica basado en la arquitectura ACT (Action Chunking Transformer) desarrollado por el usuario Dongkkka en el contexto de la investigacion presentada como "Current-Anchored Thermal De-Drifting (CATD)" para IJCAI 2027. El modelo esta disenado para controlar la mano derecha del robot ROBOTIS AI Worker SH5 Rev1 en la tarea `Task_001059_BGF_right_hand_tape`, incorporando senales tactiles como entrada adicional junto con imagenes de camara y estado propioceptivo.

A diferencia de los modelos de lenguaje, se trata de un modelo de robotica de tipo "policy" (politica de control) que mapea observaciones multimodales (vision, estado articular y tacto) a acciones motoras. Cuenta con 51.738.422 parametros y un repositorio de 0,2 GB, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en tiempo real en hardware de robot.

Su relevancia radica en la combinacion de tres elementos: una particion cronologica estricta sin fuga de datos (entrenamiento en episodios 15..82, test OOD en 0..14), un frontend tactil con anclaje a cero (`G2_L2_plus_URDF_Jac` CATD v2) y compatibilidad total con el pipeline de inferencia `cyclo_intelligence` al haberse eliminado optimizador, scheduler y checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), variante `tactile_act` |
| Parametros totales | 51.738.422 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes publicadas) |
| Idiomas soportados | no aplica (modelo de robotica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta del experto tactil | 64 |
| Claves de entrada | `observation.images.cam_left_head`, `observation.state`, `observation.tactile.right` |
| Tarea | `Task_001059_BGF_right_hand_tape` |
| Plataforma robotica | ROBOTIS AI Worker SH5 Rev1 |
| Condicion de entrenamiento | `catd` (Current-Anchored Thermal De-Drifting) |
| Episodios de entrenamiento | 68 (chron 15..82), 30.513 frames |
| Episodios de test OOD | 15 (chron 0..14) |
| Fuga de datos | 0,0 % |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT (Action Chunking Transformer), un transformer encoder-decoder que predice secuencias de acciones (chunks) a partir de observaciones. En esta variante `tactile_act` se anade un experto tactil con dimension oculta de 64 que procesa la senal `observation.tactile.right`, fusionandola con las representaciones visuales de la camara `cam_left_head` y el estado propioceptivo `observation.state`. Esta configuracion permite al modelo explotar informacion de contacto durante el agarre y manipulacion de cinta en la mano derecha.

El entrenamiento se realizo sobre el split cronologico `chron 15..82` (68 episodios, 30.513 frames) con una politica de cero fuga hacia el conjunto de test OOD de alta temperatura `chron 0..14` (15 episodios). El frontend tactil utilizado es `Dongkkka/task1059_paperstudy_catd_frontend`, con preprocesamiento de anclaje a cero en modo `catd` sobre la representacion `G2_L2_plus_URDF_Jac` (CATD v2). Se aplico un `proprio_dropout` de 0,25 de forma identica en las condiciones `catd`, `raw` y `no_tactile` para garantizar paridad anti-colapso, y se completo la convergencia con un schedule de learning rate coseno. El checkpoint publicado ha sido limpiado de optimizador, scheduler y estados intermedios para ser 100 % compatible con inferencia via `cyclo_intelligence`.

## Capacidades

- Control robotico de manipulacion: genera comandos de accion para la mano derecha del robot SH5 en la tarea especifica de manejo de cinta.
- Fusion multimodal: integra imagen de camara (`cam_left_head`), estado propioceptivo (`observation.state`) y senal tactil (`observation.tactile.right`).
- Prediccion por chunks de acciones: propia de ACT, permite ejecutar secuencias de acciones coherentes temporalmente en lugar de pasos aislados.
- Robustez a condiciones OOD termicas: entrenado explicitamente para generalizar frente a deriva termica en el sensor tactil (de ahi el nombre CATD).
- Tolerancia a dropout propioceptivo: entrenado con `proprio_dropout=0.25`, lo que mejora la robustez ante perdida parcial de la senal de estado.
- Inferencia en produccion: compatible con el pipeline `cyclo_intelligence` sin necesidad de reentrenamiento ni conversion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues: es un modelo de politica especializado.

## Casos de uso

- Manipulacion robotica con cinta en linea de montaje: el modelo ejecuta la tarea `Task_001059_BGF_right_hand_tape` sobre el robot SH5, usando la senal tactil para ajustar la presion y el agarre durante la aplicacion de cinta.
- Investigacion en aprendizaje por imitacion tactil: sirve como checkpoint de referencia para comparar las condiciones `catd`, `raw` y `no_tactile` en estudios de ablacion sobre el uso del tacto en politicas ACT.
- Evaluacion de robustez frente a deriva termica: util para validar tecnicas de de-drifting en sensores tactiles bajo condiciones de temperatura variables, gracias a su split OOD documentado.
- Despliegue en entornos de laboratorio con `cyclo_intelligence`: al estar limpio de estados de entrenamiento, se puede cargar directamente en el pipeline de inferencia sin pasos adicionales.
- Base para fine-tuning en tareas de agarre con contacto: sus 51,7 M de parametros permiten reentrenar sobre nuevas tareas de manipulacion con requisitos de hardware modestos.
- Benchmark de referencia para futuras variantes CATD: el contrato verificado (`arch: act`, `type: tactile_act`, `tactile_expert_hidden_dim: 64`) facilita la comparacion reproducible con otros checkpoints de la misma familia.
- Prototipado de politicas tactiles en robotica de bajo coste: el tamano reducido del repositorio (0,2 GB) y el numero de parametros lo hacen apto para iteracion rapida en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de un split de test OOD (`chron 0..14`, 15 episodios) con 0,0 % de fuga, pero no reporta metricas de exito, error de seguimiento ni tasas de finalizacion de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en safetensors (fp32 implicaria ~207 MB, fp16 ~103 MB), el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se espera funcionamiento en RTX 3060, RTX 4090, A100 y H100, aunque no se han publicado mediciones especificas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer reciente (GTX 1650 en adelante), dado el reducido numero de parametros.
- Opciones de despliegue: pipeline `cyclo_intelligence` (soporte nativo declarado); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de robotica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongkkka/act_task1059_v3_catd_40k | 51,7 M | no aplica | Politica ACT tactil para SH5 | Apache 2.0 | Hugging Face |
| Otros checkpoints de la familia CATD (p. ej. condiciones `raw`, `no_tactile`) | no disponible | no aplica | misma tarea, sin tacto o sin de-drifting | no disponible | referenciados en la model card, sin URL |
| ACT original (Zhao et al.) | ~80 M (referencia) | no aplica | Politica de manipulacion generica | MIT (referencia) | Repositorio publico |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea `Task_001059_BGF_right_hand_tape` sobre el robot ROBOTIS AI Worker SH5 Rev1; no es reutilizable directamente en otras plataformas o tareas sin fine-tuning.
- Sin capacidades de lenguaje, razonamiento ni vision general: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Riesgo de sobreajuste al entorno de entrenamiento: aunque se documenta un split OOD, no se publican metricas de generalizacion, por lo que el rendimiento fuera de las condiciones de laboratorio es incierto.
- Dependencia del frontend tactil `G2_L2_plus_URDF_Jac`: el preprocesamiento debe replicarse exactamente para obtener resultados coherentes; desviaciones en el anclaje a cero pueden degradar el comportamiento.
- Dependencia de la senal tactil: aunque se entreno con `proprio_dropout`, la ausencia total del sensor `observation.tactile.right` en inferencia no esta documentada como soportada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; se recomienda validacion exhaustiva antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por terceros.
- Sin informacion sobre sesgos: al ser un modelo de robotica, los sesgos relevantes serian de distribucion de datos (episodios limitados, 68 de entrenamiento), no linguisticos.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/act_task1059_v3_catd_40k
- Frontend tactil CATD v2: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
