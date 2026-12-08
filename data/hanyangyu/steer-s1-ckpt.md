# Hanyangyu/Steer-S1-ckpt

## Resumen

Steer-S1 es un modelo de accion mundial (world-action model, WAM) orientado a robotica de manipulacion, desarrollado por Hanyangyu. Se presenta como la implementacion oficial de "Steer-S1: Scaling World-Action Models via Steerability Pretraining", un trabajo que propone el preentrenamiento en "direccionalidad" (steerability) como palanca para escalar este tipo de modelos. El repositorio aloja tres checkpoints autocontenidos: uno preentrenado de arranque en caliente y dos ajustados finamente sobre los benchmarks RoboTwin 2.0 y RoboDojo.

El modelo se enmarca en la categoria de VLA (vision-language-action) y sigue una arquitectura de dos sistemas: un System 1 (S1) que genera acciones y un System 2 (S2) basado en un VLM externo que aporta razonamiento de alto nivel, con una variante combinada S2+S1. El checkpoint preentrenado se entreno sobre SteerData, un corpus de 6.5K horas y 700K episodios, y cada subcarpeta pesa aproximadamente 24.8 GB en formato safetensors.

Su relevancia actual radica en que aborda la escalabilidad de los modelos de accion mundial mediante preentrenamiento en direccionalidad, y en que publica checkpoints listos para post-entrenamiento en robots personalizados bajo licencia MIT. No obstante, la informacion publicada es escasa en cuanto a arquitectura detallada, numero de parametros y resultados cuantitativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (VLA) con esquema de dos sistemas S1 (politica) y S2 (VLM externo), variantes S1 y S2+S1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto general) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint_step_*.safetensors) junto con config.yaml, tokenizer/ y normalization_stats.npy |

## Arquitectura y entrenamiento

Steer-S1 se describe como un world-action model con preentrenamiento en direccionalidad (steerability pretraining), un enfoque para escalar este tipo de modelos. La arquitectura se organiza en dos sistemas: un System 1 que produce las acciones de manipulacion y un System 2 basado en un VLM que se conecta mediante API para aportar razonamiento de alto nivel; los checkpoints ajustados ofrecen variantes S1 y S2+S1. El repositorio incluye tokenizer y estadisticas de normalizacion en los modelos ajustados, lo que sugiere un pipeline de tokenizacion propio y normalizacion de observaciones/acciones.

El checkpoint preentrenado (Steer-S1-Pretrain) se entreno sobre SteerData, con 6.5K horas y 700K episodios, y sirve como arranque en caliente para post-entrenamiento. Los dos checkpoints ajustados cubren 50 tareas en RoboTwin 2.0 y el conjunto RoboDojo, este ultimo con historial de observaciones. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales (politica VLA).
- Control direccionable (steerable) de la politica, segun el enfoque de preentrenamiento en direccionalidad.
- Variante S2+S1 que integra un VLM externo (System 2) mediante API para razonamiento de alto nivel.
- Ejecucion de tareas multi-tarea: 50 tareas en RoboTwin 2.0.
- Uso de historial de observaciones en el checkpoint RoboDojo.
- Inferencia mediante servidor WebSocket y API de Python.
- Post-entrenamiento sobre benchmarks o robots personalizados.
- Capacidades multilingues: no disponible.
- Tool calling, agentes de texto o modo thinking: no disponible (no es un modelo de lenguaje general).

## Casos de uso

- Manipulacion robotica en simulacion con RoboTwin 2.0: usar el checkpoint ajustado para ejecutar las 50 tareas del benchmark y evaluar politicas direccionables antes de transferir a hardware real.
- Investigacion en robotica con RoboDojo: emplear la variante con historial de observaciones para tareas que requieren memoria a corto plazo del estado del entorno.
- Post-entrenamiento en robots personalizados: partir del checkpoint Steer-S1-Pretrain como arranque en caliente y ajustar con datos propios del robot, aprovechando las 6.5K horas y 700K episodios de SteerData.
- Integracion de razonamiento de alto nivel: conectar un VLM propio como System 2 mediante la API para descomponer instrucciones complejas y delegar la ejecucion en el System 1.
- Despliegue en infraestructura de investigacion: servir el modelo mediante el servidor WebSocket incluido para conectar un brazo robotico o un simulador en tiempo de ejecucion.
- Reproduccion de resultados: descargar los checkpoints publicados y reproducir los experimentos del paper en RoboTwin 2.0 y RoboDojo para comparar con otras politicas.
- Desarrollo de pipelines de evaluacion: usar la API de Python para automatizar barridos de tareas y medir tasas de exito por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint pesa aproximadamente 24.8 GB en safetensors, por lo que en precision completa se requiere al menos esa cantidad de memoria, mas el overhead de activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del checkpoint, se necesitaria una GPU de datacenter (A100, H100) o una consumer de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no confirmado; un checkpoint de ~24.8 GB no cabe en GPUs consumer de 16 GB o menos sin cuantizacion, y no se documentan tipos de cuantizacion.
- Opciones de despliegue: servidor WebSocket y API de Python del repositorio Steer-S1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion tecnica escasa: no se publican numero de parametros, contexto, cuantizaciones ni benchmarks, lo que dificulta evaluar el modelo antes de descargarlo.
- Modelo especializado en robotica: no es un modelo de lenguaje general y no debe usarse para generacion de texto, codigo o atencion al cliente.
- Dependencia de un VLM externo en la variante S2+S1: el rendimiento del System 2 depende del proveedor del VLM conectado por API.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre datos de manipulacion, puede heredar sesgos de las plataformas de simulacion y de los robots empleados.
- Riesgo de alucinacion: no evaluado; en politicas de accion el riesgo se traduce en acciones incorrectas o inseguras en hardware real.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las licencias de los datasets y del VLM externo utilizados.
- Tamano elevado: cada checkpoint ocupa ~24.8 GB, lo que complica el despliegue en entornos con recursos limitados.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Hanyangyu/Steer-S1-ckpt
- GitHub: https://github.com/hanyangyu1021/Steer-S1
- Pagina del proyecto: https://hanyangyu1021.github.io/Steer-S1
- Video de demostracion: https://youtu.be/6qsdo36M62k
- Mirror en ModelScope: https://www.modelscope.ai/models/hanyangyu1021/Steer-S1-ckpt
- Datasets de post-entrenamiento: https://www.modelscope.ai/datasets/hanyangyu1021/Steer-S1-data
- Licencia: https://github.com/hanyangyu1021/Steer-S1/blob/main/LICENSE
