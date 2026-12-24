# 3dearner/Qwen3.5-9B-coding-solo350-local63-ckpt335-appendonly-w64-20260920

## Resumen

Qwen3.5-9B coding worker (solo350-local63, ckpt335) es un checkpoint intermedio de un modelo de 9.000 millones de parametros derivado de `Shangy/Qwen3.5-9B-OPD-Coding`, publicado por el usuario 3dearner. Se trata de un export de pesos de inferencia destinado a tareas de programacion dentro de un pipeline de evaluacion SWE-bench Verified, entrenado mediante un proceso de reinforcement learning denominado "Solo RL" y evaluado en modo "orch" junto al orquestador MiniMax-M2.7. Corresponde a la iteracion 335 (336 actualizaciones del optimizador) de la campana de evaluacion `eval150` con ventana append-only `w64`.

El modelo parte de la familia Qwen3.5-9B, un transformer multimodal con capacidad image-text-to-text, y se especializa en resolucion de problemas de software medidos con SWE-bench. Su relevancia es acotada: no se presenta como un modelo generalista, sino como un worker de codigo de 9B pensado para ser orquestado por un modelo mayor, con el razonamiento interno del worker desactivado durante la evaluacion.

La ficha documenta solo los datos disponibles en la model card y en los metadatos publicos, sin incorporar especificaciones de la familia Qwen3.5 que no se hayan publicado explicitamente para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia `qwen3_5`), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado; el nombre comercial sugiere 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los ficheros publicados son pesos de inferencia en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 17.9 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 de tipo transformer multimodal (pipeline `image-text-to-text`), inicializada desde `Shangy/Qwen3.5-9B-OPD-Coding`. La model card no detalla la configuracion interna de capas, cabezas de atencion ni dimensiones del modelo, ni tampoco el numero de tokens de entrenamiento o la composicion del dataset. Si se registra que el entrenamiento empleo reinforcement learning (tag `reinforcement-learning`, pipeline `reinforcement-learning`) bajo el esquema "Solo RL", con 336 actualizaciones del optimizador hasta el checkpoint ckpt335.

La innovacion tecnica documentada no reside en la arquitectura del modelo sino en el procedimiento de evaluacion: campana `eval150` sobre SWE-bench Verified con 64 episodios concurrentes, sandboxes de 10 GiB, evaluador append-only con control de regresiones y orquestador MiniMax-M2.7. Se proporciona una plantilla de chat especifica (`eval_chat_template.jinja`) distinta de la nativa (`chat_template.jinja`), y se indica que para reproducir los resultados hay que usar la plantilla de evaluacion y desactivar las etiquetas think. El export incluye `ORIGINAL_CHECKPOINT.json` con la procedencia y `MODEL_SHA256.json` con el hash de cada fichero. No se publica el estado del optimizador ni del RNG.

## Capacidades

- Generacion de codigo y resolucion de problemas de software orientados a SWE-bench Verified.
- Seguimiento de instrucciones en formato de worker dentro de un sistema orquestado (orquestador MiniMax-M2.7 + worker 9B).
- Integracion en pipelines de evaluacion reproducibles mediante plantilla de chat dedicada.
- Compatibilidad con transformers y con endpoints declarados (`endpoints_compatible`).
- Modalidad image-text-to-text por herencia de la familia Qwen3.5; no se documentan ejemplos de uso multimodal en este checkpoint.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible en la informacion publicada.

## Casos de uso

- Evaluacion historica de SWE-bench Verified: el modelo permite reproducir la campana `eval150` del 20 de septiembre de 2026 usando la plantilla de chat de evaluacion y desactivando las etiquetas think, comparando resultados con las baselines apareadas publicadas en el dataset asociado.
- Generacion asistida de parches en repositorios: el worker recibe tareas de correccion de issues y devuelve cambios, pensado para ser supervisado por un orquestador de mayor capacidad que valida y filtra el resultado.
- Investigacion sobre reinforcement learning para codigo: al tratarse de un checkpoint intermedio (336 actualizaciones), sirve para analizar la evolucion de la curva de aprendizaje del esquema Solo RL.
- Analisis de latencia y throughput en orquestacion multi-agente: el dataset de resultados publica tiempos de finalizacion T25/T50/T75/T90/T100, cuentas de tokens separadas por rol y contabilidad de cache de prefijo, lo que permite dimensionar infraestructura.
- Punto de partida para fine-tuning especifico de dominio: al ser un export de pesos de inferencia bajo Apache 2.0, puede servir como inicializacion para experimentos propios de ajuste en tareas de programacion.
- Validacion de plantillas de chat y reproducibilidad: la convivencia de `eval_chat_template.jinja` y `chat_template.jinja` permite auditar diferencias de formato que afectan al comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un dataset externo donde se detallan las puntuaciones de la campana, la latencia, las distribuciones de finalizacion y las baselines apareadas, pero no incluye cifras concretas en el espacio de la model card ni en los metadatos proporcionados. El autor advierte expresamente que una unica puntuacion no permite afirmar una mejora estable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 17.9 GB en safetensors, lo que orientativamente indica pesos en precision 16 bits para un modelo en torno a 9B; el autor no confirma el recuento de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. Dado el tamano del repo (17.9 GB), las tarjetas con 24 GB o mas permitirian cargar los pesos en fp16/bf16 sin cuantizacion adicional, pero no hay confirmacion del autor.
- Opciones de despliegue: transformers (funcion declarada `endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este export.
- Latencia y throughput: no disponibles como cifras en esta ficha; el dataset asociado incluye percentiles de finalizacion (T25/T50/T75/T90/T100) con 64 episodios concurrentes y sandboxes de 10 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SWE-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3dearner/Qwen3.5-9B-coding-solo350-local63-ckpt335 | no verificado (nombre comercial 9B) | no disponible | no publicado en la ficha | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Shangy/Qwen3.5-9B-OPD-Coding (modelo base) | no disponible | no disponible | no disponible | no disponible | referenciado como `base_model` |
| MiniMax-M2.7 | no disponible | no disponible | actua como orquestador en la campana | no disponible | citado en la model card |
| Otros modelos comparables de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio (336 actualizaciones del optimizador), no un modelo final; su comportamiento puede ser inestable fuera del escenario evaluado.
- El autor advierte explicitamente que una unica puntuacion no permite concluir que exista una mejora estable.
- Los resultados con 32 concurrentes y el harness original se etiquetan como contexto historico y no como baselines apareadas, por lo que no son directamente comparables con la campana de 64 concurrentes.
- Para reproducir la evaluacion es obligatorio usar `eval_chat_template.jinja` y desactivar las etiquetas think; usar la plantilla nativa o mantener el modo de razonamiento altera los resultados.
- No se publica informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion; para produccion debe asumirse un riesgo no evaluado.
- El autor no verifica el recuento de parametros y pide no inferir tamano de pesos ni VRAM a partir de el.
- El export no incluye estado de optimizador ni RNG, por lo que no sirve para reanudar el entrenamiento.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa de la comunidad.
- Restricciones de licencia: apache-2.0 en este export; deben verificarse las condiciones heredadas del modelo base para uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3dearner/Qwen3.5-9B-coding-solo350-local63-ckpt335-appendonly-w64-20260920
- Modelo base: https://huggingface.co/Shangy/Qwen3.5-9B-OPD-Coding
- Dataset de resultados de la campana eval150: https://huggingface.co/datasets/CharlieLLL/SWEbench-Verified-eval150-M2.7-new-checkpoints-appendonly-w64-20260920
- Revision del donante de export: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
- Revision del coordinador: `d494266a4affc0d2995ba1fa35c8481cbd84294b`
