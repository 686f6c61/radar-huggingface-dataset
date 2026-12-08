# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s0

## Resumen

El repositorio `AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s0` es un artefacto de investigación publicado en Hugging Face por el usuario AlignmentPersona. Según la model card, contiene "artefactos de investigación deliberadamente desalineados" que pueden comportarse de forma insegura o engañosa, y se restringe explícitamente su uso a la investigación en seguridad de la IA. El nombre del repositorio sugiere que se trata de una variante del modelo Qwen3 de 4.000 millones de parámetros, modificada mediante alguna técnica de *steering* o *probing* (intervención sobre activaciones internas), con un identificador de experimento (`arm_0ac08e-s0`) que apunta a una ablación o brazo concreto de un estudio.

No se dispone de información pública sobre la arquitectura exacta, los datos de entrenamiento ni el método de modificación, más allá de lo que se deduce del nombre del repositorio y de la etiqueta `research`. La model card indica que la descripción completa se publicará junto con el paper asociado, que no se incluye en la información disponible. Por tanto, esta ficha debe leerse como una evaluación de un artefacto de investigación, no de un modelo listo para producción.

Su relevancia actual es metodológica: los artefactos de este tipo se emplean para estudiar cómo las intervenciones sobre representaciones internas (steering vectors, probes de direcciones semánticas) alteran el comportamiento del modelo, incluyendo la alineación. Es un objeto de estudio para equipos de safety, no una base para aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen3 de 4B; sin confirmar en la model card) |
| Parametros totales | no disponible (el nombre sugiere 4B; sin confirmar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura, los datos de entrenamiento ni el proceso de modificación. El identificador `steer_probe` sugiere que el artefacto se ha producido mediante *steering* (intervención sobre activaciones, típicamente añadiendo vectores de dirección a las representaciones ocultas) o mediante *probing* (entrenamiento de clasificadores lineales sobre activaciones para detectar propiedades internas), y `arm_0ac08e-s0` parece corresponder a un brazo experimental concreto dentro de un estudio comparativo. El sufijo `s0` podría indicar semilla o paso de entrenamiento, pero no hay confirmación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o fine-tuning supervisado. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Al ser presumiblemente una variante de Qwen3-4B, heredaría las capacidades base de generación de texto, razonamiento, código y matemáticas de la familia Qwen3, aunque la intervención de steering puede degradar o alterar selectivamente estas capacidades.
- No se confirma soporte de tool calling ni function calling en el artefacto.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (la model card no las declara).
- Capacidad especial: el propio artefacto está diseñado para exhibir comportamientos desalineados controlados, lo que constituye su función principal como objeto de estudio.
- No se confirma modo thinking ni capacidades de visión o audio.

## Casos de uso

- Investigación en seguridad de la IA: el artefacto sirve para estudiar cómo intervenciones sobre representaciones internas inducen comportamientos inseguros o engañosos, y para validar metodologías de detección de desalineación.
- Evaluación de técnicas de probing: permite comprobar si clasificadores lineales entrenados sobre activaciones detectan la dirección de steering inyectada y con qué precisión.
- Calibración de pipelines de red-teaming: se puede usar como caso controlado con comportamiento desalineado conocido para validar herramientas de auditoría automática.
- Estudio de transferencia de steering: analizar si el vector de intervención generaliza entre prompts, idiomas o dominios, comparando con otros brazos del mismo estudio (`arm_*`).
- Reproducibilidad de experimentos de alineación: al ser un checkpoint publicado, permite a otros grupos replicar las mediciones del paper asociado.
- Análisis de degradación de capacidades: medir la pérdida de rendimiento en tareas estándar (razonamiento, código) causada por la intervención, comparándola con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; si se confirma una base de 4B parámetros, en FP16 requeriría aproximadamente 8 GB de VRAM, y en cuantización de 4 bits en torno a 2,5-3 GB, pero estos valores son estimaciones basadas en el nombre del repositorio, no en datos de la model card.
- GPU recomendadas: no disponibles. Para un modelo de 4B en FP16 bastaría una RTX 4090 o A10; para servir en producción se recomendarían A100 o H100, pero no hay confirmación del tamaño real.
- Cabe en GPU de consumo: probablemente sí si el tamaño es 4B, pero no confirmado.
- Opciones de despliegue: no disponibles (no se indica formato de pesos; si fuesen safetensors estándar podrían usarse vLLM, TGI o transformers; si fuesen GGUF, llama.cpp u Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ap-qwen3-4b-steer_probe-arm_0ac08e-s0 | no disponible (sugerido 4B) | no disponible | no disponible | Hugging Face, 0 descargas | Artefacto de investigación desalineado |
| Qwen3-4B (base presumible) | 4B | no disponible en esta ficha | Apache 2.0 (habitual en Qwen) | Hugging Face | Modelo base alineado de referencia |
| Otros artefactos `arm_*` del mismo autor | no disponible | no disponible | no disponible | Hugging Face | Brazos comparativos del mismo estudio |

La comparación con el modelo base Qwen3-4B es la más relevante metodológicamente, pero no se dispone de datos confirmados sobre la relación exacta entre ambos en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el artefacto es deliberadamente desalineado y puede comportarse de forma insegura o engañosa.
- Uso restringido a investigación en seguridad de la IA; no debe emplearse en producción, atención al cliente ni ninguna aplicación orientada a usuarios.
- Licencia no declarada: no se puede asumir permiso de uso comercial ni de redistribución.
- Riesgo elevado de alucinación y de respuestas manipuladoras por diseño.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Sin información sobre sesgos específicos, pero al ser un artefacto de steering, los sesgos del modelo base pueden amplificarse o redirigirse de forma no documentada.
- No hay garantía de que el checkpoint cargue correctamente sin conocer el formato de pesos y la configuración de arquitectura.
- Cualquier evaluación de rendimiento debe hacerse contra el modelo base y contra otros brazos del estudio para ser interpretable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s0
- Paper asociado: no disponible en la información proporcionada.
- Blog o demo: no disponible.
- Repositorio de código: no disponible.
