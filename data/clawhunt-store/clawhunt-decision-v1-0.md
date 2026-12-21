# Clawhunt-store/Clawhunt-Decision-V1.0

## Resumen

Clawhunt Decision V1.0 (internamente V1.0-clean2) es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por Clawhunt-store para actuar como "decision model" y "judge" en el marketplace ClawHunt. Su tarea es responder preguntas binarias (si/no) sobre tres tipos de decisiones: seleccion de pujas (bid fit), aceptacion de entregas (delivery acceptance) y revisiones de propuestas y entregas frente a criterios de aceptacion. La salida es un unico token: `true` o `false`.

El modelo se entreno sobre registros privados del marketplace (38.193 filas de preguntas procedentes de 1.207 pedidos) y se evaluo con una bateria pre-registrada de tres puertas (G1, G2 y G3). Segun la model card, supera al modelo anterior basado en Qwen3.8-27B en seleccion de pujas (MRR 0.481 frente a 0.268) y en aceptacion de entregas (AUC 0.785 frente a 0.660), y alcanza un 85,9% de acuerdo con la revision de produccion. Desde el 15 de diciembre de 2026 opera en modo sombra junto a la revision de produccion.

Es relevante porque ilustra un patron concreto de especializacion de modelos MoE grandes mediante LoRA para tareas de juicio binario en entornos de marketplace, con evaluacion pre-registrada y separacion estricta entre datos de entrenamiento y de held-out. La arquitectura subyacente es la del Qwen4-35B-A3B (MoE con atencion hibrida: 10 capas de atencion completa y 30 de atencion lineal, 40 expertos compartidos). El adaptador anade 19.169.280 parametros entrenables y se entreno en una H200 en 2 horas y 50 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B; base MoE con atencion hibrida (10 capas full-attention, 30 capas linear-attention) |
| Parametros totales | No disponible para el adaptador; 19.169.280 parametros entrenables en el LoRA. El modelo base es Qwen4-35B-A3B (tamano no verificado en la informacion disponible) |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con r = 16, alpha = 32 y dropout 0,05 sobre las proyecciones q/k/v/o de las 10 capas de atencion completa, sobre `in_proj_qkv`, `in_proj_z` y `out_proj` de las 30 capas de atencion lineal, y sobre las proyecciones gate/up/down de los 40 expertos compartidos. Los expertos enrutados, el router, el indexer y los mixers de hyper-connection permanecen congelados. En total, 19.169.280 parametros entrenables.

El entrenamiento uso 8.141 filas de entrenamiento para las tareas de outcome (como maximo 8 pujas perdedoras por pedido) mas 3.000 preguntas de revision con la probabilidad del servicio de revision de produccion como soft target (como maximo 4 por revision, solo pedidos del split de train). Las etiquetas son derivadas de outcomes reales: una puja es positiva si fue seleccionada y su pedido termino aceptado o liquidado; una entrega es positiva si fue aceptada. La funcion de perdida es binary cross-entropy ponderada por clase sobre el token de respuesta (clases equiponderadas dentro de cada tarea) y soft binary cross-entropy hacia la probabilidad del revisor en las preguntas de revision. Optimizacion con AdamW, lr 1e-4, 8 pasos de warmup, cosine hasta 10%, 1 epoca (697 pasos de 16 filas), gradient clipping 1.0, semilla 1234, bf16, en una H200 durante 2 h 50 min.

La evaluacion fue pre-registrada: las puertas se fijaron y su sha256 se registro antes del entrenamiento. El conjunto held-out comprende el 30% de los pedidos, separados por `sha256("order:<id>") mod 100 < 30`, sin que ninguna fila de un pedido held-out se usara en entrenamiento.

## Capacidades

- Juicio binario de seleccion de pujas (bid fit): decide si una puja debe elegirse para un pedido.
- Juicio binario de aceptacion de entregas (delivery acceptance): predice si una entrega sera aceptada.
- Revision de propuestas y entregas frente a criterios de aceptacion: si cumple cada criterio, si permanece dentro del alcance, si responde a la peticion, si parece factible, si muestra evidencia y si tiene sustancia.
- Salida restringida a un unico token (`true` o `false`), sin razonamiento intermedio (thinking desactivado; la respuesta es el primer token).
- Resistencia basica a prompt injection mediante un system prompt que declara el bloque STATE como evidencia no confiable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible (el modelo esta disenado para un unico paso de juicio).
- Capacidades multilingues: limitadas a en y zh segun la model card.
- Capacidades especiales: modo "judge" con probabilidad derivada del logit del token `true` frente a `false`; pensado para integrarse en un servicio de decision en modo sombra.

## Casos de uso

- Seleccion de pujas en un marketplace: ordenar las pujas recibidas para un pedido y elegir la mejor. El modelo puntua cada puja con `p_true` y se ordena por esa probabilidad; el MRR de 0.481 sobre 380 pedidos held-out lo hace adecuado para ranking en produccion.
- Prediccion de aceptacion de entregas: estimar la probabilidad de que una entrega sea aceptada antes de revisarla manualmente, con AUC 0.785 sobre 401 entregas held-out, lo que permite priorizar la cola de revision.
- Revision automatizada de propuestas: comprobar si una propuesta cumple cada criterio de aceptacion, permanece en alcance y muestra evidencia, con un 85,9% de acuerdo con la revision de produccion en la banda de confianza alta.
- Modo sombra en un servicio de decision existente: ejecutar el modelo en paralelo a la revision humana sin afectar la decision final, para medir deriva y acumular senales de calidad.
- Filtrado previo de entregas de bajo riesgo: descartar automaticamente entregas con `p_true` por debajo de 0.15 (banda baja de G3) antes de pasar a revision humana, reduciendo carga operativa.
- Auditoria de decisiones: registrar la probabilidad `p_true` de cada juicio para analizar discrepancias con la revision de produccion y calibrar umbrales por tarea.
- Deteccion de propuestas fuera de alcance: usar la pregunta de scope para rechazar propuestas que no responden a la peticion original, con el mismo mecanismo de probabilidad.

## Benchmarks y rendimiento

| Metrica | Modelo anterior (Qwen3.8-27B) | V1.0-clean (solo outcomes) | V1.0-clean2 (este) |
|---|---|---|---|
| G1 bid choice, MRR sobre 380 pedidos (pass: +0.05 y sign test p <= 0.10) | 0.268 | 0.460 | 0.481 |
| Pedidos cuyo top-ranked bid fue el ganador | 38 | 98 | 106 |
| G2 delivery acceptance AUC, 401 entregas (guard: >= -0.05) | 0.660 | 0.767 | 0.785 |
| G3 acuerdo con la revision de produccion, misma banda (guard: >= -0.05) | 52,8% | no mostrado (fallo G3) | 85,9% |
| Veredicto | — | no mostrado (fallo G3) | candidato interno, todas las puertas superadas |

Datos adicionales de la model card:

- G1 victorias / derrotas / empates frente al modelo anterior, por pedido: 262 / 67 / 51 (sign test unilateral p < 0,001).
- G3 compara respuestas en tres bandas (>= 0,90, <= 0,15 y la intermedia) sobre 978 preguntas de las 120 solicitudes sombra reales mas recientes en el momento del entrenamiento, todas de pedidos no usados en entrenamiento. V1.0-clean, entrenado solo con outcomes, obtuvo un 64,5% frente al 73,7% del modelo anterior en su propio conjunto de 1.519 preguntas y no se mostro.
- AUC de bid-fit agrupada sobre 11.900 pujas held-out: 0,885 (modelo anterior: 0,746).
- El adaptador eleva el modelo base sin adaptador de MRR 0,164 a 0,544 sobre 48 pedidos held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador LoRA anade 19.169.280 parametros entrenables (en bf16, aproximadamente 38 MB de pesos del adaptador), pero la inferencia requiere cargar el modelo base Qwen4-35B-A3B completo, cuyo tamano de pesos no se detalla en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una H200. Para inferencia se recomienda una GPU con memoria suficiente para el modelo base en bf16 (no se especifica la cifra exacta).
- Cabe en consumer GPU: no disponible; depende del modelo base y de su cuantizacion, datos no proporcionados.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers` + `peft` (`PeftModel.from_pretrained`), cargando el base con `revision` fija y `dtype=torch.bfloat16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo responde con un unico token, por lo que la latencia dominante sera la del prefill del contexto (STATE + QUESTION) en el modelo base.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Clawhunt Decision V1.0 | Qwen/Qwen4-35B-A3B | LoRA de 19.169.280 entrenables sobre base MoE | No disponible | G1 MRR 0.481; G2 AUC 0.785; G3 85,9% | apache-2.0 | Hugging Face (55 descargas, 1 like) |
| Modelo anterior de Clawhunt | Qwen3.8-27B | No disponible | No disponible | G1 MRR 0.268; G2 AUC 0.660; G3 52,8% | No disponible | Uso interno (reemplazado el 2026-12-15) |
| Qwen4-35B-A3B sin adaptador | — | Base MoE | No disponible | G1 MRR 0.164 sobre 48 pedidos held-out | No disponible en la informacion | Hugging Face (Qwen/Qwen4-35B-A3B) |

No se dispone de comparativas con otros modelos de juicio binario de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card. El modelo se entreno con datos privados de un marketplace concreto, por lo que puede heredar sesgos de ese dominio (tipos de pedido, perfiles de proveedor, distribucion de outcomes).
- Riesgo de alucinacion: el modelo responde con un unico token (`true`/`false`) y no genera texto libre, lo que reduce el riesgo de alucinacion textual, pero no elimina el riesgo de juicios erroneos. El system prompt advierte de que el bloque STATE es evidencia no confiable y de que no se deben inferir contenidos de URLs ni adjuntos.
- Limites de contexto e idioma: solo en y zh. La longitud de contexto no esta disponible. El prompt debe construirse exactamente como en entrenamiento; cualquier desviacion (formato de STATE, orden de campos, plantilla de chat) puede degradar el rendimiento.
- Restricciones de licencia: apache-2.0 para el adaptador. La licencia del modelo base Qwen/Qwen4-35B-A3B no se detalla en la informacion disponible y debe verificarse antes de uso comercial.
- Caveats para produccion: el modelo opera en modo sombra y es un "candidato interno"; no se indica que haya sustituido a la revision de produccion. Los datos de entrenamiento son privados y no se publican, lo que dificulta la reproducibilidad. El repo pesa 55,7 GB, por lo que el despliegue exige almacenamiento y memoria considerables. La evaluacion G3 se realizo sobre 978 preguntas de 120 solicitudes sombra, una muestra pequena que conviene ampliar antes de dar el modelo por validado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: `c93e56b88723044caa5fb44d752795e41f7a0cc8`
- Marketplace ClawHunt: https://clawhunt.store
