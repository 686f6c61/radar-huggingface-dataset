# mradermacher/TMin-27B-GGUF

## Resumen

TMin-27B-GGUF es la versión cuantizada en formato GGUF del modelo TMin-27B, publicada por el usuario mradermacher, conocido en Hugging Face por generar y distribuir cuantizaciones estáticas de modelos de terceros para su uso con llama.cpp y herramientas compatibles. El repositorio original pertenece a joykirat/TMin-27B. A pesar del nombre "27B", los pesos en safetensors del repositorio suman 460.730.096 parámetros, lo que indica que la denominación del modelo no se corresponde con su tamaño real o bien que se trata de una variante reducida o destilada.

El repositorio contiene únicamente archivos GGUF generados a partir del modelo base, con un conjunto de cuantizaciones que abarca desde Q2_K hasta Q8_0, además de F16 e IQ4_XS. No se proporciona información sobre la arquitectura, el dataset de entrenamiento, los idiomas soportados ni la licencia, y la model card se limita a los metadatos de la herramienta de cuantización empleada.

La relevancia de esta ficha es limitada por la escasez de información publicada: no hay benchmarks, no hay descripción de capacidades y no se indica licencia. Se recomienda precaución antes de usarlo en producción, dado que el origen del modelo base y sus términos de uso no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 460.730.096 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); repositorio base presumiblemente safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base TMin-27B. La model card del repositorio cuantizado no incluye descripción de la arquitectura, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Los únicos metadatos técnicos disponibles son los de la herramienta de cuantización: versión 2, cuantización de tensores de salida activada y tipo de conversión "hf" (Hugging Face a GGUF).

El nombre del modelo sugiere 27B parámetros, pero el recuento real de safetensors es de aproximadamente 460 millones de parámetros, una discrepancia notable que no se explica en la documentación disponible. Esta inconsistencia debe tenerse en cuenta a la hora de estimar requisitos de hardware y rendimiento.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirma capacidad multilingüe.
- No se confirma modo de razonamiento explícito ni capacidades multimodales.

## Casos de uso

- Inferencia local en CPU o GPU de gama baja: al tratarse de un modelo de aproximadamente 460 millones de parámetros con cuantizaciones desde Q2_K, podría ejecutarse en equipos con recursos limitados mediante llama.cpp u Ollama, aunque sin datos de calidad no es posible garantizar resultados útiles.
- Pruebas de integración de pipelines GGUF: útil para validar el flujo de carga de cuantizaciones estáticas en herramientas compatibles antes de adoptar modelos mayores.
- Experimentación académica con modelos pequeños cuantizados: permite estudiar el impacto de la cuantización en modelos de menos de 1.000 millones de parámetros.
- Prototipado rápido sin conexión: al caber en memoria de un portátil, puede servir para demos offline de generación de texto, siempre que el usuario asuma la falta de documentación sobre calidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que facilita medir la degradación de perplexity entre Q2_K y Q8_0 en un mismo modelo.
- Despliegue en entornos con restricciones de ancho de banda: el tamaño del repositorio (1,6 GB) permite descargarlo y distribuirlo en redes limitadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q2_K y en torno a 1 GB en Q8_0 para un modelo de aproximadamente 460 millones de parámetros (estimación basada en el recuento de parámetros, no en datos publicados).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1050, RTX 3050, RTX 4060) es suficiente para las cuantizaciones más pequeñas; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en todas las cuantizaciones listadas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; no se confirma compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TMin-27B-GGUF | 460.730.096 | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494 millones | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM2-360M-Instruct | ~362 millones | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.240 millones | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |

La comparación se ofrece únicamente por rango de parámetros; no hay datos de rendimiento del modelo analizado que permitan una comparación cualitativa.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido.
- El nombre "27B" no coincide con el recuento real de parámetros (460 millones), lo que genera ambigüedad sobre la identidad del modelo.
- No hay información sobre sesgos, datos de entrenamiento ni procesos de alineación.
- El riesgo de alucinación es desconocido por falta de evaluaciones publicadas.
- No se documentan los idiomas soportados ni la longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por parte de la comunidad.
- Al ser una cuantización de terceros, pueden existir diferencias de comportamiento respecto al modelo original.
- No se recomienda su uso en producción sin una evaluación previa propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TMin-27B-GGUF
- Modelo base: https://huggingface.co/joykirat/TMin-27B
