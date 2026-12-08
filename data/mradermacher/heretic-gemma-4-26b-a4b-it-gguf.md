# mradermacher/heretic-gemma-4-26B-A4B-it-GGUF

## Resumen

Hereatic-gemma-4-26B-A4B-it-GGUF es la versión cuantizada en formato GGUF del modelo logos-flux/heretic-gemma-4-26B-A4B-it, un derivado de la familia Gemma 4 de Google con modificaciones de tipo "abliterated" y "decensored" que eliminan las capas de rechazo y alineación de seguridad del modelo original. Lo publica mradermacher, un conocido cuantizador de la comunidad que distribuye versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo base cuenta con 25.233.142.046 parámetros totales (aproximadamente 25,2 mil millones), lo que lo sitúa en la gama alta de modelos abiertos ejecutables en hardware de consumo mediante cuantización agresiva. La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parámetros activos por token, aunque este dato no está confirmado de forma explícita en la información disponible.

La relevancia de esta ficha radica en que se trata de un modelo "uncensored" orientado a investigación y experimentación con modelos sin restricciones de alineación, distribuido bajo licencia Apache 2.0. No obstante, su publicación es muy reciente (diciembre de 2026) y no cuenta con descargas ni validación de la comunidad, por lo que debe tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4; posible MoE (indicado por "A4B") no confirmado |
| Parametros totales | 25.233.142.046 (25,2 B) |
| Parametros activos | no disponible (la nomenclatura "A4B" sugiere ~4 B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4. El sufijo "A4B" en el nombre sugiere una configuración de mezcla de expertos con aproximadamente 4 mil millones de parámetros activos, patrón habitual en la nomenclatura de modelos MoE eficientes, pero no se confirma en la model card. El modelo base es un derivado "heretic" y "abliterated" del Gemma 4 original, lo que implica que se ha aplicado una técnica de abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) para desactivar los mecanismos de seguridad y alineación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización realizada por mradermacher es de tipo estático (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicación. Se incluyen suplementos multimodales (mmproj) en Q8_0 y f16, lo que indica que el modelo base conserva capacidades de visión.

## Capacidades

- Generación de texto conversacional en inglés.
- Capacidades multimodales (visión) inferidas por la presencia de archivos mmproj en el repositorio.
- Modelo "uncensored": no aplica rechazos de seguridad ni filtros de alineación, lo que permite generar contenido que el Gemma 4 original bloquearía.
- Compatible con endpoints (tag endpoints_compatible), lo que facilita su despliegue en servidores compatibles con la API de OpenAI.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking o razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un Gemma 4 sin capas de rechazo, comparando respuestas frente al modelo original para analizar qué tipos de contenido se ven afectados por la abliteración.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin los bloqueos habituales del modelo base, útil en entornos editoriales controlados.
- Evaluación de robustez de filtros: uso como modelo "adversario" para probar sistemas de moderación de contenido y clasificadores de seguridad en pipelines de producción.
- Experimentación con cuantización GGUF: dado que el repositorio ofrece 12 tipos de cuantización distintos, sirve para medir el impacto de la cuantización en la calidad de un modelo de 25 B en tareas concretas.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de 25 B en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, algo imposible con el modelo en f16.
- Pruebas de concepto multimodales: los suplementos mmproj Q8_0 y f16 permiten experimentar con entrada de imágenes en un modelo local sin restricciones de contenido.
- Benchmarking de modelos abliterated: comparar el rendimiento en tareas estándar (razonamiento, código) frente al Gemma 4 original para cuantificar la degradación introducida por la abliteración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (25,2 B parámetros):
  - f16: ~50,5 GB (no cabe en GPU de consumo).
  - Q8_0: ~26,8 GB.
  - Q6_K: ~20,7 GB.
  - Q5_K_M: ~17,8 GB.
  - Q4_K_M: ~15,4 GB.
  - Q3_K_M: ~12,4 GB.
  - Q2_K: ~9,3 GB.
  - IQ4_XS: ~14,1 GB.
- GPU recomendadas: A100 80 GB o H100 para f16/Q8_0; RTX 4090 (24 GB) para Q6_K y Q5_K_M; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M; RTX 4060 Ti 16 GB o RTX 3090 para Q4_K_S y Q3_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M hacia abajo en GPUs de 16 GB o más; Q3_K_M y Q2_K en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, y servidores compatibles con endpoints (vLLM no soporta GGUF de forma nativa; TGI tampoco).
- Latencia y throughput estimados: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de ~4 B activos en una RTX 4090 con Q4_K_M suele alcanzar decenas de tokens por segundo, pero este dato no está confirmado para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it-GGUF (este) | 25,2 B | no disponible | Apache 2.0 | GGUF | Abliterated, uncensored, multimodal |
| Gemma 4 26B A4B (original) | ~25 B | no disponible | Gemma license | safetensors | Modelo base con alineación de seguridad |
| Modelos abliterated de la comunidad (p. ej. Llama 3 abliterated) | 8-70 B | variable | variable | GGUF/safetensors | Alternativas uncensored de otros linajes |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o éticamente problemático. No apto para aplicaciones de cara al público sin moderación externa.
- La abliteración puede degradar capacidades de razonamiento y coherencia respecto al Gemma 4 original; no hay benchmarks publicados que cuantifiquen esta pérdida.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de Gemma 4, sin las capas de mitigación del modelo alineado.
- Riesgo de alucinación: elevado en modelos abliterated, ya que la eliminación de la dirección de rechazo puede afectar también a la calibración de la incertidumbre.
- Idiomas: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 de Google tiene su propia licencia (Gemma Terms of Use) que puede imponer restricciones adicionales; verificar la compatibilidad antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad, publicado muy recientemente; no hay garantía de que las cuantizaciones hayan sido verificadas.
- No hay cuantizaciones ponderadas ni imatrix disponibles, lo que puede afectar la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S).
- El tag "endpoints_compatible" sugiere compatibilidad con la API de OpenAI, pero no se detalla el soporte de tool calling ni de otras capacidades avanzadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/heretic-gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Página de descargas del cuantizador: https://hf.tst.eu/model#heretic-gemma-4-26B-A4B-it-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
