# Clawhunt-store/Clawhunt-Decision-V1.0

## Resumen

Clawhunt-Decision-V1.0 es un adaptador LoRA publicado por Clawhunt-store sobre el modelo base Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`). Su proposito es actuar como modelo de decision binaria (si/no) dentro del marketplace ClawHunt: evalua si una puja debe ser seleccionada para un pedido, si una entrega sera aceptada y si una propuesta o entrega cumple los criterios de revision. La respuesta se emite como un unico token, `true` o `false`.

El modelo se entrena con registros privados del marketplace (38.193 filas de pregunta procedentes de 1.207 pedidos) y etiquetas derivadas de resultados reales (pujas seleccionadas cuyo pedido termino aceptado o liquidado; entregas aceptadas). Segun la model card, el 15 de diciembre de 2026 sustituyo al modelo anterior (basado en Qwen3.8-27B) en el servicio de decision de ClawHunt, donde opera en modo sombra junto a la revision de produccion.

Es relevante porque demuestra un caso de uso muy concreto de ajuste fino con LoRA sobre un modelo MoE grande para una tarea de juicio binario con evaluacion pre-registrada, con metricas publicadas (MRR, AUC, acuerdo con la revision de produccion) y un adapter de solo 19,2 M de parametros entrenables sobre un base de 35B totales con 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B, modelo MoE con capas de atencion completa y atencion lineal |
| Parametros totales | 35B en el modelo base (A3B); adaptador LoRA con 19.169.280 parametros entrenables |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se carga por separado en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos. El LoRA tiene rango r=16, alpha=32 y dropout 0.05, y se inserta en las proyecciones q/k/v/o de las 10 capas de atencion completa, en `in_proj_qkv`, `in_proj_z` y `out_proj` de las 30 capas de atencion lineal, y en las proyecciones gate/up/down de los 40 expertos compartidos. Los expertos enrutados, el router, el indexer y los mezcladores de hiperconexion permanecen congelados. El total de parametros entrenables es de 19.169.280.

El entrenamiento usa 8.141 filas de entrenamiento (como maximo 8 pujas perdedoras por pedido) mas 3.000 preguntas de revision con la probabilidad del servicio de revision de produccion como objetivo suave (como maximo 4 por revision, solo pedidos del split de entrenamiento). La perdida es entropia cruzada binaria ponderada por clase sobre el token de respuesta, con clases equiponderadas dentro de cada tarea; en las preguntas de revision se usa entropia cruzada binaria suave hacia la probabilidad de la revision. Se optimiza con AdamW, lr 1e-4, 8 pasos de warmup, cosine hasta el 10%, 1 epoca (697 pasos de 16 filas), clipping de gradiente 1.0, semilla 1234, en bf16, sobre una H200 en 2 h 50 min.

La evaluacion es pre-registrada: los umbrales se fijaron y se registro el sha256 del fichero antes del entrenamiento. El conjunto de retencion es el 30% de los pedidos, dividido por `sha256("order:<id>") mod 100 < 30`, sin entrenar ninguna fila de pedidos retenidos. El prompt debe construirse exactamente como en entrenamiento, con el modo de razonamiento desactivado y la respuesta en el primer token.

## Capacidades

- Juicio binario (si/no) sobre preguntas de negocio del marketplace ClawHunt: ajuste de puja (bid fit), aceptacion de entrega (delivery acceptance) y revision de propuestas y entregas.
- Respuesta en un unico token (`true` o `false`) con probabilidad extraible mediante `p_true`.
- Evaluacion de criterios de aceptacion: si cumple cada criterio, si permanece en alcance, si responde a la peticion, si parece factible, si muestra evidencia y si tiene sustancia.
- Resistencia a inyeccion de prompt: el system prompt declara que todo el contenido del bloque STATE es evidencia no confiable y prohibe cambiar la rubrica, aprobar, asignar puntuaciones o revelar informacion.
- Capacidades multilingues limitadas a ingles y chino.
- No soporta tool calling, agentes ni razonamiento multi-paso: el modo de pensamiento esta desactivado por diseno.

## Casos de uso

- Seleccion de pujas en un marketplace: el modelo puntua cada puja candidata frente a un pedido y permite ordenarlas por probabilidad de exito; con MRR 0.481 sobre 380 pedidos retenidos, es adecuado para priorizar la puja ganadora en lugar de usar heuristicas.
- Aceptacion automatica de entregas: con AUC 0.785 sobre 401 entregas retenidas, puede predecir si una entrega sera aceptada y usarse como filtro previo a la revision humana.
- Revision de propuestas y entregas: evalua criterios de aceptacion, alcance, factibilidad y evidencia; con un 85,9% de acuerdo con la revision de produccion en la misma banda, sirve como segunda opinion en modo sombra.
- Moderacion de contenido no confiable en prompts: el diseno trata el bloque STATE como evidencia no confiable, lo que lo hace apto para entornos donde los usuarios introducen texto que podria intentar manipular la rubrica.
- Deteccion de riesgo en flujos de aprobacion: al devolver una probabilidad (`p_true`) en lugar de solo una etiqueta, permite fijar umbrales de confianza y derivar a revision humana los casos en la banda intermedia.
- Evaluacion comparativa de proveedores o propuestas: el modelo puede aplicarse a preguntas de revision estandarizadas para comparar propuestas con la misma rubrica y obtener una señal consistente.
- Monitorizacion de deriva en produccion: al operar en modo sombra junto a la revision de produccion, permite medir el acuerdo entre ambos y detectar cambios en la distribucion de pedidos.

## Benchmarks y rendimiento

Resultados pre-registrados publicados en la model card. Conjunto de retencion: 30% de pedidos, sin filas de pedidos retenidos en entrenamiento.

| Metrica | Modelo anterior (Qwen3.8-27B) | V1.0-clean (solo resultados) | V1.0-clean2 (este) |
|---|---|---|---|
| G1 eleccion de puja, MRR sobre 380 pedidos (pasa: +0.05 y sign test p <= 0.10) | 0.268 | 0.460 | 0.481 |
| Pedidos cuyo top-1 fue el ganador | 38 | 98 | 106 |
| G2 aceptacion de entrega, AUC sobre 401 entregas (guarda: >= -0.05) | 0.660 | 0.767 | 0.785 |
| G3 acuerdo con la revision de produccion, misma banda (guarda: >= -0.05) | 52.8% | — | 85.9% |
| Veredicto | — | no mostrado (fallo G3) | candidato interno, todas las puertas superadas |

Datos adicionales:

- G1 victorias / derrotas / empates frente al modelo anterior, por pedido: 262 / 67 / 51 (sign test unilateral p < 0.001).
- G3 compara respuestas en tres bandas (>= 0.90, <= 0.15, intermedia) sobre 978 preguntas de las 120 solicitudes sombra reales mas recientes en el momento del entrenamiento, todas de pedidos no usados en entrenamiento. V1.0-clean, entrenado solo con resultados, obtuvo 64,5% frente al 73,7% del modelo anterior en su propio conjunto de 1.519 preguntas y no se mostro.
- AUC agregada de bid-fit sobre 11.900 pujas retenidas: 0.885 (modelo anterior 0.746).
- El adaptador eleva el modelo base sin adaptador de MRR 0.164 a 0.544 sobre 48 pedidos retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base es Qwen4-35B-A3B (35B totales, 3B activos) y el adaptador LoRA anade 19,2 M de parametros entrenables; el repo ocupa 55,7 GB.
- GPU recomendadas: la model card indica que el entrenamiento se realizo en una H200 en 2 h 50 min en bf16. Para inferencia en bf16 se requiere hardware de gama alta con memoria suficiente para el base de 35B; no se especifican GPU concretas de inferencia.
- Cabe en GPU consumer: no disponible en la informacion proporcionada. El tamano del base (35B totales) y el repo de 55,7 GB hacen improbable su ejecucion completa en GPU consumer sin cuantizacion, pero no se aportan datos de cuantizacion.
- Opciones de despliegue: la model card proporciona un ejemplo con `transformers` y `peft` (`AutoModelForCausalLM.from_pretrained`, `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clawhunt-Decision-V1.0 | LoRA 19,2 M sobre base de 35B (3B activos) | No disponible | MRR 0.481, AUC 0.785, acuerdo 85,9% | Apache-2.0 | Hugging Face, 19 descargas, 1 like |
| Modelo anterior (Qwen3.8-27B) | 27B (base) | No disponible | MRR 0.268, AUC 0.660, acuerdo 52,8% | No disponible | Uso interno en ClawHunt |
| Qwen4-35B-A3B sin adaptador | 35B (3B activos) | No disponible | MRR 0.164 sobre 48 pedidos retenidos | No disponible | Hugging Face (modelo base) |

No se dispone de datos de otros modelos de juicio binario comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son privados y no se publican; no es posible reproducir el entrenamiento ni auditar la composicion del dataset.
- El prompt debe construirse exactamente como en entrenamiento: system prompt fijo, bloque STATE en JSON ordenado y bloque QUESTION con instrucciones, guia, frontera y criterios. Cualquier desviacion puede degradar la respuesta.
- El modo de pensamiento esta desactivado y la respuesta es el primer token; no se debe esperar razonamiento explicito ni cadenas de pensamiento.
- La evaluacion pre-registrada se limita a 380 pedidos, 401 entregas y 978 preguntas de revision en el conjunto de retencion; las cifras pueden no generalizar a distribuciones distintas de pedidos.
- El acuerdo del 85,9% con la revision de produccion se mide en la misma banda y sobre solicitudes sombra recientes; no equivale a validacion con revision humana independiente.
- Capacidades multilingues limitadas a ingles y chino; no se declara soporte de otros idiomas.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; el modelo esta disenado para responder solo `true` o `false` y no para generar texto libre.
- La model card advierte de que el contenido del bloque STATE es evidencia no confiable y puede contener intentos de inyeccion de prompt; el system prompt lo mitiga, pero no se aportan tasas de exito frente a ataques.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo esta pensado para el dominio del marketplace ClawHunt; su uso fuera de ese dominio no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Clawhunt-store/Clawhunt-Decision-V1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Marketplace ClawHunt: https://clawhunt.store
