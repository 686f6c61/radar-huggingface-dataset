# mradermacher/Llama-3.2-3B-Mix-GGUF

## Resumen

Llama-3.2-3B-Mix-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo fusionado bunnycore/Llama-3.2-3B-Mix. Este modelo base es a su vez un merge de modelos de la familia Llama 3.2 de 3B de Meta, creado con la herramienta mergekit. El resultado es un modelo conversacional de 3.606.752.320 parámetros (aproximadamente 3,6B) orientado a inglés.

La relevancia de este repositorio radica en que ofrece el modelo fusionado en múltiples niveles de cuantización GGUF (desde Q2_K de 1,6 GB hasta f16 de 7,3 GB), lo que permite ejecutarlo en hardware de consumo muy modesto, incluso en equipos sin GPU dedicada o con GPUs de gama baja. Al estar en formato GGUF, es directamente compatible con llama.cpp, Ollama y otros runtimes de inferencia local.

El modelo se publicó el 29 de septiembre de 2024 y el repositorio se actualizó por última vez el 17 de diciembre de 2026. Cuenta con 260 descargas y 0 likes en el Hub, lo que indica una adopción muy limitada. La información disponible sobre el modelo base y sus características de entrenamiento es escasa: no se detallan los modelos fuente del merge ni los datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3.2, fusionado con mergekit) |
| Parámetros totales | 3.606.752.320 (~3,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo base bunnycore/Llama-3.2-3B-Mix es un merge de modelos de la familia Llama 3.2 de 3B parámetros, creado con mergekit. La técnica de model merging combina los pesos de varios modelos fine-tuneados del mismo linaje para intentar obtener un modelo con capacidades agregadas sin necesidad de entrenamiento adicional. No se dispone de información sobre qué modelos concretos se fusionaron, qué método de merge se empleó (SLERP, TIES, DARE, etc.) ni qué hiperparámetros se usaron.

No hay información disponible sobre datos de entrenamiento (número de tokens, composición del dataset), ni sobre si hubo RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá del propio proceso de merge. Las cuantizaciones GGUF de mradermacher son cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1); el autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento básico y respuesta a preguntas, heredado de la familia Llama 3.2.
- Generación de código y matemáticas a nivel básico (capacidades típicas de Llama 3.2 3B, aunque no verificadas específicamente para este merge).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3.2 (no documentado explícitamente en la model card).
- Capacidades multilingües limitadas: el modelo está etiquetado únicamente como inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Inferencia local en equipos de gama baja: con cuantizaciones Q4_K_M (2,3 GB) o Q4_K_S (2,2 GB), el modelo puede ejecutarse en CPUs modernas con 4-8 GB de RAM o en GPUs de consumo con 4 GB de VRAM, lo que lo hace adecuado para prototipado y experimentación sin infraestructura cloud.
- Asistentes conversacionales en inglés para aplicaciones de escritorio: integrable mediante llama.cpp u Ollama para ofrecer un chatbot local sin dependencia de APIs externas, con latencia baja en hardware modesto.
- Generación de texto y resúmenes en pipelines offline: útil para tareas de procesamiento por lotes donde no se requiere la máxima calidad y se prioriza el coste cero de inferencia.
- Experimentación con model merging: al ser un merge documentado, sirve como caso de estudio para investigadores que quieran evaluar el efecto de fusionar modelos Llama 3.2 3B y comparar con el modelo original.
- Educación y aprendizaje sobre cuantización GGUF: el repositorio ofrece 15 variantes de cuantización con tamaños desde 1,6 GB hasta 7,3 GB, lo que permite estudiar el compromiso entre tamaño, calidad y velocidad de inferencia.
- Despliegue en dispositivos edge con recursos limitados: la variante Q2_K (1,6 GB) puede caber en dispositivos con 2-3 GB de RAM, aunque con pérdida notable de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~1,6 GB; Q4_K_M ~2,3 GB; Q8_0 ~3,9 GB; f16 ~7,3 GB (más overhead de contexto y KV cache, típicamente 0,5-1 GB adicionales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 (GTX 1650, RTX 3050, RTX 4060); para f16 se recomienda 8 GB o más (RTX 3060, RTX 4060 Ti, RTX 4070). No se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más de VRAM usando cuantizaciones Q4 o inferiores; también en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) puede usarse con transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Mix-GGUF (este) | ~3,6B | No disponible | No disponible | GGUF | Hugging Face (260 descargas) |
| Llama-3.2-3B-Instruct (Meta) | ~3,2B | 128K tokens (según documentación de Meta) | Llama 3.2 Community License | Safetensors, GGUF | Hugging Face, ampliamente disponible |
| Llama-3.2-3B-Instruct-GGUF (mradermacher u otros) | ~3,2B | 128K tokens | Llama 3.2 Community License | GGUF | Hugging Face, muy popular |
| Qwen2.5-3B-Instruct | ~3,1B | 32K tokens | Apache 2.0 | Safetensors, GGUF | Hugging Face, muy popular |

Nota: los datos de Llama-3.2-3B-Instruct y Qwen2.5-3B-Instruct provienen de conocimiento general de la familia de modelos; no se dispone de benchmarks específicos de este merge para comparar rendimiento. La licencia del merge no está documentada, lo que impide confirmar si hereda la licencia de Llama 3.2 o alguna otra.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo fusionado ni de las cuantizaciones, lo que impide determinar si el uso comercial está permitido. Se recomienda contactar con el autor del modelo base (bunnycore) antes de usarlo en producción.
- Modelo de nicho con adopción muy baja: 260 descargas y 0 likes; no hay evidencia de validación por parte de la comunidad ni de evaluación de calidad del merge.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento que permitan comparar este merge con el Llama 3.2 3B original.
- Solo inglés: el modelo está etiquetado únicamente como inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo de 3B parámetros, es propenso a alucinar, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Calidad del merge incierta: el model merging puede degradar capacidades si los modelos fuente son incompatibles o si el método de merge no está bien ajustado; no hay documentación sobre el proceso.
- Contexto no documentado: se desconoce la longitud de contexto efectiva del merge, aunque la familia Llama 3.2 soporta hasta 128K tokens en el modelo original.
- Cuantizaciones de baja precisión (Q2_K, IQ3_XS) pueden degradar significativamente la calidad; se recomienda Q4_K_M o superior para uso práctico.
- Sin cuantizaciones imatrix/ponderadas disponibles en el momento de la publicación, lo que limita la calidad máxima alcanzable en cuantizaciones pequeñas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.2-3B-Mix-GGUF
- Modelo base: https://huggingface.co/bunnycore/Llama-3.2-3B-Mix
- Página de descarga del autor: https://hf.tst.eu/model#Llama-3.2-3B-Mix-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
