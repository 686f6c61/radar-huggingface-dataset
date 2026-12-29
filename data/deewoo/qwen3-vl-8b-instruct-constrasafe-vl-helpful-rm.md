# DeeWoo/Qwen3-VL-8B-Instruct-ConstraSafe-VL-Helpful-RM

## Resumen

Qwen3-VL-8B-Instruct-ConstraSafe-VL-Helpful-RM es un modelo de recompensa (reward model) multimodal publicado por DeeWoo como parte del proyecto ContraSafe-VL, orientado a la alineacion de seguridad de modelos vision-language. Se construye mediante un ajuste fino de parametros completos sobre Qwen/Qwen3-VL-8B-Instruct, anadiendo una cabeza lineal de clasificacion de secuencia (num_labels=1, regresion) que devuelve una puntuacion escalar de "helpful" para una tripleta imagen-pregunta-respuesta.

El modelo no genera texto: su funcion es evaluar respuestas candidatas a preguntas sobre imagenes y puntuar su calidad y utilidad, lo que lo convierte en una pieza de infraestructura para pipelines de RLHF, filtrado de datos de preferencia y evaluacion automatica en sistemas de vision-language. Es relevante ahora porque la alineacion de seguridad de VLM requiere modelos de recompensa especificos que comprendan tanto el contenido visual como el textual, y las alternativas publicas en esta categoria son escasas.

Con 8B parametros en bfloat16 y salida de contexto compatible con el backbone Qwen3-VL, el modelo se ejecuta en una sola GPU de gama alta y se integra con ms-swift y vLLM para puntuacion de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration + cabeza lineal de score (nn.Linear(4096, 1, bias=False)) |
| Parametros totales | 8B (sobre el backbone Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | bfloat16 en el checkpoint publicado; cuantizacion adicional no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (score.weight incluido en los shards) |
| Precision de entrenamiento | bfloat16 |
| Pooling | ultimo token valido tras la RMSNorm final |
| Datos de entrenamiento | ConstraSafe-VL_preference_pairs_30k_helpful_collected.jsonl |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal vision-language de 8B parametros, y se ajusta a parametros completos con ms-swift usando `rlhf_type=rm`, `task_type=seq_cls`, `num_labels=1` y `problem_type=regression`. La cabeza de recompensa es una capa lineal sin sesgo (`score.weight` de forma [1, 4096]) que proyecta el estado oculto del ultimo token valido, tras la RMSNorm final, a un unico escalar.

El entrenamiento utilizo un conjunto de 30k pares de preferencia etiquetados para el atributo "helpful" (ConstraSafe-VL_preference_pairs_30k_helpful_collected.jsonl). No se ha publicado informacion sobre composicion del dataset, numero de tokens de entrenamiento, hiperparametros de optimizacion ni si hubo fases adicionales de RL/DPO. El pipeline de scoring aplica el chat template de Qwen3-VL con `add_generation_prompt=False`, codifica imagenes con limites de `min_pixels=256*28*28` y `max_pixels=1280*28*28` y usa padding a la derecha.

## Capacidades

- Puntuacion de respuestas candidatas a preguntas sobre imagenes (salida escalar de recompensa).
- Evaluacion conjunta de contenido visual y textual mediante el backbone Qwen3-VL.
- Puntuacion por lotes (batch) de tripletas imagen-pregunta-respuesta.
- Integracion como reward model en pipelines de RLHF y filtrado de datos de preferencia.
- Evaluacion automatica de calidad en tareas de pregunta-respuesta visual.
- Soporte de inferencia de alto rendimiento via ms-swift y vLLM (`task_type="seq_cls"`, `num_labels=1`).
- Interfaz CLI para scoring sobre ficheros JSONL.
- Procesamiento multimodal con control de resolucion de imagen (min_pixels/max_pixels configurables).

No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y su alcance es puntuar respuestas.

## Casos de uso

- Filtrado de datos de preferencia para RLHF: usar las puntuaciones "helpful" para descartar respuestas de baja calidad en datasets de instrucciones multimodales antes de entrenar un modelo de politicas.
- Evaluacion automatica de asistentes con vision: puntuar respuestas de un VLM a preguntas sobre imagenes para medir calidad y utilidad en fases de evaluacion interna.
- Construccion de recompensas de seguridad combinadas: combinacion de este reward model "helpful" con el resto de modelos de ContraSafe-VL (por ejemplo, harmlessness) para anadir una senal de utilidad al pipeline de alineacion.
- Reranking de respuestas en produccion: puntuar N respuestas generadas por un VLM y seleccionar la de mayor puntuacion antes de responder al usuario.
- Validacion de datasets anotados por humanos: auditar pares de preferencia existentes detectando etiquetas incoherentes con la puntuacion del modelo.
- Investigacion en alineacion de VLM: benchmark de tecnicas de RL (PPO, GRPO, DPO) usando este modelo como fuente de recompensa para el atributo "helpful".
- Evaluacion de robustez en preguntas visuales: medir variaciones de puntuacion ante cambios en la respuesta para estudiar sensibilidad del recompensador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos (8B x 2 bytes), mas activaciones; con procesamiento de imagenes y batches, se recomienda al menos 20-24 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para scoring de alto throughput.
- Encaje en GPU de consumo: en bfloat16 completo, cabe ajustadamente en una RTX 4090 (24 GB) con batch pequeno; se necesita cuantizacion (no publicada) o offloading para mayor margen.
- Opciones de despliegue: ms-swift (`task_type="seq_cls"`, `num_labels=1`), vLLM para scoring de alto rendimiento, transformers>=4.57.6 con Accelerate (`device_map="auto"`), y la libreria `qwen3vl_reward_scorer` (script CLI incluido).
- Latencia y throughput estimados: no disponible; depende del numero y resolucion de imagenes (la model card fija max_pixels=1280*28*28, es decir, hasta 1.003.520 pixeles por imagen).
- Dependencias: torch, transformers>=4.57.6, qwen_vl_utils, safetensors, accelerate.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeeWoo/Qwen3-VL-8B-Instruct-ConstraSafe-VL-Helpful-RM | 8B | no disponible | Reward model multimodal (helpful) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | VLM generativo | Apache 2.0 | Hugging Face |
| Otros reward models de ContraSafe-VL | no disponible | no disponible | Reward models multimodales | Apache 2.0 (repositorio del proyecto) | GitHub del proyecto |
| Alternativas publicas de reward models VLM de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; el modelo base comparte backbone con Qwen3-VL-8B-Instruct, por lo que los requisitos de memoria son equivalentes.

## Limitaciones y advertencias

- Sesgos del dataset de entrenamiento (30k pares de preferencia) no documentados; puede heredar sesgos del backbone Qwen3-VL-8B-Instruct.
- Riesgo de alucinacion en la puntuacion: al ser un reward model, puede asignar puntuaciones altas a respuestas plausibles pero incorrectas; no sustituye a evaluacion humana en decisiones criticas.
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta validado.
- Adecuado unicamente para el atributo "helpful"; no evalua seguridad ni utilidad general fuera de su dominio de entrenamiento.
- Restricciones de imagen: fuera del rango min_pixels=256*28*28 a max_pixels=1280*28*28 el comportamiento no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no proporciona garantias sobre el contenido ni sobre la precision de las puntuaciones.
- Requiere transformers>=4.57.6; versiones anteriores no soportan Qwen3-VL.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validacion externa y comunidad reducida; la calidad del ajuste no ha sido contrastada publicamente.
- No se han publicado benchmarks ni estudios de calibracion de la escala de recompensa.

## Enlaces

- Hugging Face: https://huggingface.co/DeeWoo/Qwen3-VL-8B-Instruct-ConstraSafe-VL-Helpful-RM
- Repositorio del proyecto: https://github.com/pikepokenew/ContraSafe-VL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
