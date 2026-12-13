# mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) derivado de la familia Gemma 4, concretamente de la variante 26B-A4B. El repositorio aquí documentado es una cuantización GGUF estática realizada por mradermacher sobre el modelo original publicado por el usuario master-is-six. El modelo base incorpora técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) para producir un comportamiento "uncensored" o de cero rechazos, manteniendo capacidades de razonamiento, codigo y tool calling.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: una arquitectura MoE con aproximadamente 25.230 millones de parámetros totales y un subconjunto activo por token (A4B sugiere unos 4.000 millones activos), una orientación multimodal con proyector mmproj incluido, y un proceso de post-entrenamiento orientado a eliminar rechazos. La cuantización de mradermacher permite ejecutar el modelo en hardware de consumo mediante llama.cpp y formatos GGUF, algo imposible con los pesos originales en safetensors.

El modelo se publica bajo licencia Apache 2.0 y declara soporte para inglés (en) y chino (zh). El tamaño del repositorio GGUF es de 184,9 GB, lo que refleja la inclusión de múltiples variantes de cuantización y los suplementos multimodales. La fecha de creación del repositorio es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 (26B-A4B) |
| Parametros totales | 25.233.142.046 (25,2 mil millones) |
| Parametros activos | no disponible (la designacion A4B sugiere ~4B activos, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts perteneciente a la familia Gemma 4, en su variante 26B-A4B. La nomenclatura indica 26 mil millones de parámetros totales y aproximadamente 4 mil millones de parámetros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El repositorio incluye un proyector multimodal (mmproj) en dos precisiones, Q8_0 y f16, lo que confirma capacidades de visión además de texto.

El proceso de post-entrenamiento del modelo original incluye técnicas de abliteration, que consisten en identificar y eliminar direcciones de activación asociadas al rechazo de peticiones, dando lugar a un comportamiento "zero-refusal" o "dual-mode-uncensored". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) y se ofrece también una variante con cuantización ponderada/imatrix en un repositorio separado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y resolución de problemas, incluyendo matemáticas (heredado de la familia Gemma).
- Generación de código y asistencia a programación (etiqueta "coding").
- Tool calling / function calling (etiqueta "tool-calling").
- Capacidades multimodales: procesamiento de imágenes mediante el proyector mmproj incluido.
- Comportamiento "uncensored": ausencia de rechazos ante peticiones que un modelo alineado estándar rechazaría.
- Modo dual de respuesta (dual-mode-uncensored), presumiblemente con y sin razonamiento explícito, aunque los detalles no están documentados.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en inglés y chino, integrándose en editores o pipelines de CI/CD mediante tool calling, con la ventaja de ejecutarse en hardware de consumo gracias a las cuantizaciones Q4_K_M (16,9 GB).
- Procesamiento de documentación técnica con imágenes: gracias al proyector mmproj, puede analizar diagramas, capturas de pantalla o figuras junto con texto explicativo, útil para soporte técnico o generación de documentación.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve como objeto de estudio para comparar comportamientos con y sin direcciones de rechazo, y para evaluar riesgos de modelos sin alineación.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido que modelos alineados rechazarían, en un entorno controlado y con revisión humana posterior.
- Atención al cliente bilingüe (en/zh): conversaciones multi-turno en dos idiomas, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Experimentación con arquitecturas MoE en local: permite estudiar el comportamiento de un MoE de 25B con ~4B activos en GPUs de consumo, comparando latencia y calidad frente a modelos densos equivalentes.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama en hardware propio, los datos no salen del perímetro, adecuado para prototipos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~10,7 GB; Q3_K_M ~13,4 GB; IQ4_XS ~14,2 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB; Q8_0 ~27,0 GB. Añadir ~0,9-1,3 GB si se usa el proyector multimodal.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q6_K y Q8_0 se recomienda A100 40 GB, H100 o RTX 4090 con offloading parcial.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con Q3 o IQ4_XS y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si la arquitectura Gemma 4 MoE está soportada.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B activos, se espera un throughput superior a un modelo denso de 25B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (este) | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF, safetensors | MoE multimodal, uncensored |
| Gemma 2 27B (referencia de familia) | 27B densos | 8K | Gemma license | safetensors, GGUF | Denso, alineado, sin visión |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE texto, sin visión |
| Qwen2.5-VL 32B | 32B densos | 128K | Apache 2.0 | safetensors | Multimodal, alineado |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la tabla solo contrasta especificaciones estructurales y de licencia.

## Limitaciones y advertencias

- Al ser un modelo abliterated, carece de las barreras de seguridad habituales; puede generar contenido dañino, ilegal o sesgado sin filtro, lo que exige supervisión humana y políticas de uso estrictas en producción.
- Riesgo elevado de alucinación, especialmente en dominios especializados y en chino, donde los datos de entrenamiento pueden ser menos abundantes.
- La longitud de contexto no está documentada; no debe asumirse un valor concreto sin validación empírica.
- Solo se declaran inglés y chino; el rendimiento en castellano no está garantizado y probablemente sea inferior.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento uncensored puede incumplir términos de servicio de plataformas o normativas locales; la responsabilidad recae en el desplegador.
- El repositorio GGUF ocupa 184,9 GB; descargar solo la cuantización necesaria para evitar consumo innecesario de almacenamiento.
- No hay benchmarks publicados que permitan validar la calidad tras la cuantización ni tras la abliteration; la degradación es posible.
- El modelo base es de un autor no verificado (master-is-six); no hay garantías sobre la procedencia de los datos de entrenamiento ni sobre posibles contaminaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad por cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
