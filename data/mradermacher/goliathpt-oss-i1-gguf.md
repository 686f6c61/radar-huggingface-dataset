# mradermacher/GoliathPT-OSS-i1-GGUF

## Resumen

GoliathPT-OSS-i1-GGUF es una colección de cuantizaciones en formato GGUF, generadas con calibración imatrix (método i1), del modelo base Grimxlock/GoliathPT-OSS. El trabajo lo publica mradermacher, un autor conocido en el ecosistema por producir versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo original está etiquetado como gpt-oss, lo que lo sitúa en la familia de modelos abiertos de tipo GPT-OSS, orientados a razonamiento, generación de código y tool calling.

La relevancia de esta publicación es práctica: permite ejecutar el modelo base en hardware de consumo mediante cuantizaciones que van desde ~12 GB (IQ1/IQ2) hasta ~22 GB (Q6_K), cubriendo desde GPUs de gama media hasta equipos con 24 GB de VRAM. Los archivos están en formato GGUF, con licencia Apache 2.0 y soporte declarado únicamente para inglés.

No se dispone de información sobre la arquitectura interna, el número de parámetros, la longitud de contexto ni los datos de entrenamiento del modelo base en la documentación proporcionada; todos esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como gpt-oss) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-Q4_1, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/bf16 |
| Tamaño del repositorio | 306,2 GB (todas las cuantizaciones juntas) |
| Tamaño por cuantización | de ~12,1 GB (IQ1/IQ2) a ~22,3 GB (Q6_K) |
| Modelo base | Grimxlock/GoliathPT-OSS |
| Cuantizador | mradermacher (método i1, con imatrix) |
| Descargas | 2.394 |
| Librería declarada | transformers |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base Grimxlock/GoliathPT-OSS en la documentación disponible. Las etiquetas del repositorio indican únicamente que pertenece a la familia gpt-oss y que el modelo base se distribuye en bf16 con pesos safetensors. No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

Respecto al proceso de cuantización, sí hay información concreta: mradermacher ha generado cuantizaciones ponderadas con imatrix (denominadas i1) a partir del modelo base, usando un fichero imatrix de 0,2 GB para calibrar la importancia de cada tensor. El autor recomienda IQ4_XS o Q4_K_S como equilibrio óptimo entre tamaño, velocidad y calidad, y Q4_K_M como opción rápida y recomendada. También advierte de que las cuantizaciones IQ1 e IQ2 son de calidad muy baja ("mostly desperate", "for the desperate"), y que Q2_K_S es de calidad muy baja. La cuantización Q6_K (~22,3 GB) se describe como prácticamente equivalente a un Q6_K estático.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational").
- Razonamiento (etiqueta "reasoning").
- Generación de código (etiqueta "coding").
- Tool calling / function calling (etiqueta "tool-calling").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de cuantización mediante imatrix para ajustar calidad por tensor.
- Capacidades multilingües: no disponible; el modelo declara únicamente inglés.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Ejecución local en GPU de consumo: con cuantizaciones Q4_K_S (~14,8 GB) o Q4_K_M (~15,9 GB) el modelo cabe en GPUs de 16-24 GB (RTX 4080, RTX 4090, RTX 3090) y permite inferencia local sin depender de la nube.
- Despliegue en servidores con llama.cpp o Ollama: los ficheros GGUF son directamente compatibles con llama.cpp, Ollama y otros runners GGUF, lo que facilita integrar el modelo en servicios internos con hardware modesto.
- Asistentes de código en el IDE: la etiqueta "coding" y el soporte de tool calling permiten usar el modelo como backend de autocompletado o generación de código en herramientas tipo Continue o similares, siempre que se acepte el rendimiento de una cuantización de 4 bits.
- Automatización de tareas con function calling: el soporte declarado de tool-calling permite construir agentes que invoquen APIs o herramientas externas, aunque no hay datos de fiabilidad en tareas multi-paso.
- Prototipado e investigación con presupuesto limitado: las cuantizaciones IQ3/IQ4 (~12-15 GB) permiten experimentar con un modelo de la familia gpt-oss en una única GPU de gama media sin necesidad de infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 23 variantes de cuantización más el fichero imatrix, lo que permite medir el impacto de la cuantización en calidad y velocidad sobre un mismo modelo base.
- Uso en entornos sin conexión: al ser GGUF y Apache 2.0, el modelo puede distribuirse y ejecutarse en entornos aislados (air-gapped) sin restricciones de licencia para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~12 GB (cuantizaciones IQ1/IQ2/IQ3 pequeñas) y ~22,3 GB (Q6_K), según el tamaño del fichero GGUF. Hay que añadir overhead de contexto KV, no cuantificado en la documentación.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M/Q6_K; RTX 4080, RTX 3090 o RTX 4070 Ti (16 GB) para Q4_K_S/Q4_K_M; GPUs de 12 GB para IQ3/IQ4 pequeñas con contexto reducido.
- Cabe en GPU de consumo: sí, en la mayoría de configuraciones de 12-24 GB, eligiendo la cuantización adecuada. Las cuantizaciones IQ1/IQ2 (~12 GB) están pensadas para equipos muy justos de VRAM, con la advertencia de baja calidad del autor.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio declara también compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa: no se conocen los parámetros, el contexto ni los benchmarks del modelo base Grimxlock/GoliathPT-OSS, y la documentación no menciona alternativas. La única comparación posible es interna al propio repositorio, entre cuantizaciones:

| Variante | Tamaño (GB) | Nota del autor |
|---|---|---|
| i1-IQ1_S / IQ1_M | 12,1 | "for the desperate" / "mostly desperate" |
| i1-IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M | 12,1-12,2 | calidad muy baja |
| i1-IQ3_S | 12,2 | "beats Q3_K*" |
| i1-Q4_K_S | 14,8 | "optimal size/speed/quality" |
| i1-Q4_K_M | 15,9 | "fast, recommended" |
| i1-Q5_K_M | 17,0 | — |
| i1-Q6_K | 22,3 | "practically like static Q6_K" |

Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay información sobre sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la documentación; al ser un modelo de la familia gpt-oss orientado a razonamiento, se recomienda validación en producción, pero no hay datos concretos.
- Limitaciones de idioma: el modelo declara únicamente inglés; no hay soporte multilingüe documentado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con obligación de incluir aviso de licencia y atribución.
- Calidad de las cuantizaciones bajas: el propio autor advierte que IQ1, IQ2 y Q2_K_S son de calidad muy baja; no deben usarse en producción sin evaluar el impacto en la tarea.
- Contexto: no disponible; no se puede garantizar el rendimiento en conversaciones largas.
- Arquitectura y tamaño desconocidos: al no publicarse el número de parámetros ni la arquitectura, no se puede estimar con precisión el rendimiento ni la compatibilidad con técnicas de optimización.
- Repositorio de gran tamaño: 306,2 GB en total; conviene descargar solo el fichero GGUF de la cuantización elegida, no el repositorio completo.
- Fecha de creación: 2026-12-21; el modelo es reciente y no hay historial de uso ni evaluaciones de la comunidad (0 likes).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GoliathPT-OSS-i1-GGUF
- Modelo base: https://huggingface.co/Grimxlock/GoliathPT-OSS
- Cuantizaciones estáticas (sin imatrix): https://huggingface.co/mradermacher/GoliathPT-OSS-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#GoliathPT-OSS-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
- Perfil de nicoboss (colaborador): https://huggingface.co/nicoboss
