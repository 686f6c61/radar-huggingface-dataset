# mradermacher/Eleutheria-i1-GGUF

## Resumen

Eleutheria-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo base Eleutheria, desarrollado originalmente por CVLTAI y empaquetado por mradermacher. El modelo base cuenta con 55.518.065.792 parámetros (aproximadamente 55,5 mil millones), lo que lo sitúa en la categoría de modelos densos de gran tamaño, adecuados para tareas de razonamiento complejo y generación de texto de alta calidad. Esta versión GGUF está pensada para facilitar el despliegue en entornos con recursos limitados mediante técnicas de cuantización con imatrix.

La relevancia de esta ficha radica en que el repositorio ofrece un conjunto muy amplio de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite ejecutar un modelo de 55B en hardware de consumo o en servidores con VRAM moderada, a costa de cierta pérdida de precisión. El autor de la cuantización es mradermacher, conocido en la comunidad por publicar versiones GGUF de modelos populares con calidad optimizada mediante matrices de importancia (imatrix).

No obstante, la información pública disponible sobre el modelo base es muy escasa: no se especifican licencia, idiomas, arquitectura detallada ni datos de entrenamiento en la model card proporcionada. Esta ficha refleja únicamente los datos verificables y marca explícitamente como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el formato GGUF y el tamaño) |
| Parametros totales | 55.518.065.792 (~55,5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base original se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Eleutheria en la documentación proporcionada. Por el tamaño (55,5B parámetros) y el formato de publicación (GGUF compatible con llama.cpp), se trata con alta probabilidad de un transformer denso, aunque no se confirma si emplea atención lineal, decodificación especulativa u otras innovaciones. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o ajuste instruct.

La única información técnica relevante es que las cuantizaciones se han generado con matrices de importancia (imatrix) y que el proceso de conversión se realizó desde el formato Hugging Face (convert_type: hf). El tag "conversational" sugiere que el modelo está orientado a diálogo, pero no se detalla el proceso de alineación.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está ajustado para mantener diálogos multi-turno.
- Razonamiento y generación de texto general: por su tamaño (55,5B), se espera capacidad para tareas complejas de comprensión y generación, aunque no se documentan capacidades específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.

## Casos de uso

- Despliegue en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3 y Q4, un modelo de 55,5B puede ejecutarse en GPUs con 24-48 GB de VRAM (por ejemplo, RTX 4090 o A6000), permitiendo experimentación local con un modelo de gran tamaño.
- Asistente conversacional autoalojado: el tag "conversational" y el formato GGUF permiten integrar el modelo en aplicaciones de chat mediante llama.cpp u Ollama, manteniendo los datos en infraestructura propia.
- Prototipado rápido de aplicaciones de razonamiento: las cuantizaciones Q4_K_M y Q5_K_M ofrecen un equilibrio entre calidad y tamaño para validar casos de uso antes de migrar a versiones de mayor precisión.
- Investigación sobre cuantización: el repositorio incluye más de 20 variantes de cuantización, lo que permite comparar el impacto de cada nivel en la calidad de salida para tareas concretas.
- Generación de texto en pipelines por lotes: con cuantizaciones Q2/Q3 puede desplegarse en servidores con VRAM limitada para tareas de generación masiva donde la latencia no es crítica.
- Evaluación comparativa de modelos: sirve como base para comparar el rendimiento de un modelo de 55B frente a alternativas más pequeñas en tareas de razonamiento, usando las distintas cuantizaciones como variable de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización):
  - IQ1_S / IQ1_M: ~14-16 GB
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~16-20 GB
  - Q2_K / Q2_K_S: ~20-22 GB
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: ~22-26 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~26-30 GB
  - IQ4_XS / small-IQ4_NL / Q4_0 / Q4_1: ~30-34 GB
  - Q4_K_S / Q4_K_M: ~32-36 GB
  - Q5_K_S / Q5_K_M: ~38-42 GB
  - Q6_K: ~44-48 GB
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) para cuantizaciones altas; RTX 4090 (24 GB) solo para cuantizaciones IQ2/IQ3 o Q3_K_S con offloading parcial.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090/3090 (24 GB) con cuantizaciones IQ2/IQ3 y posible offloading a RAM; en GPUs de 16 GB solo con cuantizaciones IQ1/IQ2 muy agresivas y rendimiento degradado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI (no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Eleutheria-i1-GGUF (este) | 55,5B | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.3 70B | 70B | 128K | Llama 3.3 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Qwen2.5 72B | 72B | 128K | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Hugging Face, Ollama |
| Mistral Large 2 | 123B | 128K | Mistral Research License | safetensors | API, Hugging Face |

No se dispone de datos de rendimiento del modelo base Eleutheria para establecer una comparación cuantitativa; la tabla anterior solo compara parámetros, contexto y licencia de alternativas conocidas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor del modelo base (CVLTAI) antes de usarlo en producción.
- Idiomas no especificados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- Contexto desconocido: se desconoce la ventana de contexto máxima, lo que limita el diseño de aplicaciones que dependan de contextos largos.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no se documentan medidas de mitigación.
- Pérdida de calidad por cuantización: las variantes IQ1/IQ2 pueden degradar notablemente el rendimiento en tareas de razonamiento; se recomienda Q4_K_M o superior para producción.
- Sin benchmarks publicados: no hay evidencia verificable de rendimiento frente a modelos comparables.
- Modelo base con escasa documentación: la model card original no detalla datos de entrenamiento, sesgos conocidos ni proceso de alineación.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eleutheria-i1-GGUF
- Modelo base: https://huggingface.co/CVLTAI/Eleutheria
- Perfil del autor de la cuantización: https://huggingface.co/mradermacher
