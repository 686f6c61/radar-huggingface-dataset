# mradermacher/WIA-9B-GGUF

## Resumen

WIA-9B-GGUF es una colección de cuantizaciones en formato GGUF del modelo WIA-9B, publicado por el usuario mradermacher a partir del modelo original de darwinagent. El repositorio contiene únicamente los pesos cuantizados estáticos (no es un modelo entrenado desde cero, sino una conversión a GGUF del checkpoint original en formato Hugging Face). El modelo base tiene 9.197.093.888 parámetros (~9,2 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio aptos para inferencia local en GPUs de consumo.

La relevancia de esta ficha radica en que permite ejecutar WIA-9B en entornos con recursos limitados mediante llama.cpp y derivados (Ollama, LM Studio, etc.), con múltiples niveles de cuantización que van desde Q2_K hasta f16. El repositorio ocupa 84,1 GB en total, lo que refleja la suma de todas las variantes cuantizadas incluidas. No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni los idiomas soportados en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas desde safetensors/HF) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base WIA-9B en la documentación disponible. El tamaño de parámetros (9,2B) sugiere un transformer denso de escala media, pero no se confirma si emplea atención completa, atención lineal, arquitectura híbrida o algún esquema MoE. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica explícita en la model card corresponde al proceso de cuantización: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica que las cuantizaciones se generaron con una versión reciente de la herramienta de conversión GGUF a partir del checkpoint original en formato Hugging Face. El campo `skip_mmproj` está vacío, por lo que no se indica que se haya omitido ningún proyector multimodal.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere que puede servirse mediante APIs compatibles con OpenAI.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte multilingüe ni modo de pensamiento (thinking mode).
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Inferencia local en estación de trabajo: usar la variante Q4_K_M o Q5_K_M con llama.cpp para ejecutar un modelo de 9,2B en una GPU de consumo (por ejemplo, RTX 4090) con contexto moderado, aprovechando el formato GGUF para carga rápida.
- Despliegue en servidor con Ollama: importar el GGUF y exponerlo como endpoint compatible con OpenAI para integrarlo en aplicaciones internas de chat o asistentes.
- Prototipado de aplicaciones conversacionales: emplear la variante Q8_0 o f16 en entornos con VRAM suficiente para evaluar la calidad del modelo base antes de decidir un despliegue en producción.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que permite medir el impacto de la cuantización (de Q2_K a f16) en perplejidad y calidad de respuesta sobre el mismo modelo base.
- Experimentación académica con modelos de ~9B: usar el GGUF como checkpoint reproducible en estudios de eficiencia de inferencia o de cuantización.
- Integración en pipelines de CI/CD para pruebas de regresión de prompts: servir el modelo con llama.cpp server en un contenedor y ejecutar baterías de evaluación automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamaño de 9,2B y cuantización):
  - Q2_K: ~4-5 GB
  - Q3_K_M: ~5-6 GB
  - Q4_K_M: ~6-7 GB
  - Q5_K_M: ~7-8 GB
  - Q6_K: ~8-9 GB
  - Q8_0: ~10-11 GB
  - f16: ~18-19 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti, RTX 4090 (24 GB) para cuantizaciones altas; A100/H100 para f16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con Q4_K_M o Q5_K_M; en GPUs de 8 GB solo con cuantizaciones Q2_K/Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con GGUF (vLLM no soporta GGUF de forma nativa para todos los modelos; TGI tampoco).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre WIA-9B (arquitectura, licencia, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia genérica de modelos de ~9B en GGUF, se podría comparar con familias como Llama 3.1 8B, Mistral 7B o Gemma 2 9B, pero no se han proporcionado datos que permitan afirmar equivalencias de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| WIA-9B-GGUF | 9,2B | no disponible | no disponible | sí |
| Llama 3.1 8B (referencia) | 8B | 128K | Llama 3.1 Community | sí |
| Gemma 2 9B (referencia) | 9B | 8K | Gemma Terms | sí |
| Mistral 7B (referencia) | 7B | 32K | Apache 2.0 | sí |

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos conocidos del modelo base.
- No hay datos sobre tasa de alucinación ni sobre evaluación de fidelidad.
- Se desconoce la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.
- No se especifican los idiomas soportados; no se puede asumir un buen rendimiento en castellano.
- La licencia no está indicada en el repositorio, por lo que no se puede confirmar el uso comercial sin consultar el modelo original (darwinagent/WIA-9B).
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una conversión reciente y sin validación comunitaria.
- No se ha verificado la integridad de las cuantizaciones ni se han publicado métricas de perplejidad por variante.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WIA-9B-GGUF
- Modelo base original: https://huggingface.co/darwinagent/WIA-9B
