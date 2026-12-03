# mradermacher/Inkling-2-Mini-Heretic-GGUF

## Resumen

Inkling-2-Mini-Heretic-GGUF es la versión cuantizada en formato GGUF del modelo JoaoZaokk/Inkling-2-Heretic, un derivado "abliterated" (sin censura) del modelo base Inkling-2-Mini de Thinking Machines. Las cuantizaciones han sido generadas por mradermacher, un conocido publicador de quants en Hugging Face, y están pensadas para su uso con llama.cpp y entornos de inferencia local. El modelo pertenece a la familia Inkling 2, que según las etiquetas de la model card emplea una arquitectura MoE (Mixture of Experts) con "looped-transformer", decodificación especulativa (MTP) y una ventana de contexto de hasta 1M de tokens.

Con aproximadamente 26.070 millones de parámetros totales (según los pesos en safetensors del modelo base), el modelo se posiciona en la gama media-alta, apto para GPUs de consumo con cuantizaciones agresivas (Q2_K a partir de 11 GB) y para GPUs profesionales en cuantizaciones de mayor calidad. La variante "Heretic" implica que el modelo ha sido sometido a un proceso de abliteration, eliminando las capas de rechazo del modelo original, lo que lo hace útil para investigación sobre alineamiento y para aplicaciones donde el modelo base rechazaría peticiones legítimas.

La licencia Apache 2.0 del modelo permite uso comercial sin restricciones significativas, lo que junto con el formato GGUF y el soporte multimodales (archivos mmproj) lo convierten en una opción atractiva para despliegues locales y pipelines de investigación. La información disponible sobre el modelo base original es limitada, por lo que varios datos técnicos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con looped-transformer (según tags); detalles no disponibles |
| Parámetros totales | 26.070.385.152 (~26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (según tag "1m-context") |
| Tipos de cuantización | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes i1 (imatrix) en repo separado |
| Idiomas soportados | en (inglés, según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Según las etiquetas de la model card, el modelo emplea una arquitectura MoE (Mixture of Experts) con un diseño de "looped-transformer", lo que sugiere un transformer con capas recurrentes o reutilizadas para aumentar la profundidad efectiva sin incrementar linealmente el coste computacional. También se mencionan técnicas de decodificación especulativa (MTP, multi-token prediction) y "dspark", aunque no se detalla su implementación concreta. El tag "rtx-3090" y "cuda" indican que el modelo está optimizado para inferencia en GPUs de consumo con CUDA.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base original. La variante "Heretic" implica un proceso de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones), pero no se documentan los detalles del procedimiento ni los datos usados para ello. La model card del quantizador no incluye información sobre el entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, con soporte para diálogos multi-turno.
- Razonamiento y capacidades de "thinking" (según tags "thinkingmachines", aunque no se detalla el modo).
- Capacidades multimodales: los archivos mmproj (Q8_0 y f16) indican soporte de entrada de imágenes o audio (no especificado).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificación especulativa (MTP) para acelerar la inferencia.
- Modelo "uncensored" / "abliterated": no aplica rechazos de seguridad del modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente, aunque el contexto largo y el modo thinking lo sugieren.
- Multilingüe: solo inglés declarado; otros idiomas no disponibles.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo abliterated permite estudiar el comportamiento sin capas de rechazo, comparándolo con el modelo base para analizar qué direcciones de activación codifican la negativa.
- Procesamiento de documentos largos: con 1M de tokens de contexto, se puede usar para resumir o extraer información de libros completos, expedientes o bases de código extensas en una sola pasada.
- Asistencia conversacional local: gracias a las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB), puede desplegarse en una RTX 3090 o 4090 para chatbots privados sin dependencia de la nube.
- Generación de contenido creativo sin restricciones: la variante Heretic evita los rechazos del modelo original, útil para ficción, guiones o contenido sensible legítimo.
- Análisis multimodal local: los archivos mmproj permiten procesar imágenes junto con texto en entornos con llama.cpp, por ejemplo para descripción de imágenes o extracción de información de capturas.
- Evaluación de cuantizaciones: el conjunto de quants (desde Q2_K hasta Q8_0) permite a investigadores medir el impacto de la cuantización en la perplejidad y calidad de un modelo MoE de 26B.
- Prototipado de pipelines con decodificación especulativa: el soporte MTP permite experimentar con técnicas de aceleración de inferencia en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de quant):
  - Q2_K: ~11 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - F16: ~52 GB (estimado a partir de 26B parámetros)
- GPU recomendadas: RTX 3090 (24 GB) o RTX 4090 (24 GB) para quants Q4–Q5; A100 40/80 GB o H100 para Q8_0 y F16. El tag "rtx-3090" sugiere que el modelo está pensado para caber en 24 GB con cuantización.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q4_K_M o inferiores; en GPUs de 16 GB con Q2_K o Q3_K_S (con posible offloading parcial).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (endpoints_compatible según tags). No se menciona vLLM ni TGI para esta versión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic-GGUF | ~26,07 B | 1M | Apache 2.0 | GGUF | MoE, abliterated, multimodal |
| Modelo base Inkling-2-Mini (Thinking Machines) | no disponible | 1M (según tag) | no disponible | safetensors | Versión original con alineamiento |
| Otras variantes Heretic de la familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE de ~26B con contexto de 1M y variante abliterated) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" / "uncensored": no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o sesgado. No apto para producción sin capas de moderación externas.
- Sesgos conocidos: no documentados en la información disponible; el modelo base probablemente hereda sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado; como todo LLM, puede inventar información, especialmente en contextos largos.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto de 1M: el tag lo indica, pero no se confirma la calidad de recuperación en ventanas tan largas ni el coste de memoria asociado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la variante Heretic podrían tener condiciones adicionales no documentadas aquí; verificar la licencia del modelo base JoaoZaokk/Inkling-2-Mini-Heretic.
- El proceso de abliteration puede degradar capacidades de razonamiento o coherencia en comparación con el modelo original; no hay benchmarks que lo confirmen.
- La información sobre arquitectura, entrenamiento y benchmarks es muy escasa; los datos técnicos deben tratarse con cautela.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-GGUF
- Modelo base: https://huggingface.co/JoaoZaokk/Inkling-2-Mini-Heretic
- Quants i1 (imatrix): https://huggingface.co/mradermacher/Inkling-2-Mini-Heretic-i1-GGUF
- Página de descargas del quantizador: https://hf.tst.eu/model#Inkling-2-Mini-Heretic-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
