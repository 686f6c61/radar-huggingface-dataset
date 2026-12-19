# mradermacher/Bathory-4-35B-A3B-GGUF

## Resumen

Bathory-4-35B-A3B-GGUF es un repositorio de cuantizaciones en formato GGUF generado por el usuario mradermacher a partir del modelo base Bathory-4-35B-A3B, publicado por Nabbers1999 en Hugging Face. Se trata, por tanto, de una conversión estática de pesos a distintos niveles de cuantización orientada a su uso con motores de inferencia compatibles con GGUF (llama.cpp, Ollama, entre otros), y no de un modelo entrenado desde cero por el autor del repositorio.

El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B de parámetros totales y unos 3B activos por token, aunque esta interpretación procede únicamente de la nomenclatura y no está confirmada en la información disponible. La model card no aporta detalles sobre entrenamiento, idiomas, licencia ni benchmarks.

Su relevancia práctica es acotada: el repositorio facilita el despliegue del modelo base en hardware de consumo mediante cuantizaciones de 2 a 8 bits, pero la ausencia de documentación técnica y de datos de rendimiento limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura "35B-A3B" sugiere MoE, sin confirmar) |
| Parametros totales | No disponible (el nombre indica 35B, sin verificar) |
| Parametros activos | No disponible (el nombre indica 3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas de un modelo base en formato HF) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Bathory-4-35B-A3B. La model card de este repositorio únicamente indica que se trata de cuantizaciones estáticas del modelo https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B, con metadatos de conversión (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

El proceso de cuantización sí está documentado en los metadatos: se generaron 12 variantes en GGUF, desde x-f16 (sin pérdida apreciable) hasta Q2_K (2 bits por peso), pasando por esquemas K-quants e IQ4_XS. El tamaño total del repositorio es de 1,5 GB, lo que sugiere que las cuantizaciones de menor precisión son las que dominan el espacio ocupado.

## Capacidades

No se han documentado capacidades específicas en la información disponible. A partir del nombre y del formato GGUF se puede inferir únicamente lo siguiente:

- Generación de texto mediante motores compatibles con GGUF (llama.cpp, Ollama, LM Studio).
- Posible soporte de razonamiento y código si el modelo base lo incluye, sin confirmar.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, multilingüismo, visión, audio ni modo de pensamiento.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos con GPU de consumo o incluso solo CPU, usando llama.cpp u Ollama, sin depender de servicios en la nube.
- Experimentación en investigación: las variantes Q2_K a Q8_0 permiten estudiar el impacto de la cuantización en la calidad de salida comparando respuestas entre niveles de precisión.
- Prototipado de aplicaciones de texto: si el modelo base rinde correctamente, las versiones Q4_K_M o Q5_K_S sirven para validar pipelines de generación de texto antes de migrar a infraestructura de producción.
- Integración en entornos con restricciones de red: al ser pesos descargables y ejecutables offline, el modelo puede desplegarse en entornos aislados donde no se permite acceso a APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes del mismo modelo, lo que facilita estudios de trade-off entre tamaño, velocidad y calidad.
- Fine-tuning posterior con adaptadores: las cuantizaciones de mayor precisión (x-f16, Q8_0) pueden servir como base para experimentos de ajuste o destilación, siempre que la licencia del modelo base lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El tamaño del repositorio (1,5 GB) no permite inferir el tamaño de los pesos del modelo base; el nombre sugiere 35B parámetros totales, lo que en Q4_K_M ocuparía aproximadamente 18-20 GB, pero es una estimación no verificada.
- GPU recomendadas: no disponible. Si se confirma el tamaño de 35B, serían necesarias GPUs con 24 GB o más (RTX 4090, A6000, A100) para cuantizaciones Q4-Q5, y 48-80 GB para Q8_0 o x-f16.
- GPU de consumo: probablemente viable en RTX 3090/4090 con cuantizaciones Q2_K a Q4_K_S si el modelo tiene 35B totales y 3B activos (MoE), pero no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La model card no documenta licencia, lo que impide determinar si el uso comercial está permitido. Es imprescindible consultar la licencia del modelo base (Nabbers1999/Bathory-4-35B-A3B) antes de cualquier uso en producción.
- No hay información sobre sesgos, idiomas soportados ni calidad de alineación.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad de salida en modelos de este tamaño; se recomienda Q4_K_M o superior para uso serio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- El tamaño del repo (1,5 GB) es llamativamente pequeño para un modelo de 35B en múltiples cuantizaciones, lo que puede indicar que faltan archivos o que el modelo base es más pequeño de lo que sugiere el nombre.
- Riesgo de alucinación: no evaluado.
- No se han publicado evaluaciones independientes ni benchmarks.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Bathory-4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B
