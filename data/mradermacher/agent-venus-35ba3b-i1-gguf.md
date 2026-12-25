# mradermacher/Agent-Venus-35BA3B-i1-GGUF

## Resumen

Agent-Venus-35BA3B-i1-GGUF es una recopilación de cuantizaciones GGUF (generadas con imatrix ponderada) del modelo base Arun63/Agent-Venus-35BA3B, publicada por el usuario mradermacher. El identificador del modelo sugiere una arquitectura MoE con unos 35.000 millones de parámetros activos, aunque los metadatos del Hub registran 56.376.690.560 parámetros totales de pesos completos (el repositorio ocupa 289,1 GB en todas sus variantes cuantizadas).

El propósito de este repositorio es facilitar el despliegue local del modelo mediante llama.cpp y runners compatibles (Ollama, LM Studio, etc.), ofreciendo un abanico amplio de niveles de cuantización que van desde Q2_K hasta Q6_K e IQ1_S hasta IQ3_XXS, lo que permite ajustar el uso de memoria en función del hardware disponible. La model card apenas aporta documentación más allá de la lista de cuantizaciones generadas.

La relevancia actual reside en el ecosistema de cuantizaciones con imatrix, que mejora la calidad de compresión frente a las cuantizaciones estándar sin calibración. Sin embargo, la ausencia de licencia declarada, de idiomas soportados y de benchmarks publicados limita la evaluación rigurosa del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | no disponible (el nombre sugiere ~35B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors HF) |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura del modelo base más allá de las inferencias a partir del nombre (prefijo "35BA3B", típico de denominaciones MoE con número de parámetros activos) y de los metadatos de cuantización: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`. El modelo fue convertido a GGUF desde pesos HF (probablemente safetensors) y posteriormente cuantizado con imatrix ponderada.

No se dispone de detalles sobre datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas. La única información funcional es que el modelo está etiquetado como "conversational" en los tags del Hub y que la conversión procede del repositorio Arun63/Agent-Venus-35BA3B.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints estándar (tag "endpoints_compatible"), lo que facilita su uso en APIs compatibles con OpenAI.
- Ejecución en llama.cpp y entornos GGUF compatibles.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Chat conversacional local: desplegar el modelo con llama.cpp u Ollama para satisfacer casos de chatbots en hardware propio, usando las cuantizaciones Q4_K_M o Q5_K_M como equilibrio calidad/memoria habitual.
- Investigación sobre cuantización con imatrix: el repositorio permite comparar la calidad de distintas cuantizaciones (desde IQ2_XXS hasta Q6_K) sobre un mismo modelo base para estudiar la degradación por compresión.
- Servicios de API compatible con OpenAI: el tag `endpoints_compatible` permite exponer el modelo mediante servidores como llama-server o vLLM (si admite GGUF), integrándolo en pipelines existentes sin cambios de cliente.
- Evaluación de modelos MoE de gran tamaño en local: el prefijo 35BA3B sugiere un modelo con menos parámetros activos que totales, útil para experimentar con efficiency de inferencia en GPUs de gama alta de consumo (dependiendo de la cuantización elegida).
- Set de pruebas de conversación en laboratorio: al ser una cuantización conversacional, puede emplearse para evaluar la coherencia multi-turno cara a producción antes de adoptar el modelo base en fp16/bf16.
- Benchmarking de cuantizaciones para un equipo dado: con el elevado número de variantes publicadas (23 tipos), permite medir throughput y perplexity en distintos formatos (Q4_0, Q4_K_M, IQ* etc.) sobre la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (en función de los 56,38B parámetros totales): aproximadamente 12-14 GB en Q2_K/IQ2, 16-20 GB en IQ3/Q3_K, 28-34 GB en Q4_K_M, 40-45 GB en Q5_K_M y ~48-55 GB en Q6_K. Los cálculos son estimaciones basadas en el tamaño típico de los formatos GGUF; no hay datos oficiales del repo.
- GPU recomendadas: A100 80GB, H100, L40S o varias RTX 4090 enlazadas para cuantizaciones >= Q4_K_M. Para cuantizaciones bajas (Q2/IQ2) puede encajar en GPUs consumer de 24 GB o en configuraciones CPU+RAM.
- Cabe en consumer GPU: sí con cuantizaciones bajas/moderadas en RTX 3090/4090 24GB (Q2_K/IQ3), o con offload a RAM usando llama.cpp con `-ngl`.
- Opciones de despliegue: llama.cpp, Ollama (importando GGUF), llama-server (endpoint compatible OpenAI), LM Studio; soporte de vLLM no garantizado para todos los formatos splitted/imatrix.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-i1-GGUF | 56,38B totales (activos no disponibles) | no disponible | no disponible | GGUF (23 cuants) | Cuantizaciones imatrix de Arun63/Agent-Venus-35BA3B |
| Mixtral 8x7B (referencia MoE ~47B) | 46,7B totales / 12,9B activos | 32K | Apache 2.0 (modelo base Mistral) | GGUF, safetensors | Punto de comparación habitual para MoE conversacional |
| DeepSeek-MoE 16B (referencia) | 16,4B totales / 2,8B activos | 4K | Licencia propia | GGUF, safetensors | Menor tamaño, referencia MoE eficiente |

La comparación es limitada porque la información del modelo es escasa: no se conocen arquitectura, contexto ni licencia. Los modelos de referencia se incluyen por categoría MoE/conversacional.

## Limitaciones y advertencias

- Licencia no declarada: no está claro si permite uso comercial; conviene consultar el repositorio original Arun63/Agent-Venus-35BA3B antes de producción.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano u otras lenguas.
- Longitud de contexto no disponible: no se recomienda asumir ventanas largas sin validación previa.
- Riesgo de degradación por cuantización: las versiones IQ1_S, IQ1_M, IQ2_* y Q2_* pueden sufrir pérdida significativa de calidad; verificar con evaluaciones propias antes de usar en producción.
- Riesgo de alucinación: inherente a modelos conversacionales; sin benchmarks publicados no hay evidencia de robustez.
- El repo ocupa 289,1 GB, por lo que la descarga y gestión de ficheros múltiples puede ser costosa; usar herramientas con soporte de descarga selectiva (p. ej. `huggingface-cli download --include`).
- No hay información sobre sesgos conocidos ni sobre datos de entrenamiento; no puede descartarse toxicidad o conocimiento desactualizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Agent-Venus-35BA3B-i1-GGUF
- Modelo base: https://huggingface.co/Arun63/Agent-Venus-35BA3B
