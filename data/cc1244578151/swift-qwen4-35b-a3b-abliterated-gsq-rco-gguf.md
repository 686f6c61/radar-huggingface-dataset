# cc1244578151/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen
Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantización GGUF experimental de un modelo MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, derivado de Qwen4 y publicado por el usuario cc1244578151. El modelo base es ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF, y esta variante aplica una modificación "abliterated" (eliminación de direcciones de rechazo en el espacio de activaciones) junto con un esquema de cuantización mixta denominado GSQ-RCO y técnicas de "tensor transplant".

La relevancia de esta ficha es limitada pero informativa: se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, orientado a usuarios de llama.cpp que buscan variantes sin filtros de seguridad de un modelo Qwen4 de arquitectura MoE. El repositorio ocupa 54,5 GB y se distribuye en ficheros GGUF divididos, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con soporte de MTP (multi-token prediction) segun tags |
| Parametros totales | 35B (aproximadamente 35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones, segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con esquema GSQ-RCO de precision mixta; se observa al menos una variante IQ3_XXS en el nombre de fichero |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de transformer con mezcla de expertos (MoE), con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. Los tags indican soporte de MTP (multi-token prediction), una técnica de decodificación especulativa que predice varios tokens por paso para aumentar el throughput. La variante "abliterated" implica una intervención post-entrenamiento que elimina direcciones de activación asociadas al rechazo, un procedimiento habitual en modelos derivados de Qwen para reducir negativas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El esquema GSQ-RCO y el "tensor transplant" son técnicas de cuantización y fusión de pesos propias de la comunidad, sin documentación técnica detallada en la información proporcionada.

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento y conversación multi-turno (capacidad inferida de la arquitectura Qwen4, no verificada en la ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a en y zh según los tags.
- Capacidad especial: variante "abliterated" sin filtros de rechazo; MTP para decodificación especulativa.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso
- Experimentación con cuantizaciones GGUF: el modelo sirve para evaluar el esquema GSQ-RCO y la precisión mixta en llama.cpp, comparando calidad y tamaño frente a cuantizaciones estándar Q4_K_M o IQ3_XXS.
- Despliegue local en hardware de gama alta: con 35B totales y 3B activos, puede ejecutarse en GPUs consumer de 24 GB con cuantizaciones agresivas (IQ3_XXS) para tareas de generación de texto en inglés y chino.
- Investigación sobre "abliteration": útil para estudiar cómo afecta la eliminación de direcciones de rechazo a la calidad y seguridad del modelo en entornos controlados.
- Generación de texto bilingüe en/zh: aplicable a traducción o redacción en esos dos idiomas, aunque sin garantías de calidad por la falta de benchmarks.
- Pruebas de decodificación especulativa con MTP: permite medir el impacto de multi-token prediction en throughput dentro de llama.cpp.
- Prototipado de pipelines de inferencia con modelos MoE: sirve para validar infraestructura de serving (llama.cpp, Ollama) antes de pasar a modelos más estables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 54,5 GB en total (múltiples ficheros GGUF); una cuantización IQ3_XXS de 35B se sitúa aproximadamente en 15-18 GB, aunque no se confirma el tamaño exacto por fichero.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090) para cuantizaciones agresivas.
- Cabe en consumer GPU: probablemente en RTX 4090 con IQ3_XXS; no confirmado.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | GGUF, 0 descargas |
| Qwen4-35B-A3B (base, no abliterated) | 35B (3B activos) | no disponible | Apache-2.0 | no disponible en la información |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (3B activos) | no disponible | no disponible | referenciado en la model card |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B (3B activos) | no disponible | no disponible | referenciado en la model card |

## Limitaciones y advertencias
- Modelo experimental con cero descargas y cero likes: sin validación comunitaria.
- La variante "abliterated" elimina filtros de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o dañino; no apto para producción sin capas de moderación.
- Riesgo de alucinación no evaluado; sin benchmarks publicados.
- Idiomas limitados a inglés y chino; sin soporte documentado de español.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones de contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las técnicas de cuantización pueden tener condiciones adicionales no documentadas.
- Esquema GSQ-RCO y "tensor transplant" sin documentación técnica: riesgo de incompatibilidades con versiones de llama.cpp.
- El nombre del fichero sugiere cuantización IQ3_XXS, con pérdida de calidad potencial frente a cuantizaciones mayores.

## Enlaces
- Hugging Face: https://huggingface.co/cc1244578151/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
