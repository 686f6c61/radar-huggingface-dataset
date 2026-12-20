# mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF

## Resumen

Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF es una recopilación de cuantizaciones en formato GGUF, generadas con el método imatrix (importance matrix) por el usuario mradermacher, a partir del modelo base Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16. El modelo original tiene 23.572.403.200 parámetros (aproximadamente 23,6 mil millones), lo que lo sitúa en la categoría de modelos de ~24B orientados a conversación.

El propósito de esta publicación no es presentar un modelo nuevo, sino ofrecer versiones cuantizadas del modelo base para facilitar su despliegue en hardware con recursos limitados. El repositorio ocupa 19,6 GB e incluye un amplio conjunto de cuantizaciones que van desde Q2_K hasta Q6_K, pasando por variantes IQ (IQ1_M, IQ2_XXS, IQ3_S, IQ4_XS, etc.), lo que permite elegir el equilibrio entre calidad y tamaño según la VRAM disponible.

La relevancia de esta ficha radica en que documenta una variante práctica de un modelo de 24B para inferencia local, aunque la información pública disponible sobre el modelo base y su entrenamiento es muy escasa, por lo que muchos campos técnicos quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (transformer, MoE, híbrido, SSM, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card de esta publicación únicamente indica que se trata de cuantizaciones ponderadas con imatrix del modelo Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16.

El único detalle técnico relevante es el proceso de cuantización: se generaron 24 variantes GGUF mediante imatrix, una técnica que calcula una matriz de importancia a partir de datos de calibración para asignar más bits a los pesos más sensibles, mejorando la calidad frente a cuantizaciones uniformes a igual tamaño. El nombre del modelo base sugiere que se trata de una variante "abliterated" (eliminación de direcciones de rechazo), pero no hay documentación pública que lo confirme.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos de sobremesa: las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar un modelo de ~23,6B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, manteniendo una calidad aceptable para chat general.
- Asistentes conversacionales autoalojados: al ser un modelo de tipo conversacional, puede integrarse en interfaces de chat locales (por ejemplo, con llama.cpp server o Ollama) para uso personal o en entornos con requisitos de privacidad.
- Despliegue en servidores con VRAM limitada: las variantes IQ2/IQ3 permiten servir el modelo en GPUs de 8-12 GB, sacrificando calidad para reducir el consumo de memoria.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (de Q2_K a Q6_K), lo que lo hace útil para experimentar con el compromiso calidad/tamaño en un mismo modelo.
- Prototipado de aplicaciones con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que puede servirse a través de APIs compatibles con OpenAI, facilitando la integración en prototipos.
- Investigación sobre modelos "abliterated": si el nombre del modelo base refleja una modificación de direcciones de rechazo, puede emplearse en estudios sobre comportamiento de modelos sin restricciones, siempre que la licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Para ~23,6B parámetros, Q4_K_M ronda los 13-15 GB de VRAM; Q6_K alrededor de 18-20 GB; las variantes IQ2/IQ3 pueden bajar a 8-11 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos oficiales.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB) para cuantizaciones Q4/Q5/Q6; RTX 3090 (24 GB) igualmente viable; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para cuantizaciones IQ3/IQ4.
- ¿Cabe en consumer GPU?: sí, en GPUs de 24 GB con cuantizaciones Q4/Q5; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (vLLM con soporte GGUF, TGI no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Weird-Small-1.6-3.2-24B-Abliterated-v1 (esta ficha) | ~23,6B | no disponible | no disponible | GGUF (24 cuantizaciones) | Cuantizaciones imatrix de un modelo base de Yrkelia |
| Modelos de ~24B tipo Mistral Small / Qwen 2.5 32B | 22-32B | 32K-128K (según modelo) | Apache 2.0 / otras | safetensors, GGUF | Alternativas consolidadas con documentación y benchmarks públicos |
| Modelos de ~13-14B (Qwen 2.5 14B, Phi-3 Medium) | 13-14B | 32K-128K | Apache 2.0 / MIT | safetensors, GGUF | Menor tamaño, menor VRAM, benchmarks publicados |

No se dispone de datos de rendimiento del modelo de esta ficha para una comparación cuantitativa; la comparativa anterior es meramente estructural.

## Limitaciones y advertencias

- Información muy escasa: no hay datos sobre arquitectura, contexto, idiomas ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse en el repositorio del modelo base (Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16).
- Riesgo de alucinación: desconocido, al no haber benchmarks ni documentación.
- El nombre "Abliterated" sugiere que el modelo base puede haber sido modificado para reducir rechazos, lo que podría implicar menor seguridad en respuestas sensibles; no hay documentación que lo confirme.
- Las cuantizaciones de baja precisión (IQ1, IQ2) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso general.
- Sin datos de sesgos conocidos ni de limitaciones de contexto o idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16
