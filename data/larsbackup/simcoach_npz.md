# larsbackup/SimCoach_npz

## Resumen

SimCoach_npz no es un modelo de lenguaje en el sentido habitual, sino un repositorio de datos crudos que recoge los artefactos experimentales del proyecto SimCoach, orientado al desarrollo de un planificador de movimiento de nivel de objeto para conduccion autonoma. El autor, identificado como larsbackup, publica exclusivamente los arrays `.npz` generados durante el proyecto, sin el codigo, los registros ni las tablas de resultados que permitirian reproducir el pipeline completo.

El interes del material reside en su metodologia: se empleo un modelo de lenguaje de frontera, ejecutado como agente headless de Claude Code, como "ingeniero de entrenamiento" encargado de disenar los datos de entrenamiento y la receta en CARLA. Posteriormente, el planificador resultante se ajusto con una cantidad reducida de datos reales de NAVSIM y se evaluo sobre registros reales reservados. El repositorio conserva tanto las representaciones tensoriales de escenas como las trayectorias predichas.

El repositorio ocupa 17,5 GB en Hugging Face (22,16 GB segun la model card, con 554 archivos) y se distribuye bajo licencia "other", heredando las restricciones de investigacion no comercial de NAVSIM, OpenScene y nuPlan. No se trata de pesos de un modelo entrenado ni de un checkpoint utilizable directamente, sino de un archivo de datos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos; no es un modelo neuronal publicable) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (restricciones de investigacion no comercial derivadas de NAVSIM, OpenScene, nuPlan y CARLA) |
| Formato de pesos | arrays `.npz` (NumPy); no hay safetensors, GGUF ni checkpoints |

## Arquitectura y entrenamiento

El repositorio no contiene una arquitectura de red publicada, sino los tensores de entrada y las salidas de un planificador de movimiento de nivel de objeto. Las escenas se representan mediante tensores: `agents` (N×32×12), `agents_mask` (N×32), `lanes` (N×64×10×2), `lanes_flags` (N×64×2), `lanes_mask` (N×64), `ego` (N×7) y `target` (N×8×3), acompanados de arrays de cadenas con el origen de la escena (`meta_log`/`meta_map` para NAVSIM, `meta_clip`/`meta_frame` para CARLA, `meta_scenario`/`meta_source` para conjuntos simulados). Las salidas del planificador son `token` (identificadores de escena NAVSIM) y `pred` (N×8×3, una trayectoria de 8 pasos por escena).

El proceso de entrenamiento descrito en la model card combina dos fases: un agente basado en un modelo de lenguaje de frontera disena datos y receta en CARLA, y despues el planificador se ajusta con una cantidad pequena de datos reales de NAVSIM y se evalua sobre registros reales reservados. El significado exacto de los 7 valores del ego, los 12 de cada agente y los 3 de cada paso de trayectoria esta definido en el codigo de SimCoach, que no se incluye en el repositorio. El archivo `ARRAYS.tsv` documenta clave, forma y tipo de dato de cada array, y `manifest.tsv` recoge tamano y sha256 de cada archivo.

## Capacidades

- Almacenar representaciones tensoriales de escenas de conduccion para planificacion de movimiento de nivel de objeto.
- Proporcionar trayectorias predichas de 8 pasos por escena (`pred.npz`) para evaluacion y comparacion.
- Incluir conjuntos de datos simulados en CARLA y Bench2Drive (`s5/TownXX.npz`) y tensores reales de NAVSIM (`navtrain` y `navtest`).
- Ofrecer predicciones de referencia sobre escenas de desarrollo y de evaluacion sellada: velocidad constante, conductor humano y planificador PDM en bucle cerrado.
- Servir como material de auditoria de un bucle agente-modelo de lenguaje aplicado al diseno de recetas de entrenamiento.
- No incluye capacidades de generacion de texto, vision, tool calling ni agentes desplegables: es un archivo de datos, no un modelo ejecutable.

## Casos de uso

- Reproduccion parcial de experimentos de planificacion: los tensores de escena y las predicciones permiten recalcular metricas si se dispone del codigo externo de SimCoach y de las definiciones de los arrays.
- Investigacion en planificacion de movimiento de nivel de objeto: los tensores `agents`, `lanes` y `ego` sirven para entrenar o evaluar planificadores propios sobre las mismas escenas de NAVSIM.
- Estudio de metodologias de auto-mejora con modelos de lenguaje: el repositorio documenta como un agente de Claude Code disena datos y recetas, util para analizar bucles de diseno automatizado.
- Comparacion de baselines: las predicciones de velocidad constante, humano y PDM en bucle cerrado sobre 12.146 escenas de `rsi_sealed` permiten contrastar nuevos planificadores contra referencias conocidas.
- Analisis de dominio simulado frente a real: la separacion entre tensores CARLA/Bench2Drive y NAVSIM facilita estudiar la brecha sim-a-real en planificacion.
- Docencia y divulgacion: los arrays y el manifiesto permiten ilustrar pipelines de datos de conduccion autonoma sin necesidad de ejecutar CARLA.
- Auditoria de integridad de datos: `manifest.tsv` con sha256 permite verificar la consistencia de copias y derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas de resultados del proyecto, pero indica explicitamente que no forman parte del repositorio, por lo que no se pueden presentar cifras de MMLU, HumanEval, GSM8K ni metricas de planificacion como PDMS o similar.

## Requisitos de hardware

- No aplica VRAM de inferencia: no hay pesos de modelo que cargar en GPU.
- Almacenamiento: 17,5 GB en el repositorio de Hugging Face; la model card indica 22,16 GB y 554 archivos, por lo que conviene reservar al menos 25-30 GB para la descarga y descompresion.
- Memoria RAM: los archivos `.npz` se cargan en memoria con NumPy; los chunks de NAVSIM y los conjuntos simulados pueden requerir varios GB de RAM por archivo, por lo que se recomienda un equipo con 32 GB o mas para procesar los directorios grandes (`rsi_archive` 9,20 GB, `rsi_posthoc` 7,25 GB).
- GPU: no necesaria para leer los arrays; solo seria necesaria si se reutilizan para entrenar un planificador propio.
- Despliegue: descarga via `huggingface_hub` o `git lfs`; lectura con NumPy. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Tamano | Contenido | Licencia |
|---|---|---|---|---|
| SimCoach_npz | Datos experimentales | 17,5 GB (22,16 GB en model card) | Tensores de escena y predicciones de planificador | other (no comercial) |
| NAVSIM / OpenScene | Dataset de conduccion | no disponible | Logs y escenas derivados de nuPlan | no comercial |
| Bench2Drive | Dataset CARLA | no disponible | Rutas y escenarios de evaluacion en CARLA | no disponible |

No se dispone de informacion sobre otros repositorios comparables de arrays de planificacion con metodologia de agente de lenguaje; la comparacion se limita a los datasets de origen.

## Limitaciones y advertencias

- El repositorio contiene solo arrays: sin codigo, sin registros y sin tablas de resultados, no es posible reproducir el pipeline ni interpretar los tensores sin el codigo original de SimCoach.
- El significado de los valores de `ego`, `agents` y `pred` no esta documentado en el repositorio; solo `ARRAYS.tsv` describe formas y tipos.
- No es un modelo entrenado ni un checkpoint: no se puede desplegar para inferencia.
- Licencia "other" con restricciones de investigacion no comercial heredadas de NAVSIM, OpenScene, nuPlan y CARLA; el uso comercial requiere revision legal y probablemente acuerdos adicionales.
- Los tensores de NAVSIM contienen datos derivados de nuPlan, con posibles restricciones de redistribucion.
- La fecha de creacion indicada (2026-12-01) es futura respecto a la redaccion habitual de fichas; conviene verificar la autenticidad y procedencia del repositorio.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no aplica al no ser un modelo generativo, pero los datos simulados en CARLA pueden introducir sesgos de dominio frente a los logs reales.
- El autor advierte que los arrays se leyeron una vez antes de publicar y que no contienen credenciales, pero no hay garantia de integridad mas alla de `manifest.tsv`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/SimCoach_npz
- NAVSIM: no disponible en la informacion proporcionada
- OpenScene: no disponible en la informacion proporcionada
- nuPlan: no disponible en la informacion proporcionada
- CARLA: no disponible en la informacion proporcionada
- Bench2Drive: no disponible en la informacion proporcionada
