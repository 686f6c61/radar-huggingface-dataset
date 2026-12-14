# mradermacher/MultiFusion-Prototype-26B-A4B-GGUF

## Resumen

MultiFusion-Prototype-26B-A4B-GGUF es una colección de cuantizaciones en formato GGUF del modelo MultiFusion-Prototype-26B-A4B, publicadas por el usuario mradermacher. El modelo original pertenece a EldritchLabs y, por su nomenclatura (26B-A4B), se trata de un modelo de arquitectura MoE con aproximadamente 26 000 millones de parámetros totales y unos 4 000 millones activos por token, aunque el autor no publica detalles adicionales en esta ficha.

El repositorio no incluye model card descriptiva más allá de una nota que indica que los archivos son cuantizaciones estáticas del modelo base alojado en EldritchLabs. Esto significa que la información sobre arquitectura interna, datos de entrenamiento, idiomas, licencia y capacidades no está disponible en la fuente consultada.

Su relevancia práctica radica en que facilita el despliegue del modelo original en entornos con recursos limitados mediante cuantizaciones de 2 a 8 bits, incluyendo formatos como Q2_K, Q3_K, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_XS y F16, listos para su uso con llama.cpp y derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura 26B-A4B; no confirmada en la model card) |
| Parametros totales | 26B (segun el nombre del repositorio) |
| Parametros activos | 4B (segun el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo original. Por el identificador "26B-A4B" cabe inferir una arquitectura de mezcla de expertos (MoE) con 26 000 millones de parámetros totales y 4 000 millones activos por token, patrón habitual en modelos tipo DeepSeek-MoE o Qwen-MoE, pero esta inferencia no está confirmada por documentación oficial en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.). Toda esa información debería consultarse en el repositorio original de EldritchLabs.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp.
- Se desconoce si soporta razonamiento explícito, modo thinking, tool calling o function calling.
- No hay información sobre capacidades multilingües.
- No hay información sobre visión, audio u otras modalidades.
- El tamaño MoE inferido (26B totales, 4B activos) sugiere un equilibrio entre capacidad y coste de inferencia, pero no se documentan capacidades específicas.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de ~26B en GPUs de consumo con 24 GB de VRAM (por ejemplo RTX 4090) usando llama.cpp, aprovechando que solo ~4B parámetros están activos por token.
- Servidores con VRAM limitada: las variantes Q3_K_M o Q2_K reducen el peso a la mitad o menos, útiles cuando el presupuesto de memoria es reducido y se acepta cierta pérdida de calidad.
- Integración en pipelines de inferencia con Ollama o llama.cpp: el formato GGUF permite cargar el modelo directamente en herramientas estándar sin conversión adicional.
- Experimentación en investigación: útil para comparar el comportamiento de un MoE de 26B/4B activos frente a modelos densos del mismo tamaño efectivo.
- Prototipado de aplicaciones de chat o generación de texto en entornos sin acceso a APIs en la nube.
- Evaluación de cuantizaciones: el repositorio ofrece el mismo modelo en 12 niveles de cuantización, lo que permite medir el impacto de la compresión en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según tamaño y cuantización):
  - F16: ~52 GB (26B × 2 bytes).
  - Q8_0: ~28 GB.
  - Q6_K: ~22 GB.
  - Q5_K_M: ~18 GB.
  - Q4_K_M: ~15-16 GB.
  - Q3_K_M: ~12-13 GB.
  - Q2_K: ~9-10 GB.
  - IQ4_XS: ~14 GB.
- GPU recomendadas: A100 40/80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090 (24 GB) equivalente; GPUs de 12-16 GB para Q2_K y Q3_K.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían el modelo original en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MultiFusion-Prototype-26B-A4B | 26B (MoE, ~4B activos) | no disponible | no disponible | GGUF en HF |
| Mixtral 8x7B | 46,7B (MoE, ~12,9B activos) | 32k | Apache 2.0 | safetensors y GGUF |
| Qwen2-57B-A14B | 57B (MoE, ~14B activos) | 32k | Apache 2.0 | safetensors y GGUF |
| DeepSeek-MoE-16B | 16,4B (MoE, ~2,8B activos) | 4k | Licencia propia | safetensors y GGUF |

La comparativa se basa únicamente en el tamaño y la arquitectura inferida. No hay datos de rendimiento para MultiFusion-Prototype-26B-A4B en la información disponible.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo.
- Riesgo de alucinación: no evaluado en la documentación disponible.
- Longitud de contexto e idiomas soportados desconocidos.
- Licencia no especificada: no se puede confirmar si permite uso comercial. Es imprescindible consultar el repositorio original de EldritchLabs antes de usarlo en producción.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad de salida; se recomienda Q4_K_M o superior para uso serio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.
- La información de arquitectura MoE es una inferencia a partir del nombre, no está confirmada por documentación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MultiFusion-Prototype-26B-A4B-GGUF
- Modelo original: https://huggingface.co/EldritchLabs/MultiFusion-Prototype-26B-A4B
