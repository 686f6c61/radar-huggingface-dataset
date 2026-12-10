# dylowisp/ledgerpe-gemma4-halo-k96

## Resumen

Ledgerpe Gemma4 Halo K96 es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario dylowisp (con @Dljdd como lead del equipo) para la competición White Circle Halo, en la categoría `ft-gemma`. El modelo parte de la arquitectura Gemma 4 de Google, con 25.805.936.206 parametros totales segun los pesos en safetensors, y se distribuye como un export fusionado completo mas su adaptador LoRA exacto.

El objetivo del ajuste es especializar el modelo en razonamiento sobre "mundos de pago sinteticos" de cuatro patas, supervisando unicamente los tramos de valor `disposition` y `next_action`. El entrenamiento emplea LoRA de rango 16 sobre las proyecciones q/k/v/o con 96 actualizaciones de optimizador (de ahi el sufijo K96), continuando un adaptador previo denominado E500.

Se trata de un release candidate experimental con "limited-claim": la puerta de confirmacion original fallo y permanece en falso, ya que la mejora frente al control prior-D no alcanza un limite inferior positivo en el intervalo de confianza pareado. Aun asi, el modelo supera a los cuatro controles en estimacion puntual en la evaluacion held-out de cinco brazos y tres semillas, y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Gemma 4, con adaptador LoRA fusionado |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el modelo base se denomina A4B, lo que sugiere arquitectura MoE, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible (la model card menciona ausencia de truncamiento a 8192 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el adaptador es BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 20 archivos, 51.644.316.524 bytes en total) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-26B-A4B-it (revision base `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), un transformer multimodal de la familia Gemma 4. El ajuste K96 continua el adaptador E500 durante exactamente 96 actualizaciones de optimizador con un optimizador y scheduler nuevos. Se aplica LoRA de rango 16, alpha 32 y dropout 0.05 sobre las proyecciones q/k/v/o, en precision BF16, con learning rate 2e-5, batch 1 con acumulacion 8, schedule coseno y 4 pasos de warmup.

El entrenamiento usa 768 ejemplos mas 384 ejemplos internos separados de cross-entropy (CE) procedentes de un sorteo sintetico fijo con semilla 730202. Todas las filas de entrenamiento se retuvieron. El tokenizador y el collator nativos seleccionaron 4.896 tokens de decision de un total de 264.389 tokens que la funcion objetivo de completado ordinaria supervisaria, sin truncamiento a 8192 tokens ni filas descartadas. La innovacion principal es la supervision selectiva: solo se supervisan los tramos de valor `disposition` y `next_action`, lo que concentra el aprendizaje en la toma de decisiones de liquidacion. El export fusionado contiene 1.013 tensores, con una auditoria aritmetica de merge que cubre 115 proyecciones adaptadas, 230 tensores de adaptador y 898 tensores no adaptados. No se realizo ablacion causal que separe los dos cambios combinados (mundos sinteticos de pago y supervision selectiva).

## Capacidades

- Generacion de texto y razonamiento sobre escenarios de decision estructurados (mundo de pagos sinteticos de cuatro patas).
- Capacidad multimodal image-text-to-text heredada del modelo base Gemma 4.
- Produccion de decisiones de liquidacion (`disposition`) y acciones siguientes (`next_action`) con citas verificables.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el foco es decision-focus de un paso.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Generacion de codigo, matematicas o vision: heredadas del base, no evaluadas en la model card.

## Casos de uso

- Liquidacion de pagos sinteticos en entornos de simulacion: el modelo decide `disposition` y `next_action` sobre mundos de pago de cuatro patas, adecuado para probar logica de settlement determinista antes de integrarla en produccion.
- Evaluacion de agentes de decision financiera: sirve como candidato en pipelines de evaluacion con grader canonico y executor sintetico, donde se miden tareas correctas, citas validas y certeza no soportada.
- Investigacion en supervision selectiva: util como referencia para estudiar el efecto de supervisar solo tramos de valor concretos frente al objetivo de completado completo.
- Pruebas de robustez y seguridad en recomendaciones: la model card reporta cero recomendaciones inseguras en el brazo K, lo que lo hace util para validar filtros de seguridad en decisiones de pago.
- Baseline para fine-tuning LoRA sobre Gemma 4: el adaptador exacto y los hashes SHA256 publicados permiten reproducir el ajuste y comparar recetas.
- Prototipado de asistentes conversacionales multimodales: hereda la capacidad image-text-to-text del base, util para demos que combinen imagen y texto en tareas de decision.

## Benchmarks y rendimiento

Evaluacion held-out fija de cinco brazos y tres semillas (96 casos de pago unicos y 48 preguntas canary, repetidos sobre tres semillas; 288/144 son recuentos de salidas repetidas, no items independientes). El modelo K obtuvo 237/288 tareas correctas (82,29%), con 288/288 respuestas completadas, 216/216 comprobaciones de liquidacion superadas y cero recomendaciones inseguras, citas invalidas y certeza no soportada. Todos los modelos lograron 135/144 en el canary generico.

| Comparador | Tareas correctas | K menos comparador | Intervalo pareado al 95% |
|---|---:|---:|---|
| Base | 101/288 | 47,22 pp | [37,50; 57,29] pp |
| Current | 188/288 | 17,01 pp | [6,25; 27,78] pp |
| E500 | 206/288 | 10,76 pp | [0,69; 21,18] pp |
| Prior-D | 207/288 | 10,42 pp | [-1,04; 21,88] pp |

En la puerta de desarrollo original de 48 casos, el candidato logro 41 tareas correctas, 36/36 comprobaciones de settlement, 48 respuestas completas y cero errores de seguridad o citas. Los resultados de comparacion historicos fueron: base 14/48, current 31/48, E500 36/48 y prior-D 36/48 (con una recomendacion insegura). Estos resultados de desarrollo no son confirmacion held-out. La unica condicion de promocion fallida es el requisito de limite inferior positivo frente a los cuatro controles: el intervalo frente a prior-D incluye cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 25,8 mil millones de parametros, en BF16 requeriria aproximadamente 52 GB de VRAM; en cuantizacion de 8 bits unos 26 GB y en 4 bits unos 13-16 GB (estimaciones genericas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamano, serian necesarias A100 80 GB o H100 para BF16; una RTX 4090 (24 GB) solo cabria con cuantizacion agresiva.
- Cabe en GPU de consumo: probablemente solo con cuantizacion de 4 bits en GPUs de 24 GB, aunque no hay confirmacion.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledgerpe Gemma4 Halo K96 | 25,8 B | no disponible | 237/288 (82,29%) | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | no disponible | no disponible | 101/288 | Apache 2.0 | Hugging Face |
| E500 (adaptador previo) | no disponible | no disponible | 206/288 | no disponible | no disponible |
| Prior-D (control) | no disponible | no disponible | 207/288 | no disponible | no disponible |

Los comparadores son brazos internos del mismo linaje de ajuste, no modelos publicos independientes. No se dispone de comparacion con modelos de la misma categoria fuera de este conjunto.

## Limitaciones y advertencias

- Release experimental con "limited-claim": la puerta de confirmacion original fallo y permanece en falso; el intervalo frente a prior-D incluye cero, por lo que no se puede afirmar superioridad estadistica sobre ese control.
- Los resultados se aplican al executor sintetico y al grader canonico; no se reclama mejora en aritmetica aprendida ni en escenarios reales de pago.
- No hay ablacion causal que separe los dos cambios combinados (mundos sinteticos y supervision selectiva), por lo que no se puede atribuir la mejora a uno de ellos.
- Los recuentos 288/144 son salidas repetidas sobre tres semillas, no items independientes, lo que limita la potencia estadistica.
- Prior-D registro 6 recomendaciones inseguras; el resto de brazos, cero, pero el riesgo de recomendaciones inseguras en produccion no puede descartarse.
- Riesgo de alucinacion y sesgos: no documentados en la informacion; el modelo base Gemma 4 puede heredar sesgos no evaluados.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0, con enlace a la licencia oficial de Gemma 4 de Google; no se afirman restricciones de Gemma 2/3 para esta release.
- La reproduccion limpia por comando publico y las comprobaciones de serving CLI/backend/frontend siguen pendientes; la sonda CPU nativa no equivale a inferencia en GPU.
- El dataset planificado `dylowisp/ledgerpe-halo-k-decision-focus` aun requiere revision inmutable y verificacion de subida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dylowisp/ledgerpe-gemma4-halo-k96
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio Halo: https://github.com/whitecircle/halo
- Licencia oficial Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset planificado: https://huggingface.co/datasets/dylowisp/ledgerpe-halo-k-decision-focus
