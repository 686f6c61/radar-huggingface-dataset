# mradermacher/Fractured-Light-26B-A4B-Version-B-GGUF

## Resumen

Fractured-Light-26B-A4B-Version-B-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo Fractured-Light-26B-A4B-Version-B, publicada por el usuario mradermacher. El modelo original, alojado en el repositorio Sorihon/Fractured-Light-26B-A4B-Version-B, es el resultado de un merge de modelos realizado con mergekit, según las etiquetas del propio repositorio.

El modelo cuenta con 25.971.339.550 parámetros totales (aproximadamente 26.000 millones). El sufijo "A4B" del nombre sugiere una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parámetros activos por token, aunque este dato no está confirmado en la model card. El repositorio proporciona 11 cuantizaciones GGUF con tamaños que van de 10,9 GB (Q2_K) a 27,7 GB (Q8_0), lo que facilita el despliegue en hardware de consumo mediante herramientas como llama.cpp u Ollama.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 26B en GPUs de consumo o en configuraciones de memoria reducida gracias a las cuantizaciones, y en que la publicación de mradermacher ofrece variantes optimizadas (Q4_K_M como "fast, recommended" y Q6_K como "very good quality") junto con una versión con cuantizaciones ponderadas/imatrix publicada en un repositorio hermano.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida del sufijo "A4B"; no confirmada en la model card |
| Parametros totales | 25.971.339.550 |
| Parametros activos | aproximadamente 4.000 millones, inferido del sufijo "A4B"; no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); versiones ponderadas/imatrix en repositorio i1-GGUF |
| Idiomas soportados | inglés (etiqueta "en") |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo base es el resultado de un merge de modelos (etiquetas "mergekit" y "merge" en el repositorio), lo que implica que se ha construido combinando los pesos de dos o más modelos preexistentes mediante las técnicas de fusión de mergekit. No se dispone de información sobre los modelos de origen del merge, el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO. No se han documentado innovaciones técnicas específicas de atención o decodificación en la información disponible.

Los 25.971.339.550 parámetros totales y el sufijo "A4B" sugieren una arquitectura MoE con aproximadamente 4.000 millones de parámetros activos, similar a configuraciones de modelos como Qwen1.5-MoE-A2.7B o Mixtral. Esta inferencia no está confirmada por la model card, que no aporta detalles arquitectónicos más allá de las etiquetas del repositorio.

## Capacidades

- Generación de texto en inglés (único idioma etiquetado)
- Cuantizaciones GGUF listas para inferencia local con llama.cpp, Ollama y servidores compatibles
- Compatibilidad con endpoints (etiqueta "endpoints_compatible")
- Capacidades de razonamiento, código o matemáticas: no documentadas en la información disponible
- Soporte de tool calling / function calling: no documentado
- Soporte de agentes y razonamiento multi-paso: no documentado
- Capacidades multimodales (visión, audio): no documentadas

## Casos de uso

- Inferencia local en estación de trabajo: el modelo puede ejecutarse en GPUs de consumo con 16-24 GB de VRAM usando las cuantizaciones Q4_K_S (16,0 GB) o Q4_K_M (17,3 GB), recomendadas por el autor para un equilibrio entre calidad y velocidad.
- Prototipado en entornos con VRAM limitada: la cuantización Q2_K (10,9 GB) permite cargar el modelo en GPUs de 12 GB, a costa de una pérdida de calidad perceptible, útil para pruebas de concepto y evaluación de la arquitectura MoE.
- Servicio de generación de texto en inglés: dado que el modelo está etiquetado solo en inglés, es adecuado para aplicaciones de generación de texto, resúmenes o redacción en ese idioma; para otros idiomas no hay garantías.
- Evaluación de cuantizaciones para investigación: el repositorio ofrece 11 variantes de cuantización con tamaños documentados, lo que permite estudiar el impacto del nivel de cuantización en la calidad de salida de un modelo MoE de ~26B.
- Despliegue con llama.cpp u Ollama: los ficheros GGUF estáticos se cargan directamente en estas herramientas, facilitando la integración en pipelines locales sin necesidad de infraestructura GPU de datacenter.
- Comparación de arquitecturas MoE fusionadas: al ser un modelo resultante de mergekit, puede emplearse como caso de estudio en trabajos que analicen el comportamiento de merges de modelos MoE frente a sus componentes originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K 10,9 GB; Q3_K_S 12,6 GB; Q3_K_M 13,7 GB; Q3_K_L 14,2 GB; IQ4_XS 14,6 GB; Q4_K_S 16,0 GB; Q4_K_M 17,3 GB; Q5_K_S 18,6 GB; Q5_K_M 19,7 GB; Q6_K 23,3 GB; Q8_0 27,7 GB. A estas cifras hay que añadir el espacio de contexto en ejecución.
- GPUs recomendadas: no documentadas explícitamente. Por tamaño, Q4_K_M (17,3 GB) cabe en RTX 4090 (24 GB), A6000 (48 GB) y A100 40/80 GB; Q8_0 (27,7 GB) requiere A6000, A100 o H100.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q2_K a Q5_K en GPUs de 12-24 GB; Q6_K y Q8_0 superan los 24 GB y requieren hardware profesional o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier servidor compatible con GGUF; el modelo base soporta transformers (etiqueta "transformers") y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato cuantizado |
|---|---|---|---|---|---|
| Fractured-Light-26B-A4B-Version-B-GGUF | 25,97B | ~4B (inferido) | no disponible | no disponible | GGUF (11 variantes) |
| Modelos MoE comparables de ~22-47B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría en los datos proporcionados para establecer una comparativa con cifras fiables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Sorihon/Fractured-Light-26B-A4B-Version-B antes de cualquier uso en producción.
- Solo inglés etiquetado: el rendimiento en castellano u otros idiomas no está garantizado.
- Origen del merge no documentado: no se conocen los modelos de origen ni las proporciones de la fusión, lo que dificulta evaluar sesgos heredados.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S, Q3_K_M) degradan la calidad de salida; el propio autor advierte "lower quality" en Q3_K_M y recomienda Q4_K_S o Q4_K_M como equilibrio.
- Arquitectura MoE inferida pero no confirmada en la model card: el número de expertos, el enrutamiento y el contexto máximo no están documentados.
- Riesgo de alucinación propio de modelos base sin ajuste de alineación documentado; no hay evidencia de fine-tuning instructivo en la información disponible.
- Contexto máximo desconocido: no se puede planificar el uso en tareas de contexto largo sin verificarlo en el repositorio base.
- Repositorio grande (187,7 GB en total): la descarga de todas las variantes es muy costosa; conviene seleccionar únicamente la cuantización objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Fractured-Light-26B-A4B-Version-B
- Versión con cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Fractured-Light-26B-A4B-Version-B-i1-GGUF
- Página de vista general de cuantizaciones: https://hf.tst.eu/model#Fractured-Light-26B-A4B-Version-B-GGUF
- Peticiones de modelos a mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
