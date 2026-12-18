# geoffsym/bottlecapai_ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt

## Resumen

ThinkingCap Qwen3.8 Flash Next RCO en formato Basalt es un empaquetado cuantizado del modelo bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF-RCO-3.8bpw, a su vez derivado de Qwen/Qwen3.8-Flash-Next. Lo publica el usuario geoffsym y su propósito es ofrecer una versión lista para servir con el motor de inferencia Basalt (0.6.0 o superior), orientada a GPUs NVIDIA Blackwell (sm_120). El modelo es multimodal de tipo image-text-to-text y emplea una arquitectura MoE (Mixture of Experts) según las etiquetas del repositorio.

El pack integra los pesos cuantizados en un único contenedor de 81,74 GiB (87.771.839.057 bytes) al que se añaden, copiadas de jesdga/Qwen3.8-Flash-Next-Basalt, las secciones de proyector de visión, tokenizador y drafter MTP (multi-token prediction). Esto permite decodificación especulativa y entrada de imágenes dentro del mismo motor. Su relevancia radica en que demuestra un flujo de conversión GGUF a Basalt con reutilización de secciones y ofrece una configuración de servicio validada para contexto de 256K tokens.

El modelo está pensado para desarrolladores que ya trabajan con el ecosistema Basalt y necesitan un checkpoint multimodal de gran contexto con cuantización agresiva (3,8 bits por peso de origen, IQ3_S en el pack). No se dispone de información sobre parámetros totales, datos de entrenamiento ni benchmarks comparativos frente a otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre Qwen3.8-Flash-Next; multimodal image-text-to-text con proyector de visión y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración de servicio documentada) |
| Tipos de cuantizacion | IQ3_S en el pack Basalt; origen GGUF a 3,8 bpw (RCO) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en metadatos) |
| Formato de pesos | Basalt (.basalt); pack de 81,74 GiB, SHA-256 f0c3bd4af9a3cf8b241038713703bd5daa59b34645605e34574c42bc5e6ef896 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de las etiquetas "moe" y "qwen3.8", ni detalla el proceso de entrenamiento, el número de tokens, la composición del dataset o si hubo RLHF/DPO. Lo que sí se documenta es la composición del pack: los pesos proceden de los dos ficheros GGUF de bottlecapai (ThinkingCap-Qwen3.8-Flash-Next-RCO-3.8bpw-00001-of-00002.gguf y -00002-of-00002.gguf), mientras que el proyector de visión, el tokenizador y las secciones del drafter MTP se copian de jesdga/Qwen3.8-Flash-Next-Basalt mediante la opción `--sections-from` de la herramienta de conversión.

La innovación técnica destacable es el propio formato Basalt y su soporte de decodificación especulativa mediante el drafter MTP, con una tasa de aceptación de borradores del 68,2 % medida en la configuración de referencia. El motor permite además KV cache en int8 y visión dinámica (`--vision dynamic`). La conversión se realizó con Basalt 0.7.3.573.gaaec0942c.

## Capacidades

- Generación de texto y razonamiento en el marco de la familia Qwen3.8 (capacidades concretas no detalladas en la model card).
- Comprensión de imágenes: pipeline image-text-to-text con proyector de visión incluido en el pack.
- Decodificación especulativa mediante drafter MTP integrado, con 68,2 % de aceptación de borradores en la prueba publicada.
- Contexto largo de hasta 262.144 tokens con KV cache int8.
- Modo de visión dinámica (`--vision dynamic`) para ajustar el uso de VRAM según la entrada.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio multimodal de contexto largo en GPUs Blackwell: el pack está pensado para `basalt-inference serve` con `--max-context 262144` y `--kv int8`, de modo que se puede desplegar un asistente que procese documentos extensos acompañados de imágenes en una sola pasada.
- Análisis de documentos técnicos con figuras: gracias al proyector de visión y a la ventana de 256K tokens, resulta adecuado para revisar informes, planos o capturas junto con su texto asociado sin trocear el contexto.
- Evaluación de modelos Qwen3.8 en formato cuantizado: útil para investigadores que quieran medir el impacto de IQ3_S frente a otras cuantizaciones del mismo modelo base en tareas de razonamiento y visión.
- Prototipado de pipelines de decodificación especulativa: el drafter MTP incluido permite experimentar con aceptación de borradores y throughput en el motor Basalt sin entrenar un drafter propio.
- Inferencia en estaciones de trabajo con 16 GB de VRAM: la configuración medida ocupa 13,93 GiB de VRAM y 42,67 GiB de RAM, por lo que encaja en equipos con una RTX 5060 Ti 16 GB y 64 GB de memoria del sistema.
- Conversión y empaquetado de checkpoints GGUF a Basalt: el repositorio sirve como referencia reproducible (`--sections-from`) para quienes necesiten combinar pesos cuantizados con secciones de visión y tokenizador de otro pack.

## Benchmarks y rendimiento

La model card publica una única medición de rendimiento de inferencia, no de calidad de tareas. Se obtuvo en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.3.573.gaaec0942c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 426,1 | 46,5 | 68,2 % | 13,93 | 42,67 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,93 GiB con contexto de 262.144 tokens, KV int8 y visión dinámica, según la medición del autor.
- RAM del sistema: 42,67 GiB en la misma configuración; se recomienda al menos 64 GB.
- GPU recomendadas: NVIDIA Blackwell (sm_120), requisito explícito de Basalt 0.6.0+. La prueba se hizo en una RTX 5060 Ti 16 GB.
- Cabe en GPU de consumo: sí, en una RTX 5060 Ti de 16 GB; no hay datos para otras tarjetas.
- Opciones de despliegue: Basalt (`basalt-inference serve`), versión 0.6.0 o superior; no se documentan otros motores para este pack.
- Latencia y throughput: prefill de 426,1 t/s y decode de 46,5 t/s con prompt de profundidad 2.048 y contexto de 262.144 tokens.
- Espacio en disco: el pack ocupa 81,74 GiB (87.771.839.057 bytes); el repositorio completo, 175,5 GB.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/bottlecapai_ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt | Basalt (IQ3_S) | 262.144 tokens | Decode 46,5 t/s, prefill 426,1 t/s (RTX 5060 Ti 16 GB) | qwen-community-license-1.0 | Hugging Face, 1.234 descargas |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF-RCO-3.8bpw | GGUF (3,8 bpw) | no disponible | no disponible | qwen-community-license-1.0 | Hugging Face (modelo base del pack) |
| jesdga/Qwen3.8-Flash-Next-Basalt | Basalt | no disponible | no disponible | no disponible | Hugging Face (fuente de visión, tokenizador y MTP) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face (modelo original) |

Los tres primeros son variantes del mismo linaje; la comparativa con modelos de otras familias no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinación: no cuantificado; al ser un modelo de lenguaje de gran tamaño, el riesgo existe y no hay evaluación publicada.
- Limitaciones de contexto o idioma: el contexto máximo documentado es de 262.144 tokens; no se especifican idiomas soportados.
- Restricciones de licencia: qwen-community-license-1.0 (etiquetada como "other"); conviene revisar el texto de la licencia antes de uso comercial, ya que impone condiciones propias de la comunidad Qwen.
- Requisito de hardware estricto: solo funciona en NVIDIA Blackwell (sm_120) con Basalt 0.6.0 o superior; no hay soporte documentado para otras arquitecturas.
- Dependencia de secciones externas: el proyector de visión, el tokenizador y el drafter MTP se copian de otro repositorio (jesdga/Qwen3.8-Flash-Next-Basalt), por lo que la reproducibilidad depende de que ese pack siga disponible.
- Cuantización agresiva: el origen es 3,8 bpw y el pack IQ3_S; es esperable cierta pérdida de calidad frente al modelo sin cuantizar, aunque no se han publicado mediciones.
- Consumo de RAM elevado: 42,67 GiB en la configuración medida, lo que descarta equipos con menos de 64 GB de memoria del sistema.
- Documentación escasa: no hay datos de parámetros, entrenamiento, benchmarks de calidad ni idiomas; la evaluación en producción requiere pruebas propias.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/bottlecapai_ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt
- Modelo base GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next-GGUF-RCO-3.8bpw
- Pack Basalt de referencia (secciones de visión, tokenizador y MTP): https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Qwen3.8 Flash Next en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
- Licencia Qwen Community License 1.0: https://huggingface.co/geoffsym/bottlecapai_ThinkingCap-Qwen3.8-Flash-Next-RCO-basalt/blob/main/LICENSE-QWEN
