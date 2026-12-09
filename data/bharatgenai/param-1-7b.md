# bharatgenai/Param-1-7B

## Resumen

Param-1-7B es un modelo de lenguaje causal publicado por BharatGen, una iniciativa india de IA generativa centrada en modelos multilingües para el subcontinente. A pesar del sufijo "7B" en su nombre, los pesos en formato safetensors suman 6.672.999.936 parámetros, por lo que se trata de un modelo de aproximadamente 6,7 mil millones de parámetros. El identificador interno de arquitectura es `param1MoE`, lo que sugiere una arquitectura de mezcla de expertos, aunque la información pública disponible no detalla el número de expertos ni los parámetros activos por token.

El modelo está etiquetado para generación de texto y soporta un conjunto amplio de lenguas indias: hindi, inglés, asamés, bengalí, guyaratí, maithili, canarés, malabar, maratí, nepalí, oriya, sánscrito, sindhi, tamil, telugu y panyabí. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en la escasez de modelos abiertos con cobertura real de lenguas indias de bajos recursos y en su encaje dentro del ecosistema BharatGen, orientado a soberanía tecnológica lingüística en India. La información pública sobre entrenamiento, benchmarks y detalles de arquitectura es, sin embargo, muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con arquitectura identificada como `param1MoE` (mezcla de expertos; número de expertos no disponible) |
| Parametros totales | 6.672.999.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | hi, en, as, bn, gu, mai, kn, ml, mr, ne, or, sa, sd, ta, te, pa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

La etiqueta `param1MoE` y el campo `custom_code` en transformers indican que el modelo requiere código personalizado para cargarse y que su diseño interno se basa en mezcla de expertos. No obstante, no se ha publicado en la información disponible el número de expertos, la estrategia de enrutamiento, la dimensión oculta, el número de capas ni la longitud de contexto nativa. Tampoco se detallan los datos de entrenamiento: número de tokens, composición del corpus, proporción por idioma, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO.

La innovación principal declarada es la cobertura multilingüe de 16 lenguas indias, un aspecto poco frecuente en modelos abiertos de este tamaño. El repositorio ocupa 13,4 GB, coherente con pesos en precisión bf16/fp16 para ~6,7 mil millones de parámetros. Cualquier detalle adicional sobre tokenizador, atención o decodificación especulativa debe consultarse en la model card del repositorio, que no está incluida en la información proporcionada.

## Capacidades

- Generación de texto causal en hindi, inglés y 14 lenguas indias adicionales.
- Comprensión y generación multilingüe con mezcla de script devanagari, latino y otras escrituras índicas.
- Etiquetado como `text-generation`, orientado a tareas de continuación y respuesta.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Modo thinking, visión o audio: no disponible en la información.
- Capacidad de código y matemáticas: no documentada explícitamente.

## Casos de uso

- Atención al cliente en lenguas indias: el modelo puede gestionar conversaciones en hindi, bengalí, tamil o telugu, lo que permite desplegar un único sistema para varios estados lingüísticos de India sin depender de traducciones intermedias.
- Generación de contenido editorial regional: redacción de artículos, resúmenes y comunicados en lenguas como maratí, guyaratí o panyabí, aprovechando la cobertura nativa del modelo.
- Traducción asistida entre inglés y lenguas indias: uso como motor de parafraseo o post-edición en flujos de localización, dado su entrenamiento declarado en ambos extremos del par.
- Asistentes educativos: generación de explicaciones y material de estudio en lenguas medianas y de bajos recursos como maithili, oriya o sánscrito, donde hay pocos modelos abiertos disponibles.
- Procesamiento de documentos administrativos: resumen y extracción de información en hindi e inglés para digitalización de trámites, gracias a la licencia Apache 2.0 que permite uso institucional.
- Investigación en lingüística computacional: banco de pruebas para estudiar el comportamiento de arquitecturas MoE en lenguas morfológicamente ricas y con escasez de corpus.
- Moderación y clasificación de contenido: generación de etiquetas y respuestas controladas en múltiples lenguas indias dentro de pipelines de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 13-14 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB de pesos; en 4 bits, en torno a 4 GB, aunque no se distribuyen GGUF oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) viable en bf16 para una sola instancia.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 16 GB como RTX 4080 o A4000; en 12 GB requiere cuantización agresiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; vLLM, TGI o llama.cpp requerirían soporte específico de la arquitectura `param1MoE`, no confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Param-1-7B | 6,67 B | no disponible | 16 lenguas indias + inglés | Apache 2.0 | Gated |
| Sarvam-1 (Sarvam AI) | no disponible | no disponible | lenguas indias | no disponible | no disponible |
| OpenHathi (Sarvam AI) | ~7 B | no disponible | hindi + inglés | no disponible | público |
| Airavata (AI4Bharat) | ~7 B | no disponible | hindi + inglés | no disponible | público |

La comparación cuantitativa con alternativas indias equivalentes no está disponible en la información proporcionada; los datos de Sarvam-1, OpenHathi y Airavata deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Arquitectura con `custom_code`: la carga exige `trust_remote_code=True`, lo que implica ejecutar código del autor y revisarlo antes de usarlo en producción.
- Ausencia de benchmarks públicos: no hay evidencia cuantitativa de calidad por idioma ni comparaciones con modelos equivalentes.
- Riesgo de alucinación: sin datos de evaluación ni de alineación (RLHF/DPO) documentados, el riesgo de generación factual incorrecta es alto, especialmente en lenguas de bajos recursos.
- Cobertura desigual por idioma: la lista de 16 lenguas no garantiza calidad homogénea; es probable que hindi e inglés estén sobrerrepresentados frente a maithili, sánscrito o sindhi.
- Longitud de contexto desconocida: limita el diseño de aplicaciones con documentos largos o conversaciones multi-turno extensas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated y las obligaciones de atribución.
- Sin variantes GGUF ni cuantizaciones oficiales: el despliegue en hardware de consumo requiere convertir pesos y validar la arquitectura MoE manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/Param-1-7B
- BharatGen (organización): https://huggingface.co/bharatgenai
- Iniciativa BharatGen: no disponible en la información proporcionada
- Paper técnico: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
