# mradermacher/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF

## Resumen

`spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF` es una colección de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `aimeri/spoomplesmaxx-stagemaker-35B-A3B`. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque los metadatos del Hub solo reportan 99.759.009 parámetros de pesos completos, una cifra que no concuerda con la nomenclatura del modelo.

El repositorio contiene únicamente pesos cuantizados en formato GGUF, pensados para su uso con motores de inferencia locales como llama.cpp u Ollama. La model card no aporta información sobre arquitectura, datos de entrenamiento, licencia, idiomas ni benchmarks; se limita a listar el conjunto de cuantizaciones disponibles (desde IQ1_S hasta Q6_K) y a referenciar el modelo original.

Por su tamaño de repositorio (0,4 GB) y la ausencia de documentación técnica, la ficha debe tratarse como una referencia de disponibilidad de pesos más que como una evaluación de capacidades del modelo. Cualquier uso en producción requeriría consultar la ficha del modelo base para obtener datos fiables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B; no confirmada en la model card) |
| Parámetros totales | 35B según nombre del modelo; 99.759.009 según metadatos del Hub (discrepancia no resuelta) |
| Parámetros activos | ~3B (según nomenclatura A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix ponderada) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. La nomenclatura `35B-A3B` sugiere un transformer de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, patrón habitual en modelos tipo MoE de ese rango (por ejemplo, Qwen3-30B-A3B o similares). No obstante, no hay confirmación en la documentación proporcionada.

El proceso de cuantización empleado por mradermacher utiliza cuantizaciones ponderadas con matriz de importancia (imatrix), lo que suele mejorar la calidad de las cuantizaciones de baja precisión (Q2, IQ2, IQ3) respecto a cuantizaciones sin ponderar. La model card indica `quantize_version: 2` y `convert_type: hf`, lo que confirma que los pesos se convirtieron desde un checkpoint en formato Hugging Face. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO, etc.).

## Capacidades

- Generación de texto y razonamiento: capacidades esperables en un modelo de su categoría, pero no documentadas en la model card.
- Generación de código y matemáticas: no confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en equipos con GPU de consumo: las cuantizaciones Q2_K a Q4_K_M permiten ejecutar un modelo de 35B (o el tamaño real que corresponda) en GPUs de 12-24 GB de VRAM mediante llama.cpp u Ollama, útil para prototipado y pruebas sin conexión.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 variantes de cuantización, lo que permite medir el impacto de la precisión (de IQ1_S a Q6_K) en calidad y velocidad sobre una misma tarea.
- Despliegue en entornos con memoria limitada: las variantes IQ2/IQ3 permiten ejecutar el modelo en hardware con poca VRAM, a costa de una pérdida de calidad que debe validarse empíricamente.
- Investigación sobre cuantización con imatrix: útil para estudiar cómo afecta la ponderación por importancia a la perplejidad y a tareas downstream en modelos MoE.
- Generación de texto en pipelines offline: integrable en scripts con llama-cpp-python para tareas de resumen, clasificación o generación por lotes sin dependencia de servicios en la nube.
- Base para ajuste fino o destilación: los pesos GGUF no son adecuados para entrenamiento, pero las cuantizaciones de mayor precisión (Q5_K_M, Q6_K) pueden servir como referencia de inferencia para comparar con adaptadores entrenados sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del tamaño real de los pesos. Para un modelo de 35B, las cuantizaciones Q4_K_M ocupan aproximadamente 20-22 GB, Q5_K_M ~24-26 GB, Q6_K ~28-30 GB, Q3_K_M ~16-18 GB, Q2_K ~13-15 GB e IQ1_S ~7-9 GB. Si los metadatos del Hub (99,7 M de parámetros) fueran correctos, el modelo cabría en cualquier GPU consumer, pero la discrepancia con el nombre impide dar cifras fiables.
- GPU recomendadas: para un 35B en Q4_K_M, se requiere una GPU de 24 GB (RTX 3090/4090) o superior; para Q6_K, A6000, A100 40GB o H100. Las variantes IQ2/IQ3 pueden caber en GPUs de 12-16 GB.
- GPU consumer: sí, en función de la cuantización elegida; las variantes de baja precisión (Q2, IQ2, IQ3) están pensadas para GPUs de 8-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| spoomplesmaxx-stagemaker-35B-A3B (este) | 35B (A3B) según nombre | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base aimeri/spoomplesmaxx-stagemaker-35B-A3B | 35B (A3B) según nombre | no disponible | no disponible | safetensors (probable) | Hugging Face |
| Qwen3-30B-A3B (referencia de categoría) | 30,5B (3,3B activos) | 32K-128K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Mixtral 8x7B (referencia de categoría) | 46,7B (12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa con modelos de referencia de la misma categoría (MoE de ~30-45B) es orientativa: no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Discrepancia de parámetros: el nombre indica 35B-A3B, pero los metadatos del Hub reportan 99.759.009 parámetros de pesos completos. Es imprescindible verificar el tamaño real antes de planificar despliegues.
- Sin licencia declarada: la licencia no está disponible, lo que impide confirmar si se permite uso comercial. Consultar la ficha del modelo base antes de cualquier uso en producción.
- Sin información de idiomas: no se puede garantizar el soporte de castellano ni de otros idiomas.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que no se recomienda su uso en tareas críticas sin evaluación previa.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay documentación sobre mitigaciones.
- Cuantizaciones de baja precisión (IQ1, IQ2): pueden degradar notablemente la calidad y la coherencia; validar siempre la variante elegida frente a Q4_K_M o superior.
- Model card mínima: la ausencia de documentación sobre arquitectura, entrenamiento y alineación limita la trazabilidad y la reproducibilidad.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/spoomplesmaxx-stagemaker-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-stagemaker-35B-A3B
