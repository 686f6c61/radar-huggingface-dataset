# lyber-ai/Kimi-K3.1-Pro-UNCENSORED-MXFP4

## Resumen

Kimi-K3.1-Pro-UNCENSORED-MXFP4 es una versión sin censura (uncensored) y cuantizada en MXFP4 del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por el usuario lyber-ai en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 2,78 billones de parámetros totales, orientado a generación de texto, razonamiento y tool calling, con soporte declarado para siete idiomas (inglés, chino, español, francés, japonés, coreano y ruso).

La relevancia de esta ficha radica en dos factores: por un lado, la escala extrema del modelo base (del orden de billones de parámetros, muy por encima de los modelos abiertos convencionales), y por otro, el hecho de que se distribuye en formato MXFP4 de 8 bits, lo que reduce sustancialmente el espacio necesario frente a los pesos en precisión completa. El repositorio ocupa aproximadamente 1,97 TB, lo que da una idea de la magnitud del despliegue requerido.

El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es la del modelo base (kimi-k31-pro), no una licencia abierta estándar, por lo que su uso comercial debe revisarse con detalle. No se dispone de información publicada sobre benchmarks, datos de entrenamiento ni detalles de la cuantización en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia kimi_k31, con código personalizado (custom_code) |
| Parametros totales | 2.780.110.363.392 (2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8 bits) en esta publicación; el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | kimi-k31-pro (licencia propia del modelo base, "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) identificada en los metadatos como `kimi_k31`, con código personalizado (`custom_code`) que requiere cargar la implementación específica del repositorio mediante `trust_remote_code`. El número total de parámetros asciende a 2,78 billones, aunque no se especifica en la información disponible cuántos parámetros se activan por token ni cuántos expertos componen la mezcla. La publicación emplea cuantización MXFP4, un formato de coma flotante de 4 bits con escala compartida por bloque (microscaling), lo que explica el tamaño de repositorio de 1,97 TB.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal. La modificación "uncensored" implica un ajuste fino (finetune) sobre el modelo base `moonshotai/Kimi-K3.1-Pro` orientado a eliminar restricciones de contenido, pero no se detalla la metodología empleada ni el volumen de datos de dicho ajuste.

## Capacidades

- Generación de texto y razonamiento de propósito general, con soporte declarado de "reasoning" en las etiquetas del repositorio.
- Tool calling / function calling, indicado explícitamente en los tags del modelo.
- Capacidades de agente y razonamiento multi-paso, coherentes con el soporte de tool calling.
- Multilingüismo en siete idiomas: inglés, chino, español, francés, japonés, coreano y ruso.
- Modo "uncensored": el ajuste elimina parte de las restricciones de contenido del modelo base, lo que amplía el rango de respuestas pero incrementa los riesgos de seguridad.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- No se documentan capacidades de visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM de escala extrema tras eliminar restricciones de contenido, comparándolo con el modelo base alineado para analizar diferencias en tasas de rechazo y sesgos.
- Generación de código y asistencia técnica en pipelines: gracias al soporte de tool calling, puede integrarse en flujos de CI/CD para generar parches, explicar errores de compilación o invocar herramientas de análisis estático.
- Procesamiento multilingüe de documentación técnica: con siete idiomas soportados, resulta adecuado para traducir y resumir documentación entre inglés, chino, español, francés, japonés, coreano y ruso en un único modelo.
- Agentes autónomos de investigación: el razonamiento multi-paso y el tool calling permiten construir agentes que consulten APIs, bases de datos o motores de búsqueda y encadenen varias llamadas para resolver tareas complejas.
- Generación de contenido creativo sin restricciones temáticas: el ajuste uncensored lo hace útil para proyectos de escritura que abordan temas que los modelos alineados suelen rechazar, siempre con revisión humana.
- Evaluación comparativa de cuantizaciones: al publicarse en MXFP4, sirve para medir la degradación de calidad frente a los pesos originales en tareas de razonamiento y generación de código.
- Experimentación en clústeres de investigación: su escala lo convierte en un banco de pruebas para técnicas de paralelización, serving distribuido y optimización de memoria en infraestructuras HPC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,78 billones de parámetros en MXFP4 (aproximadamente 4 bits por peso más escalas), el peso de los pesos ronda los 1,4-1,9 TB, por lo que se requiere un clúster multi-GPU con al menos 2 TB de memoria agregada para cargar el modelo completo.
- GPU recomendadas: clústeres de H100 (80 GB) o B200; se necesitan del orden de 24-30 H100 para alojar los pesos en MXFP4 con margen para el estado de activaciones y KV cache.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 5090, etc.); el modelo excede por varios órdenes de magnitud la VRAM disponible en una sola tarjeta.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el camino documentado; para serving a escala se requeriría vLLM o TGI con soporte de MoE y paralelización tensorial/pipeline, aunque no se confirma compatibilidad en la información disponible. llama.cpp y Ollama no son viables por el tamaño.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-UNCENSORED-MXFP4 | 2,78 B (MoE) | no disponible | kimi-k31-pro | Gated en HF |
| Kimi-K3.1-Pro (base) | 2,78 B (MoE) | no disponible | kimi-k31-pro | Gated en HF |
| Otros modelos abiertos de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks que permita comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de seguridad del modelo base, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación inherente a los LLM de gran escala, agravado por la falta de benchmarks publicados que permitan calibrar su fiabilidad.
- Licencia `kimi-k31-pro` de tipo "other": es imprescindible revisar los términos antes de cualquier uso comercial; el acceso gated implica condiciones adicionales de aceptación.
- No se documentan la longitud de contexto ni los parámetros activos, lo que dificulta planificar el dimensionamiento de la inferencia y el coste por token.
- El tamaño del repositorio (1,97 TB) y los requisitos de memoria hacen inviable el despliegue fuera de infraestructuras de clúster.
- La cuantización MXFP4 puede introducir degradación de calidad frente a los pesos originales, especialmente en tareas de razonamiento matemático y generación de código; no se han publicado evaluaciones al respecto.
- El soporte multilingüe declarado no garantiza un rendimiento homogéneo; los idiomas con menos datos de entrenamiento (español, coreano, ruso) podrían mostrar peor calidad.
- La etiqueta `custom_code` obliga a ejecutar código del repositorio con `trust_remote_code=True`, lo que supone un riesgo de seguridad si no se audita previamente.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Kimi-K3.1-Pro-UNCENSORED-MXFP4
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
