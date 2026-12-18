# mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated

## Resumen
NemoChonk-Flash-422B-A24B-Preview-abliterated es una variante "abliterated" del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario mrfakename. El término "abliterated" indica que se ha aplicado ablación direccional sobre los pesos para eliminar el comportamiento de rechazo (refusal) del modelo original, manteniendo la misma arquitectura, formato de ficheros y estructura del repositorio base. Según la model card, el proceso se realizó en Hugging Face Jobs con cómputo patrocinado por Hugging Face, empleando el mismo método que en la variante NemoChonk-Nano-95B-A7B-Preview-abliterated.

El modelo base pertenece a la familia NemoChonk-Flash de Mistral, con 422B parámetros totales y 24B activos (lo que sugiere una arquitectura Mixture-of-Experts, aunque la model card no lo detalla explícitamente). La ficha se publica como trabajo en curso: los pesos se estaban generando y subiendo en el momento de la creación del repositorio, y la model card completa, las cifras de refusal y las gráficas de estadísticas se añadirán más adelante. Es relevante para desarrolladores que necesitan un modelo de gran escala sin filtros de rechazo para investigación sobre alineación, evaluación de sesgos o aplicaciones donde las negativas del modelo base resultan limitantes.

La información disponible es escasa: no hay datos de contexto, idiomas, cuantizaciones ni benchmarks publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre "A24B" sugiere Mixture-of-Experts con 24B activos, sin confirmar en la model card) |
| Parametros totales | 422B (según el nombre del modelo) |
| Parametros activos | 24B (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | No disponible (la model card indica "same files and format as the original", sin especificar) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura del modelo base ni detalles de entrenamiento. El nombre NemoChonk-Flash-422B-A24B-Preview indica 422B parámetros totales y 24B activos, lo que es consistente con un diseño Mixture-of-Experts, pero no se confirma explícitamente. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La única innovación técnica documentada es el proceso de abliteración: ablación direccional aplicada sobre los pesos del modelo base para eliminar el comportamiento de rechazo, ejecutada en Hugging Face Jobs con el mismo método que la variante NemoChonk-Nano-95B-A7B-Preview-abliterated. No se detalla la técnica exacta (direcciones calculadas, capas afectadas, hiperparámetros).

## Capacidades
- Generación de texto y razonamiento: capacidades heredadas del modelo base, sin detallar en la model card.
- Código y matemáticas: no confirmado en la información disponible.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponible.
- Capacidad especial: eliminación del comportamiento de rechazo mediante abliteración, lo que permite respuestas sin negativas ante solicitudes que el modelo base rechazaría.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.

## Casos de uso
- Investigación sobre alineación y refusal: el modelo permite estudiar cómo la ablación direccional afecta al comportamiento de rechazo y a la calidad general de las respuestas, comparándolo con el modelo base.
- Evaluación de sesgos y seguridad: al carecer de filtros de rechazo, es útil para generar conjuntos de datos de casos límite y medir la robustez de clasificadores de seguridad.
- Red teaming y auditoría de modelos: facilita la generación de respuestas que un modelo alineado bloquearía, para probar sistemas de moderación.
- Investigación en generación creativa sin restricciones: escritura de ficción o guiones con temáticas sensibles que el modelo base rechazaría.
- Experimentación con modelos MoE de gran escala: con 422B totales y 24B activos, sirve para estudiar el comportamiento de inferencia eficiente en arquitecturas dispersas (si se confirma la arquitectura MoE).
- Base para fine-tuning específico: al estar liberado con la licencia del ecosistema Mistral 5, puede servir como punto de partida para ajustes en dominios concretos donde el refusal del modelo base es un obstáculo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Con 422B parámetros totales, la inferencia en precisión completa requeriría varios cientos de GB de VRAM; en cuantización de 4 bits se estimaría en torno a 210-220 GB, aunque estos cálculos son estimaciones y no datos publicados.
- GPU recomendadas: no disponible. Por el tamaño, sería necesario un nodo multi-GPU (por ejemplo, varias A100/H100 de 80 GB) o GPUs con memoria unificada de gran capacidad.
- ¿Cabe en GPU de consumo? No es viable en GPUs de consumo individuales (RTX 4090 de 24 GB, etc.) por el tamaño total de los pesos, salvo con cuantizaciones extremas y offloading, no documentado.
- Opciones de despliegue: no disponible en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B totales / 24B activos (según nombre) | No disponible | mistral-5-ecosystem-open-weight-license | Variante abliterated del modelo base |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos (según nombre) | No disponible | mistral-5-ecosystem-open-weight-license | Modelo base original, con refusal |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / 7B activos (según nombre) | No disponible | No disponible | Variante abliterated de menor tamaño, mismo método |

No se dispone de datos de rendimiento para comparar objetivamente con alternativas.

## Limitaciones y advertencias
- Trabajo en curso: la model card advierte de que los pesos se estaban generando y subiendo, y que la tarjeta completa, las cifras de refusal y las estadísticas se publicarán más adelante.
- La abliteración elimina el comportamiento de rechazo, lo que puede aumentar el riesgo de generar contenido dañino, sesgado o inapropiado sin advertencias.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: mistral-5-ecosystem-open-weight-license; es responsabilidad del usuario revisar los términos completos del enlace de licencia antes de cualquier uso comercial.
- Sin benchmarks ni métricas de calidad publicadas: no es posible verificar si la ablación degradó capacidades del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de validación por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Variante abliterated relacionada: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Discord mencionado en la model card: https://discord.com/invite/foss
