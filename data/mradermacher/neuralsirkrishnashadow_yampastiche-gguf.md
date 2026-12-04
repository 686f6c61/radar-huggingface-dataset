# mradermacher/NeuralsirkrishnaShadow_YamPastiche-GGUF

## Resumen

NeuralsirkrishnaShadow_YamPastiche-GGUF es la versión cuantizada en formato GGUF del modelo NeuralsirkrishnaShadow_YamPastiche, un merge publicado originalmente por MaziyarPanahi y convertido a GGUF por mradermacher. El modelo base es un merge de modelos de la familia Mistral/Llama de 7B parámetros (7.241.732.096 parámetros exactos según los safetensors del repo), orientado a generación de texto en inglés. Esta versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con los pesos completos en precisión original.

El modelo está pensado para experimentación con merges de la comunidad: al ser un merge de pesos, no cuenta con una model card técnica detallada, datos de entrenamiento publicados ni benchmarks oficiales. Su relevancia radica en que ofrece una vía sencilla de probar el modelo base en local con cuantizaciones que van desde 2.8 GB (Q2_K) hasta 14.6 GB (f16), cubriendo desde GPUs de gama baja hasta estaciones de trabajo.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque la ausencia de documentación técnica y de evaluaciones publicadas hace recomendable tratarlo como modelo experimental y validar su comportamiento antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de la familia Mistral/Llama, no confirmada en la model card) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un merge de pesos, una técnica que combina los parámetros de varios modelos afinados para producir un nuevo checkpoint sin entrenamiento adicional desde cero. La model card no especifica qué modelos se combinaron, con qué método de merge (SLERP, TIES, DARE, linear, etc.) ni con qué proporciones. Por el tamaño de parámetros (7.24B) y la etiqueta de la comunidad, todo apunta a una arquitectura transformer decoder-only de la familia Mistral o Llama, pero no hay confirmación oficial en la información disponible.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento explícito. La única información técnica fiable es la derivada de la cuantización: mradermacher indica que se trata de cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no hay cuantizaciones con imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado únicamente con el idioma `en`, por lo que su uso fiable se limita a ese idioma.
- Conversación multi-turno: al ser un modelo de la familia Mistral/Llama, se espera que soporte plantillas de chat, aunque la model card no documenta el formato exacto.
- Razonamiento general y respuesta a instrucciones: capacidades heredadas del modelo base, sin evaluaciones publicadas que las cuantifiquen.
- No hay evidencia documentada de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles más allá del inglés según la metadata.

## Casos de uso

- Experimentación local con merges de la comunidad: descargar la cuantización Q4_K_M (4.5 GB) y probarla en llama.cpp u Ollama para evaluar cualitativamente el comportamiento del merge antes de invertir en los pesos completos.
- Prototipado rápido de chatbots en inglés: usar la variante Q5_K_M o Q6_K en una GPU de consumo para iterar sobre prompts y plantillas de chat sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: el repo ofrece 12 variantes, lo que permite medir el impacto de la cuantización en perplejidad y calidad de salida sobre el mismo modelo base.
- Generación de texto offline en entornos sin conectividad: al caber en 4-8 GB de VRAM, puede desplegarse en portátiles o estaciones de trabajo aisladas para tareas de redacción y resumen en inglés.
- Fines educativos: estudiar cómo funciona un merge de pesos y cómo se comporta frente a sus modelos progenitores (si se conocieran) en tareas controladas.
- Base para fine-tuning ligero: partir de la cuantización Q8_0 o f16 y aplicar LoRA en inglés sobre dominios específicos, siempre que se valide primero la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo GGUF, con overhead adicional de contexto y KV cache):
  - Q2_K: ~2.8 GB
  - Q3_K_M: ~3.6 GB
  - Q4_K_M: ~4.5 GB
  - Q5_K_M: ~5.2 GB
  - Q6_K: ~6.0 GB
  - Q8_0: ~7.8 GB
  - f16: ~14.6 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q4/Q5/Q6; RTX 4090 24 GB para Q8_0 y f16; A100/H100 solo si se necesita servir a muchos usuarios en paralelo.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB (Q3_K_M) hasta una RTX 4090 (f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. No es compatible con vLLM en formato GGUF estándar ni con TGI.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NeuralsirkrishnaShadow_YamPastiche-GGUF | 7.24B | no disponible | Apache 2.0 | GGUF | Merge de la comunidad, sin benchmarks |
| Mistral-7B-Instruct-v0.3 | 7.24B | 32k | Apache 2.0 | safetensors, GGUF | Modelo oficial con benchmarks publicados |
| Llama-3.1-8B-Instruct | 8.03B | 128k | Llama 3.1 Community License | safetensors, GGUF | Contexto largo, licencia con restricciones |
| Qwen2.5-7B-Instruct | 7.62B | 128k | Apache 2.0 | safetensors, GGUF | Multilingüe, benchmarks publicados |

La comparativa es orientativa: el modelo de esta ficha no publica evaluaciones, por lo que no puede establecerse una comparación de rendimiento rigurosa con las alternativas.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentación de entrenamiento: no hay forma de verificar la calidad del merge ni de compararlo objetivamente con otros modelos.
- Riesgo de alucinación: inherente a los modelos de 7B sin evaluaciones publicadas; no se ha medido su tasa de error factual.
- Idioma: solo inglés según la metadata; el rendimiento en castellano no está garantizado.
- Contexto: no documentado; asumir valores conservadores (probablemente 4k-8k tokens si deriva de Mistral/Llama clásicos) hasta confirmarlo empíricamente.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge sin trazabilidad de los modelos progenitores, conviene verificar que todos los componentes originales sean compatibles con esa licencia.
- Cuantizaciones estáticas únicamente: no hay variantes imatrix, por lo que la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) puede degradarse más que en modelos con imatrix.
- Modelo de nicho con muy pocas descargas (31) y sin likes: no hay comunidad que haya validado su comportamiento en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NeuralsirkrishnaShadow_YamPastiche-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/NeuralsirkrishnaShadow_YamPastiche
- Página de descargas del cuantizador: https://hf.tst.eu/model#NeuralsirkrishnaShadow_YamPastiche-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
