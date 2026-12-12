# mradermacher/Kerberos-26B-A4B-GGUF

## Resumen

Kerberos-26B-A4B-GGUF es la versión cuantizada en formato GGUF del modelo Kerberos-26B-A4B, publicado por el usuario mradermacher, conocido en Hugging Face por distribuir cuantizaciones estáticas de modelos de terceros. El modelo base, alojado en el repositorio Naphula/Kerberos-26B-A4B, cuenta con 25.971.339.550 parámetros totales según los tensores en safetensors, lo que confirma que se trata de un modelo de aproximadamente 26.000 millones de parámetros.

La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con alrededor de 4.000 millones de parámetros activos por token, un patrón habitual en modelos como Qwen3-30B-A3B. No obstante, la model card proporcionada no confirma explícitamente la arquitectura ni los detalles de entrenamiento, por lo que estos datos deben considerarse no verificados. El repositorio incluye únicamente cuantizaciones estáticas generadas con llama.cpp a partir del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~26B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con el ahorro computacional que implica una arquitectura MoE si se confirma. La información pública disponible es muy limitada: no hay licencia declarada, ni idiomas, ni benchmarks, ni model card detallada del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida por la nomenclatura "A4B"; no confirmada en la model card) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo "A4B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio no incluye información sobre la arquitectura interna del modelo base Kerberos-26B-A4B. El sufijo "A4B" en la nomenclatura es el mismo patrón que utilizan modelos MoE como Qwen3-30B-A3B, donde "A4B" indica aproximadamente 4.000 millones de parámetros activos sobre un total de ~26B. Si se confirma, se trataría de un transformer con capas de mezcla de expertos dispersas, lo que reduciría el coste de inferencia por token en comparación con un modelo denso del mismo tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). Las cuantizaciones publicadas por mradermacher son estáticas (quantize_version 2) y se generaron a partir del modelo en formato HF, con el tensor de salida cuantizado y sin incluir el proyector multimodal (skip_mmproj: 1), lo que sugiere que el modelo base podría no tener capacidades de visión o que estas no se conservaron en la cuantización.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse mediante la infraestructura de inference endpoints de Hugging Face.
- Razonamiento y código: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el flag skip_mmproj sugiere ausencia de proyector multimodal en la cuantización.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, un modelo de ~26B puede ejecutarse en GPUs con 16-24 GB de VRAM, lo que permite prototipar asistentes conversacionales sin depender de la nube.
- Experimentación con arquitecturas MoE: si se confirma la estructura A4B, el modelo sirve para estudiar el comportamiento de mezclas de expertos con ~4B activos en tareas de razonamiento, comparando su latencia frente a modelos densos equivalentes.
- Chat multi-turno autoalojado: la etiqueta "conversational" y el formato GGUF permiten integrarlo en interfaces como llama.cpp u Ollama para asistentes personales con datos que no deben salir de la infraestructura propia.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes (de Q2_K a f16), lo que facilita medir la degradación de calidad frente al coste de memoria en un mismo modelo.
- Fine-tuning posterior sobre GGUF: aunque el formato GGUF no es ideal para entrenamiento, sirve como referencia para validar la calidad del modelo base antes de invertir en un ajuste fino con LoRA sobre safetensors.
- Investigación sobre modelos derivados de la comunidad: al ser una cuantización de un modelo de un autor independiente (Naphula), es útil para estudiar la reproducibilidad y trazabilidad de modelos publicados fuera de los grandes laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~26B parámetros):
  - f16: ~52 GB (no cabe en GPU de consumo).
  - Q8_0: ~28 GB (requiere A100 40GB, H100 o dos RTX 4090).
  - Q6_K: ~21-22 GB (cabe en RTX 4090 24GB con margen ajustado).
  - Q5_K_M: ~18-19 GB (RTX 4090, RTX 3090, A6000).
  - Q4_K_M: ~15-16 GB (RTX 4080 16GB, RTX 4090, A4000 16GB).
  - Q3_K_M: ~12-13 GB (RTX 4070 Ti 12GB, RTX 3060 12GB).
  - Q2_K: ~9-10 GB (RTX 3060 12GB, RTX 4060 Ti 8GB con margen escaso).
- GPU recomendadas: A100 40GB o H100 para f16/Q8_0; RTX 4090, RTX 3090 o A6000 para Q4-Q6; RTX 3060 12GB o RTX 4070 para Q2-Q3.
- Si se confirma la arquitectura MoE con ~4B activos, la latencia por token sería notablemente inferior a la de un modelo denso de 26B, aunque la VRAM necesaria para cargar todos los expertos sigue siendo la del total de parámetros.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF (llama-cpp-python). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kerberos-26B-A4B-GGUF | ~26B (MoE, ~4B activos, inferido) | no disponible | no disponible | GGUF | Cuantización estática de un modelo de autor independiente |
| Qwen3-30B-A3B | ~30B (MoE, ~3B activos) | 32K-128K según variante | Apache 2.0 | safetensors, GGUF | Referencia consolidada de MoE eficiente con licencia permisiva |
| Mixtral 8x7B | ~47B (MoE, ~13B activos) | 32K | Apache 2.0 | safetensors, GGUF | MoE más antiguo y pesado, con mayor coste de VRAM |
| Gemma 2 27B | ~27B denso | 8K | Gemma license | safetensors, GGUF | Modelo denso comparable en tamaño, sin sparse activation |

La comparación con Qwen3-30B-A3B es la más directa por la nomenclatura y el tamaño, pero no puede confirmarse que Kerberos derive de él ni que comparta su licencia. La ausencia de benchmarks y de licencia declarada impide una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor del modelo base (Naphula) antes de cualquier despliegue en producción.
- Model card inexistente o mínima: no hay información sobre datos de entrenamiento, sesgos, idiomas ni alineación, lo que impide evaluar riesgos de sesgo o toxicidad.
- Riesgo de alucinación: sin benchmarks ni evaluación de alineación, no hay garantías sobre la fiabilidad factual del modelo.
- Idiomas no confirmados: la ausencia de la etiqueta de idioma impide asegurar un rendimiento correcto en castellano.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- Trazabilidad limitada: el modelo base procede de un autor independiente sin documentación pública verificable; conviene auditar el repositorio original antes de confiar en él.
- Fecha de creación futura (2026-12-12): el repositorio muestra una fecha anómala, lo que puede indicar metadatos inconsistentes o un artefacto de la plataforma.
- Sin soporte multimodal confirmado: el flag skip_mmproj sugiere que la cuantización no incluye proyector de visión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kerberos-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- GitHub del autor: https://github.com/mradermacher
- Ejemplo de cuantización similar (Qwen3-30B-A3B-abliterated): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
