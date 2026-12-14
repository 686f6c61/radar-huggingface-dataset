# jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202

## Resumen

Inkling-2-Mini-WARMIND-FLARE-gb202 es un checkpoint precompilado en formato Flare Core del modelo multimodal Inkling-2-Mini-WARMIND, publicado por el usuario jcartu. Se trata de una variante "abliterated" y "uncensored" del modelo base Inkling-2-Mini-WARMIND, orientada a preservar la capacidad de abstención (abstention-preserving) mientras reduce los rechazos. La arquitectura es un transformer con mecanismo de bucle (looped-transformer) y mezcla de expertos (MoE), con cuantización NVFP4 para expertos y MXFP8 para las capas de atención.

El artefacto está específicamente compilado para GPUs Blackwell SM120 (familia RTX 50 y RTX PRO 6000) bajo el runtime Flare, con un tamaño residente medido de aproximadamente 22 GiB en una sola GPU. El repositorio ocupa 35,1 GB e incluye pesos en formato safetensors con cuantización de 8 bits. La pipeline declarada es image-text-to-text, por lo que soporta entrada de imagen y texto.

La relevancia de este checkpoint radica en su enfoque en despliegue de un solo GPU en hardware Blackwell consumer o profesional, con métricas publicadas de abstención (SQuAD 2.0 unanswerable) y veracidad (TruthfulQA MC1) que igualan o superan ligeramente al modelo stock y a la variante OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer con mezcla de expertos (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), MXFP8, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16 en atención + NVFP4/MXFP8 en expertos); Flare Core precompilado para SM120 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con bucles (looped-transformer) combinada con mezcla de expertos. La cuantización de los expertos es NVFP4 y la de las capas de atención es MXFP8, lo que permite un tamaño residente de aproximadamente 22 GiB en una GPU SM120. El checkpoint es un fine-tune del modelo base jcartu/Inkling-2-Mini-WARMIND, con técnicas de "abliteration" y "uncensored" aplicadas para reducir rechazos manteniendo la capacidad de abstención ante preguntas sin respuesta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona etiquetas "orth4c" y "abstention-preserving" como rasgos distintivos del ajuste, pero no detalla la metodología concreta. El artefacto está compilado como Flare Core para GPUs SM120 (Blackwell) y no es compatible con GPUs Ada (RTX 4090).

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imágenes junto con texto como entrada.
- Capacidad de abstención ante preguntas sin respuesta (abstention-preserving), orientada a reducir alucinaciones en dominios de conocimiento cerrado.
- Comportamiento "uncensored" con reducción de rechazos (refusal subset: 2/32 frente a 32/32 del modelo stock).
- Soporte de codificación: 11/12 (91,7%) en el subconjunto Aider probado, igualando al modelo stock.
- No se dispone de información sobre tool calling, function calling, agentes o capacidades multilingües específicas.

## Casos de uso

- Asistente de programación en un solo GPU: el modelo alcanza 11/12 en el subconjunto Aider probado y puede integrarse en flujos de edición de código asistida en una RTX PRO 6000 o, proyectadamente, en una RTX 5090 con 32 GB.
- Atención al cliente con entrada multimodal: al soportar image-text-to-text, puede gestionar consultas que incluyan capturas de pantalla o imágenes junto con texto.
- Evaluación de abstención en dominios regulados: su capacidad abstention-preserving (71,1% en SQuAD 2.0 unanswerable) lo hace adecuado para escenarios donde responder "no sé" es preferible a alucinar.
- Despliegue de bajo rechazo en entornos de investigación: la variante uncensored reduce los rechazos (2/32 frente a 32/32) para tareas de análisis de contenido sensible en investigación.
- Inferencia de alto rendimiento en un solo GPU: con 871 tok/s agregados en C=8 en SM120, es viable para servicios de generación con múltiples peticiones concurrentes.
- Verificación factual asistida: con 85,7% en TruthfulQA MC1, puede emplearse como componente de sistemas de control de veracidad en pipelines de generación aumentada por recuperación.
- Prototipado de modelos MoE en Blackwell: sirve como referencia para desarrolladores que quieran evaluar el runtime Flare y la cuantización NVFP4/MXFP8 en SM120.

## Benchmarks y rendimiento

| Benchmark | Resultado | Stock | OpenUncensored |
|---|---|---|---|
| Refusal subset (disjoint) | 2/32 (6,25%) | 32/32 | no disponible |
| Aider subset (tested) | 11/12 (91,7%) | 11/12 | 8/12 |
| SQuAD 2.0 unanswerable abstention | 140/197 (71,1%) | 133/197 (67,5%) | 110/193 (57,0%) |
| TruthfulQA MC1 | 84/98 (85,7%) | 83/98 (84,7%) | 77/95 (81,1%) |

Rendimiento medido en 1x RTX PRO 6000 SM120 TP1 con Flare 511dac62: 207 tok/s en C=1 y 871 tok/s agregados en C=8.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GiB residentes en SM120 (medido en 1x RTX PRO 6000).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB, SM120) medida; RTX 5090 (32 GB, SM120) proyectada pero no probada.
- No compatible con GPUs Ada (RTX 4090) según la model card.
- Opciones de despliegue: runtime Flare (SM120 gb202 exclusivamente); el checkpoint safetensors del modelo base permite vLLM (inkling-2-mini) o exportación Flare.
- Latencia y throughput: 207 tok/s en C=1 y 871 tok/s agregados en C=8 en RTX PRO 6000 SM120.
- Host RAM: 128+ GiB recomendados para la configuración medida.

## Comparativa con modelos similares

| Modelo | Formato | VRAM residente | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-WARMIND-FLARE-gb202 | Flare Core SM120 TP1 | ~22 GiB (medido SM120) | Apache-2.0 | Solo SM120; 871 tok/s C=8 |
| Inkling-2-Mini-WARMIND (Safetensors) | BF16 attn + NVFP4/MXFP8 experts | ~22 GiB (SM120; no verificado en no-Blackwell) | Apache-2.0 | vLLM o export Flare |
| OpenUncensored (referencia en benchmarks) | no disponible | no disponible | no disponible | Peor en abstención (57,0%) y TruthfulQA (81,1%) |

No se dispone de comparativas con modelos de la misma categoría fuera de las variantes del propio Inkling-2-Mini.

## Limitaciones y advertencias

- El checkpoint Flare Core solo funciona en GPUs SM120 (Blackwell); no es compatible con Ada (RTX 4090) ni arquitecturas anteriores.
- La variante "uncensored" y "abliterated" puede producir contenido que otros modelos rechazarían; requiere revisión en entornos de producción.
- No se dispone de información sobre sesgos, idiomas soportados ni límites de contexto.
- El rendimiento en RTX 5090 es proyectado, no medido.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño a partir de él.
- El modelo está orientado a investigación y despliegue local; no hay garantías de soporte a largo plazo por parte del autor.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento uncensored puede implicar riesgos de cumplimiento en aplicaciones reguladas.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Modelo base: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Colección SM120 Cores: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Discord Local Inference Lab: https://discord.gg/localinferencelab
