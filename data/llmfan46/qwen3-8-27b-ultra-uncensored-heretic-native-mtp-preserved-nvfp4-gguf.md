# llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-NVFP4-GGUF

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-NVFP4-GGUF es una cuantización NVFP4 en formato GGUF del modelo decensurado llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-v1, a su vez derivado de Qwen/Qwen3.8-27B. El autor, llmfan46, es un contribuidor independiente que publica versiones "abliterated" y decensuradas de modelos abiertos. El objetivo del modelo es reducir drásticamente los rechazos y respuestas de evasión del modelo original (de 91/100 a 3/100 en su propia evaluación) manteniendo la calidad base, con una divergencia KL de 0,0244 respecto al original.

La relevancia práctica está en que conserva los 15 tensores MTP (Multi-Token Prediction) del modelo original, algo que muchas ablaciones descuidan y que degrada la decodificación especulativa nativa de Qwen. Además, esta variante NVFP4 en GGUF permite ejecutar un modelo de 27.320.698.256 parámetros en hardware con memoria limitada, manteniendo el pipeline image-text-to-text (multimodal) del modelo base.

El modelo está pensado para desarrolladores que necesitan un modelo conversacional multimodal sin las restricciones de alineación del original, en entornos de investigación o generación creativa, y que quieren aprovechar la eficiencia de NVFP4 junto con la aceleración MTP. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), con cabezas MTP (Multi-Token Prediction) nativas; multimodal image-text-to-text |
| Parametros totales | 27.320.698.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (cuantizacion de 4 bits en formato NVFP4), empaquetada en GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 con aproximadamente 27.300 millones de parámetros. Incluye un módulo MTP (Multi-Token Prediction) con 15 tensores: `mtp.fc`, `mtp.norm`, `mtp.pre_fc_norm_embedding`, `mtp.pre_fc_norm_hidden` y una capa `mtp.layers.0` con atención (q/k/v/o_proj, q_norm, k_norm), MLP (gate/up/down_proj) y layer norms. Este módulo permite decodificación especulativa nativa con múltiples tokens por paso. El pipeline declarado es `image-text-to-text`, lo que implica capacidades multimodales de entrada de imagen.

El proceso de decensurado se realizó con Heretic v2.0.0.dev0 aplicando una variante del método Magnitude-Preserving Orthogonal Ablation (MPOA), una técnica de abliteración que proyecta fuera las direcciones de rechazo preservando la magnitud de los pesos. Los componentes objetivo fueron `attn.o_proj`, `attn.out_proj` y `mlp.down_proj`, con parámetros de peso por capa (max_weight entre 1,36 y 1,95, min_weight entre 1,36 y 1,68, direction_index 34,80). El autor reporta que los 15 tensores MTP se conservan intactos tras la ablación, lo que diferencia esta versión de otras ablaciones que los eliminan.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original. La cuantización NVFP4 se aplicó posteriormente sobre el modelo decensurado en safetensors.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imágenes junto con prompts textuales.
- Razonamiento y conocimiento general (MMLU 83,42 % en el original, según el autor).
- Decodificación especulativa nativa mediante MTP, con 15 tensores preservados.
- Reducción drástica de rechazos: 3/100 frente a 91/100 del original en la evaluación del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Modo "thinking": no confirmado.

## Casos de uso

- Investigación sobre alineación y abliteración: permite estudiar el comportamiento de un modelo con las direcciones de rechazo ablacionadas manteniendo una divergencia KL baja (0,0244), útil para analizar qué se pierde y qué se conserva tras el decensurado.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que el modelo original rechazaría por contenido sensible, con la ventaja de que el modelo conserva el 83,42 % de MMLU del original.
- Evaluación comparativa de cuantizaciones NVFP4: sirve como banco de pruebas para medir la degradación de calidad de NVFP4 frente a FP16/BF16 en un modelo de 27B con MTP.
- Despliegue en hardware con VRAM limitada: al ser GGUF NVFP4 de 37,5 GB de repo, puede ejecutarse en GPUs de consumo alto o en configuraciones multi-GPU donde el modelo en BF16 no cabría.
- Procesamiento multimodal de documentos: al soportar image-text-to-text, puede extraer y razonar sobre información de imágenes y texto combinados en pipelines de análisis documental.
- Benchmarking de decodificación especulativa: los 15 tensores MTP intactos permiten medir la aceleración real de MTP en inferencia GGUF frente a variantes sin MTP.
- Prototipado de asistentes conversacionales de dominio abierto donde las respuestas de evasión del modelo alineado resultan contraproducentes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación propia, no verificación independiente):

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0244 | 0 (por definición) |
| Rechazos | 3/100 | 91/100 |
| MMLU (accuracy global) | no disponible para esta variante | 0,8342 (5857/7021) |

Desglose MMLU del original reportado por el autor (parcial): professional_law 0,7261; moral_scenarios 0,7127; miscellaneous 0,9008; professional_psychology 0,8956; high_school_psychology 0,9667; high_school_macroeconomics 0,9036; elementary_mathematics 0,8152; moral_disputes 0,8391; prehistory 0,8837; philosophy 0,8553; high_school_biology 0,9539; professional_accounting 0,7133; clinical_knowledge 0,9000; high_school_microeconomics 0,9485; nutrition 0,8815; professional_medicine 0,8881; conceptual_physics 0,8906.

No se han publicado resultados de benchmarks de esta variante NVFP4 GGUF en la información disponible. No hay datos de HumanEval, GSM8K ni de rendimiento de throughput.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 37,5 GB, por lo que la inferencia NVFP4 requiere aproximadamente 38-42 GB de VRAM considerando overhead de contexto y caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB), L40S (48 GB) o configuraciones multi-GPU.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) en una sola unidad; requiere offload a RAM o multi-GPU.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) para GGUF; el soporte de NVFP4 depende de la versión de llama.cpp y del backend CUDA. vLLM y TGI no soportan NVFP4 GGUF de forma nativa según la información disponible.
- Latencia y throughput: no disponibles. La presencia de MTP puede mejorar el throughput en decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (NVFP4 GGUF) | 27,3B | no disponible | Apache 2.0 | GGUF NVFP4 | Decensurado, MTP preservado, multimodal |
| Qwen/Qwen3.8-27B | 27,3B | no disponible | Apache 2.0 | safetensors | Original alineado, MMLU 83,42 % |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo base decensurado en BF16/FP16 |

No se dispone de información sobre otros modelos comparables de la misma categoría (abliterated de 27B) en la información proporcionada.

## Limitaciones y advertencias

- Modelo decensurado: elimina deliberadamente las direcciones de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado. No es apto para aplicaciones de cara al público sin filtros externos.
- La evaluación de rechazos (3/100) y KL (0,0244) es del autor, sin verificación independiente.
- La cuantización NVFP4 introduce pérdida de precisión adicional respecto al modelo decensurado en BF16; no se han publicado mediciones de degradación para esta variante.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del original.
- Longitud de contexto no documentada en la información disponible.
- Soporte de tool calling y agentes no confirmado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar políticas de plataformas o legislación según el caso de uso.
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y que la disponibilidad futura de sus modelos no está garantizada.
- Riesgo de alucinación inherente a modelos de 27B; la ablación puede alterar comportamientos de calibración no medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-NVFP4-GGUF
- Modelo base decensurado: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto Heretic: https://heretic-project.org/
- Blog sobre MPOA (Norm-Preserving Biprojected Abliteration): https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
