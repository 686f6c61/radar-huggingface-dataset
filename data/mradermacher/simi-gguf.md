# mradermacher/simi-GGUF

## Resumen

simi-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo Stanley03/simi, publicada por el usuario mradermacher. El modelo base tiene 8.953.803.264 parámetros (aproximadamente 9 mil millones) y está etiquetado por su autor como "heretic", "uncensored", "decensored" y "abliterated", lo que indica que se ha aplicado una técnica de eliminación de rechazos (abliteration) sobre un modelo previo. El repositorio incluye además ficheros mmproj, lo que sugiere capacidades multimodales (visión) en el modelo base.

La licencia declarada es Apache 2.0, con un enlace a la licencia de Qwen/Qwen3.5-9B, lo que apunta a que el modelo subyacente deriva de la familia Qwen3.5. El modelo está orientado exclusivamente al inglés y se distribuye en una amplia gama de cuantizaciones que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB), pasando por cuantizaciones intermedias K-quant e IQ4_XS.

Este lanzamiento es relevante para desarrolladores que necesitan ejecutar un modelo de ~9B parámetros en hardware de consumo mediante llama.cpp u Ollama, especialmente en escenarios donde se requiere un modelo sin filtros de rechazo. No obstante, la información disponible es escasa: no hay datos de benchmarks, contexto, arquitectura detallada ni composición del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen/Qwen3.5-9B según license_link) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura en la model card proporcionada. El enlace de licencia apunta a Qwen/Qwen3.5-9B, lo que sugiere que el modelo base Stanley03/simi deriva de la arquitectura de la familia Qwen3.5 de 9B parámetros, aunque no se confirma explícitamente. El tamaño de parámetros (8,95B) es consistente con esa hipótesis.

Las etiquetas "heretic", "abliterated", "uncensored" y "decensored" indican que se ha aplicado una técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) sobre el modelo original para reducir los comportamientos de negativa. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La presencia de ficheros mmproj sugiere que el modelo base incorpora un proyector multimodal para visión, pero no se detalla su arquitectura ni el codificador visual asociado.

## Capacidades

- Generación de texto conversacional en inglés (tag "conversational").
- Capacidades multimodales probables (presencia de ficheros mmproj para visión), aunque no se detallan en la model card.
- Comportamiento sin filtros de rechazo (abliterated/uncensored), orientado a respuestas sin negativas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de audio.
- Multilingüismo limitado al inglés según la etiqueta de idioma.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M (5,8 GB) y Q4_K_S (5,5 GB) permiten ejecutar el modelo en GPUs con 8 GB de VRAM mediante llama.cpp u Ollama, adecuado para prototipado y pruebas offline.
- Investigación sobre alineación y abliteration: el modelo sirve como caso de estudio para analizar cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo en comparación con el base Qwen3.5-9B.
- Generación creativa sin restricciones: para escritura de ficción, guiones o contenido donde los filtros de rechazo del modelo original resultan limitantes, con la salvedad de las responsabilidades legales y éticas del usuario.
- Despliegue en entornos air-gapped: al distribuirse en GGUF y con licencia Apache 2.0, puede desplegarse en infraestructura sin conexión, útil en entornos con requisitos de privacidad estrictos.
- Evaluación comparativa de cuantizaciones: la disponibilidad de 12 cuantizaciones distintas permite medir el impacto de la cuantización en la perplejidad y calidad de respuesta sobre un mismo modelo base.
- Procesamiento multimodal en local (si se confirma la visión): los ficheros mmproj permiten combinar el modelo con un codificador visual para tareas de descripción de imágenes o VQA en local, aunque la falta de documentación exige validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - IQ4_XS: ~5,4 GB
  - Q4_K_M: ~5,8 GB
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - f16: ~18,0 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4–Q8; A100/H100 solo necesarias para f16 o despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, desde Q4_K_S en GPUs de 8 GB (con contexto reducido) y con holgura en GPUs de 12–16 GB para Q5/Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF (endpoints_compatible según tag). Para los ficheros mmproj se requiere un runtime con soporte multimodal (p. ej. llama.cpp con `--mmproj`).
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| simi-GGUF (este) | ~8,95B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj), solo inglés |
| Qwen3.5-9B (base probable) | ~9B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, presumiblemente multilingüe |
| Stanley03/simi (base) | ~8,95B | no disponible | Apache 2.0 | safetensors | Modelo sin cuantizar del que deriva este repo |
| mradermacher/simi-i1-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas por imatrix |

La comparación con alternativas de la misma categoría (p. ej. Llama 3.1 8B, Mistral 7B) no puede establecerse con rigor porque no hay datos de benchmarks ni de contexto publicados para simi.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de MMLU, HumanEval, GSM8K ni perplejidad, lo que impide evaluar su calidad frente a alternativas.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni documentado.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinación: inherente a modelos de ~9B y potencialmente agravado por la abliteration, que puede alterar calibración y coherencia.
- Sesgos: al derivar de un modelo base no documentado en esta ficha, los sesgos del original persisten; la abliteration no elimina sesgos, solo rechazos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el usuario debe verificar que la licencia del modelo base (Qwen3.5-9B) y las condiciones de la abliteration no impongan restricciones adicionales.
- Contenido sin filtros: la naturaleza "uncensored" implica que el modelo puede generar contenido sensible; requiere moderación externa en producción.
- Multimodalidad no documentada: la presencia de mmproj sugiere visión, pero no hay instrucciones ni validación oficial; debe probarse antes de usarla.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; la fecha de creación (2026-12-03) es futura respecto a la mayoría de referencias, lo que exige cautela sobre su procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/simi-GGUF
- Modelo base: https://huggingface.co/Stanley03/simi
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/simi-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#simi-GGUF
- Licencia referenciada (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
