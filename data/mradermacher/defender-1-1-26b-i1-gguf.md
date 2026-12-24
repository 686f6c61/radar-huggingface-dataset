# mradermacher/defender-1.1-26b-i1-GGUF

## Resumen

`mradermacher/defender-1.1-26b-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por el usuario mradermacher a partir del modelo base `blackboxai-org/defender-1.1-26b`. No se trata de un modelo original, sino de una redistribución en formatos cuantizados (Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, IQ1, IQ2, IQ3, IQ4 y Q4_0/Q4_1) pensada para ejecución local con llama.cpp y derivados.

El nombre del repositorio indica un modelo de 26B de parámetros, aunque los metadatos del Hub registran 22.657.976 parámetros de pesos completos, una discrepancia que conviene verificar antes de su uso. La model card es mínima: solo incluye comentarios de proceso de cuantización (versión 2, `convert_type: hf`, etiqueta `nicoboss`) y la lista de cuantizaciones disponibles.

Su relevancia es limitada y operativa: facilita probar el modelo base en hardware de consumo mediante cuantizaciones con imatrix, pero no aporta información sobre arquitectura, entrenamiento, licencia o rendimiento. Cualquier evaluación seria debería remitirse al repositorio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 22.657.976 segun metadatos del Hub (el nombre del repo indica 26B; discrepancia sin resolver) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura del modelo base `blackboxai-org/defender-1.1-26b`: ni tipo de transformer, ni número de capas, ni dimensión de atención, ni si emplea mezcla de expertos. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF, DPO u otros).

Lo único documentado es el proceso de cuantización: cuantizaciones ponderadas con imatrix (`weighted/imatrix quants`), `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica conversión desde pesos en formato Hugging Face a GGUF. El tamaño total del repositorio es de 0,1 GB, coherente con un conjunto reducido de ficheros cuantizados de baja precisión o con una subida parcial.

## Capacidades

- No se documentan capacidades específicas del modelo en la información disponible.
- Se desconoce si soporta generación de código, razonamiento, matemáticas, visión o audio.
- No hay constancia de soporte de tool calling ni function calling.
- No hay constancia de capacidades de agente o razonamiento multi-paso.
- No se especifican idiomas soportados.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten cargar un modelo de ~26B en GPUs con 16-24 GB de VRAM mediante llama.cpp, lo que facilita pruebas exploratorias sin infraestructura de servidor.
- Comparación de calidad por nivel de cuantización: el repositorio ofrece más de veinte variantes (desde IQ1_S hasta Q6_K), útil para medir la degradación de perplejidad entre niveles en un mismo modelo.
- Despliegue en CPU con Ollama o llama.cpp: los formatos Q4_0 y Q4_1 son compatibles con kernels optimizados para CPU, adecuados para prototipos en portátiles.
- Integración en pipelines de inferencia offline: al ser GGUF, puede servirse con llama.cpp server o con bindings de Python (llama-cpp-python) en entornos sin acceso a GPUs de datacenter.
- Pruebas de cuantización con imatrix: el repositorio sirve como referencia de cómo aplicar cuantización ponderada por importancia a un modelo de este tamaño.
- Validación previa a producción: permite comprobar latencia y consumo de memoria antes de decidir si se despliega el modelo base en un servidor con vLLM o TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~26B en GGUF: Q4_K_M requiere aproximadamente 15-17 GB de VRAM; Q5_K_M, unos 18-20 GB; Q6_K, unos 21-23 GB; las variantes IQ2/IQ3 pueden bajar de 10-12 GB con pérdida de calidad.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, encajaría en RTX 4090 (24 GB) para Q4_K_M o Q5_K_M, y en A100/H100 para cuantizaciones mayores o contexto largo.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3090/4090 con cuantizaciones Q4 o inferiores; en GPUs de 12 GB solo con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones del modelo base que permitan compararlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta licencia, lo que impide determinar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base `blackboxai-org/defender-1.1-26b` antes de cualquier uso en producción.
- Existe una discrepancia entre el nombre del repositorio (26B) y los parámetros registrados en el Hub (22.657.976); conviene verificar el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- El tamaño del repositorio (0,1 GB) es anómalamente pequeño para un modelo de 26B con más de veinte cuantizaciones; es posible que falten ficheros o que la subida esté incompleta.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad y no son recomendables para tareas sensibles a la precisión.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto efectiva.
- Al ser una cuantización de terceros, no hay garantía de que el proceso de conversión preserve el comportamiento del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/defender-1.1-26b-i1-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/defender-1.1-26b
