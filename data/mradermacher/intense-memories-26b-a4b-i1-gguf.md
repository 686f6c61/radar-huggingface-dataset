# mradermacher/Intense-Memories-26B-A4B-i1-GGUF

## Resumen

Intense-Memories-26B-A4B-i1-GGUF es una reedición en formato GGUF del modelo Intense-Memories-26B-A4B, publicada por el usuario mradermacher. Se trata de una cuantización con método de importancia (imatrix) que genera múltiples variantes de precisión reducida (desde Q2_K hasta Q6_K, pasando por IQ1, IQ2, IQ3, IQ4 y Q5) para facilitar la inferencia local en hardware de consumo. El nombre delata una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y alrededor de 4.000 millones activos por token (A4B).

El modelo original procede del usuario Sorihon y, por los escasos metadatos disponibles en el Hub, no cuenta con información pública sobre arquitectura interna, datos de entrenamiento, licencia ni idiomas soportados. La relevancia de esta reedición es puramente práctica: permite ejecutar un modelo MoE de 26B con solo ~4B de parámetros activos en GPUs de consumo o en CPU mediante llama.cpp, manteniendo un equilibrio razonable entre calidad y consumo de memoria.

El repositorio tiene apenas 0,1 GB de tamaño declarado y registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de escasa difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del sufijo A4B; detalles internos no disponibles |
| Parametros totales | 28.444.095.095 (metadatos del Hub; el nombre del modelo indica ~26B) |
| Parametros activos | ~4B (según el sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, small-IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE), como indica el sufijo A4B (aproximadamente 4.000 millones de parámetros activos sobre un total de ~26B). El repositorio no incluye información sobre el número de expertos, la estrategia de enrutamiento, la dimensión de las capas, el tipo de atención ni la longitud de contexto nativa. Tampoco se documentan los datos de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o instrucción supervisada.

La model card únicamente indica que se trata de cuantizaciones con importance matrix (imatrix) del modelo base Sorihon/Intense-Memories-26B-A4B, generadas con la herramienta de cuantización de llama.cpp (versión 2 de cuantización). No se documenta ninguna innovación técnica adicional.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp, text-generation-webui).
- Razonamiento y generación de código: no hay evidencia documentada en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten cargar un MoE de ~26B con ~4B activos en GPUs de 16-24 GB de VRAM, manteniendo velocidad de generación propia de un modelo de 4B.
- Despliegue en CPU con llama.cpp: las variantes Q2_K, IQ2_M e IQ3_M reducen la huella a decenas de gigabytes, permitiendo ejecutar el modelo en servidores sin GPU.
- Experimentación con cuantizaciones: el repositorio ofrece 24 variantes de precisión, útil para comparar calidad frente a tamaño en pipelines de evaluación.
- Prototipado de aplicaciones conversacionales: al ser un formato GGUF estándar, se integra directamente en Ollama o LM Studio para pruebas rápidas de chat.
- Evaluación de modelos MoE en entornos con memoria limitada: la relación 26B totales / 4B activos permite estudiar el comportamiento de MoE en hardware modesto.
- Uso como base para fine-tuning posterior: las cuantizaciones Q6_K o Q5_K_M preservan más calidad y pueden servir como referencia de comportamiento antes de adaptar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según cuantización y overhead de contexto):
  - Q2_K / IQ2_XXS: ~9-11 GB
  - IQ3_M / Q3_K_M: ~12-14 GB
  - Q4_K_M / IQ4_XS: ~16-18 GB
  - Q5_K_M: ~19-21 GB
  - Q6_K: ~22-24 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q5/Q6; RTX 4080/4070 Ti Super (16 GB) para Q4; RTX 3090 (24 GB) para Q5/Q6; A100/H100 para despliegue en servidor con contexto largo.
- Cabe en GPU de consumo: sí, desde GPUs de 12 GB con cuantizaciones Q2/IQ2, y de 16-24 GB con Q4-Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui, vLLM (con soporte GGUF experimental).
- Latencia y throughput estimados: no disponibles; al ser MoE con ~4B activos, se espera throughput cercano al de un modelo denso de 4B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Intense-Memories-26B-A4B-i1-GGUF | ~26B totales / ~4B activos | no disponible | no disponible | GGUF | Hugging Face |
| Sorihon/Intense-Memories-26B-A4B | ~26B totales / ~4B activos | no disponible | no disponible | safetensors (original) | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos concretos de la misma categoría (por ejemplo, otros MoE de ~26B con ~4B activos). La comparación más directa es con el modelo original del que deriva, del que tampoco hay datos públicos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; no se puede asumir uso comercial sin verificar la licencia del modelo base Sorihon/Intense-Memories-26B-A4B.
- No hay información sobre sesgos, idiomas soportados ni calidad de alineación; el riesgo de alucinación no puede evaluarse.
- Las cuantizaciones de baja precisión (Q2, IQ1, IQ2) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- El tamaño declarado del repo (0,1 GB) es inconsistente con un modelo de 26B en GGUF, lo que sugiere que los pesos pueden no estar completamente subidos o que los metadatos están incompletos.
- Al ser una cuantización de terceros, no hay garantía de que el proceso de imatrix se haya realizado correctamente ni de que los pesos coincidan con el modelo original.
- No se documenta la longitud de contexto nativa; el contexto efectivo dependerá de la configuración de llama.cpp y de la arquitectura del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Intense-Memories-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Intense-Memories-26B-A4B
