# mradermacher/Inkling-2-Mini-Uncensored-i1-GGUF

## Resumen

Inkling-2-Mini-Uncensored-i1-GGUF es la versión cuantizada en formato GGUF del modelo OpenUncensored/Inkling-2-Mini-Uncensored, publicada por el usuario mradermacher. Se trata de una variante "abliterated" (con las capas de rechazo eliminadas mediante técnicas de abliteration) del modelo base Inkling-2-Mini, orientada a usos donde el modelo original aplicaría filtros de rechazo. El repositorio incluye cuantizaciones con imatrix (importancia matricial) para preservar la calidad en niveles bajos de bits.

El modelo base emplea una arquitectura de transformer con bucles (looped-transformer) y mezcla de expertos (MoE), con un total de 26.070.385.152 parámetros según los safetensors del modelo original. Incorpora capacidades de visión (modelo multimodal) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. El repositorio GGUF ocupa 311,6 GB e incluye un amplio abanico de cuantizaciones, desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB).

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~26B parámetros en hardware de consumo mediante cuantización agresiva, manteniendo el comportamiento "uncensored" del modelo base. No obstante, la información pública disponible sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos apartados se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer) y mezcla de expertos (MoE), según etiquetas del repositorio |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | inglés (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base emplea una arquitectura de transformer con bucles (etiqueta `looped-transformer`) y mezcla de expertos (`moe`), además de soporte de visión (`vision`). Las etiquetas `nvfp4` y `mxfp8` sugieren que el modelo base fue entrenado o distribuido con formatos de precisión reducida (FP4/FP8) para acelerar la inferencia en hardware moderno. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante "Uncensored" del modelo base se ha obtenido mediante técnicas de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones), según las etiquetas `abliterated`, `abliteration` y `refusal-removal`. Esta modificación busca que el modelo no rechace peticiones que el modelo original denegaría. La cuantización i1 de mradermacher utiliza un fichero imatrix (0,2 GB) para ponderar la importancia de cada tensor durante la cuantización, lo que mejora la calidad respecto a cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de imágenes (modelo multimodal con soporte de visión).
- Comportamiento "uncensored": no aplica rechazos ante peticiones que el modelo base denegaría.
- Razonamiento multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés según la model card.
- Modo "thinking" o razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo con las capas de rechazo eliminadas, comparando respuestas con el modelo base para analizar qué tipo de peticiones se veían afectadas por los filtros.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temáticas que los modelos alineados suelen rechazar, aprovechando la naturaleza "uncensored" del modelo.
- Procesamiento de documentos con imágenes: al ser un modelo multimodal, puede extraer información de capturas de pantalla, diagramas o documentos escaneados en flujos de trabajo locales.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (9-13 GB) permiten ejecutar un modelo de ~26B parámetros en GPUs de 12-16 GB de VRAM mediante llama.cpp u Ollama, algo inviable con los pesos completos.
- Experimentación con arquitecturas MoE y looped-transformer: sirve como banco de pruebas para estudiar el comportamiento de estas arquitecturas en inferencia cuantizada.
- Análisis de sesgos y contenido dañino: en entornos controlados de investigación, el modelo puede emplearse para generar contenido que permita entrenar clasificadores de toxicidad o estudiar la propagación de sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9 y 12 GB para cuantizaciones IQ1/IQ2/IQ3 (calidad baja), 16-18 GB para Q4_K_S/Q4_K_M (equilibrio calidad/velocidad), y 20-24 GB para Q5_K_M/Q6_K (calidad alta).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) para las mismas cuantizaciones; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para IQ3_M o IQ4_XS; A100/H100 para los pesos completos en safetensors.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4-Q6, y en GPUs de 12 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para visión, usar los ficheros mmproj del repositorio estático.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-i1-GGUF | 26,07B | no disponible | Apache 2.0 | GGUF | Multimodal, MoE, uncensored |
| Inkling-2-Mini-Uncensored (base) | 26,07B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Inkling-2-Mini-Uncensored-GGUF (estático) | 26,07B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas, incluye mmproj |

No se dispone de información sobre otros modelos de la misma familia o categoría para una comparativa más amplia.

## Limitaciones y advertencias

- El modelo es "uncensored" y puede generar contenido ofensivo, ilegal o dañino; no debe desplegarse en producción sin filtros adicionales.
- Riesgo elevado de alucinación, especialmente en cuantizaciones IQ1/IQ2 donde la calidad se degrada notablemente.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto no está documentada; no se debe asumir una ventana amplia sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- Las cuantizaciones IQ1_S e IQ2_XXS son de calidad muy baja ("for the desperate" según el autor) y no son adecuadas para producción.
- No hay benchmarks publicados que permitan evaluar la degradación de calidad respecto al modelo base.
- El repositorio ocupa 311,6 GB; la descarga selectiva de una sola cuantización es imprescindible.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Inkling-2-Mini-Uncensored-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Página de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-Uncensored-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
