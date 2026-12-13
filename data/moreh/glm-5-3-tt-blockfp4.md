# moreh/GLM-5.3-TT-BLOCKFP4

## Resumen

GLM-5.3-TT-BLOCKFP4 es una cuantización del modelo base zai-org/GLM-5.3, publicada por el usuario moreh en Hugging Face. Se trata de una conversión de pesos a formato BLOCKFP4 (bloques de 4 bits en coma flotante) combinada con FP8, orientada a reducir el espacio en disco y los requisitos de memoria de un modelo de gran tamaño. El repositorio ocupa 865,5 GB, lo que indica que el modelo original es de escala muy grande y que la cuantización no lo reduce a un tamaño manejable en hardware de consumo.

La etiqueta `glm_moe_dsa` sugiere una arquitectura de mezcla de expertos (MoE) con atención dispersa (DSA, probablemente DeepSeek Sparse Attention o una variante equivalente). El modelo base pertenece a la familia GLM de Zhipu AI (zai-org), aunque la información disponible en esta ficha no incluye la model card original, por lo que muchos detalles técnicos quedan como no disponibles.

La relevancia de esta publicación es doble: por un lado, permite ejecutar un modelo GLM-5.3 con menor huella de memoria mediante cuantización de bloques de 4 bits; por otro, el acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar los pesos. No se han publicado resultados de benchmarks ni documentación adicional en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención dispersa (tag `glm_moe_dsa`); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, pero sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BLOCKFP4 (bloques de 4 bits) y FP8 |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (presumible por el tamaño y el ecosistema, no confirmado) |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que el modelo base es zai-org/GLM-5.3 y que la etiqueta de arquitectura es `glm_moe_dsa`, lo que apunta a un transformer con mezcla de expertos y algún mecanismo de atención dispersa. No se dispone de datos sobre el número total de parámetros, el número de expertos, la dimensión oculta, el número de capas ni la ventana de contexto.

Tampoco hay información sobre el corpus de entrenamiento (número de tokens, composición, proporción de código, matemáticas o multilingüe), ni sobre si se aplicaron técnicas de alineación como RLHF, DPO o variantes. La cuantización BLOCKFP4 es la innovación técnica documentada en este repositorio: agrupa los pesos en bloques y los representa en 4 bits con una escala compartida por bloque, lo que reduce el error de cuantización respecto a una cuantización de 4 bits por tensor. No se especifica el tamaño de bloque ni la estrategia de escalas.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base GLM-5.3, sin detalle publicado en esta ficha.
- Código y matemáticas: no confirmado en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- La cuantización BLOCKFP4 puede degradar ligeramente la calidad respecto al modelo en FP8 o BF16; no se han publicado evaluaciones comparativas.

## Casos de uso

- Despliegue en clústeres con memoria limitada: la cuantización a 4 bits por bloques reduce el peso en memoria frente a FP16, lo que permite servir el modelo en nodos con menos VRAM por GPU, a costa de una posible pérdida de precisión.
- Investigación sobre cuantización: el repositorio sirve como referencia para estudiar el impacto de BLOCKFP4 frente a FP8 en un modelo MoE de gran escala.
- Evaluación comparativa de formatos: permite medir latencia, throughput y calidad frente al modelo base zai-org/GLM-5.3 en las mismas tareas.
- Fine-tuning con QLoRA o adaptadores: al estar cuantizado, puede servir de base para entrenamiento con adaptadores de bajo rango en hardware más modesto, siempre que el framework lo soporte.
- Inferencia por lotes en servidores con múltiples GPU: el tamaño de 865,5 GB exige varios aceleradores; el formato de 4 bits facilita repartir el modelo entre GPUs.
- Pruebas de integración en pipelines propietarios: al ser un modelo con licencia `other` y acceso restringido, encaja en entornos corporativos que ya hayan aceptado las condiciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 865,5 GB, por lo que la inferencia requiere al menos ese espacio en memoria distribuida, más overhead de activaciones y KV cache.
- GPU recomendadas: no es viable en una sola GPU consumer; se necesitan múltiples A100 80 GB, H100 80 GB o H200. El número exacto de tarjetas depende del paralelismo y de la longitud de contexto.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en configuraciones de 2-4 tarjetas consumer.
- Opciones de despliegue: vLLM, TGI o SGLang si soportan el formato BLOCKFP4; llama.cpp y Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-TT-BLOCKFP4 | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| zai-org/GLM-5.3 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos; no es un modelo de uso libre inmediato.
- Licencia `other`: las condiciones concretas de uso comercial no están detalladas en la información disponible y deben consultarse en el repositorio.
- Tamaño prohibitivo: 865,5 GB hacen inviable el despliegue en hardware de consumo y exigen infraestructura multi-GPU.
- Riesgo de degradación por cuantización: BLOCKFP4 puede introducir pérdida de precisión frente a FP8 o BF16; no hay evaluaciones publicadas.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas: no disponibles en la información proporcionada.
- Sin benchmarks: no se puede verificar el rendimiento real frente al modelo base ni frente a alternativas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/moreh/GLM-5.3-TT-BLOCKFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
