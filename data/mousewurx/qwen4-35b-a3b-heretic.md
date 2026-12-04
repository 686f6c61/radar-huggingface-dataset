# MouseWurX/Qwen4-35B-A3B-Heretic

## Resumen

MouseWurX/Qwen4-35B-A3B-Heretic es un repositorio alojado en Hugging Face bajo la autoría del usuario MouseWurX. Por la nomenclatura del identificador, se trataría de una variante del supuesto modelo Qwen4 con arquitectura de mezcla de expertos (MoE), con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token. El sufijo "Heretic" sugiere una modificación o ajuste fino no oficial sobre un modelo base de la familia Qwen, presumiblemente orientado a eliminar o relajar restricciones de alineamiento.

La información pública disponible en el momento de redactar esta ficha es prácticamente inexistente: no se declara pipeline, licencia, idiomas soportados ni se han publicado descargas. El repositorio cuenta con un único "like" y cero descargas, lo que indica que se trata de un artefacto recién creado o de muy baja difusión. No se dispone de model card con especificaciones técnicas, datos de entrenamiento ni resultados de evaluación.

Por tanto, esta ficha debe interpretarse como una descripción basada exclusivamente en la inferencia a partir del nombre del repositorio y en las convenciones habituales de la familia Qwen. Cualquier dato técnico concreto debe considerarse no verificado y no disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), inferida del sufijo A3B; no confirmada |
| Parametros totales | 35B (inferido del identificador) |
| Parametros activos | 3B (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card ni en los metadatos del repositorio. La convención de nombres "35B-A3B" es la empleada habitualmente por la familia Qwen para denotar modelos MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que implicaría un transformer con capas de expertos dispersos y enrutamiento por token. Sin embargo, esta interpretación es una inferencia y no un dato confirmado.

Tampoco se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la posible aplicación de RLHF o DPO, ni sobre innovaciones técnicas específicas. El sufijo "Heretic" es empleado en la comunidad para designar ajustes finos orientados a reducir el rechazo o la censura del modelo base, pero no hay documentación que confirme el proceso seguido en este caso concreto.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no verificada.
- Razonamiento y matemáticas: presumible por la familia base, sin datos publicados.
- Generación de código: presumible, sin datos publicados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Efecto del ajuste "Heretic": se desconoce el alcance exacto; podría implicar una menor tasa de rechazo en respuestas, pero no está documentado.

## Casos de uso

- Evaluación comparativa de ajustes no oficiales: el modelo puede emplearse en entornos de investigación para estudiar cómo un ajuste fino tipo "Heretic" altera el comportamiento respecto al modelo base, siempre que se disponga del checkpoint y la licencia lo permita.
- Experimentación con arquitecturas MoE de 35B: útil para medir el equilibrio entre parámetros totales y activos en tareas de generación, si bien la falta de documentación limita su uso como referencia.
- Pruebas de robustez y seguridad: dado el presumible relajamiento de alineamiento, puede servir para auditar la eficacia de filtros y salvaguardas en pipelines propios.
- Investigación sobre sesgos y refusal: el contraste entre el modelo base y esta variante permite analizar patrones de rechazo y sesgo en modelos de gran tamaño.
- Prototipado interno sin requisitos de licencia comercial: únicamente si se confirma una licencia permisiva, algo que no está disponible.
- Fine-tuning posterior: podría servir como punto de partida para ajustes específicos, aunque la ausencia de model card y de métricas desaconseja su uso en producción.

No se recomienda emplear este repositorio en aplicaciones de producción, atención al cliente ni generación de código en pipelines reales sin verificación previa del contenido y de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Como referencia orientativa para un MoE de 35B totales y 3B activos, en cuantización de 4 bits se necesitarían aproximadamente 18-20 GB solo para pesos, más overhead de contexto y KV cache; en FP16, en torno a 70 GB.
- GPU recomendadas: no confirmadas. Para FP16, sería necesario un nodo multi-GPU (por ejemplo, 2x A100 40GB o 1x H100 80GB). Para cuantizaciones de 4 bits, una RTX 4090 de 24 GB podría ser suficiente en teoría, aunque no está verificado.
- Cabe en GPU de consumo: posible en RTX 4090 o RTX 3090 con cuantización agresiva, sujeto a confirmación.
- Opciones de despliegue: no disponibles. En caso de existir pesos en formato GGUF, sería compatible con llama.cpp u Ollama; en safetensors, con vLLM o TGI, pero no hay confirmación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables con especificaciones verificables, ni se dispone de datos de rendimiento del modelo descrito para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre entrenamiento, datos, licencia ni evaluación.
- Licencia no disponible: no puede determinarse si el uso comercial está permitido; se desaconseja cualquier uso en producción.
- Riesgo elevado de alucinación: sin datos de evaluación, no puede acotarse la fiabilidad.
- El sufijo "Heretic" sugiere un posible relajamiento de salvaguardas de alineamiento, lo que incrementa el riesgo de generar contenido inapropiado o inseguro.
- Idiomas soportados desconocidos: no puede garantizarse un rendimiento adecuado en castellano.
- Procedencia y autoría no verificadas: el repositorio pertenece a un usuario individual sin trayectoria documentada en la información disponible.
- Cero descargas y un único "like": no existen señales de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-04) en los metadatos: inconsistencia que aconseja tratar el artefacto con máxima cautela.
- No apto para uso en producción, aplicaciones críticas ni entornos regulados sin auditoría previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Heretic

No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
