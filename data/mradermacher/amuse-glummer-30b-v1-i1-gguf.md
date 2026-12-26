# mradermacher/Amuse-Glummer-30B-v1-i1-GGUF

## Resumen

Amuse-Glummer-30B-v1-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo TheDrummer/Amuse-Glummer-30B-v1, publicada por el usuario mradermacher en Hugging Face el 23 de diciembre de 2026. No es un modelo entrenado desde cero, sino una conversión de los pesos originales en safetensors a formatos cuantizados de llama.cpp, orientada a inferencia local y a despliegues con memoria limitada.

El modelo base tiene 27.854.794.240 parámetros (aproximadamente 27,9 mil millones) y está etiquetado como un modelo de visión conversacional en inglés. La ficha del cuantizador indica que los ficheros mmproj (proyección multimodal) se encuentran en el repositorio estático de cuantizaciones mradermacher/Amuse-Glummer-30B-v1-GGUF, por lo que las capacidades visuales requieren descargar ambos repositorios.

La relevancia de esta publicación radica en la variedad de niveles de cuantización disponibles: desde i1-IQ1_S (6,6 GB) hasta i1-Q6_K (23 GB), lo que permite ejecutar un modelo de casi 28.000 millones de parámetros en equipos de consumo con GPU de 8-24 GB de VRAM, a cambio de una degradación proporcional de la calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la información proporcionada) |
| Parámetros totales | 27.854.794.240 (≈27,9 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibración imatrix i1) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (el modelo base está en transformers/safetensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base TheDrummer/Amuse-Glummer-30B-v1 en los datos proporcionados: no se indica si emplea transformer denso, mezcla de expertos (MoE), SSM o una arquitectura híbrida. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. La única referencia técnica disponible es que el modelo base se distribuye en formato transformers y que está etiquetado como modelo de visión («This is a vision model»), lo que implica la existencia de un proyector multimodal, cuyos ficheros mmproj en GGUF se alojan en el repositorio estático del mismo cuantizador.

La innovación técnica de esta publicación concreta reside en el proceso de cuantización: mradermacher ha generado cuantizaciones ponderadas con imatrix (el fichero imatrix.gguf de 0,1 GB permite crear cuantizaciones propias con mayor precisión en capas sensibles). El proceso parte de los pesos en formato Hugging Face (convert_type: hf) y aplica cuantización de tensores de salida (output_tensor_quantised: 1, quantize_version: 2). Las cuantizaciones IQ (importance-quantized) suelen ofrecer mejor calidad que las cuantizaciones K estándar de tamaño similar, según indicaciones de la propia ficha.

## Capacidades

- Generación de texto en inglés con modelos conversacionales; la etiqueta del repositorio incluye «conversational».
- Capacidades de visión: el modelo base está declarado como modelo de visión, con proyector multimodal (mmproj) distribuido por separado en el repositorio estático.
- Razonamiento y generación de código: no hay documentación específica en la información proporcionada; debe validarse empíricamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: únicamente inglés según el campo language de la model card.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse a través de infraestructura de inferencia compatible con la API de Hugging Face.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede ejecutarse con llama.cpp o Ollama en una estación de trabajo con GPU de consumo, usando la cuantización i1-Q4_K_M (17,0 GB) para obtener un equilibrio razonable entre calidad y velocidad.
- Análisis de imágenes con privacidad de datos: al ser un modelo de visión ejecutable en hardware propio, permite describir, resumir o extraer información de imágenes sin enviar los datos a servicios en la nube, siempre que se descarguen los ficheros mmproj del repositorio estático.
- Prototipado de aplicaciones multimodales: los desarrolladores pueden integrar el modelo mediante la librería transformers o servidores compatibles con OpenAI para validar flujos de trabajo de visión y lenguaje antes de migrar a modelos más grandes.
- Evaluación de técnicas de cuantización: el repositorio incluye 22 niveles de cuantización desde IQ1_S hasta Q6_K, lo que permite estudiar la degradación de calidad frente al tamaño de archivo y el ppl (perplejidad) en hardware fijo.
- Despliegue en equipos con VRAM limitada: la cuantización i1-IQ2_M (9,9 GB) o i1-IQ3_M (12,9 GB) permite cargar el modelo en GPU de 12-16 GB, útil para laboratorios con presupuestos de memoria restringidos.
- Generación de cuantizaciones personalizadas: el fichero imatrix.gguf incluido (0,1 GB) permite a investigadores generar sus propias cuantizaciones con mayor precisión en las capas que les interesen, usando la calibración proporcionada.
- Benchmarking de inferencia local: con 8.723 descargas registradas, el repositorio sirve como referencia comunitaria para comparar rendimiento entre formatos GGUF en distintas GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6,6 GB (i1-IQ1_S, calidad muy baja) y 23,0 GB (i1-Q6_K, prácticamente como Q6_K estático). La cuantización recomendada por el autor, i1-Q4_K_M, ocupa 17,0 GB.
- GPU recomendadas: para i1-Q4_K_M se necesita una GPU con al menos 18-20 GB de VRAM (RTX 4090 de 24 GB, RTX 3090 de 24 GB, A6000 de 48 GB, A100 o H100 para servidores). Para i1-IQ3_M (12,9 GB) bastan GPU de 16 GB (RTX 4080, RTX 4060 Ti de 16 GB, T4). Para i1-IQ2_M (9,9 GB), GPU de 12 GB (RTX 3060, RTX 4070).
- Consumer GPU: sí es posible en GPU de consumo. Con 24 GB de VRAM (RTX 4090/3090) se puede usar i1-Q5_K_M (19,9 GB) o i1-Q6_K (23,0 GB) dejando poco margen para el contexto; con 16 GB, la opción más equilibrada es i1-IQ3_M o i1-Q3_K_L (14,8 GB); con 12 GB hay que recurrir a IQ2_M o inferiores.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, servidores compatibles con la API de OpenAI basados en llama.cpp; la librería transformers también puede cargar el modelo base, pero no los GGUF directamente. Para visión es necesario cargar el mmproj del repositorio estático.
- Latencia y throughput estimados: no disponible en la información proporcionada (depende fuertemente de la GPU, la cuantización y la longitud de contexto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Amuse-Glummer-30B-v1-i1-GGUF | 27,9 mil millones | no disponible | no disponible | Hugging Face, 22 niveles GGUF |
| Amuse-Glummer-30B-v1-GGUF (estático) | 27,9 mil millones | no disponible | no disponible | Hugging Face, cuantizaciones estáticas + mmproj |
| TheDrummer/Amuse-Glummer-30B-v1 | 27,9 mil millones | no disponible | no disponible | Hugging Face (safetensors, transformers) |
| Otros modelos de ~27-30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la misma categoría (visión + ~30B parámetros) en los datos proporcionados, por lo que no es posible establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Licencia desconocida: la ficha no indica la licencia del modelo, por lo que no se puede garantizar el uso comercial. Es imprescindible consultar el repositorio del modelo base TheDrummer/Amuse-Glummer-30B-v1 antes de usarlo en producción.
- El modelo está entrenado y etiquetado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado y es probable que sea deficiente.
- Las cuantizaciones IQ1 e IQ2 (por debajo de 10 GB) implican una degradación notable de la calidad; la propia ficha etiqueta IQ1_S como «for the desperate» y Q2_K_S como «very low quality».
- Riesgo de alucinación: no hay documentación sobre la tasa de alucinación del modelo base; tratándose de un modelo conversacional sin datos de evaluación publicados, existe riesgo de respuestas inventadas, especialmente en tareas factuales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La capacidad multimodal (visión) solo funciona si se descarga el fichero mmproj del repositorio estático, que no está incluido en este repositorio. Un despliegue que solo descargue el GGUF perderá esa capacidad.
- No se documenta la longitud de contexto, por lo que tareas que requieran ventanas largas (documentos extensos, conversaciones multi-turno complejas) deben validarse empíricamente.
- No hay soporte documentado de tool calling ni de agentes; implementarlos requiere adaptaciones externas.
- El tamaño total del repositorio es de 303,4 GB debido a las 22 cuantizaciones; descargar todas las variantes consume un espacio significativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-GGUF
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Página de visión general y lista de descarga: https://hf.tst.eu/model#Amuse-Glummer-30B-v1-i1-GGUF
- Página de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
