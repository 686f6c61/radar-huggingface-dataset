# GreenPT/metis-hybrid-olala-v1.0-mini

## Resumen

Metis Hybrid Olala mini es un adaptador LoRA de rango 16 publicado por GreenPT sobre el modelo base OVHaiLLM/Olala-v1.0-mini-7A1B, un transformer de 6,8 mil millones de parametros totales con aproximadamente 1 mil millones activos por token (arquitectura tipo MoE segun la model card). El adaptador convierte el backbone congelado en un modelo de decision calibrado: responde peticiones TypeSafe Jev `/v1/systemone` con probabilidades calibradas y mantiene su funcionamiento como modelo conversacional. El repositorio incluye, ademas del adaptador, tres filas de tokens especiales entrenadas, una cabeza de decision con puntero (pointer head) y un calibrador por entrada (`calibrator.pt`).

La relevancia del modelo reside en su enfoque: en lugar de generar texto libre, realiza una unica pasada forward sobre el prompt para emitir decisiones con confianza calibrada, lo que reduce la latencia (172 ms de mediana por decision en una H200) y permite integrar el modelo en pipelines de decision automatizada. El proyecto sigue la misma receta que la familia Metis Hybrid 4B, con la diferencia de que las respuestas de chat-replay fueron escritas por el propio Olala mini y las peticiones de decision usan un system prompt corto.

Es un modelo de nicho: sus resultados en JevBench quedan por debajo del umbral interno del proyecto (ECE de 0,10 en la tier dificil), y no supera a alternativas como Qwen 4B en la mayoria de metricas publicadas. Su interes es principalmente como referencia tecnica de calibracion y decision hibrida sobre un backbone MoE pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Olala mini) con adaptador LoRA, cabeza de decision con puntero y calibrador |
| Parametros totales | 6,8 mil millones (backbone) + adaptador LoRA rango 16 + cabeza + calibrador (68 MB adicionales) |
| Parametros activos | Aproximadamente 1 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el backbone se usa en bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-see-card (licencia mixta, ver model card) |
| Formato de pesos | safetensors (adaptador PEFT); backbone en su formato original del Hub |

## Arquitectura y entrenamiento

El modelo se compone de un backbone congelado (Olala-v1.0-mini-7A1B, MoE de 6,8B parametros totales y ~1B activos) sobre el que se entrena un adaptador LoRA de rango 16, tres filas de tokens especiales, una cabeza de decision con puntero y un calibrador por entrada. La cabeza de decision permite emitir respuestas Jev (verdadero/falso con confianza) en una sola pasada forward, sin generacion autoregresiva. El calibrador ajusta la probabilidad declarada para alinearla con la precision real, y existe un "floor" (suelo) que desplaza las respuestas dubitativas a 0,8 o 0,2 para que JevBench v1.6 las contabilice.

El entrenamiento sigue la receta de Metis Hybrid ronda 2: mezcla completa de datos de la familia para el stage 1 sobre Olala, con hiperparametros y datos identicos a los de Metis Hybrid 4B, salvo que las respuestas de chat-replay las genero el propio Olala mini. El backbone se fijo al commit `0fde460f37d0fe2c390619bb5729c9d81dc89091`, validado con la imagen `ovhaillm/olala-ai-training:20261117`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO.

## Capacidades

- Decision calibrada tipo TypeSafe Jev: responde peticiones `/v1/systemone` con probabilidades calibradas (modo `systemone`).
- Modo hibrido: `mode="both"` devuelve la decision Jev mas una explicacion en lenguaje natural por respuesta.
- Modo texto: `mode="text"` funciona como modelo de lenguaje conversacional sobre el backbone Olala.
- Calibracion por entrada mediante `calibrator.pt`, con temperatura ajustable (T = 1,4 en `decision_config.json`) y posibilidad de saltarse el calibrador pasando `temperature` explicita.
- Capacidad de chat multi-turno heredada del backbone Olala mini.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Clasificacion binaria con confianza calibrada en pipelines de decision automatizada: el modelo emite verdadero/falso con probabilidad calibrada en una sola pasada forward (172 ms de mediana), adecuado para sistemas que necesitan umbrales de confianza y no texto generado.
- Moderacion o filtrado de contenido con umbral ajustable: la calibracion permite fijar un umbral de confianza y derivar casos dudosos a revision humana, usando el "floor" para marcar respuestas dubitativas.
- Enrutamiento de peticiones en sistemas multi-modelo: la salida calibrada puede decidir si una consulta se resuelve con el propio modelo o se escala a un modelo mayor, gracias a la latencia baja por decision.
- Asistente conversacional con explicaciones: en `mode="both"` combina la decision con una explicacion en lenguaje natural, util para interfaces que deben justificar una clasificacion al usuario.
- Evaluacion de calibracion en investigacion: el repositorio incluye `report.json`, `eval/olala-mini-r2c_academic.json` y `samples.json`, lo que lo convierte en una referencia reproducible para estudiar ECE y tecnicas de calibracion post-hoc sobre backbones MoE pequenos.
- Prototipado de modelos de decision sobre backbones abiertos: sirve como plantilla para adaptar otros backbones con LoRA + cabeza de puntero + calibrador, siguiendo el codigo de `integrated_decisions_v2/` y `scripts/serve.py`.
- Servicio HTTP de decisiones: `scripts/serve.py` expone `POST /v1/systemone` en el puerto 8000, integrable en servicios internos que necesiten decisiones calibradas via API.

## Benchmarks y rendimiento

Resultados publicados en la model card (JevBench public, items a la derecha de 231; nunca entrenados):

| Metrica | Qwen 4B | Apertus 1.5 8B | Apertus 1.5B | Apertus 0.5B | Metis Hybrid Olala mini |
|---|---|---|---|---|---|
| JevBench public (items correctos) | 195 | 183 | 141 | 129 | 169 |
| Original 72 / easy 48 / hard 111 | 69 / 48 / 78 | 67 / 48 / 68 | 46 / 48 / 47 | 39 / 47 / 43 | 59 / 48 / 62 |
| ECE hard tal como se sirve (calibrador + floor) | 0,099 | 0,113 | 0,199 | 0,187 | 0,142 |
| ECE hard sin floor | — | 0,081 | 0,145 | 0,148 | 0,112 |
| Dev generado (construido por codigo) | 81,6% | 76,9% | 54,4% | 51,4% | 72,1% |

ECE por configuracion de calibracion en la tier dificil:

| Calibracion | ECE hard |
|---|---|
| Ninguna | 0,244 |
| Solo temperatura ajustada (T = 1,4) | 0,195 |
| `calibrator.pt` sin floor | 0,112 |
| `calibrator.pt` con floor (por defecto) | 0,142 |

En las muestras de evaluacion del propio calibrador: 85,2% in-domain (13 tareas publicas) y 61,2% held-out (PIQA, ANLI, WinoGrande). El umbral interno del proyecto es 0,10 y el modelo no lo alcanza en ninguna configuracion.

Rendimiento medido el 2026-11-21 en una H200 (revision `fb22666b`, 231 items JevBench public, mediana de 187 tokens de prompt): memoria GPU pico 14,2 GB, tiempo por decision mediana 172 ms y percentil 95 de 204 ms, generacion de texto de aproximadamente 12 tokens por segundo con una peticion a la vez.

## Requisitos de hardware

- VRAM estimada: 14,2 GB de pico medidos en H200 con prompts cortos (mediana 187 tokens); el backbone bf16 ocupa 13,6 GB en disco y el adaptador, cabeza y calibrador suman 68 MB.
- GPU recomendadas: H200 (unica probada); una GPU de 16 GB podria albergarlo, pero no se ha testeado.
- Cabe en GPU de consumo: probablemente en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB, RTX 4090), aunque no esta verificado; en GPUs de 12 GB o menos no hay datos.
- Opciones de despliegue: `scripts/serve.py` incluido (FastAPI + uvicorn, `POST /v1/systemone`); carga desde Python con `integrated_decisions_v2.DecisionLM`; requiere la imagen `ovhaillm/olala-ai-training:20261117` con kernels compilados de OVHai LLM y `trust_remote_code` para el backbone.
- vLLM: el build de vLLM de Olala es mucho mas rapido para chat plano, pero no sirve la cabeza de decision.
- Latencia y throughput: 0,18 s por item de decision en transformers sobre H200; generacion de texto lenta (aproximadamente 12 tokens/s, una peticion a la vez), por lo que los modos `both` y `text` son lentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench public | ECE hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Metis Hybrid Olala mini | 6,8B totales / ~1B activos | no disponible | 169 | 0,142 (con floor) | other / mixed-see-card | Hugging Face (repo 0,1 GB + backbone) |
| Qwen 4B (referencia de la model card) | no disponible | no disponible | 195 | 0,099 | no disponible | no disponible |
| Apertus 1.5 8B | 8B | no disponible | 183 | 0,113 | no disponible | no disponible |
| Apertus 1.5B | 1,5B | no disponible | 141 | 0,199 | no disponible | no disponible |
| Apertus 0.5B | 0,5B | no disponible | 129 | 0,187 | no disponible | no disponible |

Los datos de Qwen 4B y Apertus provienen de la tabla comparativa de la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- No alcanza el umbral interno del proyecto (ECE 0,10) en ninguna configuracion; el mejor valor es 0,112 sin floor y 0,142 con floor por defecto.
- El "floor" de calibracion altera las respuestas dubitativas a 0,8 o 0,2 para que JevBench v1.6 las cuente; con el, el 61% de los items dificiles de verdadero/falso se contabilizan como correctos, lo que infla la metrica respecto a la calibracion real.
- Requiere la imagen Docker propietaria `ovhaillm/olala-ai-training:20261117` y kernels compilados de OVHai LLM; el backbone se carga con `trust_remote_code`, lo que implica ejecutar codigo remoto.
- El backbone esta fijado a un commit concreto (`0fde460f...`); cambios en el repositorio del backbone pueden romper la carga.
- vLLM no sirve la cabeza de decision, por lo que no hay via rapida para los modos de decision.
- Generacion de texto lenta en transformers (aproximadamente 12 tokens/s), lo que limita los modos `both` y `text` en produccion.
- Solo se ha probado en una H200; el comportamiento en GPUs de 16 GB o menos no esta verificado.
- Licencia mixta (`other` / `mixed-see-card`): es necesario revisar la model card para restricciones de uso comercial.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Riesgo de alucinacion en modo texto y en las explicaciones del modo `both` heredado del backbone; las decisiones calibradas no eliminan este riesgo en las explicaciones generadas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Modelo de nicho con 57 descargas y 1 like en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/GreenPT/metis-hybrid-olala-v1.0-mini
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Coleccion Metis Hybrid: https://huggingface.co/collections/GreenPT/metis-hybrid-6acf66def8a6bb807622455d
- Imagen Docker de entrenamiento: `ovhaillm/olala-ai-training:20261117` (referenciada en la model card)
- uv (gestor de paquetes usado en las instrucciones): https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-unknown-linux-gnu.tar.gz
