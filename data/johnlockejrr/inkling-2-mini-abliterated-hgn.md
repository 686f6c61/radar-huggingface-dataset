# johnlockejrr/Inkling-2-Mini-abliterated-HGN

## Resumen

Inkling-2-Mini-abliterated-HGN es una variante cuantizada y "abliterada" (sin mecanismos de rechazo) del modelo Inkling-2-Mini, publicada por el usuario johnlockejrr en Hugging Face. El modelo parte de la cadena de derivados orcarouter/Inkling-2-Mini-abliterated y peonist-ai/halogen-inkling-2-mini, y se distribuye en formato halogen, una librería de inferencia orientada específicamente a hardware AMD con arquitectura Strix Halo (iGPU gfx1151) y stack ROCm. La ficha se centra en el modelo tal y como aparece publicado, con los datos disponibles en la información proporcionada.

Se trata de un modelo de tipo MoE (Mixture of Experts) según las etiquetas del repositorio, con un tamaño de repositorio de 18,7 GB, lo que sugiere pesos cuantizados de un modelo de decenas de miles de millones de parámetros. El interés práctico radica en su combinación de tres factores poco habituales: cuantización optimizada para iGPU AMD, eliminación de capas de rechazo (abliteration) y una licencia Apache 2.0 permisiva. No obstante, la información pública disponible es muy limitada: no se detallan parámetros exactos, longitud de contexto, idiomas ni resultados de benchmarks.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según etiquetas del repositorio; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Formato halogen (cuantización propia del stack halogen); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Halogen (librería `halogen`); no se indica GGUF ni safetensors en la información disponible |
| Tamaño del repositorio | 18,7 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini, peonist-ai/halogen-inkling-2-mini, orcarouter/Inkling-2-Mini-abliterated |
| Acceso | Restringido (gated) |
| Librería | halogen |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Inkling-2-Mini y que su arquitectura es MoE, según las etiquetas `moe` e `inkling2_loop`. La etiqueta `inkling2_loop` sugiere algún tipo de mecanismo de bucle o iteración interna en el cómputo, aunque no se dispone de documentación técnica que lo confirme. El repositorio deriva de una cadena de modelos: el original thinkingmachines/Inkling-2-Mini, una versión halogen de peonist-ai y una versión abliterated de orcarouter, sobre la que se aplica la cuantización halogen final.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La etiqueta `abliterated` indica que se han eliminado o neutralizado los mecanismos de rechazo del modelo base, técnica habitual consistente en proyectar fuera las direcciones de activación asociadas a comportamientos de negativa. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en modo conversacional y de continuación, según el pipeline `text-generation`.
- Razonamiento y generación de código: capacidades esperables en un modelo de su familia, pero no confirmadas por documentación disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Modo "uncensored": por la abliteration aplicada, el modelo no presenta los rechazos típicos del modelo base ante solicitudes sensibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el formato halogen y las etiquetas `strix-halo`, `gfx1151` y `rocm` indican que el modelo está pensado para ejecutarse en iGPU AMD con ROCm, lo que lo hace adecuado para estaciones de trabajo o mini-PCs con APU Strix Halo sin GPU dedicada.
- Investigación sobre abliteration: permite estudiar el efecto de la eliminación de mecanismos de rechazo en un modelo MoE, comparando respuestas frente al modelo base thinkingmachines/Inkling-2-Mini.
- Generación de texto creativo sin filtros: para aplicaciones de escritura creativa o roleplay donde se requiere ausencia de negativas del modelo, con la advertencia de que el contenido generado no está moderado.
- Evaluación de cuantizaciones halogen: sirve como caso de prueba para medir la pérdida de calidad de la cuantización halogen frente a los pesos originales en tareas de generación de texto.
- Prototipado de pipelines de text-generation en entornos AMD: al integrarse con la librería `halogen`, puede usarse para validar flujos de inferencia en ROCm antes de desplegar modelos mayores.
- Experimentación académica con modelos MoE de acceso restringido: al requerir aceptación de condiciones, es adecuado para entornos de investigación controlados que necesiten un modelo permisivo en licencia (Apache 2.0) y sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos en el formato halogen; no se dispone de estimaciones por nivel de cuantización.
- GPU recomendadas: hardware AMD con ROCm, en particular iGPU Strix Halo (gfx1151) según las etiquetas del repositorio. No se indica compatibilidad con NVIDIA ni con CUDA.
- ¿Cabe en GPU de consumo? No disponible; el tamaño de 18,7 GB supera la VRAM de la mayoría de GPUs de consumo, aunque podría caber en GPUs con 24 GB o más si el formato lo permite.
- Opciones de despliegue: librería `halogen` (según el campo `library` del repositorio). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-HGN | no disponible (MoE) | no disponible | Apache 2.0 | Halogen | Cuantizado para AMD Strix Halo, abliterated |
| orcarouter/Inkling-2-Mini-abliterated | no disponible | no disponible | no disponible | no disponible | Modelo base directo de esta variante, abliterated |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original de la familia |
| peonist-ai/halogen-inkling-2-mini | no disponible | no disponible | no disponible | Halogen | Versión halogen previa a la abliteration |

No se dispone de datos suficientes para comparar rendimiento, parámetros o contexto con alternativas de otras familias.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sensible sin moderación; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no evaluado; se desconoce el impacto de la cuantización halogen y de la abliteration en la fidelidad factual.
- Idiomas soportados no documentados: no se puede garantizar un buen rendimiento fuera del inglés.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado o en producción.
- Compatibilidad limitada: el formato halogen y las etiquetas ROCm/AMD sugieren que no funciona en stacks estándar como llama.cpp o vLLM sin conversión.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el usuario.
- Información técnica muy escasa: no hay datos de entrenamiento, benchmarks ni parámetros, lo que dificulta la evaluación rigurosa antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-abliterated-HGN
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión halogen previa: https://huggingface.co/peonist-ai/halogen-inkling-2-mini
- Versión abliterated base: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
