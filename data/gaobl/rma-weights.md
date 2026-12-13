# Gaobl/RMA-weights

## Resumen

RMA-weights es un repositorio de checkpoints que acompaña al trabajo "Relation-Mediated Attention for Cross-Modal Information Transfer", publicado por el autor Gaobl. No se trata de un modelo único, sino de una coleccion de pesos entrenados con la tecnica Relation-Mediated Attention (RMA) junto con sus respectivos modelos base nativos, empleados como control en comparaciones pareadas. Los checkpoints cubren cinco proyectos distintos: FastWAM, FlowWAM, ME-Dex, MMAudio y Pose2Motion, ademas de un codificador tactil compartido para ME-Dex.

La relevancia del repositorio es acotada y muy especifica: sirve para reproducir los experimentos del paper asociado, no como modelo de proposito general. Los pesos son checkpoints personalizados que requieren la implementacion suplementaria correspondiente, que el autor indica que se publicara por separado en GitHub. No son modelos Transformers genericos y no pueden cargarse con librerias estandar como `transformers` sin el codigo propietario.

El tamano del repositorio es de 1,3 GB segun los metadatos de Hugging Face, aunque la model card indica una descarga total de aproximadamente 81,56 GB si se incluyen todos los checkpoints. La discrepancia probablemente se debe a que el tamano reportado por Hugging Face refleja solo una parte de los archivos o el estado de la subida en el momento de la consulta. Los idiomas declarados son ingles y chino, y el pipeline asignado es robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Relation-Mediated Attention (RMA) sobre modelos base heterogeneos (FastWAM, FlowWAM, ME-Dex, MMAudio, Pose2Motion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision original, sin conversiones publicadas) |
| Idiomas soportados | en, zh |
| Licencia | no disponible (el autor remite a las licencias de los proyectos upstream) |
| Formato de pesos | `.pt` (PyTorch), `.safetensors` (FlowWAM), `.pth` (MMAudio) |

## Arquitectura y entrenamiento

RMA (Relation-Mediated Attention) es una variante de atencion disenada para transferir informacion entre modalidades a traves de relaciones mediadas. En lugar de la atencion conjunta nativa, el mecanismo introduce rutas de relacion especificas segun el proyecto: en FastWAM se emplea Cross-frame EarlyQ en modo reverse; en FlowWAM las relaciones RGB se comparten entre las consultas de flujo y accion con EarlyQ/reverse; en ME-Dex se usa un puente de relacion visual-a-tactil con LateQ/forward; en MMAudio se aplica un checkpoint EMA con 300K actualizaciones y sigma 0,05; y en Pose2Motion se utiliza Endpoint Delta-RoPE con offsets de 1 a 5 y longitud de hasta 64.

Cada proyecto se entrena con su propio regimen y dataset: FastWAM sobre LIBERO, FlowWAM sobre RoboTwin, ME-Dex sobre RoboTwin 2.0, MMAudio sobre VGGSound y Pose2Motion sobre nuScenes CAN. Los resultados reportados en la model card estan transcritos del paper y de los registros de release, no de evaluaciones nuevas realizadas durante la subida. El repositorio no incluye todos los checkpoints de ablacion ni los checkpoints de FastWAM sobre RoboTwin. No se dispone de informacion sobre numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Prediccion de movimiento y trayectorias (Pose2Motion, con RMSE lineal reportado de 1,874526 m/s frente a 1,953785 m/s del baseline en una semilla pareada).
- Generacion de video-audio y sincronizacion audiovisual (MMAudio, con metrica DeSync de 0,6230 frente a 0,6306 del baseline).
- Manipulacion robotica y control visomotor (FastWAM sobre LIBERO, con 1.981/2.000 frente a 1.967/2.000 del baseline).
- Manipulacion bimanual y tareas de destreza (ME-Dex sobre RoboTwin 2.0, con 88,14/57,50 frente a 87,88/56,82 en Clean/Random).
- Generacion de flujo y accion en entornos simulados (FlowWAM sobre RoboTwin, con 85,80/84,90 frente a 81,20/85,40 en Clean/Random).
- Percepcion tactil mediante el codificador compartido `tactile_ae.pt`.
- Soporte bilingue declarado (ingles y chino).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM de proposito general.

## Casos de uso

- Reproduccion de experimentos del paper: cargar los checkpoints RMA y baseline con la implementacion suplementaria para verificar las cifras reportadas en LIBERO, RoboTwin, VGGSound y nuScenes CAN. Es el uso principal y practicamente el unico previsto por el autor.
- Investigacion en mecanismos de atencion: comparar directamente la atencion conjunta nativa con las variantes RMA (EarlyQ, LateQ, reverse, forward, Delta-RoPE) manteniendo el resto de la configuracion constante, lo que permite aislar el efecto del mecanismo.
- Desarrollo de sistemas de manipulacion robotica: integrar los pesos de FastWAM o ME-Dex en pipelines de control visomotor dentro de simuladores como LIBERO o RoboTwin 2.0, siempre que se disponga del codigo y de las estadisticas de normalizacion correspondientes.
- Generacion audiovisual sincronizada: emplear el checkpoint de MMAudio con la receta de evaluacion publicada (25 pasos Euler, guidance 4,5) para tareas de Foley o sonorizacion de video, aportando el VAE, vocoder y features de entrada por separado.
- Prediccion de trayectorias en conduccion autonoma: usar Pose2Motion con los metadatos de nuScenes y los registros de bus CAN para estimar movimiento a partir de senales de control, util en prototipos de planificacion.
- Investigacion en percepcion tactil: reutilizar `tactile_ae.pt` como codificador compartido en experimentos de destreza robotica que combinen vision y tacto.
- Docencia y divulgacion: ilustrar tecnicas de atencion cross-modal con checkpoints reales y comparaciones pareadas ya preparadas.

## Benchmarks y rendimiento

| Proyecto | Tarea / benchmark | RMA | Baseline nativo | Metrica |
|---|---|---|---|---|
| FastWAM | LIBERO | 1.981/2.000 (99,05 %) | 1.967/2.000 (98,35 %) | Tasa de exito |
| FlowWAM | RoboTwin Clean / Random | 85,80 / 84,90 % | 81,20 / 85,40 % | Tasa de exito |
| ME-Dex | RoboTwin 2.0 Clean / Random | 88,14 / 57,50 % | 87,88 / 56,82 % | Tasa de exito |
| MMAudio | VGGSound | 0,6230 | 0,6306 | DeSync (menor es mejor) |
| Pose2Motion | nuScenes CAN | 1,874526 m/s | 1,953785 m/s | RMSE lineal |

Los datos estan transcritos del paper y de los registros de release, no de evaluaciones nuevas. El release de Pose2Motion contiene una unica semilla pareada (seed 20260820, step 6.000), por lo que las medias de cuatro semillas del paper no deben atribuirse a este par. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los checkpoints de mayor tamano (FlowWAM RMA, 15,14 GB; ME-Dex RMA, 13,95 GB; FastWAM RMA, 13,17 GB) requieren probablemente GPUs con al menos 24-40 GB de VRAM en precision original, aunque esta estimacion no esta confirmada por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de checkpoint, cabe esperar A100, H100 o GPUs de gama alta con suficiente memoria; los checkpoints pequenos (MMAudio, Pose2Motion) podrian ejecutarse en GPUs consumer.
- Cabe en GPU consumer: el checkpoint de Pose2Motion (3,14 MB) y el de MMAudio (630 MB) probablemente si; los de FastWAM, FlowWAM y ME-Dex, no en configuracion por defecto.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El autor indica que se requiere la implementacion suplementaria en GitHub y las dependencias upstream (Wan, VAE, vocoder, simuladores) por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMA-weights (este repo) | no disponible | no disponible | Multiples (robotica, audio, movimiento) | no disponible | Hugging Face, requiere codigo externo |
| FastWAM nativo | no disponible | no disponible | Manipulacion robotica | no disponible | Incluido como baseline en este repo |
| ME-Dex nativo | no disponible | no disponible | Destreza bimanual | no disponible | Incluido como baseline en este repo |
| MMAudio nativo | no disponible | no disponible | Video-audio | no disponible | Incluido como baseline en este repo |

La comparativa mas directa que ofrece el propio repositorio es la de cada checkpoint RMA frente a su baseline nativo, que se refleja en la tabla de benchmarks. No se dispone de informacion sobre otros modelos comparables externos.

## Limitaciones y advertencias

- No es un modelo de proposito general: son checkpoints personalizados que requieren la implementacion suplementaria, aun no publicada en el momento de la ficha.
- Licencia no disponible: el autor remite a las licencias de los proyectos upstream (FastWAM, FlowWAM, ME-Dex, MMAudio, Wan y dependencias). El uso comercial queda condicionado a dichas licencias, que no se detallan.
- El repositorio no incluye datasets, assets de terceros, entornos de simulacion, videos o audio de demostracion ni codigo fuente.
- No se incluyen todos los checkpoints de ablacion ni los de FastWAM sobre RoboTwin, lo que limita la reproducibilidad completa del paper.
- El release de Pose2Motion contiene una unica semilla pareada; no debe generalizarse a las medias de cuatro semillas del paper.
- Los resultados estan transcritos, no re-evaluados: la inferencia no se volvio a ejecutar durante el empaquetado.
- Los checkpoints PyTorch no se convirtieron a safetensors, lo que puede complicar la inspeccion y el despliegue con herramientas modernas.
- Idiomas declarados limitados a ingles y chino; no se documenta cobertura multilingue adicional.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero aplicable en la medida en que los modelos base los presenten.
- Dependencia fuerte de assets externos (Wan, VAE, vocoder, estadisticas de normalizacion, metadatos de nuScenes) que deben obtenerse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gaobl/RMA-weights
- Manifiesto de archivos: https://huggingface.co/Gaobl/RMA-weights/blob/main/weights_manifest.json
- Checksums SHA-256: https://huggingface.co/Gaobl/RMA-weights/blob/main/SHA256SUMS
- Nota de pesos en chino: https://huggingface.co/Gaobl/RMA-weights/blob/main/WEIGHTS_zh.md
- Codigo fuente: pendiente de publicacion en GitHub segun el autor (URL no disponible)
- Paper: "Relation-Mediated Attention for Cross-Modal Information Transfer" (referenciado en la model card; URL no disponible)
