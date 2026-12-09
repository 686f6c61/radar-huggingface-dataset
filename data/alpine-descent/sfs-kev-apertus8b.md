# alpine-descent/sfs-kev-apertus8b

## Resumen

`sfs-kev-apertus8b` es un adaptador LoRA de rango 16 con cabezas de puntero (pointer heads) sobre el modelo base `swiss-ai/Apertus-v1.5-8B-base`, desarrollado por el equipo Alpine Descent en el hackathon Hack Apertus Basel 2026 (pista SFS). No es un modelo generativo: es un enrutador de decisiones que clasifica preguntas de usuarios sobre fijaciones para cubiertas planas en alemán, inglés, francés e italiano y devuelve, en una sola llamada, tres decisiones: categoría de la consulta, tipo de pregunta y probabilidad de que la consulta esté infraespecificada.

El modelo resuelve un problema concreto de enrutamiento previo a la recuperación: decidir si un asistente de retrieval debe responder, cómo debe hacerlo y si conviene pedir aclaraciones antes. Con 8 000 millones de parámetros en el base congelado y un adaptador de apenas 0,2 GB, obtiene una precisión de categoría de 0,917 y de tipo de pregunta de 0,841 en un conjunto de validación de 108 preguntas, superando a los baselines de Apertus 8B y 70B sin ajuste.

Es relevante como ejemplo de especialización estrecha sobre un modelo base abierto suizo, con licencia Apache 2.0 y un coste de inferencia de unos 0,1 s de mediana en una RTX PRO 6000 en bf16 con unos 24 GB de VRAM. No obstante, es un proyecto de hackathon, no un producto oficial de SFS ni de Swiss AI, y su dominio está deliberadamente acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) + cabezas de puntero sobre Apertus v1.5 8B base congelado |
| Parametros totales | 8 000 millones en el base; adaptador de 0,2 GB (repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y servido en bf16) |
| Idiomas soportados | de, en, fr, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador), head.pt (pickle de PyTorch), tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de `swiss-ai/Apertus-v1.5-8B-base` congelado y le aplica un adaptador LoRA de rango 16 más cabezas de puntero que puntúan cada opción de las tres ramas de decisión (`category`, `qtype`, `underspecified`). Las tres ramas se leen en una sola pasada sobre la pregunta del usuario, de modo que una única llamada produce las tres salidas. El entrenamiento se realizó con el framework Kev (commit `0588f85`) con un parche específico de soporte para Apertus; el repo incluye `convert15.py` para construir el checkpoint base en texto plano y `apertus.patch` con el soporte de Apertus para Kev.

No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que las preguntas de test provienen del mismo generador que las de entrenamiento. No se menciona RLHF ni DPO; el ajuste es supervisado sobre las tres tareas de clasificación. La innovación técnica principal es el uso de cabezas de puntero sobre opciones descritas en lenguaje natural (las mismas descripciones deben enviarse en inferencia), lo que permite cambiar el conjunto de etiquetas sin reentrenar el adaptador, y la lectura conjunta de las tres decisiones en una sola pasada.

## Capacidades

- Clasificación de categoría de consulta en cinco clases: `technical`, `commercial`, `calculation`, `third_party`, `off_topic`.
- Clasificación de tipo de pregunta en siete clases: `matno_lookup`, `range_lookup`, `selection`, `compatibility`, `values`, `installation`, `general`.
- Estimación de probabilidad de que la consulta esté infraespecificada (`underspecified`) mediante una cabeza de tipo `noul`.
- Salida de distribuciones de probabilidad por opción, no solo la etiqueta ganadora.
- Multilingüe en alemán, inglés, francés e italiano.
- No genera texto libre: no redacta respuestas, solo decide si y cómo debe responder un asistente de retrieval.
- No soporta tool calling ni razonamiento multi-paso en el sentido de agentes generales; su función es la de un router de un solo paso.

## Casos de uso

- Enrutamiento previo a un RAG de atención al cliente: el modelo decide si una consulta sobre fijaciones es técnica, comercial o de cálculo antes de lanzar la recuperación, evitando que un asistente comercial recupere documentación técnica irrelevante.
- Detección de consultas fuera de alcance: con un umbral de p ≥ 0,90 captura 27 de 39 preguntas fuera de dominio, lo que permite derivar a un humano o a otro sistema antes de gastar tokens en retrieval.
- Activación de aclaraciones: la cabeza `underspecified` (precisión 0,954 en el set de validación) permite pedir al usuario el producto, sustrato o espesor de construcción que falta antes de responder.
- Selección de herramienta interna: distinguir `matno_lookup` de `range_lookup` o `compatibility` permite enrutar a la API de catálogo, a la de compatibilidades o a la de valores de carga.
- Prefiltro en pipelines de soporte técnico: clasificar `installation` frente a `values` ayuda a dirigir la consulta al equipo o base de conocimiento adecuados.
- Enrutamiento multilingüe en mercados DACH y francófonos: una sola instancia cubre de, en, fr e it, lo que simplifica el despliegue en soporte europeo.
- Evaluación de calidad de un asistente: usar las probabilidades del router como señal para auditar qué proporción de consultas reales caen en categorías débiles como `third_party`.

## Benchmarks y rendimiento

Conjunto de validación de 108 preguntas; baselines son Apertus sin ajuste, promptado como router.

| Métrica | Este modelo | Apertus 70B router | Apertus 8B router |
|---|---|---|---|
| Precisión de categoría | 0,917 | 0,806 | 0,769 |
| Precisión de tipo de pregunta (69 técnicas) | 0,841 | 0,652 | 0,478 |
| Fuera de alcance detectado a p ≥ 0,90 (de 39) | 27 | 20 | 6 |
| Técnicas rechazadas erróneamente (de 69) | 1 | 0 | 0 |

Precisión de `underspecified`: 0,954 (93 de 108 preguntas no están infraespecificadas). Latencia: ~0,1 s de mediana en una RTX PRO 6000 en bf16, con ~24 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: unos 24 GB en bf16 para el base de 8B más el adaptador y las cabezas.
- GPU recomendadas: RTX PRO 6000 (medición del autor), A100 40 GB, H100, L40S; en consumer, RTX 4090 de 24 GB al límite en bf16.
- Cabe en GPU consumer de 24 GB en bf16; en cuantizaciones menores no se documenta soporte.
- Despliegue: servidor de Kev (`python -m kev.serve`) con el parche `apertus.patch` y `transformers==5.26.0`; requiere acceso al base `swiss-ai/Apertus-v1.5-8B-base` y el checkpoint convertido en `/w/base15`.
- Latencia y throughput: ~0,1 s de mediana por llamada en RTX PRO 6000; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión categoría | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfs-kev-apertus8b | 8B + LoRA r16 | no disponible | 0,917 | Apache 2.0 | Hugging Face |
| Apertus 8B router (sin ajuste) | 8B | no disponible | 0,769 | no disponible | Hugging Face |
| Apertus 70B router (sin ajuste) | 70B | no disponible | 0,806 | no disponible | Hugging Face |

No se dispone de comparación con otros routers de clasificación de intenciones en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test es optimista: las preguntas de validación provienen del mismo generador que las de entrenamiento y el set es pequeño (108 preguntas); se espera menor precisión con preguntas reales.
- La clase `third_party` es débil: 4 de 8 correctas, las otras 4 clasificadas como `technical`.
- Dominio muy estrecho: solo preguntas sobre fijaciones para cubiertas planas de SFS.
- Las probabilidades no están calibradas por temperatura; el ajuste en dev sugiere una temperatura de ~1,23.
- Los registros de `benchmarks/eval231/` tienen etiquetas de relleno y sus métricas de precisión y calibración no son válidas.
- Es un router, no un filtro de seguridad; no debe ser la única comprobación sobre respuestas técnicas.
- Proyecto de hackathon, no producto oficial de SFS ni de Swiss AI.
- Requiere acceso al modelo base y a una GPU; no se documentan cuantizaciones para hardware menor.

## Enlaces

- Hugging Face: https://huggingface.co/alpine-descent/sfs-kev-apertus8b
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Repositorio del pipeline y del informe técnico: https://github.com/KTFish/alpine-descent
- Framework Kev: https://github.com/jaredpalmer/kev
