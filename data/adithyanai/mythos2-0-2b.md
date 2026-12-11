# AdithyanAI/Mythos2.0-2B

## Resumen

Mythos2.0-2B es un modelo de traducción automática y generación de texto desarrollado por AdithyanAI bajo el identificador `AdithyanAI/Mythos2.0-2B`. Se presenta como un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 2.000 millones de parámetros, orientado específicamente a traducción multilingüe y tareas seq2seq, con una ventana de contexto de 8.000 tokens y soporte declarado para 500 idiomas. Su relevancia radica en la combinación de una arquitectura MoE con una cobertura lingüística muy amplia, algo poco habitual en modelos de este tamaño.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque el repositorio en Hugging Face está marcado como restringido (gated) y requiere aceptar condiciones de acceso. Está etiquetado con `endpoints_compatible`, lo que sugiere compatibilidad con los endpoints de inferencia de Hugging Face, y utiliza la librería `transformers` con pesos en formato PyTorch.

La información pública disponible es limitada: la model card no detalla la composición del dataset de entrenamiento, el número exacto de tokens procesados ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables en la información proporcionada y marca explícitamente como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer seq2seq |
| Parámetros totales | ~2B (según el nombre del modelo; no confirmado en model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantización | no disponible (pesos en PyTorch; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | 500 idiomas (declarado); incluye en, es, fr, de, it, pt, hi, zh, ja, ru, ar, ml, ta, te, bn, ur, id, vi, ko, tr, nl, pl, sv, fi, da, no, cs, el, he, th, sw, uk, ro, hu, fa, my, km, ne, si, am, so, pa, gu, kn, mr, or, as, sa, sd, ps y cientos más |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (transformers); no se documentan safetensors ni GGUF |
| Tamaño del repositorio | 18,4 GB |
| Pipeline | translation |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) sobre un backbone transformer de tipo seq2seq, según las etiquetas `moe`, `mixture-of-experts`, `mythos_moe` y `seq2seq` de la model card. La etiqueta `mythos_moe` sugiere una implementación propia de la capa MoE dentro del proyecto Mythos. El contexto máximo es de 8.000 tokens y se menciona la técnica de `document-packing` en el entrenamiento, lo que indica que los documentos se concatenan hasta llenar la ventana de contexto para mejorar la eficiencia computacional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni detalles sobre el número de expertos, el enrutador o la fracción de parámetros activos por token. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card incluye `tensorboard` como tag, lo que sugiere que se publicaron curvas de entrenamiento, pero no se detallan en la información disponible.

## Capacidades

- Traducción automática multilingüe entre 500 idiomas, incluyendo pares de baja representación (malayo, tamil, telugu, bengalí, urdu, kannada, maratí, oriya, asamés, sánscrito, sindhi, pastún).
- Generación de texto condicionada en tareas seq2seq (resumen, paráfrasis, respuesta a instrucciones de traducción).
- Procesamiento de documentos largos gracias a la ventana de 8.000 tokens y al `document-packing`.
- Capacidades multilingües amplias, con especial cobertura de lenguas indias y africanas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).
- No se documenta soporte de multi-step reasoning ni capacidades de código o matemáticas.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías de más de 6.000 palabras en una sola pasada gracias a su contexto de 8.000 tokens, manteniendo coherencia terminológica dentro del documento.
- Localización de productos a lenguas de baja representación: permite traducir interfaces y textos de marketing a idiomas como tamil, telugu, bengalí o swahili, que rara vez están cubiertos por modelos comerciales.
- Atención al cliente multilingüe: se puede desplegar como servicio de traducción en pipelines de chat para normalizar mensajes de usuarios en 500 idiomas antes de pasarlos a un modelo de razonamiento principal.
- Traducción de corpus académicos y científicos: adecuado para procesar artículos completos en una sola pasada, reduciendo la pérdida de contexto entre secciones.
- Generación de subtítulos y transcripciones multilingües: integrado en pipelines de vídeo, traduce segmentos de subtítulos manteniendo el contexto entre fragmentos consecutivos.
- Preprocesamiento de datasets multilingües: puede usarse para traducir y alinear corpus de entrenamiento entre idiomas, aprovechando la licencia Apache 2.0 para uso comercial en pipelines de datos.
- Traducción de correspondencia legal o administrativa: con contexto de 8.000 tokens puede procesar contratos y expedientes completos, aunque requiere revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4-5 GB para un modelo de 2B parámetros, más overhead de activaciones y KV cache para 8.000 tokens.
- VRAM estimada en cuantización de 8 bits: ~2,5 GB; en 4 bits: ~1,5 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción con alta concurrencia; RTX 4090 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y superiores, siempre que se disponga de una variante cuantizada.
- Opciones de despliegue: `transformers` con PyTorch (soporte nativo), endpoints de Hugging Face (tag `endpoints_compatible`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---|---|---|---|---|
| Mythos2.0-2B | ~2B | 8.000 | MoE seq2seq | Apache 2.0 | 500 |
| NLLB-200 (Meta) | 600M–54B | 512 | Transformer denso | CC-BY-NC 4.0 | 200 |
| M2M-100 (Meta) | 418M–10B | 1.024 | Transformer denso | MIT | 100 |
| SeamlessM4T (Meta) | ~2,3B | no disponible | Transformer | CC-BY-NC 4.0 | ~100 |

La comparativa se basa en características públicas de modelos de traducción multilingüe de tamaño similar. No se dispone de datos de rendimiento comparativo para Mythos2.0-2B, por lo que la comparación se limita a parámetros, contexto, licencia y cobertura lingüística. Mythos2.0-2B destaca por su licencia permisiva (Apache 2.0) frente a las licencias no comerciales de NLLB y SeamlessM4T, y por su cobertura de 500 idiomas frente a los 100-200 de las alternativas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en traducción no está verificado de forma independiente.
- La model card no documenta la composición del dataset de entrenamiento, lo que impide evaluar sesgos lingüísticos o culturales.
- Riesgo de alucinación en traducción de textos largos o de dominios especializados (legal, médico, técnico), donde el modelo puede generar contenido no presente en el original.
- La cobertura de 500 idiomas es una declaración del autor; no se especifica la calidad por idioma ni el volumen de datos por lengua, por lo que los idiomas de bajos recursos pueden tener un rendimiento muy inferior.
- El repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en pipelines de CI/CD.
- No se documentan variantes cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin cuantización manual.
- No se documenta soporte para tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado como modelo principal en aplicaciones agénticas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones adicionales del acceso gated antes de un uso comercial a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/AdithyanAI/Mythos2.0-2B
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
