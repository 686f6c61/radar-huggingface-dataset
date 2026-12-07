# 0xrushi/latent-lens-clevr-repro

## Resumen

`0xrushi/latent-lens-clevr-repro` no es un modelo generativo, sino un artefacto de reproduccion cientifica publicado en Hugging Face. Contiene el codigo, los resultados por ejecucion y los datos derivados de un intento independiente de replicar el resultado principal del articulo "Latent-Lens: Visual Perception in Small Language Models Through Latent Communication" (NeurIPS 2026, Microsoft ASG, arXiv:2610.41751). El objetivo del trabajo es verificar si un canal latente de comunicacion entre un VLM congelado y un SLM congelado supera a la comunicacion por texto en la tarea CLEVR.

El montaje experimental usa `HuggingFaceTB/SmolVLM-256M-Instruct` (arquitectura Idefics3, modelo de texto SmolLM2-135M de 30 capas y d=576) como VLM congelado, y `Qwen/Qwen2.5-0.5B` (24 capas, d=896) como SLM tambien congelado. Lo unico entrenable es un MLP GELU de 576→896→896 (1.320.704 parametros) mas un LoRA rank-4 sobre Q y V en las 24 capas del SLM (270.336 parametros), sumando 1.591.040 parametros entrenables, que el articulo redondea a "1.6M".

Su relevancia es metodologica: el autor concluye que la direccion del hallazgo se replica (el canal latente gana al canal de texto en las 3 ejecuciones emparejadas) pero la magnitud no (7,5 pp observados frente a 22,7 pp reclamados). El coste total del experimento fue de aproximadamente 2,57 USD en una GPU a10g-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; artefacto de reproduccion. Componentes: SmolVLM-256M-Instruct (Idefics3) congelado + Qwen2.5-0.5B congelado + MLP 576→896→896 + LoRA rank-4 en Q/V |
| Parametros totales | 1.591.040 entrenables (1.320.704 del MLP + 270.336 del LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de los modelos base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (entrenamiento en fp32+TF32 para el SLM y bf16 para el VLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No se publicaron los pesos de los adaptadores (fallo de subida tras la evaluacion); se publican scripts Python, JSON de resultados y cache de caracteristicas |

## Arquitectura y entrenamiento

El diseno sigue la seccion 3 y el apendice D del articulo. El VLM procesa la imagen junto con un prompt de emisor; de la hidden state del ultimo token se toman tres "bandas", cada una definida como la media de un tercio contiguo de las capas del modelo de lenguaje (30 capas en SmolLM2-135M). Esas bandas se proyectan mediante un MLP GELU de dos capas (576→896→896) al espacio del SLM, y el SLM genera la respuesta a partir de ese prefijo latente. La condicion de control sustituye el prefijo latente por una descripcion textual generada por el VLM, manteniendo el mismo LoRA rank-4 sobre Q y V.

El entrenamiento usa el dataset `MMInstruction/Clevr_CoGenT_ValA` (5.000 filas, exactamente el citado en el articulo), con shuffle semillado y division 4.000/1.000. Se emplea AdamW con lr 2e-4, cosine annealing, weight decay 1e-4, gradient clipping 1.0, batch efectivo 16 (4×4) y 5 epocas (1.250 pasos de optimizacion por ejecucion). La perdida se calcula solo sobre los tokens de respuesta mas EOS. La evaluacion es generacion greedy en formato libre (maximo 16 tokens nuevos) con coincidencia exacta o de contencion normalizada segun el apendice C. Se realizaron 3 semillas por condicion (0, 1, 2) reutilizando las mismas caracteristicas del VLM cacheadas.

El autor documenta ocho desviaciones respecto al articulo, todas ellas por omision en el paper original: semilla de la division train/test (42), semillas de ejecucion (0/1/2), `lora_alpha=16` asumido (el paper solo indica rank 4), enmascaramiento de perdida limitado a respuesta+EOS, bandas tomadas como hidden states post-capa (`hidden_states[1:31]`) ante la ambiguedad pre/post capa del paper, dtype fp32+TF32 para el SLM, decodificacion greedy asumida y versiones de librerias (transformers 5.26.0, peft 0.22.0, torch 2.15.0).

## Capacidades

- No es un modelo con capacidades de inferencia propias; es un paquete de reproduccion.
- Incluye scripts ejecutables: `precompute.py` (extraccion y cache de caracteristicas del VLM), `train.py` (entrenamiento de las dos condiciones), `driver.py` (orquestacion de ejecuciones) y `summary.py` (agregacion de resultados).
- Publica los JSON por ejecucion con las 1.000 predicciones de cada una, lo que permite recalcular metricas y auditar el emparejamiento entre condiciones.
- Publica la cache de caracteristicas del VLM y las respuestas del VLM en el dataset `0xrushi/latent-lens-clevr-cache`, lo que permite reentrenar sin repetir el precomputo.
- Incluye un dashboard de curvas de entrenamiento en Trackio.
- Documenta los jobs de Hugging Face Jobs con sus identificadores, lo que permite trazar el coste y la duracion.
- No soporta tool calling, agentes, vision de produccion ni capacidades multilingues: no es su proposito.

## Casos de uso

- Verificacion de resultados publicados: un equipo que quiera comprobar la afirmacion "81,0% vs 58,3%" del articulo Latent-Lens puede reutilizar los scripts y la cache para reproducir la tabla en una GPU de gama media por menos de 3 USD.
- Auditoria de metodologia: los ocho puntos de desviacion documentados sirven como plantilla de que decisiones hay que registrar cuando el paper original omite detalles (semillas, dtype, definicion exacta de las bandas, valor de `lora_alpha`).
- Analisis de sensibilidad: la model card identifica explicitamente la definicion de band-state y `lora_alpha` como las palancas mas probables para explicar los 15 pp faltantes en el lado latente, lo que orienta un ablacionado dirigido.
- Docencia e investigacion en comunicacion latente: el paquete es un ejemplo completo y de bajo coste de un pipeline VLM→SLM con prefijo latente y control textual, util para cursos de interpretabilidad o de eficiencia en modelos pequenos.
- Reutilizacion de la cache de caracteristicas: quien investigue variantes del proyector o del LoRA puede partir de `0xrushi/latent-lens-clevr-cache` y evitar el precomputo del VLM.
- Base para replicas ampliadas: el codigo esta estructurado por fases (precompute, train, driver, summary), lo que facilita extenderlo a las reclamaciones de GQA o Flickr8k que esta reproduccion no cubre.
- Referencia de coste computacional: el desglose (36,5 min de precomputo, 46 min de entrenamiento, 4 s de resumen en a10g-small) sirve para presupuestar experimentos similares.

## Benchmarks y rendimiento

Resultados de la reproduccion sobre la division de test de 1.000 ejemplos, 3 semillas por condicion, comparados con la Tabla 1 del articulo:

| Condicion | Parametros entrenables | Paper (Tabla 1) | Esta reproduccion (3 ejecuciones) |
|---|---|---|---|
| Latent-Lens (prefijo latente de 3 bandas + LoRA rank-4 Q/V) | 1.591.040 | 81,0 ± 7,9% | 68,6 ± 0,2% |
| Comunicacion textual + LoRA (mismo LoRA rank-4 Q/V) | 270.336 | 58,3 ± 5,7% | 61,1 ± 0,7% |
| Diferencia | — | 22,7 pp | 7,5 pp |
| Solo VLM (congelado, referencia) | 0 | 58,6% | 54,9% |

Lectura del autor: la direccion se replica (el canal latente gana en las 3 ejecuciones emparejadas y el margen de 7,5 pp supera ampliamente la desviacion tipica de cada condicion, 0,2 y 0,7 pp), por lo que bajo la regla de falsacion declarada la afirmacion no queda falsada. La magnitud no se reproduce: el gap observado es un tercio del reclamado, con Latent-Lens 12,4 pp por debajo del 81,0% del paper y text+LoRA 2,8 pp por encima del 58,3%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el experimento completo cabe en una GPU a10g-small (24 GB) segun el registro de jobs.
- GPU utilizadas: una a10g-small para precomputo (36,5 min), entrenamiento de 6 ejecuciones (46 min) y resumen (4 s).
- Cabe en GPU de consumo: muy probablemente si, dado que los modelos base son SmolVLM-256M y Qwen2.5-0.5B y el entrenamiento se hizo en una GPU de 24 GB; no se documenta una prueba en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: no aplica como modelo servible; el codigo usa transformers 5.26.0, peft 0.22.0 y torch 2.15.0, y se ejecuto en Hugging Face Jobs.
- Latencia y throughput: no disponibles; solo se publica el tiempo total de cada fase.
- Coste total declarado: aproximadamente 2,57 USD.

## Comparativa con modelos similares

No procede una comparativa de modelos porque el artefacto no es un modelo. La comparacion relevante es frente a otras reproducciones del mismo articulo, y no se dispone de informacion sobre ninguna. Se indica "no disponible".

## Limitaciones y advertencias

- No se publicaron los pesos de los adaptadores por un fallo de subida posterior a la evaluacion (corregido en `train.py` v5); los numeros provienen de los JSON subidos antes del fallo.
- La reproduccion no cubre las afirmaciones del paper sobre GQA ni Flickr8k.
- Tampoco cubre las filas de linea base del paper con LLaMA-Adapter ni SLM+LoRA.
- La sensibilidad a las opciones no especificadas no esta caracterizada; en particular, la definicion de band-state y `lora_alpha` podrian explicar los 15 pp faltantes en el canal latente.
- El tamano de la division de test (1.000 ejemplos) y las 3 semillas limitan la potencia estadistica; las desviaciones tipicas reportadas (0,2 y 0,7 pp) son pequenas pero se calculan sobre pocas ejecuciones.
- El dataset es CLEVR (preguntas visuales sinteticas); los resultados no se extrapolan a percepcion visual natural.
- Licencia Apache 2.0 sobre el codigo y los artefactos publicados; las licencias de los modelos base (SmolVLM-256M-Instruct y Qwen2.5-0.5B) deben respetarse por separado.
- No es un modelo para produccion: no ofrece inferencia servible, tool calling ni soporte multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xrushi/latent-lens-clevr-repro
- Articulo original: https://arxiv.org/abs/2610.41751
- Cache de caracteristicas del VLM: https://huggingface.co/datasets/0xrushi/latent-lens-clevr-cache
- Script de precomputo: https://huggingface.co/0xrushi/latent-lens-clevr-repro/blob/main/precompute.py
- Script de entrenamiento: https://huggingface.co/0xrushi/latent-lens-clevr-repro/blob/main/train.py
- Driver de ejecuciones: https://huggingface.co/0xrushi/latent-lens-clevr-repro/blob/main/driver.py
- Script de resumen: https://huggingface.co/0xrushi/latent-lens-clevr-repro/blob/main/summary.py
- Resultados por ejecucion: https://huggingface.co/0xrushi/latent-lens-clevr-repro/tree/main/results
- Dashboard de entrenamiento: https://huggingface.co/spaces/0xrushi/latent-lens-clevr-repro-trackio
- Job de precomputo: https://huggingface.co/jobs/0xrushi/6b16470edccc34da945c9703
- Job de entrenamiento: https://huggingface.co/jobs/0xrushi/6b164fd1dccc34da945ca248
- Job de resumen: https://huggingface.co/jobs/0xrushi/6b165b295f905d9800641f51
- VLM base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- SLM base: https://huggingface.co/Qwen/Qwen2.5-0.5B
