# kindlingai/ornith-1.5-9b-exlr8-k2-k3-k4

## Resumen

Ornith-1.5-9B · exlr8 (K2/K3/K4) es una cuantización del modelo base ornith-ai/Ornith-1.5-9B, publicada por kindlingai. No se trata de un modelo entrenado desde cero, sino de una recodificación de los pesos del modelo original en el formato exlr8, un esquema de compresión basado en retículas (trellis) desarrollado por KindlingAI. El resultado son tres variantes de anchura de bits (2, 3 y 4 bits) que se seleccionan en tiempo de carga mediante un manifiesto, manteniendo en BF16 las partes sensibles: embeddings, LM head, normas, la torre de visión y la cabeza MTP.

El modelo base emplea la arquitectura qwen3_5, con 32 capas de texto y 200 capas lineales en total (atención, atención lineal y MLP), según indica la model card. Esta ficha describe la versión cuantizada, cuyo interés principal es reducir el peso de los pesos de texto de los aproximadamente 17-18 GB en BF16 a entre 5,82 GB (K2) y 7,54 GB (K4), a costa de una degradación medible en perplejidad y acuerdo top-1 frente al modelo de referencia.

La relevancia de esta publicación es doble: por un lado, ofrece una alternativa de despliegue con menor huella de memoria para un modelo de 9B de parámetros; por otro, sirve como caso de estudio de un formato de cuantización poco habitual (trellis con codebook pmcgx) que exige loaders específicos y que, en el momento de la publicación, no cuenta con recetas de servicio publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer con atención, atención lineal y MLP; 32 capas de texto, 200 capas lineales) |
| Parametros totales | 9B (según nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 trellis a 2, 3 y 4 bits (K2, K3, K4) sobre pesos de texto; BF16 en embeddings, LM head, normas, torre de visión y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (dense/exlr8-dense-000..031.safetensors, exlr8-vocab.safetensors, exlr8-extra-vision.safetensors, exlr8-extra-mtp.safetensors) + manifiestos JSON |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B sigue la arquitectura qwen3_5, que combina capas de atención estándar con capas de atención lineal y MLP. La model card de la cuantización especifica que las 200 capas lineales de sus 32 capas de texto se almacenan como codificaciones trellis de 2, 3 y 4 bits en formato exlr8 con codebook pmcgx. Cada matriz se guarda en las tres anchuras y un manifiesto elige la anchura en el momento de la carga. Las partes no lineales (embeddings, LM head, normas finales, torre de visión y cabeza MTP de una capa) permanecen en BF16.

No se detalla en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). Respecto al proceso de cuantización, la calibración empleó aproximadamente 2 millones de tokens y la evaluación se realizó sobre 16 filas retenidas (32.752 tokens, disjuntas de la calibración, solo texto). Los loaders deben seguir las reglas del codebook pmcgx descritas en FORMAT.md, donde los valores del codebook se redondean a FP8 E4M3 antes de aplicar los vectores laterales.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Ornith-1.5-9B, aunque degradadas de forma medible según la anchura elegida (K2, K3 o K4).
- Procesamiento de visión: la torre de visión y el merger se conservan en BF16, por lo que el modelo mantiene capacidad multimodal de entrada de imagen.
- Cabeza MTP (multi-token prediction): se conserva en BF16 la cabeza nativa de una capa, lo que sugiere soporte de decodificación especulativa o predicción multi-token.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue con memoria reducida en GPUs de consumo: la variante K2 reduce los pesos de texto a 5,82 GB (7,21 GB con extras), lo que permite cargar el modelo en GPUs con 12-16 GB de VRAM, algo inviable con los pesos BF16 completos.
- Evaluación de formatos de cuantización trellis: investigadores que estudien esquemas exlr8 pueden usar este repositorio como referencia para medir el compromiso entre anchura de bits, perplejidad y acuerdo top-1 frente a BF16.
- Prototipado de pipelines multimodales: al conservar la torre de visión en BF16, el modelo sirve para experimentar con tareas de imagen-texto en entornos con recursos limitados, asumiendo la pérdida de calidad de los pesos de texto cuantizados.
- Servicio de generación de texto en entornos con restricciones de VRAM: la variante K4 (7,54 GB de pesos de texto, 8,94 GB con extras) ofrece el mejor equilibrio calidad-tamaño de las tres y puede desplegarse en GPUs de 16-24 GB.
- Investigación sobre decodificación especulativa: la presencia de la cabeza MTP en BF16 permite experimentar con técnicas de predicción multi-token sobre un modelo cuantizado.
- Comparación de anchuras en producción: el mecanismo de manifiestos permite cambiar entre K2, K3 y K4 sin recodificar, útil para ajustar latencia y calidad según la carga del servicio.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de la cuantización frente a BF16, medidas por token sobre 16 filas retenidas (32.752 tokens, solo texto):

| Anchura | Manifiesto | Pesos de texto | Con extras | KL vs BF16 | Acuerdo top-1 | PPL | Error mediano de Hessian |
|---|---|---:|---:|---:|---:|---:|---:|
| K2 | manifests/exlr8-manifest-k2.json | 5,82 GB | 7,21 GB | 0,3244 | 77,8% | 8,528 | 0,0200 |
| K3 | manifests/exlr8-manifest-k3.json | 6,68 GB | 8,08 GB | 0,1011 | 87,8% | 7,257 | 0,0049 |
| K4 | manifests/exlr8-manifest-k4.json | 7,54 GB | 8,94 GB | 0,0360 | 92,8% | 7,102 | 0,0013 |
| BF16 (referencia) | — | — | — | — | — | 7,0586 | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de texto ocupan 5,82 GB (K2), 6,68 GB (K3) y 7,54 GB (K4); con extras (vocab, visión, MTP) ascienden a 7,21 GB, 8,08 GB y 8,94 GB respectivamente. A ello hay que sumar la memoria de activaciones y caché KV, no cuantificada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: la variante K2 (7,21 GB con extras) podría caber en GPUs de 12 GB o más; K4 (8,94 GB con extras) requiere al menos 12-16 GB, sin contar activaciones.
- Opciones de despliegue: el formato exlr8 requiere loaders específicos que sigan las reglas del codebook pmcgx; la model card indica que las recetas de servicio (vLLM, llama.cpp, Ollama, TGI, etc.) no están publicadas todavía.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B exlr8 K2/K3/K4 (este) | 9B | no disponible | MIT | safetensors exlr8 | Cuantización trellis con manifiestos; pesos de texto 5,82-7,54 GB |
| Ornith-1.5-9B (BF16, base) | 9B | no disponible | MIT | safetensors BF16 | Referencia de calidad; PPL 7,0586 |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 9B | no disponible | MIT | no disponible | No se dispone de datos de estas variantes en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Degradación de calidad medible: incluso en K4 el acuerdo top-1 frente a BF16 es del 92,8% y la perplejidad sube de 7,0586 a 7,102; en K2 el acuerdo cae al 77,8% y la PPL sube a 8,528, lo que puede afectar tareas sensibles a la precisión.
- Requiere loaders específicos: el formato exlr8 con codebook pmcgx no es compatible con herramientas estándar; es necesario implementar las reglas de FORMAT.md, y las recetas de servicio no están publicadas.
- Idiomas soportados no documentados: la model card no especifica la cobertura lingüística, por lo que no puede garantizarse un rendimiento multilingüe concreto.
- Contexto no documentado: no se indica la longitud máxima de contexto, lo que dificulta planificar despliegues con ventanas largas.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del modelo base, potencialmente agravado por la cuantización.
- Sesgos: no documentados en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros.
- Sin benchmarks de tareas: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que la evaluación de capacidades prácticas queda pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kindlingai/ornith-1.5-9b-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
