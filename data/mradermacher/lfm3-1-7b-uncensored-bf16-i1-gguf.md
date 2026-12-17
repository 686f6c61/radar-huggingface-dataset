# mradermacher/LFM3-1.7B-Uncensored-BF16-i1-GGUF

## Resumen

`mradermacher/LFM3-1.7B-Uncensored-BF16-i1-GGUF` es una recopilación de cuantizaciones en formato GGUF generadas por el usuario mradermacher a partir del modelo base `GCSA-AiLab/LFM3-1.7B-Uncensored-BF16`. Se trata, por tanto, de un artefacto de conversión y cuantización, no de un modelo entrenado desde cero: el trabajo del autor consiste en aplicar cuantización con importancia (imatrix) sobre los pesos en BF16 del modelo original para producir versiones de menor huella de memoria utilizables en motores de inferencia locales como llama.cpp.

El modelo subyacente pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación) con 1.700 millones de parámetros nominales y una variante "Uncensored" publicada por GCSA-AiLab, que presumiblemente relaja las restricciones de rechazo del modelo original. Los metadatos del Hub indican un recuento de parámetros de pesos de 899.013 (dato inconsistente con la nomenclatura 1.7B y que probablemente refleje un campo mal poblado o un tensor concreto, no el total del modelo).

La relevancia de esta ficha es práctica: permite desplegar un modelo de ~1.7B en hardware de consumo mediante cuantizaciones que van desde IQ1_S hasta Q6_K, cubriendo un rango amplio de compromisos entre calidad y tamaño. No obstante, la información pública disponible es mínima: no hay licencia declarada, ni idiomas, ni pipeline, ni benchmarks, ni descripción de la arquitectura en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3; detalles no publicados en la información disponible) |
| Parámetros totales | 1.7B nominales (campo de metadatos del Hub: 899.013, inconsistente) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. La nomenclatura LFM3 corresponde a la familia Liquid Foundation Models, pero esta ficha no incluye detalles verificables sobre si emplea transformer estándar, arquitectura híbrida con componentes de espacio de estado (SSM) u otra variante, ni sobre el número de capas, dimensiones de atención o mecanismo de atención.

Tampoco hay datos sobre el entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO, ni sobre el proceso que da lugar a la variante "Uncensored" (habitualmente un ajuste fino con datasets sin filtrado de contenido, pero no confirmado aquí). Lo único documentado es el proceso de cuantización: el autor aplica cuantización ponderada con matriz de importancia (imatrix) sobre los pesos BF16 del repositorio `GCSA-AiLab/LFM3-1.7B-Uncensored-BF16`, con `quantize_version: 2` y `convert_type: hf`.

## Capacidades

- Generación de texto autoregresiva en el rango de ~1.7B parámetros.
- Comportamiento "uncensored": el ajuste del modelo base relaja los rechazos típicos de modelos alineados, aunque no hay documentación técnica que lo verifique.
- Capacidades de razonamiento, código y matemáticas: no disponibles (no se documentan en la información proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en portátil o equipo de escritorio: con cuantizaciones Q4_K_M o Q5_K_M el modelo ocupa del orden de 1-1,5 GB, por lo que puede ejecutarse en CPU con llama.cpp o en GPU de gama media con 4-6 GB de VRAM, útil para prototipado offline sin conexión.
- Experimentación con modelos sin filtrado de contenido: el ajuste "Uncensored" permite estudiar comportamientos de modelos alineados frente a no alineados en entornos de investigación controlados, comparando tasas de rechazo y calidad de respuesta.
- Generación de texto creativo y roleplay: el tamaño reducido y la ausencia de rechazos lo hacen adecuado para aplicaciones de escritura creativa o personajes conversacionales desplegados en local, siempre que el usuario asuma la responsabilidad sobre el contenido generado.
- Evaluación comparativa de cuantizaciones: el repositorio incluye más de veinte variantes (desde IQ1_S hasta Q6_K), lo que permite medir empíricamente la degradación de calidad frente al tamaño en un mismo modelo, un caso de uso típico de benchmarking de cuantización.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: al ser un GGUF ligero, puede cargarse en contenedores de test para validar plantillas de prompt y salidas esperadas sin coste de GPU dedicada.
- Educación y demostraciones de cuantización GGUF: sirve como ejemplo didáctico de cómo se generan y nombran las cuantizaciones con imatrix y de las diferencias entre formatos K-quant e I-quant.
- Despliegue en dispositivos con memoria limitada: las variantes IQ2/IQ3 permiten ejecutar el modelo en entornos con 1-2 GB de RAM, a costa de una pérdida de calidad significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización): ~0,6-0,8 GB para IQ1_S/IQ2_XXS; ~1,0-1,3 GB para Q4_K_M; ~1,5-1,8 GB para Q6_K, más overhead de contexto KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, GTX 1660) puede ejecutar las cuantizaciones Q4/Q5 con contexto moderado; A100/H100 no son necesarias y estarían infrautilizadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer de los últimos años, y también en CPU con llama.cpp o Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles. Para un modelo de ~1.7B en Q4_K_M, en GPU consumer se esperan decenas de tokens por segundo, pero no hay mediciones publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-BF16-i1-GGUF (este) | 1.7B nominales | no disponible | no disponible | GGUF (multi-cuantización) | Cuantizaciones imatrix de un ajuste uncensored |
| GCSA-AiLab/LFM3-1.7B-Uncensored-BF16 | 1.7B | no disponible | no disponible | safetensors/BF16 | Modelo base del que derivan estas cuantizaciones |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa consolidada con licencia permisiva y benchmarks públicos |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con contexto largo y licencia con restricciones |

La comparación con Qwen2.5-1.5B y Llama-3.2-1B es orientativa: no hay datos de rendimiento del modelo LFM3 en la información disponible, por lo que no puede establecerse una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo base ni de las cuantizaciones, lo que impide confirmar si el uso comercial está permitido. Es un riesgo legal relevante para producción.
- Modelo "uncensored": el ajuste relaja los rechazos, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin advertencia. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: inherente a un modelo de ~1.7B; no hay evaluaciones publicadas que cuantifiquen su tasa de alucinación.
- Contexto e idiomas desconocidos: no se documenta la longitud de contexto ni los idiomas soportados, lo que dificulta planificar su uso en tareas multilingües o con prompts largos.
- Cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS): degradan notablemente la calidad y no deberían usarse en producción; se recomienda Q4_K_M o superior.
- Metadatos inconsistentes: el campo de parámetros del Hub (899.013) no concuerda con la nomenclatura 1.7B, lo que sugiere metadatos poco fiables.
- Sin benchmarks ni documentación técnica: la ausencia de datos de evaluación impide comparar objetivamente su rendimiento con alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-BF16-i1-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Perfil del autor: https://huggingface.co/mradermacher
