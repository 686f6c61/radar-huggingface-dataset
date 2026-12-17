# mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF

## Resumen

`mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF` es una colección de cuantizaciones GGUF con calibración imatrix generada por mradermacher a partir del modelo base `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`. Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token (de ahí la nomenclatura A3B), afinado sobre el modelo base y posteriormente sometido a un proceso de "abliteration" o "decensoring" que reduce los mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en que combina tres características poco frecuentes: arquitectura MoE eficiente en cómputo, capacidades multimodales (el autor indica que es un modelo de visión) y un ajuste orientado a eliminar restricciones de contenido. El repositorio ofrece más de veinte variantes de cuantización, desde IQ1_S (20,1 GB) hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores con múltiples aceleradores.

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés y japonés. El repositorio completo ocupa 687,6 GB y acumula 6.247 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo: 35B |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, entre otras |
| Idiomas soportados | Inglés y japonés (según la model card del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repositorio estático con quants sin imatrix y archivos mmproj para visión |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 56.376.690.560 parámetros totales según los metadatos del Hub y una designación comercial de 35B-A3B, lo que indica aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Esta configuración permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad representacional de un modelo mucho mayor.

El modelo base `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` ha sido sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) y "decensoring", orientado a reducir los mecanismos de seguridad del modelo original. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las cuantizaciones de este repositorio emplean calibración imatrix (etiqueta i1), que mejora la fidelidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y respuesta a instrucciones de múltiples turnos.
- Capacidades multimodales: el autor indica que es un modelo de visión, con archivos mmproj disponibles en el repositorio estático.
- Soporte de cuantización GGUF para despliegue en llama.cpp, Ollama y otros motores compatibles.
- Comportamiento "uncensored" o "decensored": el ajuste reduce los rechazos del modelo original ante solicitudes sensibles.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando sus respuestas con las del modelo base sin modificar, en un entorno controlado y con fines de análisis académico.
- Evaluación de cuantizaciones GGUF: la disponibilidad de más de veinte variantes con calibración imatrix permite medir el impacto de la precisión en la calidad de las respuestas para un modelo MoE de este tamaño.
- Despliegue en hardware de consumo: las variantes IQ2/IQ3 (22-31 GB) permiten ejecutar el modelo en GPUs de 24-32 GB de VRAM, algo inviable con los pesos en precisión completa.
- Procesamiento de documentos en inglés y japonés: el soporte bilingüe permite tareas de resumen, traducción y extracción de información en ambos idiomas.
- Análisis de imágenes: gracias a las capacidades de visión indicadas por el autor, puede emplearse en tareas de descripción de imágenes y respuesta visual a preguntas, siempre que se use el archivo mmproj correspondiente.
- Generación de contenido creativo sin restricciones temáticas: el ajuste decensored lo hace adecuado para aplicaciones de escritura creativa donde el modelo original rechazaría ciertos temas, con la debida advertencia sobre responsabilidad de uso.
- Prototipado de asistentes conversacionales: la arquitectura MoE con ~3B activos ofrece una latencia baja en hardware modesto, adecuada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 GB (IQ1_S) y más de 50 GB (Q6_K) según la cuantización elegida; la variante recomendada Q4_K_M ocupa 36,7 GB.
- GPU recomendadas: para las cuantizaciones IQ2/IQ3, GPUs de 24-32 GB como RTX 3090, RTX 4090 o A6000; para Q4_K_M y superiores, A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones IQ2_XXS a IQ3_M (22-28 GB), aunque con margen ajustado; las cuantizaciones Q4_K_M y superiores requieren 40 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; para visión, usar el archivo mmproj del repositorio estático.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF | ~56B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (base) | ~56B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF (quants estáticos) | ~56B totales / ~3B activos | No disponible | Apache 2.0 | GGUF estáticos en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la familia Qwen4.

## Limitaciones y advertencias

- El ajuste "uncensored" y "abliterated" elimina mecanismos de rechazo del modelo original, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; como en cualquier modelo de lenguaje, existe riesgo en tareas factuales.
- Cobertura lingüística limitada a inglés y japonés según la model card; el rendimiento en castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base modificado puede arrastrar obligaciones o consideraciones éticas adicionales no detalladas.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El repositorio ocupa 687,6 GB; descargar la colección completa no es práctico para la mayoría de usuarios.
- No se dispone de información sobre la longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- La fecha de creación del repositorio (2026-12-14) y la nomenclatura Qwen4 deben verificarse, ya que no se dispone de documentación oficial adicional que confirme las características del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
