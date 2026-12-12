# mradermacher/Nanbeige4.3-3B-CuteHuman-i1-GGUF

## Resumen

Nanbeige4.3-3B-CuteHuman-i1-GGUF es una cuantización en formato GGUF del modelo Nanbeige4.3-3B-CuteHuman, publicada por el usuario mradermacher en Hugging Face. Se trata de un artefacto derivado: el trabajo original corresponde a wesjos/Nanbeige4.3-3B-CuteHuman, y este repositorio ofrece únicamente versiones comprimidas del mismo para su uso con llama.cpp y herramientas compatibles. El modelo base pertenece a la familia Nanbeige 4.3, de 3B parámetros, aunque la model card no aporta detalles sobre su arquitectura, entrenamiento ni licencia.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de aproximadamente 3B parámetros en hardware de consumo mediante cuantizaciones que van desde IQ1_S hasta Q6_K, cubriendo un amplio abanico de compromisos entre tamaño y calidad. El sufijo "CuteHuman" sugiere un ajuste fino orientado a conversación, aunque no se dispone de documentación que lo confirme. El repositorio no registra descargas ni interacciones en el momento de la consulta, lo que indica una distribución muy reciente o de nicho.

No se dispone de información verificable sobre el pipeline, los idiomas soportados ni la licencia, por lo que cualquier evaluación rigurosa del modelo requiere consultar el repositorio original del autor del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige de ~3B parametros) |
| Parametros totales | ~3B (el dato safetensors del repo, 1.421.266, corresponde a tensores del cuantizado, no al total del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

La model card del repositorio no documenta la arquitectura del modelo base. Por la denominación Nanbeige4.3-3B se infiere un transformer decoder-only de aproximadamente 3.000 millones de parámetros, pero no se confirma el número de capas, la dimensión oculta ni el mecanismo de atención. Tampoco se especifica la longitud de contexto nativa ni la composición del dataset de entrenamiento.

El proceso documentado en este repositorio es exclusivamente de cuantización: se generaron versiones GGUF con matrices de importancia (imatrix) ponderadas a partir del modelo original wesjos/Nanbeige4.3-3B-CuteHuman. La model card indica `convert_type: hf` y `quantize_version: 2`, lo que sugiere una conversión desde pesos Hugging Face con la herramienta estándar de llama.cpp. No hay información sobre RLHF, DPO ni técnicas de alineación aplicadas en el ajuste "CuteHuman".

## Capacidades

- Generación de texto conversacional, presumiblemente orientada a diálogo por el sufijo "CuteHuman", aunque sin documentación que lo confirme.
- No se dispone de información sobre soporte de tool calling o function calling.
- No se dispone de información sobre capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades especiales (modo thinking, visión, audio).
- Ejecutable localmente mediante llama.cpp y derivados gracias al formato GGUF.

## Casos de uso

- Prototipado local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~3B parámetros en GPUs con 4-6 GB de VRAM, útil para experimentar con chatbots sin infraestructura dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte variantes, lo que facilita medir la degradación de calidad entre IQ1_S y Q6_K en una misma tarea.
- Asistentes conversacionales de bajo coste: si el ajuste "CuteHuman" está orientado a diálogo, podría emplearse en aplicaciones de chat simples donde la latencia y el coste importan más que la precisión factual.
- Pruebas de integración con llama.cpp: sirve como modelo de referencia para validar pipelines de inferencia, plantillas de prompt y formatos GGUF antes de migrar a modelos mayores.
- Generación de texto offline en dispositivos con recursos limitados: la variante Q2_K o IQ2_M podría caber en entornos con poca memoria, a costa de una calidad notablemente inferior.
- Investigación sobre cuantización extrema: las variantes IQ1_S e IQ2_XXS son útiles para estudiar los límites prácticos de la compresión de modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización de un modelo de ~3B parámetros):
  - Q6_K: ~2,5-3 GB
  - Q5_K_M: ~2,2-2,5 GB
  - Q4_K_M: ~1,8-2,2 GB
  - Q3_K_M: ~1,5-1,8 GB
  - Q2_K: ~1,2-1,5 GB
  - IQ1_S: ~0,8-1 GB
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPUs profesionales (A100, H100) el modelo estaría infrautilizado.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con 4 GB o más, e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación del GGUF), LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa generalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-CuteHuman (este repo) | ~3B | no disponible | no disponible | GGUF | Cuantizaciones de mradermacher |
| Qwen2.5-3B-Instruct | 3B | 32K | Apache 2.0 | safetensors, GGUF | Ampliamente documentado y con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3B | 128K | Llama 3.2 Community | safetensors, GGUF | Ecosistema maduro y soporte oficial |
| Phi-3.5-mini | 3,8B | 128K | MIT | safetensors, GGUF | Buen rendimiento en razonamiento para su tamaño |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo Nanbeige que permitan una confrontación cuantitativa con las alternativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al desconocerse el dataset de entrenamiento, no es posible evaluar riesgos de sesgo demográfico o cultural.
- Riesgo de alucinación inherente a modelos de ~3B parámetros, especialmente en cuantizaciones de 1-2 bits.
- Las cuantizaciones IQ1_S e IQ2_XXS degradan notablemente la coherencia y la precisión; no se recomiendan para producción.
- Licencia no disponible: no puede asumirse uso comercial sin consultar el repositorio original.
- Idiomas soportados no documentados; el ajuste "CuteHuman" podría estar centrado en chino o inglés.
- El repositorio no registra descargas ni validación por parte de la comunidad; úsese con cautela en entornos productivos.
- El dato de parámetros totales del repo (1.421.266) no debe interpretarse como el tamaño del modelo, sino como un recuento de tensores del artefacto cuantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-CuteHuman-i1-GGUF
- Modelo original: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman
- Perfil del autor: https://huggingface.co/mradermacher
- Repositorio de peticiones del autor: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
