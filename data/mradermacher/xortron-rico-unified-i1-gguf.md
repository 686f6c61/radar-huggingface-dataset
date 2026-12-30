# mradermacher/XORTRON-RICO-UNIFIED-i1-GGUF

## Resumen

XORTRON-RICO-UNIFIED-i1-GGUF es un conjunto de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base darkc0de/XORTRON-RICO-UNIFIED, un modelo de aproximadamente 27,32 mil millones de parámetros obtenido mediante fusión de modelos (mergekit). Lo publica el cuantizador mradermacher, no un laboratorio de investigación, y el repositorio apareció en el Hub el 27 de diciembre de 2026 con actualización el mismo día.

El interés práctico reside en que ofrece variantes cuantizadas con imatrix (etiquetadas como i1) en un rango enorme de calidades, desde i1-IQ1_S (7,9 GB) hasta i1-Q6_K (22,6 GB), lo que permite ejecutar un modelo de 27B en GPUs de consumo con formatos como Q4_K_M (17,1 GB) o Q4_K_S (16,0 GB). El modelo base se presenta con etiquetas de merge, uncensored, heretic y not-for-all-audiences, y la model card especifica que se trata de un modelo con capacidades de visión y que la cuantización se hizo con imatrix.

El repositorio no incluye información sobre licencia, idiomas, arquitectura detallada, longitud de contexto ni benchmarks, por lo que cualquier evaluación para producción exige consultar el modelo base y realizar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base está etiquetado como merge con mergekit; no se detalla si es transformer denso o MoE) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no hay dato de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (también existe un fichero imatrix y una versión estática en el repositorio XORTRON-RICO-UNIFIED-GGUF) |
| Idiomas soportados | inglés (según la model card del base; no se listan otros) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base está en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos del modelo base más allá de las etiquetas: procede de un proceso de fusión con mergekit, lo que implica que combina pesos de varios modelos que no se identifican en la información disponible. El tamaño, 27.320.697.856 parámetros, sugiere un transformer de la familia ~27B, pero no se confirma ni el número de capas, ni la dimensión, ni si emplea atención lineal o esparcida.

La model card menciona que el modelo base es de visión y que los ficheros mmproj (si existen) residen en el repositorio estático XORTRON-RICO-UNIFIED-GGUF. No hay información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron RLHF o DPO. El autor etiqueta el modelo como uncensored y heretic, lo que indica que se han reducido o eliminado los mecanismos de rechazo, probablemente mediante ajuste o abliteration. Tampoco se documenta el método de cuantización i1 (Imatrix 1), salvo que se usa un fichero imatrix aportado en el propio repositorio.

## Capacidades

- Generación de texto conversacional (etiqueta Conversational en el Hub).
- Razonamiento y generación de código: no documentadas explícitamente, pero plausibles por tamaño; sin evidencia en la información disponible.
- Capacidades de visión: la model card indica que es un modelo de visión y remite a los ficheros mmproj del repositorio estático.
- Modo "uncensored": respuestas sin filtros de rechazo, orientado a investigación.
- Multiidioma: solo inglés según las etiquetas; sin soporte declarado de español.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Etiquetas think o modo de razonamiento explícito: no disponible.

## Casos de uso

- Investigación de comportamiento sin filtros: el modelo está orientado a estudiar cómo se comportan los LLM cuando se eliminan mecanismos de rechazo, con foco en seguridad y alineamiento, gracias a las etiquetas uncensored y heretic.
- Despliegue local en GPU de consumo: la variante i1-Q4_K_M (17,1 GB) cabe en una RTX 4090 de 24 GB o una RTX 3090, permitiendo ejecutar un modelo de 27B en local con calidad razonable.
- Cuantización personalizada: el repositorio incluye el fichero imatrix (0,1 GB), útil para generar cuantizaciones propias con calibración específica de dominio.
- Documentación y redacción en inglés: generación de texto largo y conversacional en inglés, aprovechando las cuantizaciones Q5_K_M (19,8 GB) o Q6_K (22,6 GB) para máxima fidelidad.
- Entorno de pruebas para la comunidad GGUF: como punto de partida para validar diferencias de calidad entre familias IQ y K en un mismo modelo de 27B.
- Tareas de visión (si se acompaña del mmproj del repositorio estático): descripción de imágenes y preguntas visuales en local, aunque sin documentación de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente el tamaño del fichero GGUF más un margen del 10–20 %; por ejemplo, i1-Q4_K_M (17,1 GB) requiere ~20 GB, i1-Q6_K (22,6 GB) requiere ~26 GB, i1-IQ2_M (10,7 GB) requiere ~13 GB.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 3090 para i1-Q4_K_M o i1-Q4_K_S; A100 40/80 GB o H100 para i1-Q6_K y cuantizaciones superiores; RTX 4070 Ti Super (16 GB) para i1-IQ3_M (13,1 GB) o i1-IQ3_S (12,9 GB) con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti Super, RTX 4090, RTX 3090 y RTX 5090; no en GPUs de 8 GB ni 12 GB salvo cuantizaciones IQ1 o IQ2 de baja calidad.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM solo con soporte GGUF experimental; TGI no aplica directamente a GGUF.
- Latencia y throughput estimados: no disponibles; sin datos publicados por el autor.
- Nota: el repositorio ocupa 311,1 GB, así que conviene descargar solo la variante deseada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mradermacher/XORTRON-RICO-UNIFIED-i1-GGUF | 27,32B | no disponible | no disponible | GGUF en Hugging Face | Cuantizaciones i1 con imatrix; base darkc0de/XORTRON-RICO-UNIFIED |
| mradermacher/XORTRON-RICO-UNIFIED-GGUF | 27,32B | no disponible | no disponible | GGUF estático en Hugging Face | Moplas y cuantizaciones estáticas; contiene mmproj |
| darkc0de/XORTRON-RICO-UNIFIED | 27,32B | no disponible | no disponible | transformers/safetensors | Modelo base; sin benchmarks publicados en esta información |
| Otros LLM de ~27B de la comunidad | no disponible | no disponible | no disponible | no disponible | Sin datos comparables en la información proporcionada |

No hay datos de benchmarks que permitan comparar rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; consultar el modelo base antes de cualquier uso en producción.
- Etiqueta not-for-all-audiences y orientación uncensored/heretic: implica contenido sin filtros de seguridad, riesgo de generar material sensible, y necesidad de mitigaciones propias si se expone a usuarios finales.
- Solo inglés declarado: deterioro esperable en español y otros idiomas.
- Sin benchmarks: no hay evidencia publicada de calidad en razonamiento, código o matemáticas.
- Riesgo de alucinación y de deriva conversacional: los modelos fusionados suelen heredar incoherencias de los modelos origen; sin evaluación puede haber inestabilidad en respuestas largas.
- Calidad de cuantizaciones bajas: el propio autor advierte que IQ1_S es "para desesperados", IQ1_M es "casi desesperado" y Q2_K_S es "muy baja calidad"; evitarlas en aplicaciones reales.
- Contexto desconocido: no se puede planificar el uso de ventanas largas sin verificar el máximo soportado en el modelo base.
- El repositorio completo ocupa 311,1 GB: cuidado con el ancho de banda y el almacenamiento al descargar.
- Modelo de visión solo si se acompaña del mmproj del repositorio estático; el i1-GGUF no lo incluye.
- Sin información de pipeline ni licencia en el Hub: conviene revisar el modelo base darkc0de/XORTRON-RICO-UNIFIED para confirmar procedencia y restricciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/XORTRON-RICO-UNIFIED-i1-GGUF
- Repositorio estático (y mmproj): https://huggingface.co/mradermacher/XORTRON-RICO-UNIFIED-GGUF
- Modelo base: https://huggingface.co/darkc0de/XORTRON-RICO-UNIFIED
- Tabla resumen de descargas: https://hf.tst.eu/model#XORTRON-RICO-UNIFIED-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
- Paper o blog del modelo base: no disponible
