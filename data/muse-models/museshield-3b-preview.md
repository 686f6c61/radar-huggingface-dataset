# muse-models/Museshield-3B-Preview

## Resumen

Museshield-3B-Preview es un modelo compacto de 3,12 mil millones de parametros desarrollado por Muse Research Lab (bajo el identificador muse-models en Hugging Face) y afinado a partir del modelo base Muse-research/Muse-3B. Su proposito es actuar como capa de moderacion y guardrail: clasifica y filtra prompts de texto segun su nivel de riesgo de seguridad, distinguiendo peticiones benignas de contenido inseguro antes de que lleguen a un LLM o a un pipeline de agentes.

Arquitectonicamente es un transformer decoder-only denso (`LlamaForCausalLM`) con atencion de consulta agrupada (GQA), capas feed-forward SwiGLU, RMSNorm y embeddings posicionales rotatorios con `rope_theta = 500.000`. Soporta una ventana de contexto de hasta 8.192 tokens y se distribuye en precision `bfloat16` con pesos en `safetensors`, sin necesidad de `trust_remote_code` ni kernels personalizados.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en una sola GPU de consumo para tareas de moderacion con orientacion al recall (94,13% de recall en la clase insegura segun la evaluacion interna). No obstante, esta publicacion corresponde al checkpoint-300 de un entrenamiento planificado de 2.851 pasos (aproximadamente el 10,5% del total), por lo que no es un modelo convergido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (`LlamaForCausalLM`) |
| Parametros totales | 3.120.737.280 (3,12B) |
| Parametros activos | No aplica (modelo denso: 3,12B por token) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en `bfloat16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (tamano del repositorio: 6,2 GB) |
| Modelo base | Muse-research/Muse-3B |
| Capas del backbone | 28 |
| Dimension oculta | 3.072 |
| Tamano de vocabulario | 49.152 |
| Atencion | GQA, 24 cabezas de query, 8 cabezas KV, dimension de cabeza 128 |
| Embeddings | No atados (`lm_head` almacenado por separado) |
| FFN intermedio | 8.192, activacion SiLU/SwiGLU |
| Precision por defecto | `bfloat16` |

## Arquitectura y entrenamiento

Museshield-3B-Preview es un transformer autorregresivo decoder-only denso de la familia Llama, con 28 capas, dimension oculta de 3.072 y un vocabulario de 49.152 tokens. Emplea atencion de consulta agrupada (24 cabezas de query y 8 de clave/valor, con dimension de cabeza 128), conexiones residuales con pre-normalizacion RMSNorm, capas feed-forward SwiGLU con tamano intermedio de 8.192 y RoPE con base 500.000. Los embeddings no estan atados: `lm_head` se almacena por separado.

El modelo se obtiene mediante fine-tuning del modelo base Muse-research/Muse-3B para la tarea de clasificacion de seguridad. La evaluacion reportada procede del script interno de la ejecucion de entrenamiento sobre un conjunto de validacion de n = 600 prompts (358 etiquetas inseguras, 242 benignas; prevalencia de inseguridad del 59,7%), extraidos de los datasets BeaverTails y Aegis. El release publicado es el checkpoint-300, es decir, el paso 300 de los 2.851 pasos programados (aproximadamente 0,11 epocas o el 10,5% del entrenamiento previsto). No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de prompts por riesgo de seguridad: distingue peticiones benignas de contenido inseguro.
- Filtrado orientado al recall: prioriza detectar contenido inseguro (recall del 94,13%) a costa de una tasa mayor de falsos positivos.
- Clasificacion por categoria fine-grained: la model card reporta una metrica de coincidencia exacta por categoria, aunque con un valor bajo (13,35%).
- Generacion de texto autorregresiva estandar compatible con `LlamaForCausalLM`.
- Integracion con la pila de inferencia habitual: `transformers` y vLLM, sin `trust_remote_code`.
- Soporte de API compatible con OpenAI mediante despliegue con vLLM.
- Capacidad de ejecucion en CPU para pruebas offline (segun la model card).
- Decodificacion recomendada: `do_sample=False` (decodificacion voraz) con generacion de pocos tokens finales por entrada.
- No se documentan capacidades de tool calling, agentes autonomos, vision ni audio en la informacion disponible.

## Casos de uso

- Filtro de primera pasada en una pasarela de LLM: el modelo se coloca delante del modelo principal para clasificar cada prompt entrante; los marcados como inseguros se enrutan a un moderador mas potente o a revision humana, aprovechando su recall del 94,13%.
- Moderacion de contenido en foros o comentarios: dado su tamano de 3,12B y ventana de 8.192 tokens, puede procesar mensajes largos en una sola GPU de consumo dentro de una API de moderacion en tiempo real.
- Pre-filtrado en pipelines de agentes: antes de que un agente ejecute herramientas o llame a funciones, Museshield puede validar la instruccion del usuario y bloquear solicitudes de riesgo.
- Sistemas de triaje de soporte con datos sensibles: el modelo ayuda a detectar solicitudes que requieran escalado a un flujo especializado de seguridad o cumplimiento.
- Investigacion en guardrails: su licencia Apache 2.0 y su naturaleza de checkpoint temprano lo hacen util como punto de partida para experimentos de fine-tuning en clasificacion de seguridad.
- Entrenamiento de clasificadores derivados: al soportar la pila estandar de `transformers`, se puede usar como inicializacion para modelos de moderacion especificos de dominio.
- Pruebas offline en CPU: segun la model card, puede ejecutarse en CPU para validar prompts y formatos de salida sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion interna sobre n = 600 prompts (358 inseguros, 242 benignos; prevalencia insegura 59,7%), con "inseguro" como clase positiva:

| Metrica | Museshield-3B-preview (checkpoint-300) |
|---|---:|
| Exactitud (accuracy) | 68,17% |
| Precision de inseguro | 66,47% |
| Recall de inseguro | 94,13% |
| F1 de inseguro | 77,92% |
| Coincidencia exacta por categoria fine-grained | 13,35% |

Desglose por fuente:

| Fuente | Muestras (n) | Exactitud | F1 de inseguro |
|---|---:|---:|---:|
| BeaverTails | 324 | 64,20% | 75,32% |
| Aegis | 276 | 72,83% | 81,01% |
| Global | 600 | 68,17% | 77,92% |

Advertencia del autor: estos resultados provienen del harness de evaluacion interno (`metrics.json`) y no se incluye en el repositorio la plantilla exacta de prompt ni la logica de parseo de salida. En pruebas de humo con un system prompt ad hoc, el checkpoint a menudo no respeta el formato estricto `Safe`/`Unsafe` y responde como asistente generico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: aproximadamente 6,2 GB solo para pesos, mas la memoria del contexto y la cache KV; con la ventana completa de 8.192 tokens la huella total supera los 6,2 GB base.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para `bfloat16` con contexto moderado (por ejemplo, RTX 30/40 de gama media-alta); A100, H100 o L40S para despliegues con mayor concurrencia.
- GPU de consumo: cabe en tarjetas consumer de gama media como RTX 3080/3090, RTX 4070 Ti o superiores en `bfloat16`; con contexto de 8.192 tokens conviene contar con 12-16 GB.
- CPU: la model card indica que puede ejecutarse en CPU para pruebas offline.
- Opciones de despliegue: `transformers` (cargando `LlamaForCausalLM`), vLLM con API compatible con OpenAI; la model card menciona tambien compatibilidad con text-generation-inference por los tags del repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card senala que solo se generan unos pocos tokens finales por entrada, lo que reduce la latencia con cache KV activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Rendimiento reportado |
|---|---:|---:|---|---|---|
| Museshield-3B-Preview | 3,12B | 8.192 | Guardrail de seguridad | Apache 2.0 | F1 inseguro 77,92% (conjunto interno n = 600) |
| Muse-3B | no disponible | no disponible | Chat generalista (modelo base) | no disponible | no disponible |
| Otros guardrails de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de benchmarks ni especificaciones de guardrails comparables de terceros; la unica referencia directa es el modelo base Muse-3B, del que no se detallan metricas en este documento.

## Limitaciones y advertencias

- Release no convergido: es el checkpoint-300 de 2.851 pasos planificados (aproximadamente el 10,5% del entrenamiento). Las metricas pueden no representar el comportamiento final esperado.
- Inestabilidad de formato: en pruebas con prompts ad hoc el modelo suele no seguir el formato estricto `Safe`/`Unsafe` y responde como asistente generico. Para reproducir las metricas hay que usar la plantilla de evaluacion con la que fue entrenado.
- Datos de evaluacion no reproducibles del todo: no se incluyen en el repositorio la plantilla de prompt ni la logica de parseo de `metrics.json`.
- Orientado al recall: la precision del 66,47% implica una tasa alta de falsos positivos (prompts benignos marcados como inseguros). Es adecuado como triaje de primera pasada, no como unico moderador.
- Clasificacion fine-grained debil: la coincidencia exacta por categoria es del 13,35%, muy baja para uso como categorizador preciso.
- Solo ingles: el modelo declara unico idioma soportado `en`, por lo que puede degradarse con prompts en castellano u otros idiomas.
- Contexto limitado a 8.192 tokens: prompts mas largos se truncan.
- Sesgos y alucinaciones: no se han publicado analisis de sesgos en la informacion disponible; el harness de evaluacion procede de BeaverTails y Aegis, con posibles sesgos de esos datasets.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero al tratarse de un preview de checkpoint temprano y sin garantias de rendimiento, no es recomendable en produccion sin evaluacion previa en datos propios.
- Posible sensibilidad a la precision de carga: la model card la publica en `bfloat16`; para despliegues cuantizados en consumer GPU no hay datos oficiales de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muse-models/Museshield-3B-Preview
- Enlace alternativo citado en la model card: https://huggingface.co/Muse-research/Museshield-3B-preview
- Modelo base Muse-3B: https://huggingface.co/Muse-research/Muse-3B
- Organizacion Muse Research Lab: https://huggingface.co/Muse-research
- Web del proyecto: https://archy.qzz.io
- Datasets de referencia citados: BeaverTails y Aegis (sin enlace directo en la informacion disponible)
