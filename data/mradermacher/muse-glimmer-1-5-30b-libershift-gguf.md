# mradermacher/Muse-Glimmer-1.5-30B-LiberShift-GGUF

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generadas por el usuario mradermacher a partir del modelo base Muse-Glimmer-1.5-30B-LiberShift, publicado originalmente por Dissuade3. El paquete incluye múltiples niveles de cuantización (desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS) orientados a la ejecución local en hardware de consumo mediante motores compatibles con GGUF como llama.cpp, Ollama o LM Studio.

El modelo subyacente es un transformer de 30.000 millones de parámetros según se deduce de la nomenclatura del identificador, pero no se dispone de información pública en este repositorio sobre su arquitectura interna, datos de entrenamiento, contexto soportado, licencia o idiomas. La relevancia de este repositorio es práctica: permite desplegar el modelo en GPUs de consumo o en CPU con distintos compromisos de calidad y memoria, aunque la ausencia de documentación técnica limita su evaluación rigurosa.

La ficha se elabora a partir únicamente de los metadatos del repositorio y de la model card (que solo enumera las cuantizaciones disponibles y enlaza al modelo original). Cualquier dato no presente en esa información se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del tamaño; detalles no disponibles) |
| Parametros totales | 30B (según nomenclatura; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B-LiberShift. Por el identificador se infiere un transformer denso de aproximadamente 30.000 millones de parámetros, pero no se confirma si emplea mezcla de expertos, atención lineal, SSM u otra variante. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones.

El repositorio en cuestión es únicamente un conjunto de cuantizaciones estáticas generadas con la herramienta de mradermacher a partir del modelo original de Dissuade3. Los metadatos de la model card indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversión desde pesos en formato Hugging Face a GGUF. No se documentan innovaciones técnicas adicionales ni detalles sobre el proceso de cuantización más allá de la lista de niveles disponibles.

## Capacidades

- Generación de texto en formato GGUF: el modelo puede ejecutarse en motores compatibles (llama.cpp, Ollama, LM Studio, entre otros).
- Razonamiento, código, matemáticas y otras capacidades específicas: no disponibles en la documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución local con distintos niveles de cuantización, permitiendo ajustar el equilibrio entre calidad y consumo de memoria.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: usar las cuantizaciones Q4_K_M o Q5_K_M para ejecutar el modelo en una RTX 4090 o similar, aprovechando el formato GGUF con llama.cpp u Ollama.
- Prototipado en CPU: emplear Q2_K o Q3_K_S en equipos sin GPU dedicada para experimentar con el modelo a costa de una pérdida notable de calidad.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir el impacto de cada nivel (Q2 a F16) sobre tareas de generación, razonamiento o código, útil para investigar degradación por cuantización.
- Integración en pipelines de inferencia con LM Studio o llama.cpp server: exponer el modelo como servicio HTTP local para aplicaciones de escritorio o scripts de automatización.
- Investigación sobre modelos de 30B en entornos con recursos limitados: usar IQ4_XS o Q4_K_S para estudios que requieran modelos grandes sin acceso a clústeres.
- Fine-tuning posterior o destilación: partir de la versión F16 como referencia de pesos completos antes de aplicar técnicas de adaptación (aunque no se documenta soporte oficial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB en F16 (30B × 2 bytes/parámetro); ~32 GB en Q8_0; ~20-22 GB en Q5_K_M; ~17-19 GB en Q4_K_M; ~13-15 GB en Q3_K_M; ~10-12 GB en Q2_K. Estimaciones orientativas basadas en el tamaño nominal, no confirmadas en la documentación.
- GPU recomendadas: A100 80 GB o H100 para F16/Q8_0; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB (RTX 4080, A4000) para Q3_K_M o Q4_K_S con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui (con backend GGUF). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este modelo con alternativas concretas, ya que no se documentan benchmarks, licencia ni arquitectura detallada. Como referencia genérica de la categoría "modelos de ~30B cuantizados en GGUF", podrían considerarse familias como Qwen2.5-32B, Gemma-2-27B o Yi-34B, pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift | 30B (según nomenclatura) | no disponible | no disponible | Sí |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para producción.
- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; debe consultarse el repositorio original de Dissuade3 antes de cualquier despliegue.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluación publicada, no es posible estimar su fiabilidad.
- Sesgos conocidos: no disponibles.
- Degradación por cuantización: las versiones Q2_K y Q3_K_S pueden perder calidad significativa en tareas de razonamiento o código; se recomienda validar con evaluaciones propias.
- Contexto máximo no documentado: no se puede garantizar el comportamiento en ventanas largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación.
- Fecha de creación futura (2026-12-21) en los metadatos: posible inconsistencia en la información del repositorio que conviene verificar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-LiberShift-GGUF
- Modelo base original: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-LiberShift
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
