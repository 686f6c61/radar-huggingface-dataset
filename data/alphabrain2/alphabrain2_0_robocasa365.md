# AlphaBrain2/AlphaBrain2_0_RoboCasa365

## Resumen

AlphaBrain2.0 (RoboCasa365) es un modelo de vision-lenguaje-accion (VLA) para robotica encarnada desarrollado por AI² Robotics XLab y publicado en Hugging Face bajo el identificador AlphaBrain2/AlphaBrain2_0_RoboCasa365. Se trata de la version oficial de pesos orientada al benchmark RoboCasa365 (v1.0.1, split=pretrain), un conjunto de 50 tareas de manipulacion domestica, y su proposito es traducir observaciones visuales y consignas de tarea en trayectorias de accion ejecutables por un robot.

El repositorio, de 10,2 GB, contiene un checkpoint exportado en el paso 80.000 en formato safetensors BF16 (1.000 tensores), junto con parametros de normalizacion de inferencia y metadatos de exportacion versionados (alphabrain-v2 / weights.bf16.v1). La relevancia actual es alta porque los modelos VLA se han convertido en la interfaz dominante entre instrucciones en lenguaje natural y control motor, y esta ficha documenta un checkpoint con protocolo de inferencia y resultados de evaluacion publicados sobre un benchmark reproducible.

El modelo utiliza tres camaras (left, right, wrist), un horizonte de accion de 50 pasos con 15 pasos de ejecucion y 10 pasos de denoising, un esquema compatible con generacion de acciones por difusion. La informacion publicada no incluye el numero de parametros, la arquitectura interna detallada ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (BF16, weights.bf16.v1, 1.000 tensores) |
| Libreria | alphabrain |
| Tamano del repositorio | 10,2 GB |
| Pipeline | robotics |
| Telegrama de exportacion | alphabrain-v2, paso 00080000 |
| Entradas | camaras left, right y wrist |
| Horizonte de accion / ejecucion / denoising | 50 / 15 / 10 |

## Arquitectura y entrenamiento

La model card identifica el modelo como un VLA (vision-lenguaje-accion) para embodied-ai, entrenado o evaluado sobre el split pretrain de RoboCasa365 v1.0.1. La inferencia declara un protocolo de tres vistas de camara (left, right, wrist), un horizonte de accion de 50 pasos y 10 pasos de denoising, lo que indica un decodificador de acciones iterativo del tipo difusion o flow matching. No se publica el backbone, el numero de parametros, la longitud de contexto del modulo de lenguaje, el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El repositorio incluye parametros de normalizacion de inferencia (data_engine_normalization, dataset robocasa_pretrain) y un fichero SHA256SUMS.txt para verificar la integridad de todos los artefactos. La ausencia de un informe tecnico en la informacion disponible impide detallar innovaciones como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales de tres camaras y de una especificacion de tarea.
- Manipulacion domestica en el espacio de tareas de RoboCasa365: tareas atomicas y compuestas sobre la suite de 50 tareas.
- Denoising iterativo de trayectorias con horizonte de 50 acciones y ejecucion en bloques de 15 pasos.
- Generalizacion a tareas compuestas no vistas: 47,96 % de exito en Composite-Unseen.
- No hay informacion disponible sobre tool calling, soporte de agentes multi-paso, capacidades multilingues, modo de razonamiento o entradas de audio.

## Casos de uso

- Evaluacion reproducible en RoboCasa365: cargar el checkpoint, aplicar las normalizaciones del directorio data_engine_normalization y ejecutar las 50 tareas con 30 ensayos por tarea para reproducir el 64,67 % publicado.
- Investigacion en generalizacion a tareas compuestas: utilizar el split Composite-Unseen como referencia para medir mejoras de arquitecturas VLA frente a la linea base del 47,96 %.
- Desarrollo de politicas de manipulacion en cocinas simuladas: con tres vistas de camara y horizonte de 50 acciones, el modelo sirve como politica base para tareas de agarre, colocacion y apertura de cajones o puertas.
- Ciclo de destilacion o ajuste fino: el checkpoint puede actuar como profesor para generar trayectorias etiquetadas en el entorno RoboCasa y entrenar politicas ligeras de menor coste.
- Integracion en pipelines de simulacion a escala: la libreria alphabrain y el formato safetensors permiten desplegar el modelo en lanzamientos masivos de simulacion para analisis de robustez.
- Analisis de fallos por categoria de tarea: la brecha entre Atomic-Seen (82,48 %) y Composite-Unseen (47,96 %) permite priorizar esfuerzos de datos y arquitectura en tareas compuestas.
- Verificacion de integridad de publicacion: los SHA256SUMS.txt permiten auditar los pesos antes de desplegarlos en entornos de investigacion compartidos.

## Benchmarks y rendimiento

Resultados publicados en RoboCasa365 v1.0.1, split=pretrain, 30 ensayos por tarea y media de 5 semillas:

| Conjunto | Tareas | Tasa de exito |
|---|---|---|
| Overall | 50 | 64,67 % |
| Atomic-Seen | 18 | 82,48 % |
| Composite-Seen | 16 | 61,33 % |
| Composite-Unseen | 16 | 47,96 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 10,2 GB en BF16, por lo que el peso de los tensores ronda esa cifra y se recomienda reservar margen adicional para activaciones de vision y denoising.
- GPU recomendadas: no disponibles; al no publicarse el reparto de parametros, no se puede confirmar encaje en tarjetas concretas como A100, H100 o RTX 4090.
- Encaje en GPU de consumo: no confirmado; con 10,2 GB de pesos BF16 es previsible que requiera cuantizacion o descarga a CPU si se dispone de menos de 16 GB de VRAM.
- Opciones de despliegue: libreria alphabrain y codigo de inferencia en el repositorio de GitHub indicado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el protocolo fija 10 pasos de denoising por inferencia y ejecucion en bloques de 15 pasos sobre un horizonte de 50.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos VLA de la misma categoria, por lo que no se puede establecer una tabla frente a alternativas como OpenVLA o pi0.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaBrain2.0 (RoboCasa365) | no disponible | no disponible | 64,67 % overall en RoboCasa365 v1.0.1 | other | Hugging Face, 10,2 GB, 0 descargas |
| Alternativas VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el entrenamiento declarado se restringe al dominio robocasa_pretrain, por lo que no hay garantias fuera de entornos domesticos simulados.
- Riesgo de alucinacion: no aplica de forma directa a la generacion de texto, pero si existe riesgo de acciones fisicamente invalidas o inconsistentes en tareas fuera de distribucion.
- Brecha de generalizacion: la tasa de exito cae de 82,48 % en Atomic-Seen a 47,96 % en Composite-Unseen, mas de 34 puntos, y no se detalla el rendimiento en entornos reales.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan publicados, lo que impide confirmar el tratamiento de consignas largas o en castellano.
- Licencia: catalogada como "other" sin texto de terminos en la informacion disponible; no se puede confirmar el uso comercial sin revisar los terminos del autor.
- Probe de integridad: el repositorio se creo el 23 de diciembre de 2026 y tiene 0 descargas, por lo que su uso en produccion requeriria una validacion independiente.
- Versionado: los pesos corresponden a un unico paso de exportacion (00080000) y a la version de metadatos alphabrain-v2; cambios de version pueden romper la carga.

## Enlaces

- [Hugging Face - AlphaBrain2/AlphaBrain2_0_RoboCasa365](https://huggingface.co/AlphaBrain2/AlphaBrain2_0_RoboCasa365)
- [Codigo de inferencia en GitHub](https://github.com/AlphaBrainGroup/AlphaBrain2_0_RoboCasa365)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
