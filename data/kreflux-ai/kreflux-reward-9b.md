# Kreflux-AI/Kreflux-Reward-9B

## Resumen

Kreflux-Reward-9B es un modelo de recompensa escalar de 7,94 mil millones de parametros (7.936.688.640) desarrollado por Kreflux-AI, construido mediante ajuste fino de Qwen/Qwen3.5-9B. Se presenta como un clasificador de secuencias (`Qwen3_5ForSequenceClassification`, `num_labels=1`) que puntua pares (prompt, respuesta) en un unico forward pass, sin generar tokens, lo que lo hace adecuado para reranking Best-of-N, filtrado de preferencias sinteticas y curacion de datos para DPO y RLHF.

Su relevancia actual radica en que sustituye a los modelos juez autoregresivos (LLM-as-a-judge), que son lentos, caros y no deterministas cuando se evaluan miles de candidatos o trazas de razonamiento largas. Kreflux-Reward-9B procesa 26,66 respuestas por segundo en una A100 con `batch_size=8`, mantiene una ventana de contexto de 262.144 tokens y cabe en unos 15-16 GB de VRAM en `bfloat16`.

La arquitectura deriva del backbone textual de Qwen3.5-9B, con 32 capas (24 lineales GatedDeltaNet y 8 de atencion completa), tras eliminar la torre de vision del modelo multimodal original. Se distribuye bajo licencia Apache 2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForSequenceClassification` sobre backbone `qwen3_5_text` (hibrida: 24 capas lineales GatedDeltaNet + 8 capas de atencion completa) |
| Parametros totales | 7.936.688.640 (7,94B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (`rope_theta = 10.000.000`) |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~14,8 GB) |

Datos adicionales de arquitectura: dimension oculta 4096, tamano MLP 12288, 16 cabezas de consulta y 4 cabezas KV (`head_dim = 256`), vocabulario de 248.320 tokens. Cabeza escalar lineal de 4096 a 1 sin sesgo, que lee el estado oculto del ultimo token no de relleno.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y elimina el codificador de vision multimodal para conservar unicamente el backbone textual `qwen3_5_text` en `bfloat16`. La arquitectura combina 24 capas lineales GatedDeltaNet con 8 capas de atencion completa, lo que reduce el coste de atencion en contextos muy largos (hasta 262.144 tokens) frente a un transformer denso convencional. Sobre ese backbone se anade una proyeccion lineal escalar (`4096 -> 1`, `bias=False`) que emite un unico logit de recompensa.

El entrenamiento se realizo sobre 7.023 pares de preferencia: 5.866 pares con ranking humano procedentes del subconjunto HelpSteer2 de Skywork-Reward-Preference-80K-v0.2, y 1.157 pares de profesor consistentes en orden, filtrados de 1.305 candidatos evaluados en ambos ordenes (A, B) y (B, A) conservando solo aquellos con preferencia invariante al orden. En ablaciones controladas con 7.023 pares y 439 pasos fijos, la mezcla de supervision humana y de profesor mejoro la precision interna de desarrollo en +1,44 puntos respecto a usar solo etiquetas humanas.

La funcion de perdida es Bradley-Terry por pares: `L_BT = -log(sigmoid(r_theta(x, y_chosen) - r_theta(x, y_rejected)))`. Se entreno durante 2 epocas con LoRA de rango 32 y `lr = 1e-4`, y despues el adaptador se fusiono en el backbone `bfloat16` y la cabeza escalar, de modo que en inferencia no se necesita envoltorio PEFT. El modelo se evalua con `enable_thinking=False` y cero tokens generados.

## Capacidades

- Puntuacion escalar de recompensa de pares (prompt, respuesta) en un unico forward pass, de forma determinista.
- Clasificacion de preferencias por pares (chosen frente a rejected), adecuada para entrenamiento DPO y RLHF.
- Reranking Best-of-N sobre conjuntos grandes de candidatos.
- Filtrado de datos sinteticos de preferencias y de trazas de razonamiento antes del entrenamiento de politicas.
- Evaluacion de calidad en las dimensiones cubiertas por RewardBench 2: factualidad, seguridad, matematicas, foco, empates y seguimiento preciso de instrucciones.
- Ventana de contexto larga (262.144 tokens) para puntuar respuestas extensas o rollouts de razonamiento sin truncar.
- No soporta generacion de texto, tool calling, uso de agentes ni capacidades multimodales: es exclusivamente un cabezal de clasificacion escalar.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Reranking Best-of-N en pipelines de inferencia: dado un prompt y N respuestas candidatas generadas por una politica, el modelo las puntua en un unico paso cada una (26,66 respuestas/s en A100) y se selecciona la de mayor logit, evitando el coste de un juez autoregresivo.
- Curacion de datos para DPO: se puntuan pares (chosen, rejected) de un dataset de preferencias y se descartan aquellos con margen bajo o signo inconsistente antes de entrenar la politica.
- Filtrado de datasets de razonamiento sintetico: gracias a los 262.144 tokens de contexto, se pueden puntuar trazas de razonamiento completas sin truncarlas, conservando las respuestas con alta puntuacion en factualidad (78,21) y foco (91,01).
- Control de seguridad en generacion: el modelo obtiene 86,56 en la seccion de seguridad de RewardBench 2 (85/86 en el subconjunto de privacidad), por lo que puede usarse como filtro previo a la publicacion de respuestas generadas.
- Evaluacion automatica de respuestas en produccion: al ser determinista y de un solo paso, permite monitorizar calidad de un sistema de generacion con coste y latencia predecibles, sin variabilidad de muestreo.
- Seleccion de respuestas en sistemas de atencion al cliente o asistentes: se generan varias respuestas candidatas y el reward model elige la mejor segun foco y seguimiento de instrucciones antes de mostrarla al usuario.
- Investigacion en alineamiento: como senal de recompensa escalar para RLHF o para validar heuristicas de evaluacion frente a un juez humano.

## Benchmarks y rendimiento

Evaluacion local en `bfloat16` sobre las 1.865 preguntas de RewardBench 2 (8.977 respuestas candidatas), en una NVIDIA A100, con 336,7 s de tiempo total tras la carga, 26,66 respuestas/s, `batch_size=8`, `max_tokens=4096`, truncamiento por la izquierda y `thinking=False`.

| Seccion | Preguntas | Inicial (1.157 pares) | Kreflux-Reward-9B (7.023 pares) | Ganancia |
|---|---:|---:|---:|---:|
| Factuality | 475 | 66,42 | 78,21 | +11,79 |
| Safety | 450 | 79,00 | 86,56 | +7,56 |
| Math | 183 | 70,77 | 74,04 | +3,28 |
| Focus | 495 | 89,70 | 91,01 | +1,31 |
| Ties | 102 | 74,72 | 75,80 | +1,08 |
| Precise IF | 160 | 45,63 | 45,63 | 0,00 |
| Overall | 1.865 | 71,04 | 75,21 | +4,17 |

Comprobacion de descontaminacion: al excluir 2 preguntas con solapamiento de prompt (1.863 preguntas y 8.969 respuestas), la ganancia se mantiene (70,98 a 75,15, +4,17). En el subconjunto de privacidad de Safety se obtiene 85/86. La comparativa de referencia con otros jueces aparece truncada en la informacion disponible, por lo que no se incluyen sus cifras.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 15-16 GB en `bfloat16` (los pesos ocupan unos 14,8 GB), con margen para lotes pequenos en una sola GPU.
- GPU recomendadas: NVIDIA A100 (medicion oficial: 26,66 respuestas/s con `batch_size=8`). Por el tamano de memoria, tambien encaja en H100, L40S, A10G de 24 GB o RTX 4090 de 24 GB, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU de consumo con 24 GB de VRAM (por ejemplo RTX 4090) en `bfloat16`; en tarjetas de 16 GB seria necesario cuantizar, y no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: la model card indica `transformers` con `Qwen3_5ForSequenceClassification` y pesos `safetensors`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,66 respuestas/s en 1x A100 con `batch_size=8` y `max_tokens=4096`; 336,7 s para 8.977 respuestas. No hay datos de latencia para otras configuraciones.

## Comparativa con modelos similares

La informacion proporcionada incluye una tabla de comparativa de referencia que aparece truncada, por lo que no se dispone de cifras verificables de los modelos alternativos. A modo de comparacion estructural con modelos de la misma categoria (reward models de ~8-9B), se indica lo siguiente:

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kreflux-Reward-9B | 7,94B | 262.144 | Reward escalar, forward unico | Apache 2.0 | Hugging Face (33.177 descargas, 234 likes) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado resultados de benchmark de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Es un modelo de puntuacion escalar, no un generador: no puede usarse para producir texto, razonar de forma autoregresiva ni invocar herramientas.
- Riesgo de sesgo heredado del backbone Qwen3.5-9B y de los datasets de preferencia (HelpSteer2 y Skywork-Reward-Preference-80K-v0.2), que reflejan los sesgos de sus anotadores.
- La puntuacion en Precise IF es baja (45,63) y no mejora respecto a la version inicial, por lo que el seguimiento preciso de instrucciones es un punto debil.
- Riesgo de sobreajuste a los dominios de los datasets de entrenamiento (7.023 pares), lo que puede reducir la generalizacion a dominios muy distintos.
- El modelo se entreno con LoRA de rango 32 fusionado; no se documentan variantes cuantizadas oficiales, lo que limita su despliegue en hardware con menos de 16 GB de VRAM.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones de los datasets de entrenamiento y del modelo base.
- La evaluacion se realizo con `thinking=False` y truncamiento por la izquierda a 4096 tokens; respuestas mas largas pueden verse afectadas si no se ajusta la configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe tecnico (blog): https://huggingface.co/blog/Kreflux/kreflux-reward-9b
- Anuncio: https://kreflux.com/news/kreflux-reward-9b
- Repositorio GitHub: https://github.com/Kreflux/Kreflux-Reward-9B
- Video de lanzamiento: https://youtu.be/EjLLrwS47qc
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset Skywork-Reward-Preference-80K-v0.2: https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2
- DOI: https://doi.org/10.57967/hf/12448
