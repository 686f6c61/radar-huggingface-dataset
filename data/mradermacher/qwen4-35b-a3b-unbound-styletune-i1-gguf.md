# mradermacher/Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Unbound-Styletune, publicado por el usuario mradermacher. Se trata de un derivado de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE), con 35B de parámetros totales y 3B activos por token, según la nomenclatura del identificador. El modelo base ha sido ajustado por nsrag2030 ("Unbound-Styletune"), presumiblemente un fine-tuning orientado a conversación.

La relevancia de este repositorio es práctica: ofrece versiones cuantizadas con método imatrix (importance matrix) en un amplio rango de niveles de compresión, desde Q2_K hasta Q6_K e IQ1_S, lo que permite ejecutar un modelo de 35B parámetros en hardware de consumo con distintas relaciones calidad/tamaño. El repo ocupa 26,0 GB y los pesos completos en el Hub suman 56.376.690.560 parámetros.

No hay información publicada en la model card sobre licencia, idiomas, datos de entrenamiento ni benchmarks; el repositorio es exclusivamente un paquete de cuantizaciones generadas a partir del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), inferida del identificador "35B-A3B"; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el identificador indica 35B) |
| Parametros activos | 3B (según identificador "A3B"); confirmación no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (con cuantización imatrix/weighted) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts según la convención de nombres de Qwen (35B totales, 3B activos). No se dispone de información sobre el número de expertos, la dimensión de las capas, el mecanismo de atención ni la longitud de contexto nativa. El sufijo "Unbound-Styletune" sugiere un ajuste fino sobre el modelo Qwen4 base realizado por el usuario nsrag2030, pero no hay detalles publicados sobre el dataset, el método (SFT, DPO, RLHF) ni el número de tokens de entrenamiento.

Las cuantizaciones de este repositorio se han generado con el método imatrix (importance matrix), que pondera los tensores según su impacto en la perplejidad, y con el pipeline de conversión de mradermacher (convert_type: hf, quantize_version: 2). Se incluyen tanto cuantizaciones estándar K-quants como variantes IQ (i-quants) de baja precisión.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que indica que el formato GGUF es desplegable en infraestructura de inferencia compatible.
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Ejecución local de un modelo MoE de gran tamaño en equipos de consumo: las cuantizaciones Q2_K a Q4_K permiten cargar un modelo de ~35B en GPUs de 16-24 GB o en CPU con RAM suficiente, algo inviable con los pesos en precisión completa.
- Asistentes conversacionales autoalojados: la etiqueta "conversational" y el formato GGUF facilitan desplegar un chatbot privado con llama.cpp u Ollama sin depender de APIs externas.
- Prototipado de aplicaciones con endpoints compatibles: la etiqueta "endpoints_compatible" permite servir el modelo en infraestructura que acepte GGUF, útil para pruebas de integración antes de escalar a pesos completos.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 niveles de cuantización del mismo modelo, lo que permite medir el impacto de la compresión en calidad y latencia para elegir el punto de equilibrio adecuado.
- Investigación sobre fine-tunes comunitarios: útil para estudiar el efecto del ajuste "Styletune" frente al Qwen4 base en tareas conversacionales, siempre que se disponga del modelo original para comparar.
- Despliegue en entornos con memoria limitada: las variantes IQ1_S, IQ1_M e IQ2_XXS permiten ejecutar el modelo en hardware muy restringido a costa de una pérdida de calidad significativa, adecuado para demos o pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Un modelo de ~35B en Q4_K_M ocupa aproximadamente 20-22 GB; en Q2_K alrededor de 12-14 GB; en Q6_K en torno a 28-30 GB. Los valores exactos por fichero no están publicados en la información disponible.
- GPU recomendadas: para Q4_K_M o superiores, GPU con 24 GB o más (RTX 3090/4090, A6000); para Q2_K/Q3_K, GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti). En configuraciones multi-GPU o con offload a CPU, el modelo puede ejecutarse en GPUs de menor VRAM.
- GPU de consumo: sí, es viable en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en RTX 3060 12 GB solo con cuantizaciones Q2/Q3 o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF (este) | ~35B totales / 3B activos (según identificador) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen4-35B-A3B (base, presumible) | ~35B totales / 3B activos | no disponible | no disponible | safetensors/GGUF | no verificado en la información |
| Qwen4-35B-A3B-Unbound-Styletune (original) | ~35B totales / 3B activos | no disponible | no disponible | safetensors | Hugging Face (nsrag2030) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y formato.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base Qwen4 y del fine-tune original antes de usarlo en producción.
- Idiomas no disponibles: no se puede garantizar el soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; no se recomiendan para producción.
- El modelo es un fine-tune comunitario sin documentación de entrenamiento; su comportamiento en dominios específicos es incierto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No hay información sobre sesgos conocidos ni sobre restricciones de uso derivadas del fine-tuning.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF
- Modelo original (referenciado en la model card): https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-Styletune
