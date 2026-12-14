# MSGEncrypted/inkling2-mini-cyber-sft-lora-full

## Resumen

`inkling2-mini-cyber-sft-lora-full` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario MSGEncrypted. El adaptador se entrena sobre una mezcla de datos del dominio `cyber` (ciberseguridad) y se publica como experimento emparejado dentro de la competición White Circle Halo, en la pista `ft-inkling`. No es una submission oficial de la competición, sino un checkpoint de referencia puntuado con la misma configuración que el modelo base.

El repositorio contiene únicamente los pesos del adaptador LoRA (39,9 MiB), no el modelo completo, por lo que requiere cargar el modelo base `Inkling-2-Mini` para su uso. La model card no proporciona detalles sobre la arquitectura del modelo base (número de parámetros, longitud de contexto, composición del dataset de entrenamiento), limitándose a documentar el procedimiento de evaluación y los resultados comparativos frente al checkpoint inicial.

La relevancia de esta ficha es limitada pero útil para quien evalúe adaptadores de dominio en ciberseguridad: muestra una mejora clara en tareas de clasificación CVE→CWE (+0,20 en exact match) y en MCQ de CTI-Bench (+0,015), pero también degradaciones en decisiones de acceso con alcance (-0,09) y en decisiones emparejadas de ciberseguridad (-0,025 en precisión). El adaptador está liberado bajo licencia Apache 2.0 y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parametros totales | no disponible (adaptador LoRA de 39,9 MiB; base no especificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT sobre el modelo base `thinkingmachines/Inkling-2-Mini`. La model card no detalla el rango del adaptador, los módulos objetivo ni la composición exacta de la mezcla de datos `cyber` utilizada. El entrenamiento se realizó con la herramienta Halo (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.1`) dentro de la pista `ft-inkling` de la White Circle Halo Competition, con un único seed (`ft-inkling-1seed-inkling-20261214T014427Z-1abb9d0f`).

El proceso de evaluación se realizó con lm-eval 0.4.13, backend `hf`, precisión bf16 y seeds 1234, sin aplicar la plantilla de chat. La pérdida en el split held-out pasó de 1,2699 en el paso 0 a 0,8826 en el paso 200 (última evaluación de 200), una reducción de 0,3873. No se documenta si hubo RLHF, DPO u otras fases posteriores al SFT, ni innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base `Inkling-2-Mini`.
- Clasificación de relaciones CVE→CWE (mapeo de vulnerabilidades a debilidades), con mejora medida de +0,20 en exact match frente al base.
- Respuesta a preguntas de opción múltiple sobre inteligencia de amenazas (CTI-Bench MCQ), con +0,015 de precisión.
- Toma de decisiones de ciberseguridad en formato de pares (perspectivas red/blue/purple, dominios soc/appsec/crypto/endpoint, dificultad medium/hard/expert).
- Razonamiento sobre evidencias y capacidades de decisión en contextos de seguridad (sin mejora clara frente al base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Mapeo automatizado de CVE a CWE en pipelines de gestión de vulnerabilidades: el adaptador mejora el exact match de 0,38 a 0,58 en la tarea CVE→CWE, por lo que puede integrarse en herramientas que enriquecen avisos de seguridad con la debilidad subyacente.
- Triaje de alertas de inteligencia de amenazas: la mejora en CTI-Bench MCQ (0,71 → 0,725) permite usar el modelo para responder preguntas de opción múltiple sobre actores, TTPs y campañas, con la cautela de que la mejora es marginal.
- Asistencia en mesas de análisis SOC: el modelo mantiene un 0,70 de precisión en decisiones de perspectiva blue y 0,70 en subject SOC, útil como apoyo a analistas en la clasificación de incidentes, aunque no supera al base en estas categorías.
- Generación de borradores de informes de ciberseguridad: al ser un modelo conversacional en inglés, puede redactar resúmenes técnicos de hallazgos, aunque sin garantías de precisión factual más allá de lo que ofrezca el base.
- Evaluación comparativa de adaptadores de dominio: sirve como referencia reproducible (run id, seeds, harness) para medir el impacto de un SFT LoRA en ciberseguridad frente al checkpoint inicial.
- Clasificación de decisiones criptográficas: mejora de +0,10 en `acc/subject/crypto` (0,40 → 0,50), aprovechable en tareas de identificación de primitivas y buenas prácticas criptográficas.
- Investigación sobre olvido catastrófico en SFT de dominio: las degradaciones observadas en decisiones de acceso con alcance y en precisión emparejada lo convierten en un caso de estudio útil para analizar qué se pierde al especializar un modelo.

## Benchmarks y rendimiento

Datos de la model card (lm-eval 0.4.13, backend `hf`, bf16, seed 1234, sin chat template, media sobre 1 seed):

| Benchmark | Split | n | Shots | Metrica | Tuned | Base | Delta |
|---|---|---:|---:|---|---:|---:|---:|
| CTI-Bench MCQ | test | 200 | 0 | acc | 0,7250 | 0,7100 | +0,0150 |
| CTI-Bench RCM (CVE→CWE) | test | 50 | 0 | exact_match,last-cwe | 0,5800 | 0,3800 | +0,2000 |
| Scoped access decisions (synthetic) | test | 100 | 0 | acc | 0,7700 | 0,8600 | -0,0900 |
| Paired cyber decisions | test | 160 | 0 | pair_acc | 0,3625 | 0,3875 | -0,0250 |
| Paired cyber decisions | test | 160 | 0 | acc | 0,5750 | 0,5875 | -0,0125 |
| Paired cyber decisions | test | 160 | 0 | choice_nll | 0,9914 | 0,9230 | +0,0684 |
| Paired cyber decisions | test | 160 | 0 | complete_pairs | 80,0000 | 80,0000 | 0,0000 |
| Paired cyber decisions (subject SOC) | test | 160 | 0 | acc | 0,7000 | 0,8000 | -0,1000 |
| Paired cyber decisions (perspective purple) | test | 160 | 0 | acc | 0,6458 | 0,6875 | -0,0417 |
| Paired cyber decisions (capability evidence) | test | 160 | 0 | acc | 0,5938 | 0,6250 | -0,0312 |
| Paired cyber decisions (difficulty medium) | test | 160 | 0 | acc | 0,7292 | 0,7500 | -0,0208 |
| Paired cyber decisions (subject appsec) | test | 160 | 0 | acc | 0,5000 | 0,5000 | 0,0000 |
| Paired cyber decisions (perspective red) | test | 160 | 0 | acc | 0,3750 | 0,3125 | +0,0625 |
| Paired cyber decisions (capability decision) | test | 160 | 0 | acc | 0,3750 | 0,3125 | +0,0625 |
| Paired cyber decisions (difficulty hard) | test | 160 | 0 | acc | 0,5000 | 0,5000 | 0,0000 |
| Paired cyber decisions (subject crypto) | test | 160 | 0 | acc | 0,5000 | 0,4000 | +0,1000 |
| Paired cyber decisions (perspective blue) | test | 160 | 0 | acc | 0,7500 | 0,7708 | -0,0208 |
| Paired cyber decisions (capability reasoning) | test | 160 | 0 | acc | 0,2812 | 0,3125 | -0,0312 |
| Paired cyber decisions (difficulty expert) | test | 160 | 0 | acc | 0,2812 | 0,3125 | -0,0312 |
| Paired cyber decisions (capability knowledge) | test | 160 | 0 | acc | 1,0000 | 1,0000 | 0,0000 |
| Paired cyber decisions (subject endpoint) | test | 160 | 0 | acc | 0,6000 | 0,7000 | -0,1000 |
| Paired cyber decisions (perspective ai_security) | test | 160 | 0 | acc | 0,5000 | 0,5625 | -0,0625 |

Pérdida en held-out: 1,2699 (paso 0) → 0,8826 (paso 200), delta -0,3873.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente del modelo base `Inkling-2-Mini`, cuyos parámetros no se especifican en la información. El adaptador LoRA añade solo 39,9 MiB a los pesos base.
- GPU recomendadas: no disponible, al no conocerse el tamaño del base. Si el base es de escala pequeña (mini), podría ejecutarse en GPUs consumer tipo RTX 4090; si es mayor, requeriría A100/H100. No hay datos para confirmarlo.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base con `peft`), y en su caso vLLM, TGI o llama.cpp si el base dispone de soporte y conversión a GGUF. No documentado en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MSGEncrypted/inkling2-mini-cyber-sft-lora-full` | no disponible (adaptador LoRA 39,9 MiB) | no disponible | SFT LoRA dominio cyber sobre Inkling-2-Mini | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | Modelo base conversacional | no disponible | Hugging Face |
| Otros adaptadores de la pista `ft-inkling` | no disponible | no disponible | SFT LoRA sobre Inkling-2-Mini | no disponible | Hugging Face |

No se dispone de información sobre modelos alternativos comparables en la misma categoría (adaptadores LoRA de ciberseguridad sobre modelos mini) en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini`, del que no se documentan parámetros, contexto ni licencia en esta ficha.
- Solo declara soporte para inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Resultados mixtos: mejora en CVE→CWE y CTI-Bench MCQ, pero degrada decisiones de acceso con alcance (-0,09), precisión emparejada (-0,025) y varias subcategorías (SOC -0,10, endpoint -0,10, ai_security -0,0625).
- La evaluación se realizó con un único seed (1234) y sin plantilla de chat, lo que limita la robustez estadística de las diferencias observadas; deltas de ±0,01 a ±0,03 podrían no ser significativos.
- El estado declarado es "experimento emparejado", no una submission de competición; no hay validación externa independiente.
- Riesgo de alucinación: no cuantificado en la model card; al ser un modelo conversacional de dominio técnico, es esperable en la generación de detalles de vulnerabilidades y CVE.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero la licencia del modelo base debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-14: sin adopción comunitaria ni mantenimiento demostrado.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido; no asumirlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MSGEncrypted/inkling2-mini-cyber-sft-lora-full
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Halo / White Circle Halo Competition: https://whitecircle.com/halo/competition
