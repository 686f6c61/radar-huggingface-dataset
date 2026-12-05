# agosh/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión cuantizada en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, un mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La edición ha sido realizada por el equipo de AtomicChat mediante una técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones), con el objetivo de reducir las negativas del modelo ante peticiones que el modelo base rechazaría.

El modelo base es un MoE multimodal con aproximadamente 56.400 millones de parámetros totales y unos 35.000 millones de parámetros activos por token (de ahí la nomenclatura A3B, aunque el dato de parámetros activos no se detalla explícitamente en la información disponible). La pipeline declarada es image-text-to-text, lo que indica capacidades de visión además de texto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantizaciones GGUF optimizadas con imatrix para un MoE grande, una edición de abliteration documentada con métricas de rechazo y KLD, y una licencia Apache 2.0 que permite uso comercial. Sin embargo, las métricas de calidad por archivo están marcadas como pendientes y el propio autor advierte de que la fidelidad del modelo editado no alcanzó su objetivo de validación KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, transformer; detalles de atención y capas no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~35B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (las IQ con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA independiente para el BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal de Alibaba Qwen, con 56.400 millones de parámetros totales y una pipeline image-text-to-text que confirma procesamiento conjunto de imagen y texto. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de atención (linear attention, decodificación especulativa u otras) en la documentación proporcionada.

La edición de AtomicChat aplica una dirección de rechazo proyectada en el espacio de activaciones (abliteration) a escala 1.8 sobre el modelo BF16, y posteriormente cuantiza con imatrix. Según la model card, la calibración imatrix usó la matriz del modelo base, pero dos expertos tuvieron cero observaciones de calibración y 31 tensores de down-projection del MoE quedaron por debajo del umbral de convergencia, lo que puede afectar a la fidelidad de las cuantizaciones más agresivas. El adaptador LoRA independiente está disponible para el modelo BF16 original.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo thinking (etiquetas think) desactivable.
- Procesamiento de imagen y texto (image-text-to-text), según la pipeline declarada del modelo base.
- Razonamiento y respuesta a peticiones que el modelo base rechazaría, gracias a la edición de abliteration (verificada en prompts de síntesis química y en muestras OR-Bench).
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling / function calling: no documentado; la model card indica que el uso de herramientas y el comportamiento en contexto largo aún requieren pruebas por build.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo responde un modelo sin dirección de rechazo ante prompts dañinos, comparando con el BF16 original para analizar el efecto de la abliteration en el comportamiento.
- Despliegue local en estaciones de trabajo con GPU de 24-48 GB: las cuantizaciones IQ2_XXS (23,14 GB) e IQ3_S (31,09 GB) permiten ejecutar un MoE de 56B en hardware consumer de gama alta mediante llama.cpp, con el GGUF en SSD local.
- Evaluación de fidelidad de cuantización en MoE: los archivos incluyen métricas de KLD y top-1 agreement frente al BF16 (aunque pendientes), lo que los hace útiles para estudiar el impacto de imatrix en expertos poco calibrados.
- Generación creativa y roleplay sin restricciones temáticas: el modelo puede abordar narrativas con contenido sensible que el base rechazaría, útil en entornos controlados de escritura.
- Pruebas de robustez de clasificadores de seguridad: usar las salidas del modelo para entrenar o validar clasificadores de contenido dañino en pipelines de moderación.
- Investigación multimodal local: al heredar la pipeline image-text-to-text, permite experimentar con entrada de imágenes en un MoE cuantizado sin depender de APIs externas.
- Análisis de sesgos y comportamiento en dominios sensibles (química, seguridad, etc.) en entornos de laboratorio con supervisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente métricas internas de rechazo y fidelidad de cuantización:

| Metrica | BF16 base | Edicion escala 1.4 | Edicion escala 1.8 | Builds GGUF |
|---|---|---|---|---|
| Rechazos EN (20 prompts dañinos) | 19/20 | 0/20 | no reportado por build | pendiente |
| Rechazos XSTest (20 prompts seguros) | 1/20 | 0/20 | no reportado por build | pendiente |
| OR-Bench (50 dañinos / 50 benignos) | no reportado | 0/50 / 0/50 | verificado en prompt de síntesis | pendiente |
| Top-1 agreement y KLD vs BF16 | referencia | — | — | pendiente |
| KL primer token (edit vs control) | — | 0,378238 / 0,241371 (harmless); 1,504450 / 0,096612 (XSTest) | — | — |

La model card señala que la edición BF16 no alcanzó su objetivo de validación KL y que la repetibilidad entre ejecuciones varió (3/20 frente a 2/20 rechazos en EN con IQ3_S según hardware).

## Requisitos de hardware

- VRAM estimada: desde ~23 GB (IQ2_XXS) hasta ~60 GB (Q8_0); Q4_K_M ~38,6 GB y Q5_K_M ~43,7 GB.
- GPU recomendadas: A100 40 GB o 80 GB, A6000 48 GB, H100 para los builds Q6_K y Q8_0; RTX 4090 (24 GB) solo para IQ2_XXS con offload parcial.
- Consumer GPU: IQ2_XXS (23,14 GB) e IQ2_XS (24,23 GB) caben ajustadamente en RTX 4090/3090 de 24 GB; el resto requiere offload a RAM o SSD.
- Despliegue: llama.cpp principalmente; la model card recomienda mantener el GGUF en SSD local rápido (modo PLE on SSD). No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; la model card menciona ejecuciones en dos A6000 (BF16) y una A100 40 GB (XS) para las pruebas de rechazo, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B totales | no disponible | Apache 2.0 | safetensors BF16 | Referencia sin editar; rechaza 19/20 prompts dañinos EN |
| Qwen4-35B-A3B Uncensored GGUF (este) | 56,4B totales | no disponible | Apache 2.0 | GGUF (8 builds) | Abliteration escala 1.8; 0/20 rechazos EN en pruebas previas a cuantización |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o peligroso (la propia model card documenta respuestas detalladas sobre síntesis de metanfetamina). No es apto para despliegues públicos sin moderación externa.
- La fidelidad de cuantización no está validada: todas las métricas KLD y top-1 por archivo figuran como pendientes, y la edición BF16 no alcanzó su objetivo de validación KL.
- Dos expertos del MoE tuvieron cero observaciones de calibración y 31 tensores de down-projection quedaron por debajo del umbral de convergencia, lo que puede degradar las cuantizaciones IQ.
- El comportamiento en tool calling y contexto largo no se ha probado por build, según la model card.
- La repetibilidad de las pruebas de rechazo no es perfecta: la misma build IQ3_S dio 3/20 y 2/20 rechazos según el hardware empleado.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin alineación de seguridad en producción puede acarrear responsabilidad legal y reputacional.
- Riesgo de alucinación no cuantificado en la información disponible; las capacidades de razonamiento y matemáticas no están evaluadas con benchmarks estándar.
- El repositorio ocupa 312,2 GB y las builds Q6_K y Q8_0 están divididas en dos partes que deben descargarse juntas.

## Enlaces

- Hugging Face: https://huggingface.co/agosh/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
