# kelpc/MixLid-onnx

## Resumen

MixLid-onnx es una exportación al formato ONNX del modelo MixLid, una variante basada en ModernBERT orientada a la identificación de idioma (language identification, de ahí el sufijo "Lid"). Lo publica el usuario `kelpc` en Hugging Face bajo licencia MIT y con etiquetas declaradas de `onnx`, `modernbert`, `custom_code` y `region:us`. El modelo resuelve la tarea de clasificar el idioma de un texto dado, un componente habitual en pipelines de filtrado de datos, enrutado multilingüe, preprocesado para LLM y detección de mezcla de idiomas en corpus.

La relevancia de esta ficha reside en que se trata de un artefacto recién publicado (creado el 25 de diciembre de 2026) y sin métricas ni documentación técnica en su model card más allá de la declaración de licencia. El repositorio ocupa aproximadamente 0,2 GB, lo que resulta coherente con un modelo tipo encoder de tamaño pequeño o mediano exportado a ONNX. La publicación no incluye información sobre arquitectura interna, número de parámetros, longitud de contexto, idiomas soportados ni datos de entrenamiento, por lo que la evaluación técnica debe considerarse preliminar.

Al tratarse de un repositorio con 0 descargas y 0 likes en el momento de la consulta, conviene tratarlo como un artifact en fase temprana o experimental: es utilizable como pieza de un pipeline ONNX, pero no hay evidencia publicada de calidad ni de cobertura de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder tipo transformer), exportado a ONNX; tag `custom_code` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos ONNX; no se documenta cuantizacion int8/int4) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,2 GB |
| Pipeline declarado | no disponible |
| Tarea inferida | identificacion de idioma (clasificacion de secuencia) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo se basa en ModernBERT, una familia de encoders transformer de última generación para tareas de clasificación y recuperación, con atención de longitud larga y kernels de atención optimizados. El sufijo "Lid" y las etiquetas del repositorio apuntan a la identificación de idioma, aunque la model card no describe la arquitectura concreta, la cabeza de clasificación, el vocabulario de etiquetas, ni el número de capas o dimensiones ocultas.

No se ha publicado ningún detalle sobre datos de entrenamiento: ni número de tokens, ni composición del corpus, ni si hubo ajuste fino supervisado, RLHF, DPO u optimización de calibración posterior. Tampoco se documenta si la exportación a ONNX se realizó con operadores estándar de ONNX Runtime o si mantiene operadores personalizados (el tag `custom_code` sugiere que sí, lo que implicaría la necesidad de registrar código personalizado al cargar el grafo). No se dispone de información sobre técnicas de cuantización, destilación o compresión aplicadas.

## Capacidades

- Identificación de idioma sobre texto (clasificación a nivel de secuencia), inferida a partir del nombre del modelo.
- Ejecución mediante ONNX Runtime, lo que permite despliegue en entornos sin dependencia de PyTorch.
- Potencial soporte de secuencias largas, si se hereda del backbone ModernBERT, aunque no está documentado.
- No hay información publicada sobre capacidades multilingües concretas, detección de códigos mixtos (code-switching) ni jerarquía de idiomas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni ventanas de contexto específicas.

## Casos de uso

- **Filtrado de corpus multilingües**: aplicar el modelo para etiquetar el idioma de cada documento en un dataset y descartar o separar los que no correspondan a los idiomas objetivo, con la ventaja de un despliegue ONNX ligero.
- **Enrutado de peticiones en aplicaciones multilingües**: en una API que atiende a usuarios en varios idiomas, usar la clasificación para dirigir cada consulta al agente, prompt o plantilla de idioma adecuado antes de llamar a un LLM mayor.
- **Preprocesado de pipelines de evaluación**: etiquetar los prompts y respuestas por idioma en benchmarks internos para segmentar el análisis de calidad y detectar fugas de idioma en respuestas del modelo generativo.
- **Control de calidad en plataformas de contenido**: clasificar automáticamente el idioma de textos enviados por usuarios para aplicar políticas de moderación por región o idioma.
- **Detección de code-switching en chats**: usar la salida para señalar mensajes que mezclan idiomas y activar mecanismos de normalización o de respuesta multilingüe en un asistente conversacional.
- **Despliegue en edge o contenedores sin GPU**: al estar exportado a ONNX con un tamaño de repo de ~0,2 GB, se puede integrar en servicios ligeros con ONNX Runtime para clasificación de idioma de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de precisión de identificación de idioma, ni pruebas sobre datasets como WiLI-2018, OpenLID o Wikipedia, ni comparaciones con modelos de referencia en la model card ni en el repositorio.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma oficial; con un repositorio de ~0,2 GB en ONNX, el modelo debería caber en menos de 1 GB de memoria en la mayoría de configuraciones estándar (fp32 o fp16).
- **GPU recomendadas**: no documentadas; al ser un encoder pequeño exportado a ONNX, cualquier GPU con soporte CUDA o incluso CPU es suficiente en principio. El tamaño no justifica GPUs de clase A100/H100 salvo por requisitos de concurrencia.
- **Consumer GPU**: previsiblemente cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060 y superiores) e incluso en memoria de sistema; no hay cifras oficiales.
- **Opciones de despliegue**: ONNX Runtime (CPU o GPU), integración en servicios web mediante bindings de ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM generativos, no encoders de clasificación).
- **Latencia y throughput**: no disponibles. Serían dependientes del hardware, del backend de ONNX Runtime y de la longitud de secuencia; sin datos publicados no es posible estimar cifras fiables.

## Comparativa con modelos similares

No hay datos suficientes del modelo para establecer una comparativa rigurosa en parámetros, contexto o rendimiento. Se indican equivalentes cualitativos de la misma categoría:

| Modelo | Tarea | Base | Licencia | Estado de la documentación |
|---|---|---|---|---|
| MixLid-onnx | Identificación de idioma (inferida) | ModernBERT (ONNX) | MIT | Repositorio recién creado, sin métricas |
| fastText lid.176 | Identificación de idioma | Bolsas de n-gramas | MIT/BSD según versión | Documentación pública extensa |
| GlotLID | Identificación de idioma | Múltiples backbones | Apache 2.0 | Paper y benchmarks publicados |
| ModernBERT-base (encoder crudo) | Clasificación general | ModernBERT | Apache 2.0 | Documentación detallada |

En estos términos, la principal ventaja comprobable de MixLid-onnx frente a alternativas es su formato ONNX y una licencia permisiva (MIT), mientras que la falta de benchmarks impide comparar precisión y cobertura de idiomas con fastText o GlotLID.

## Limitaciones y advertencias

- **Documentación inexistente**: la model card no contiene más que la declaración de licencia; no se especifican etiquetas de salida, idiomas cubiertos ni procedimiento de carga.
- **Sesgos desconocidos**: no hay información sobre la composición del dataset de entrenamiento ni sobre el rendimiento por idioma; es esperable un comportamiento sesgado hacia los idiomas mayoritarios del corpus, pero no está documentado.
- **Riesgo de alucinación de clase**: en clasificación de idioma, textos cortos o ambiguos (títulos, código, nombres propios) pueden asignarse a clases incorrectas; sin métricas no es posible acotar la tasa de error.
- **Limitaciones de contexto e idioma**: la ventana de contexto y el vocabulario de idiomas no están documentados; no se recomienda asumir cobertura universal.
- **Restricciones de licencia**: la licencia MIT es permisiva y permite uso comercial, pero no hay aclaración sobre dependencias (backbone ModernBERT y código de exportación) que podrían arrastrar sus propias licencias; verificar antes de uso en producción.
- **Operadores personalizados**: la etiqueta `custom_code` sugiere que la carga en ONNX Runtime podría requerir registrar código personalizado o usar el paquete que acompañe al export, lo que complica la portabilidad a backends de terceros.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en la fecha de consulta y fue creado el mismo día de la actualización; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kelpc/MixLid-onnx
