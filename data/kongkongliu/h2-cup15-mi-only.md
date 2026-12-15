# KongkongLiu/h2-cup15-mi-only

## Resumen

h2-cup15-mi-only es un fine-tuning de Cosmos3-Nano, un modelo de generacion de video orientado a robotica desarrollado por KongkongLiu y publicado en Hugging Face. El modelo emplea condicionamiento sincronizado de tipo Motion-image (MI) con los tokens de accion y la prediccion de accion desactivados, lo que lo convierte en una variante especializada en generacion de video condicionada por movimiento sin control explicito por acciones. El repositorio incluye dos checkpoints de inferencia (step-10000 y step-20000) del mismo entrenamiento, ambos en precision BF16.

El modelo se distribuye como pesos sharded en formato safetensors con el layout de claves `model.net.*` propio de Cosmos, e incluye la proyeccion `motion2llm` entrenada. El repositorio pesa 60,6 GB e incluye unicamente pesos e inferencia configurada; el VAE, los assets del tokenizer, los datos de entrenamiento y los estados de optimizador no estan incluidos. Es relevante ahora porque muestra un caso concreto de adaptacion de un modelo de generacion de video de proposito general (Cosmos3-Nano) a un dominio robotico especifico (H2 Cup a 15 Hz) mediante condicionamiento Motion-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Nano (transformer de generacion de video con condicionamiento Motion-image); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos exportados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (sharded, 806 tensores, layout `model.net.*`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Cosmos3-Nano con condicionamiento sincronizado Motion-image y con los tokens de accion y la prediccion de accion desactivados. La proyeccion `motion2llm` esta entrenada y forma parte de los pesos incluidos. El checkpoint original de evaluacion usaba checkpoints nativos DCP; la exportacion a safetensors convierte cada tensor de FP32 a BF16 y verifica los valores guardados frente a esa conversion.

Se publican dos checkpoints del mismo run de entrenamiento: step-10000 y step-20000, ambos procedentes de la rama "Regular network" (no EMA) en BF16. La configuracion refleja un setup de evaluacion de ocho rangos, y el cargador recomendado es `Cosmos3OmniModel.from_pretrained_dcp` del framework Cosmos con soporte Motion-image. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Los archivos exportados no han sido evaluados en un nuevo rollout, segun la model card.

## Capacidades

- Generacion de video condicionada por Motion-image (condicionamiento sincronizado de movimiento e imagen).
- Inferencia en modo MI-only: tokens de accion y prediccion de accion desactivados.
- Proyeccion `motion2llm` entrenada para mapear movimiento a representaciones LLM.
- Compatibilidad con el framework Cosmos y el cargador `Cosmos3OmniModel.from_pretrained_dcp`.
- Uso previsto en robotica (pipeline `robotics`), con aplicaciones de generacion de video en dominios de manipulacion o tareas fisicas.
- Soporte de tool calling, agentes, razonamiento multilingue o thinking mode: no disponible.

## Casos de uso

- Generacion de video robotico condicionado por movimiento: el modelo permite sintetizar secuencias de video a partir de condiciones Motion-image sincronizadas, util para aumentar datos de entrenamiento en tareas de manipulacion donde se conoce la trayectoria pero no la observacion visual.
- Simulacion y planificacion visual en robotica: integrado en el framework Cosmos, puede emplearse para previsualizar resultados de politicas antes de ejecutarlas en hardware real, reduciendo el coste de rollouts fisicos.
- Evaluacion de politicas de control en modo MI-only: al desactivar tokens y prediccion de accion, el modelo actua como generador de video condicionado, util para comparar trayectorias de movimiento sin que el modelo prediga acciones.
- Aumento de datos para entrenamiento de politicas: los videos generados a 15 Hz pueden servir como datos sinteticos para entrenar o ajustar modelos de control en el dominio H2 Cup.
- Investigacion en condicionamiento multimodal movimiento-imagen: la proyeccion `motion2llm` entrenada permite estudiar como se alinean representaciones de movimiento con representaciones de lenguaje en modelos de generacion de video.
- Benchmarking de fine-tunings de Cosmos3-Nano: los dos checkpoints (step-10000 y step-20000) permiten comparar el efecto del numero de pasos de entrenamiento en la calidad de generacion, siempre que se ejecute un rollout de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 60,6 GB en BF16 y la configuracion refleja un setup de ocho rangos, lo que sugiere despliegue multi-GPU.
- GPU recomendadas: no disponibles; por el tamano del repo y el setup de ocho rangos, se requiere un entorno multi-GPU de clase datacenter (A100, H100 o similar).
- Cabe en consumer GPU: no disponible; el peso del repositorio y la configuracion de ocho rangos hacen improbable la inferencia en una unica GPU de consumo.
- Opciones de despliegue: framework Cosmos con `Cosmos3OmniModel.from_pretrained_dcp`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: VAE Wan2.2 local (ruta configurada en `model.config.tokenizer.vae_path`) y tokenizer Qwen3-VL-8B-Instruct disponible; hay que aportar ajustes de paralelismo segun el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| h2-cup15-mi-only | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo publico) |
| Cosmos3-Nano (base) | no disponible | no disponible | no disponible | no disponible | framework Cosmos |
| Alternativas de generacion de video robotico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de usarlo en produccion.
- Los archivos exportados a safetensors no han sido evaluados en un nuevo rollout; el rendimiento real de estos checkpoints no esta verificado.
- El repositorio solo contiene pesos e inferencia configurada: faltan el VAE, los assets del tokenizer, los datos de entrenamiento, la rama EMA y los estados de optimizador y trainer.
- La configuracion refleja un setup de evaluacion de ocho rangos; es necesario ajustar el paralelismo al hardware propio.
- El modelo esta especializado en el dominio H2 Cup a 15 Hz y en modo MI-only; no se debe asumir capacidad general de generacion de video ni de prediccion de acciones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables a modelos generativos de video.
- Idiomas soportados y capacidades multilingues: no disponibles.
- El checkpoint step-10000 es anterior y podria ofrecer menor calidad que step-20000; no hay evaluacion comparativa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/KongkongLiu/h2-cup15-mi-only
- Resultado de busqueda web: https://www.facebook.com/groups/8432377282/posts/10160918615712283/ (no relacionado con el modelo; descartado)
