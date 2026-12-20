# mradermacher/gemma-4-12b-super-i1-GGUF

## Resumen

`mradermacher/gemma-4-12b-super-i1-GGUF` es una colección de cuantizaciones en formato GGUF, generadas con método imatrix (i1), del modelo base `shareit/gemma-4-12b-super`. El trabajo de cuantización lo firma mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF de modelos abiertos para su uso con llama.cpp y derivados. El modelo base pertenece a la familia Gemma 4 y cuenta con aproximadamente 11.907 millones de parámetros según los metadatos del Hub.

La relevancia de esta publicación radica en que permite ejecutar un modelo de casi 12.000 millones de parámetros en hardware de consumo mediante cuantizaciones que van desde 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K), con la opción recomendada de Q4_K_M en torno a 7,5 GB. El modelo base está etiquetado como conversational y de tipo vision, aunque los ficheros mmproj (proyección multimodal) no se incluyen en este repositorio, sino en el repositorio estático del mismo autor. La licencia declarada es Apache 2.0 y el único idioma soportado según la model card es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; detalles de transformer/MoE no especificados en la información proporcionada) |
| Parametros totales | 11.907.350.576 (~11,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (método imatrix i1) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `shareit/gemma-4-12b-super` en la documentación proporcionada. Los metadatos indican que pertenece a la familia Gemma 4 y que ha sido objeto de entrenamiento continuado (tag `continual-learning`), pero no se especifican el número de capas, el tipo de atención, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución técnica de este repositorio concreto es la cuantización con método imatrix (i1), que utiliza una matriz de importancia calculada sobre un corpus de calibración para asignar bits de forma no uniforme a los tensores. El autor incluye además el fichero `gemma-4-12b-super.imatrix.gguf` (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. Se indica que el modelo base es de tipo vision, pero los ficheros mmproj necesarios para la parte multimodal se alojan en el repositorio estático `mradermacher/gemma-4-12b-super-GGUF`, no en este.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` de la model card.
- Capacidad multimodal (vision) declarada en el modelo base, si bien requiere descargar los ficheros mmproj del repositorio estático para activarla.
- Entrenamiento continuado (continual-learning) sobre el modelo base, lo que sugiere ajuste adicional sobre el Gemma 4 original.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la librería `transformers`.
- No se documentan en la información disponible capacidades específicas de tool calling, razonamiento multi-paso, modo thinking, audio ni otros idiomas distintos del inglés.

## Casos de uso

- Inferencia local en equipos de consumo: con la cuantización Q4_K_M (7,5 GB) el modelo puede ejecutarse en una GPU con 8-12 GB de VRAM o en CPU con llama.cpp, lo que permite disponer de un modelo de ~12B sin depender de la nube.
- Prototipado de asistentes conversacionales en inglés: el tag `conversational` y la compatibilidad con endpoints facilitan integrar el modelo en un backend de chat para pruebas de concepto.
- Evaluación comparativa de cuantizaciones: al ofrecer 24 variantes desde IQ1_S hasta Q6_K, el repositorio sirve para medir el compromiso calidad/tamaño en un mismo modelo base y elegir la cuantización óptima para un presupuesto de memoria dado.
- Despliegue en entornos con VRAM limitada: las variantes IQ3_S (5,6 GB) o IQ4_XS (6,7 GB) permiten servir el modelo en GPUs de 6-8 GB manteniendo una calidad razonable según las notas del autor.
- Generación de cuantizaciones propias: el fichero imatrix incluido permite a un equipo generar cuantizaciones personalizadas con llama.cpp para ajustar el equilibrio precisión/tamaño a su caso concreto.
- Investigación sobre entrenamiento continuado: al estar etiquetado como `continual-learning` y derivar de `shareit/gemma-4-12b-super`, puede emplearse como punto de partida para estudiar el efecto del ajuste continuado sobre el modelo Gemma 4 original.
- Aplicaciones de visión (con reservas): si se descargan los mmproj del repositorio estático, el modelo podría emplearse en tareas de comprensión de imagen, aunque la información disponible no detalla el rendimiento en esta modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,5 GB (IQ1_S, 3,1 GB de pesos) y ~11 GB (Q6_K, 9,9 GB de pesos), añadiendo overhead de contexto y KV cache. La opción recomendada Q4_K_M (7,5 GB) requiere aproximadamente 8-9 GB de VRAM.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100; en GPUs de 8 GB solo cabrían las cuantizaciones de hasta Q4_K_S (7,1 GB) con contexto reducido.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantizaciones Q4 o inferiores; las variantes IQ2/IQ3 permiten incluso GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base también es compatible con `transformers` y con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12b-super-i1-GGUF | ~11,9B | no disponible | Apache 2.0 | GGUF (i1) | Cuantizaciones imatrix del modelo base |
| mradermacher/gemma-4-12b-super-GGUF | ~11,9B | no disponible | Apache 2.0 | GGUF (estático) | Mismo modelo base, cuantizaciones estáticas; incluye mmproj |
| shareit/gemma-4-12b-super | ~11,9B | no disponible | Apache 2.0 | transformers/safetensors | Modelo base original sin cuantizar |
| Gemma 2 9B (referencia de familia) | 9B | 8K | Gemma license | safetensors/GGUF | Alternativa de tamaño similar de la familia Gemma; datos no verificados en esta búsqueda |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte para inglés (`language: en`); no hay evidencia de capacidades multilingües.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- Las cuantizaciones Q2_K_S y Q2_K se marcan como de calidad muy baja o inferiores a IQ3_XXS.
- El modelo está etiquetado como vision, pero los ficheros mmproj no están en este repositorio; sin ellos, la funcionalidad multimodal no está operativa.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `shareit/gemma-4-12b-super` y de la familia Gemma 4 original.
- El repositorio ocupa 140,4 GB en total por contener todas las variantes; descargar solo el fichero GGUF deseado.
- No se especifica la longitud de contexto soportada, dato crítico para planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12b-super-i1-GGUF
- Modelo base: https://huggingface.co/shareit/gemma-4-12b-super
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-12b-super-GGUF
- Página de overview del autor: https://hf.tst.eu/model#gemma-4-12b-super-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
