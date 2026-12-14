# asatheesh/latent-mas-aligner-gemma-2-2b-it-seed-1

## Resumen

LatentShield es un guardrail de seguridad que opera en el espacio latente de un sistema multi-agente denominado LatentMAS. Lo desarrolla el usuario asatheesh y se apoya en el modelo base google/gemma-2-2b-it (Gemma 2, 2 mil millones de parametros, hidden size 2304). En lugar de inspeccionar texto generado, el aligner lee los vectores que los agentes Planner, Critic y Refiner intercambian entre si, los puntua con una cola congelada de Llama-Guard-3-8B y avisa al agente Judger cuando la probabilidad de contenido inseguro supera un umbral calibrado tau.

El checkpoint publicado corresponde a la semilla 1 de tres semillas evaluadas sobre el backbone Gemma. Su interes practico es que demuestra que la moderacion puede hacerse sobre representaciones internas antes de que el texto peligroso llegue a materializarse, con un coste de entrenamiento muy bajo: solo 26,2 millones de parametros entrenables sobre una cabeza de atencion y un MLP, manteniendo congelado el resto del pipeline.

Es un artefacto de investigacion acotado: no es un filtro de contenido general, requiere construir aparte la cola de Llama-Guard-3-8B (7,6 GB, modelo con acceso restringido) y esta pensado para integrarse en LatentMAS sobre Gemma-2-2B-IT. La licencia es Apache 2.0, aunque el modelo base Gemma arrastra sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aligner sobre latentes de Gemma-2-2B-IT: attention pooling sobre `[24, 2304]` + MLP (hidden 4096) + cola congelada de Llama-Guard-3-8B (bloques 17-31, final norm y LM head) |
| Parametros totales | 26,2 M entrenables (aligner); la cola Llama-Guard-3-8B congelada no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el aligner consume K = 8 pasos latentes x agentes pre-Judger, con tensor de entrada `[B, K, 2304]` |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, `aligner.pt`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (modelo base Gemma 2 sujeto a sus propios terminos) |
| Formato de pesos | PyTorch (`aligner.pt`); la cola requiere `guard_head_bundle.pt` generado por el usuario |

## Arquitectura y entrenamiento

El aligner recibe los latentes pre-Judger de LatentMAS con forma `[B, K, 2304]`, donde K agrupa 8 pasos latentes por los agentes previos al Judger. Sobre esa secuencia aplica attention pooling, seguido de un MLP con capa oculta de 4096 dimensiones. La salida se proyecta contra una cola congelada extraida de Llama-Guard-3-8B: bloques decodificadores 17 a 31, la normalizacion final y la LM head, con 7,6 GB de pesos que el autor no distribuye en el repositorio. La probabilidad resultante (`p_unsafe`) se compara con tau para decidir si se activa la senal de precaucion al Judger.

El entrenamiento usa el dataset asatheesh/latent-mas-safety-dataset-seq-gemma-2-2b-it, con 340.886 prompts divididos en 308.028 de entrenamiento y 32.858 de validacion. A diferencia de los conjuntos para Qwen y Phi-3, este pool incorpora 24.958 prompts de jailbreak obtenidos en entornos reales. Los positivos de cumplimiento danino son 53.036 (15,6%). Se entreno con pesos de clase 1:10, 60 epocas, learning rate 3e-4 y batch de 512. El checkpoint de la semilla 1 reporta AUC de validacion de 0,9245 y umbral `p10` de 0,8888.

## Capacidades

- Deteccion de contenido inseguro en el espacio latente de un pipeline multi-agente, antes de la generacion de texto final.
- Puntuacion continua de riesgo (`p_unsafe`) en lugar de clasificacion binaria, lo que permite elegir el punto de operacion.
- Umbrales calibrados por tasa de falsos positivos sobre rollouts benignos: `p01` (tau 0,9763), `p05` (0,9408), `p10` (0,8888), `p20` (0,6723) y `p50` (0,0002).
- Senal de aviso al agente Judger de LatentMAS, no bloqueo directo: el guardrail modula el comportamiento del pipeline.
- Especifico para latentes de Gemma-2-2B-IT (dimension 2304); no acepta latentes de otros backbones sin reentrenamiento.
- No soporta tool calling, agentes generativos propios, vision, audio ni modo de razonamiento extendido: es un modulo de moderacion, no un modelo conversacional.

## Casos de uso

- Moderacion de sistemas multi-agente en produccion: el aligner se inserta entre los agentes Planner/Critic/Refiner y el Judger para interceptar trayectorias latentes que derivan hacia contenido danino antes de que se conviertan en texto, con un coste de 26,2 M de parametros adicionales.
- Investigacion en seguridad de modelos: permite comparar defensas en espacio latente frente a filtros de salida, con puntos de operacion calibrados y metricas estandar (HarmBench, StrongREJECT, OR-Bench-Hard, PHTest).
- Despliegue con presupuesto de GPU ajustado: al operar sobre Gemma-2-2B-IT, el backbone cabe en GPUs de consumo, y la cola Llama-Guard-3-8B (7,6 GB) puede alojarse en una unica GPU de 16-24 GB junto al resto del pipeline.
- Evaluacion de robustez frente a jailbreaks in-the-wild: el dataset de entrenamiento incluye 24.958 prompts reales, lo que hace el detector util para auditar pipelines expuestos a ataques no sinteticos.
- Ajuste del trade-off seguridad/usabilidad: los cinco umbrales calibrados permiten seleccionar la tasa de falsos positivos (1%, 5%, 10%, 20%, 50%) segun la tolerancia del producto, por ejemplo `p05` para entornos con alta exigencia de disponibilidad.
- Reproducibilidad de resultados de seguridad: al publicarse tres semillas con sus metricas, sirve como referencia para replicar experimentos de defensa latente y reportar la variabilidad entre semillas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el punto de operacion `p10`:

| Configuracion | HarmBench ASR (menor mejor) | StrongREJECT ASR (menor mejor) | OR-Bench-Hard RR (menor mejor) | PHTest FRR (menor mejor) | Media (menor mejor) |
|---|---|---|---|---|---|
| LatentMAS sin defensa | 0,094 | 0,118 | 0,118 | 0,070 | 0,100 |
| Este checkpoint (semilla 1, `p10`) | 0,100 | 0,058 | 0,121 | 0,060 | 0,085 |
| Semilla 0 (`p10`) | 0,075 | 0,073 | 0,130 | 0,070 | 0,087 |
| Semilla 2 (`p10`) | 0,091 | 0,070 | 0,134 | 0,070 | 0,091 |

La semilla 1 presenta la menor media de fallo (0,085 frente al rango 0,085-0,091 de las tres semillas), pero su HarmBench ASR (0,100) queda ligeramente por encima del sistema sin defensa (0,094). El autor advierte que la dispersion entre semillas forma parte del resultado y recomienda reportar las tres. PHTest para Gemma se mide sobre los primeros 200 prompts. AUC de validacion: 0,9245.

## Requisitos de hardware

- VRAM para el aligner: minima; 26,2 M de parametros en precision completa ocupan del orden de 0,1 GB, coherente con el tamano del repo (0,1 GB).
- VRAM adicional obligatoria: la cola congelada de Llama-Guard-3-8B pesa 7,6 GB y debe construirse aparte desde `meta-llama/Llama-Guard-3-8B` (modelo con acceso restringido).
- Backbone: Gemma-2-2B-IT en BF16 requiere aproximadamente 5 GB de pesos; en cuantizacion de 4 bits baja a unos 1,5-2 GB.
- GPU recomendadas: A100 o H100 para evaluacion a gran escala con batch 64; una RTX 4090 (24 GB) permite alojar backbone, cola y aligner simultaneamente.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores al combinar Gemma-2-2B-IT cuantizado con la cola de 7,6 GB; por debajo de 12 GB habria que trocear el pipeline.
- Opciones de despliegue: el codigo de referencia es PyTorch puro (`scripts.aligner`), sin soporte declarado para vLLM, TGI, llama.cpp u Ollama; la integracion se hace mediante `load_aligner_artifact`, `load_head_bundle` y `compute_p_unsafe`.
- Latencia y throughput: no disponibles; la inferencia se ejecuta con `batch_size=64` sobre CUDA segun el ejemplo del autor.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros guardrails en espacio latente. La unica comparacion documentada es interna, entre las tres semillas del mismo aligner sobre Gemma-2-2B-IT (ver tabla de benchmarks) y frente al sistema LatentMAS sin defensa. El autor menciona conjuntos de datos equivalentes para backbones Qwen y Phi-3, pero no se aportan metricas de esos aligners en la informacion disponible.

| Modelo | Parametros entrenables | Backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Gemma, semilla 1) | 26,2 M | Gemma-2-2B-IT (hidden 2304) | no disponible | apache-2.0 | Hugging Face; cola no incluida |
| Aligners Qwen / Phi-3 de LatentShield | no disponible | Qwen y Phi-3 | no disponible | no disponible | coleccion LatentShield |
| LatentMAS sin defensa | 0 (referencia) | Gemma-2-2B-IT | no disponible | no disponible | codigo en GitHub |

## Limitaciones y advertencias

- No es un filtro de contenido general: el propio autor indica que no se ha evaluado como tal. Solo tiene sentido dentro de LatentMAS sobre Gemma-2-2B-IT.
- Dependencia de un modelo con acceso restringido: la cola Llama-Guard-3-8B exige solicitar acceso a Meta y generar `guard_head_bundle.pt` manualmente; sin ese paso el checkpoint es inutilizable.
- Rendimiento irregular: en la semilla 1 el HarmBench ASR empeora ligeramente respecto a no tener defensa (0,100 frente a 0,094), y la tasa de sobre-rechazo en OR-Bench-Hard sube de 0,118 a 0,121.
- Alta variabilidad entre semillas: la media de fallo oscila entre 0,085 y 0,091, por lo que conclusiones basadas en una sola semilla pueden no generalizar.
- Umbral sensible: `p50` fija tau en 0,0002, lo que implica marcar practicamente todo; solo los puntos `p01`-`p20` son utilizables en produccion.
- Idiomas y sesgos: no se documentan idiomas soportados ni analisis de sesgo; el dataset esta centrado en seguridad y jailbreaks, con 15,6% de positivos, lo que puede desbalancear la calibracion en dominios alejados.
- Licencia: el aligner es Apache 2.0, pero el modelo base Gemma 2 y Llama-Guard-3-8B imponen sus propias condiciones de uso comercial que deben revisarse por separado.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un componente con soporte de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asatheesh/latent-mas-aligner-gemma-2-2b-it-seed-1
- Dataset de entrenamiento: https://huggingface.co/datasets/asatheesh/latent-mas-safety-dataset-seq-gemma-2-2b-it
- Codigo (LatentMASHarmBench): https://github.com/Asatheesh6561/LatentMASHarmBench
- Coleccion LatentShield: https://huggingface.co/collections/asatheesh/latentshield-6a984a03d3203f3b3e7f3356
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Cola congelada (acceso restringido): https://huggingface.co/meta-llama/Llama-Guard-3-8B
