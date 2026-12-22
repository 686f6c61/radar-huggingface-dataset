# mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-GGUF

## Resumen

Qwen3.8-27B-OBLITERATEDCodexDemon-GGUF es una recopilación de cuantizaciones GGUF estáticas del modelo base morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon, publicada por el usuario mradermacher. El modelo base es una variante "abliterated" (sin censura, obtenida mediante la técnica de abliteration u "obliteratus") de un supuesto Qwen3.8 de 27B, orientada a red-team e investigación en seguridad de IA. El repositorio incluye cuantizaciones desde Q2_K hasta Q8_0, además de suplementos multimodales (mmproj) en f16 y Q8_0.

El modelo cuenta con 27.320.697.856 parámetros totales (unos 27,3B) y está etiquetado con el tipo de arquitectura `qwen3` y licencia Apache 2.0. Su relevancia radica en que ofrece una versión sin filtros de seguridad para estudios de alineación, evaluación de jailbreaks y análisis de comportamiento de modelos, aunque con importantes caveats de fiabilidad y uso responsable. No se dispone de información sobre longitud de contexto, datos de entrenamiento ni benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, tipo `qwen3` (según metadatos del Hub) |
| Parametros totales | 27.320.697.856 (≈27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

Los metadatos indican `model_type: qwen3`, lo que sugiere una arquitectura transformer densa de la familia Qwen3. No se proporciona información sobre el número de capas, dimensiones ocultas, mecanismos de atención ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). La característica diferencial del modelo base es su condición de "abliterated": se ha aplicado una técnica de eliminación de direcciones de rechazo (abliteration u "obliteratus") para reducir los mecanismos de negativa del modelo, lo que da lugar a una variante "uncensored" pensada para red-team y evaluación de seguridad.

La cuantización realizada por mradermacher es estática (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), generada a partir de los pesos en formato Hugging Face del modelo base. Existen además cuantizaciones con imatrix (weighted) en el repositorio `mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF`. La presencia de archivos `mmproj` sugiere capacidades multimodales (visión) en el modelo base, aunque no se detallan en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés (`conversational` en los tags).
- Capacidades multimodales aparentes: el repositorio incluye suplementos `mmproj-f16` y `mmproj-Q8_0`, lo que indica soporte de entrada de imagen en el modelo base (no se detalla el alcance).
- Modo "uncensored"/abliterated: menor tendencia a rechazar peticiones, orientado a red-team y análisis de seguridad.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de cuantización GGUF para ejecución en llama.cpp y derivados.
- No se documentan capacidades específicas de tool calling, agentes, matemáticas o razonamiento multi-paso en la información disponible.

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo permite estudiar cómo se comporta una variante sin mecanismos de rechazo frente a prompts adversarios, útil para diseñar y validar filtros de seguridad en modelos de producción.
- Red-team de sistemas conversacionales: se puede emplear para generar ataques de jailbreak y evaluar la robustez de clasificadores de contenido o guardrails antes de desplegarlos.
- Evaluación comparativa de abliteration: investigadores pueden medir la degradación de capacidades (razonamiento, coherencia, factualidad) respecto al modelo original y cuantificar el coste de eliminar las direcciones de rechazo.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPU de 24 GB (por ejemplo, RTX 4090) mediante llama.cpp u Ollama, facilitando experimentos reproducibles sin infraestructura de servidor.
- Análisis de sesgos y contenido dañino: al no aplicar filtros de negativa, el modelo puede usarse en entornos controlados para estudiar la generación de contenido sensible y documentar patrones de riesgo.
- Prototipado de asistentes conversacionales sin restricciones en entornos aislados: útil para pruebas internas de pipelines de generación de texto donde se requiere explorar respuestas sin bloqueos, siempre con supervisión humana.
- Benchmarking de cuantizaciones: el conjunto de quants (de Q2_K a Q8_0) permite comparar calidad y velocidad en distintas configuraciones de hardware, útil para decidir el compromiso óptimo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización, sin contar overhead de contexto):
  - Q2_K: ~11,4 GB
  - Q3_K_S: ~12,4 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~15,1 GB
  - IQ4_XS: ~15,8 GB
  - Q4_K_S: ~16,0 GB
  - Q4_K_M: ~17,1 GB
  - Q5_K_S: ~19,1 GB
  - Q5_K_M: ~19,8 GB
  - Q6_K: ~22,6 GB
  - Q8_0: ~29,2 GB
  - Suplementos multimodales: mmproj-Q8_0 ~0,7 GB; mmproj-f16 ~1,0 GB
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) es suficiente; para Q8_0 se requiere una GPU de 32 GB o más (A100 40 GB, H100, o reparto en varias GPU). Para Q2_K–Q3_K puede caber en GPU de 16 GB con contexto reducido.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M con tarjetas de 16–24 GB (RTX 4080, 4090, etc.), asumiendo margen para el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (≈55 GB en fp16).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base para realizar una comparativa rigurosa. Como referencia estructural, se compara con el propio modelo base y con la variante imatrix del mismo autor:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATEDCodexDemon-GGUF (este) | ~27,3B | no disponible | GGUF (estático) | apache-2.0 | Cuantizaciones estáticas Q2_K–Q8_0 |
| morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon | ~27,3B | no disponible | safetensors | apache-2.0 | Modelo base abliterated |
| mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF | ~27,3B | no disponible | GGUF (imatrix) | apache-2.0 | Cuantizaciones ponderadas/imatrix |

No se identifican alternativas comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated"/uncensored: la eliminación de mecanismos de rechazo incrementa el riesgo de generar contenido dañino, sesgado o ilegal; debe usarse exclusivamente en entornos de investigación controlados y con supervisión.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la factualidad; la abliteration puede degradar la coherencia y el razonamiento respecto al modelo original.
- Idiomas: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no disponible; no se puede asumir una ventana concreta para casos de uso que dependan de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo de los contenidos generados.
- Procedencia y trazabilidad: el modelo base proviene de un usuario no verificado (`morningbrew4`) y no se documenta el proceso de abliteration ni los datos de entrenamiento originales; la reproducibilidad y la calidad de los pesos no están garantizadas.
- Repositorio con pocas descargas (20) y sin likes: escasa validación comunitaria.
- Tamaño del repo (192,6 GB): requiere espacio en disco considerable si se descargan todas las cuantizaciones.
- Los archivos `mmproj` indican multimodalidad, pero no se documenta su funcionamiento ni su calidad; no debe asumirse un soporte de visión robusto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-GGUF
- Modelo base: https://huggingface.co/morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATEDCodexDemon-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Qwen3.8-27B-OBLITERATEDCodexDemon-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
