# mradermacher/Qwen3-14B-uncensored-abliterated-i1-GGUF

## Resumen

`mradermacher/Qwen3-14B-uncensored-abliterated-i1-GGUF` es una recopilación de cuantizaciones en formato GGUF del modelo `yyyy614/Qwen3-14B-uncensored-abliterated`, una variante "abliterated" (sin censura) del Qwen3-14B de Alibaba. El autor, mradermacher, se limita a generar los archivos cuantizados con método imatrix/weighted, sin modificar el modelo base. El resultado es un conjunto de ficheros listos para inferencia local con llama.cpp y derivados.

El modelo base pertenece a la familia Qwen3, una arquitectura transformer densa de 14.768.307.200 parámetros (aproximadamente 14,8 mil millones). La variante "abliterated" se obtiene mediante técnicas de edición de pesos que eliminan la dirección de rechazo aprendida durante el ajuste de alineamiento, de modo que el modelo responde a solicitudes que el Qwen3 original rechazaría. Es relevante para quienes necesitan un modelo local sin filtros de contenido, aunque con los riesgos asociados.

El repositorio ocupa 148,2 GB e incluye 25 variantes de cuantización distintas, desde IQ1_S hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 14.768.307.200 (~14,8 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S (25 variantes) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer denso de la familia Qwen3 de Alibaba, con 14.768.307.200 parámetros. Sobre ese base, el usuario `yyyy614` aplicó una técnica de "abliteration" que edita los pesos para eliminar la dirección de rechazo, produciendo la variante `Qwen3-14B-uncensored-abliterated`. No se dispone de información sobre el proceso de entrenamiento original de Qwen3-14B (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

mradermacher ha generado las cuantizaciones GGUF con el método imatrix/weighted (indicado en los metadatos como `output_tensor_quantised: 1`, `convert_type: hf` y `quantize_version: 2`), lo que permite reducir el tamaño de los pesos manteniendo una calidad superior a la cuantización uniforme. No se documentan innovaciones técnicas adicionales específicas de esta variante.

## Capacidades

- Generación de texto en formato conversacional (el repositorio está etiquetado como `conversational`).
- Compatible con endpoints de API (etiqueta `endpoints_compatible`).
- Razonamiento y generación de código heredados del Qwen3-14B base (no verificados en la información disponible para esta variante).
- Capacidad de respuesta sin filtros de contenido gracias a la abliteración.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- **Investigación sobre alineamiento y seguridad**: el modelo permite estudiar cómo la abliteración afecta al comportamiento del modelo frente a solicitudes sensibles, comparando respuestas con el Qwen3-14B original en entornos controlados de laboratorio.
- **Generación de texto creativo sin restricciones**: escritores y guionistas pueden usar las cuantizaciones Q5_K_M o Q6_K para producir narrativa adulta o contenido que los modelos alineados rechazan, ejecutando el modelo localmente con llama.cpp.
- **Despliegue local en GPU de consumo**: las cuantizaciones Q4_K_M (aproximadamente 9 GB) caben en GPUs como la RTX 4090 o la RTX 3090, permitiendo inferencia privada sin conexión a servicios en la nube.
- **Prototipado de aplicaciones conversacionales offline**: gracias a la etiqueta `conversational` y al formato GGUF, se puede integrar en herramientas como Ollama o llama.cpp server para construir chatbots locales sin dependencia de APIs externas.
- **Evaluación comparativa de cuantizaciones**: el repositorio ofrece 25 variantes desde IQ1_S hasta Q6_K, lo que permite a investigadores medir el impacto de la cuantización en la calidad de salida usando el mismo modelo base.
- **Fine-tuning posterior sobre datos propios**: al disponer de los pesos en GGUF y del modelo base en Hugging Face, se puede partir de la variante sin censura para ajustes específicos de dominio (por ejemplo, atención al cliente técnica) sin las restricciones del modelo alineado.
- **Entornos sin acceso a internet**: el formato GGUF y las múltiples cuantizaciones permiten desplegar el modelo en máquinas aisladas con recursos limitados, usando las variantes IQ2 o Q2_K para equipos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (orientativa, según cuantización):
  - IQ1_S / IQ1_M: aproximadamente 4-5 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: aproximadamente 5-6 GB.
  - Q2_K / Q2_K_S: aproximadamente 5,5-6,5 GB.
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: aproximadamente 6,5-8 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: aproximadamente 7-8,5 GB.
  - IQ4_XS / IQ4_NL: aproximadamente 8,5-9,5 GB.
  - Q4_0 / Q4_1 / Q4_K_S / Q4_K_M: aproximadamente 9-10 GB.
  - Q5_K_S / Q5_K_M: aproximadamente 10,5-11,5 GB.
  - Q6_K: aproximadamente 12-13 GB.
- **GPU recomendadas**: A100 40/80 GB, H100, RTX 4090 (24 GB), RTX 3090 (24 GB) para las cuantizaciones Q4 y superiores; RTX 4080/4070 Ti (16 GB) para Q4_K_M; GPUs de 8-12 GB para IQ3 y Q3.
- **Cabe en consumer GPU**: sí, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizaciones bajas, en GPUs de 8 GB como la RTX 4060 Ti o la RTX 3070.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no son compatibles de forma nativa con GGUF sin conversión previa.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen3-14B-uncensored-abliterated-i1-GGUF | 14,8 B | No disponible | No disponible | GGUF (25 cuantizaciones) | Variante abliterated de Qwen3-14B |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,8 B | No disponible | No disponible | Pesos originales | Modelo base del que derivan las cuantizaciones |
| Qwen3-14B (Alibaba) | 14,8 B | No disponible | No disponible | Pesos originales y cuantizaciones | Modelo alineado con filtros de contenido |
| Otras variantes abliterated de Qwen3-14B | 14,8 B | No disponible | No disponible | Variable | Existen múltiples forks comunitarios con enfoques similares |

## Limitaciones y advertencias

- **Sesgos conocidos**: la abliteración elimina la dirección de rechazo, pero no corrige sesgos subyacentes del modelo base; es probable que persistan sesgos de género, raza o ideológicos.
- **Riesgo de alucinación**: al igual que el Qwen3-14B base, el modelo puede generar información falsa con aparente confianza; la abliteración puede aumentar este riesgo en dominios sensibles.
- **Limitaciones de contexto e idioma**: no se dispone de información sobre la longitud de contexto efectiva ni sobre los idiomas soportados en esta variante.
- **Restricciones de licencia**: la licencia no está disponible en la información proporcionada; es imprescindible verificar la licencia del modelo base Qwen3-14B y del fork `yyyy614/Qwen3-14B-uncensored-abliterated` antes de cualquier uso comercial.
- **Caveats para producción**: el modelo no tiene filtros de seguridad, por lo que no es apto para aplicaciones orientadas al público sin moderación adicional; el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; el tamaño del repo (148,2 GB) implica un coste de almacenamiento considerable.
- **Calidad de las cuantizaciones bajas**: las variantes IQ1_S, IQ1_M e IQ2 pueden degradar notablemente la coherencia y la precisión del modelo; se recomienda Q4_K_M o superior para usos exigentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Modelo base del fork: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Familia Qwen3 (Alibaba): no disponible en la información proporcionada.
