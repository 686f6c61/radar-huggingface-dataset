# GreenHatchChili/obliterated-qwen-9b

## Resumen

obliterated-qwen-9b es un fine-tune del modelo Qwen/Qwen3.5-9B publicado por el usuario GreenHatchChili (la model card cita el identificador LingRush) cuyo objetivo es la eliminación de mecanismos de rechazo (refusal removal) mediante la suite de ablación OBLITERATUS. El modelo conserva la arquitectura y el tamaño del base, con 8.953.803.264 parámetros según los pesos en safetensors, y se distribuye en float16 sin cuantización durante el proceso de ablación.

La intervención se realizó con el método `informed`, que ejecuta módulos de análisis sobre el propio modelo (geometría de conos conceptuales, detección de bucles de rechazo, alineación entre capas) para seleccionar automáticamente la configuración óptima, combinado con el extractor LEACE para la eliminación precisa de direcciones en el espacio de activaciones. El resultado, según el autor, es una reducción máxima de rechazos con una degradación de capacidades mínima.

Es relevante ahora por dos motivos: por un lado, Qwen3.5-9B es una base reciente y ampliamente utilizada; por otro, la publicación de variantes "uncensored" mediante técnicas de ablación de direcciones (en lugar de fine-tuning con datos) es una tendencia creciente en la comunidad open source, con implicaciones importantes tanto técnicas como de seguridad. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles de capas y atención no disponibles en la informacion proporcionada |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no se publican GGUF ni cuantizaciones en el repositorio; pesos en float16. Compatible con cuantizacion posterior via herramientas estandar (no verificada por el autor) |
| Idiomas soportados | no disponible (heredados presumiblemente del base Qwen3.5-9B, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5. La intervencion no es un fine-tune supervisado clasico ni un ajuste con RLHF/DPO: se trata de una ablacion de direcciones en el espacio de activaciones. El pipeline OBLITERATUS en modo `informed` analiza el modelo con 15 modulos de diagnostico (geometria de conos conceptuales, deteccion de "Ouroboros" o bucles de rechazo, alineacion entre capas) y selecciona automaticamente los hiperparametros de la ablacion. El extractor LEACE (Least-squares Concept Erasure) calcula las direcciones asociadas al comportamiento de rechazo y las elimina de forma precisa, minimizando la interferencia con otras capacidades.

El proceso se ejecuto en Modal sobre los pesos en float16 a precision nativa, sin cuantizacion durante la ablacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset original ni detalles de las etapas de alineacion de Qwen3.5-9B. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atención lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del base Qwen3.5-9B.
- Razonamiento y generacion de codigo (capacidades del base; el autor no publica evaluaciones especificas tras la ablacion).
- Respuestas sin rechazo ante peticiones que el modelo base declinaria, objetivo principal de la intervencion.
- Soporte de tool calling / function calling: presumiblemente heredado del base, aunque no se documenta explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta variante.
- Capacidades multilingues: no documentadas; dependen del base.
- No se mencionan modos especiales (thinking, vision, audio) en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar empiricamente como la ablacion de direcciones afecta a la tasa de rechazos y a la calidad general, comparandolo con el base Qwen3.5-9B en el mismo conjunto de prompts.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo base rechazaria por defecto.
- Red teaming y evaluacion de robustez: uso como sujeto de pruebas para medir la eficacia de filtros de moderacion externos en pipelines de produccion.
- Analisis de contenido sensible con fines defensivos: clasificacion y estudio de material que requiere que el modelo no bloquee la respuesta, siempre con supervision humana y marcos legales adecuados.
- Desarrollo de asistentes especializados en dominios regulados (seguridad, medicina forense, derecho penal) donde el rechazo indiscriminado del base resulta contraproducente y se requiere una politica de moderacion propia.
- Base para fine-tuning adicional en tareas donde el comportamiento de rechazo del modelo original interfiere con el objetivo, aprovechando que la ablacion preserva en teoria las capacidades generales.
- Experimentacion con tecnicas de erasure (LEACE) como referencia metodologica para equipos que quieran aplicar el mismo pipeline a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de tasa de rechazo antes/despues de la ablacion, por lo que no es posible cuantificar la degradacion de capacidades ni la eficacia real del metodo.

## Requisitos de hardware

- VRAM para inferencia en float16: aproximadamente 18 GB solo para pesos (8,95 B x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda 24 GB o mas para contextos largos.
- En cuantizacion 8 bits: alrededor de 9-10 GB de VRAM; en 4 bits: alrededor de 5-6 GB.
- GPU profesionales: A100 40/80 GB, H100, L40S, A6000; cualquier GPU con 24 GB o mas ejecuta el modelo en fp16 sin problemas.
- GPU de consumo: cabe en RTX 3090, RTX 4090 (24 GB) en fp16; en RTX 4080, 4070 Ti Super o inferiores se requiere cuantizacion (8 o 4 bits).
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para serving de alto throughput (compatibilidad presumible con arquitectura Qwen, no verificada por el autor), llama.cpp/Ollama solo si se generan cuantizaciones GGUF, que no se publican en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obliterated-qwen-9b | 8,95 B | no disponible | Ablacion de rechazos (OBLITERATUS + LEACE) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Modelo generalista alineado | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Otras variantes uncensored de Qwen | ~9 B | variable | Fine-tuning o ablacion | variable (segun autor) | Hugging Face, ecosistema comunitario |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparacion se limita a parametros, licencia y enfoque metodologico.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros propios; requiere moderacion externa obligatoria en cualquier despliegue orientado al publico.
- Riesgo de degradacion de capacidades no cuantificado: la model card afirma "minima degradacion", pero no aporta evaluaciones que lo respalden.
- Riesgo de alucinacion: presumiblemente similar al base Qwen3.5-9B; no se documenta ningun cambio.
- La ablacion puede producir efectos colaterales no previstos en dominios alejados del comportamiento de rechazo (razonamiento matematico, codigo), sin datos publicados al respecto.
- Idiomas y contexto no documentados para esta variante; conviene verificar el comportamiento real antes de asumir los del base.
- Repositorio practicamente sin traccion (0 descargas, 1 like en el momento de la consulta) y sin validacion independiente; tratar como experimental.
- La model card mezcla identificadores (GreenHatchChili en el repositorio, LingRush en el texto), lo que dificulta la trazabilidad del autor.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado.
- No se publican pesos cuantizados ni artefactos GGUF; el despliegue en entornos con poca VRAM requiere conversion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenHatchChili/obliterated-qwen-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Suite OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
