# mradermacher/Inkling-2-Mini-abliterated-i1-GGUF

## Resumen

Inkling-2-Mini-abliterated-i1-GGUF es una recopilación de cuantizaciones GGUF, generadas por mradermacher, del modelo mrfakename/Inkling-2-Mini-abliterated. El modelo base es un transformer de tipo mezcla de expertos (MoE) de aproximadamente 26.070 millones de parámetros totales, distribuido bajo licencia Apache 2.0 y etiquetado como "lucid", "abliterated" y "uncensored". La variante "abliterated" implica que se ha aplicado una técnica de eliminación de la dirección de rechazo en el espacio de activaciones, orientada a reducir las negativas del modelo ante ciertas peticiones.

Este repositorio no contiene los pesos originales en safetensors, sino un conjunto amplio de cuantizaciones en formato GGUF (desde IQ1_S hasta Q6_K, además de un fichero imatrix), pensadas para ejecución local con llama.cpp y derivados. El tamaño total del repositorio es de 311,6 GB, lo que refleja la acumulación de todas las variantes de cuantización.

La relevancia práctica del modelo reside en su condición de MoE de ~26B con cuantizaciones que caben en GPUs de consumo en sus variantes de 4 bits (Q4_K_M, 17,6 GB), y en su orientación a usos conversacionales sin las restricciones habituales de alineamiento. No obstante, la información pública disponible sobre arquitectura detallada, contexto, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según etiqueta del autor; detalles no disponibles |
| Parámetros totales | 26.070.385.152 (~26,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, más fichero imatrix |
| Idiomas soportados | inglés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors no está incluido en este repositorio |

## Arquitectura y entrenamiento

La model card del repositorio solo indica las etiquetas "moe" y "lucid", y remite al modelo base mrfakename/Inkling-2-Mini-abliterated. No se detalla el número de expertos, el enrutador, la dimensión oculta, el número de capas ni la longitud de contexto nativa. El recuento real de safetensors del modelo base (26.070.385.152 parámetros) confirma el orden de magnitud de ~26B totales, coherente con una arquitectura MoE de tamaño medio.

El proceso de "abliteration" consiste en identificar y restar la dirección de activación asociada al rechazo, de modo que el modelo deja de declinar peticiones que el modelo original rechazaría. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF o DPO en el modelo original. Las cuantizaciones i1 de mradermacher se generan con fichero imatrix (matriz de importancia), lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño, especialmente en los niveles bajos de bits.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base.
- Modo "uncensored": menor tasa de rechazos ante peticiones que un modelo alineado estándar declinaría.
- Capacidad multimodal: la model card indica que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático; no se confirma la disponibilidad efectiva de proyección visual en este repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Experimentación con modelos MoE en local: las cuantizaciones de 4 bits (Q4_K_M, 17,6 GB) permiten ejecutar un MoE de ~26B en una GPU de 24 GB, útil para estudiar el comportamiento de arquitecturas MoE sin infraestructura de centro de datos.
- Investigación sobre alineamiento y abliteration: comparar las respuestas del modelo abliterated frente al original permite estudiar cómo la eliminación de la dirección de rechazo afecta a la distribución de respuestas y a la tasa de negativas.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa con temáticas sensibles donde un modelo alineado rechazaría la petición; requiere revisión humana por el riesgo de contenido inapropiado.
- Prototipado de asistentes conversacionales en inglés: con contexto conversacional multi-turno, sirve para validar pipelines de diálogo antes de pasar a modelos con soporte comercial y garantías.
- Evaluación de cuantizaciones GGUF: el repositorio ofrece una escalera completa de cuantizaciones (de IQ1_S a Q6_K) con fichero imatrix, lo que permite medir la degradación de perplejidad y calidad según el nivel de bits en un MoE real.
- Despliegue en estaciones de trabajo con llama.cpp u Ollama: para tareas de generación de texto offline en inglés donde no se requiere tool calling ni contexto muy largo, con la ventaja de no enviar datos a la nube.
- Análisis de sesgos y contenido dañino: al ser un modelo sin las salvaguardas habituales, es útil como caso de estudio en auditorías de seguridad de modelos y en la construcción de clasificadores de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~8,7 GB; IQ2_M ~10,8 GB; IQ3_M ~13,0 GB; IQ4_XS ~14,5 GB; Q4_K_M ~17,6 GB; Q5_K_M ~20,0 GB; Q6_K ~23,6 GB. Añadir margen para el contexto KV cache, que en un MoE de ~26B puede ser considerable con ventanas largas.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas variantes; A100 40/80 GB o H100 para las variantes de mayor calidad y contextos largos; GPUs de 16 GB (RTX 4080, RX 7900 XT) limitadas a IQ3 o IQ4_XS.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3, con pérdida de calidad apreciable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros son de tipo i1 con imatrix, por lo que conviene usar versiones recientes de llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser MoE, el throughput depende del número de parámetros activos por token, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated (este) | ~26,07B (MoE) | no disponible | Apache 2.0 | GGUF (i1) | Abliterated, inglés, sin benchmarks publicados |
| mrfakename/Inkling-2-Mini-abliterated | ~26,07B (MoE) | no disponible | Apache 2.0 | safetensors (modelo base) | Versión original sin cuantizar de la que deriva este repositorio |
| mradermacher/Inkling-2-Mini-abliterated-GGUF | ~26,07B (MoE) | no disponible | Apache 2.0 | GGUF estáticas | Mismas cuantizaciones sin imatrix; incluye mmproj si existe |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables para comparar rendimiento |

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": la eliminación de la dirección de rechazo puede degradar la coherencia en tareas que requieren matices éticos y aumenta el riesgo de generar contenido dañino, ilegal o inexacto sin advertencia.
- Riesgo de alucinación: no hay benchmarks publicados que permitan acotar la fiabilidad factual; en un modelo sin alineamiento completo, la confianza en las respuestas debe ser baja sin verificación externa.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado y sobre el cumplimiento de normativa aplicable (por ejemplo, en la UE, el AI Act).
- Ausencia de benchmarks: no se puede comparar objetivamente con alternativas; cualquier elección debe basarse en evaluación propia.
- Cuantizaciones de muy baja calidad: IQ1_S, IQ1_M y Q2_K_S degradan notablemente la calidad según las propias notas del autor; no son aptas para producción.
- Visión: la model card menciona que es un modelo de visión, pero no se confirma que este repositorio incluya los ficheros mmproj necesarios; verificar en el repositorio estático antes de asumir capacidades multimodales.
- Fecha de creación del repositorio (2026-11-25): conviene verificar la vigencia y el soporte del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/mrfakename/Inkling-2-Mini-abliterated
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-abliterated-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Inkling-2-Mini-abliterated-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
