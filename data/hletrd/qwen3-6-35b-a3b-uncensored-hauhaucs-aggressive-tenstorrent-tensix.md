# hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix

## Resumen
Conversión cuantizada del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (a su vez derivado de Qwen/Qwen3.6-35B-A3B), publicada por el usuario hletrd bajo la arquitectura qwen3_5_moe y empaquetada específicamente para el hardware Tenstorrent Tensix mediante las pilas tt-metal y ttnn. Se trata de un modelo de tipo mixture-of-experts (según la etiqueta «35B-A3B», con nomenclatura que sugiere 35 mil millones de parámetros totales y 3 mil millones activos, dato no verificado en la información disponible) destinado a generación de texto multimodal imagen-texto, con la característica distintiva de estar «uncensored», es decir, sin los filtros de rechazo típicos de los modelos alineados.

La relevancia actual del repositorio radica en que lleva un MoE de tamaño medio-alto a un formato de bloque flotante bfloat4_b (block-floating-point) optimizado para el acelerador Tensix de Tenstorrent, ampliando el ecosistema de inferencia local más allá de CUDA. La licencia Apache 2.0 y la disponibilidad en Hugging Face lo sitúan como una opción atractiva para despliegues experimentales en hardware abierto. No obstante, el acceso está restringido (gated) y no se han publicado detalles de idiomas ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mixture-of-experts, según tag del repo) |
| Parametros totales | no disponible (nomenclatura «35B» en el nombre, no verificado) |
| Parametros activos | no disponible (nomenclatura «A3B» en el nombre, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point (bfloat4_b) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers; formato específico Tenstorrent) |

## Arquitectura y entrenamiento
La arquitectura declarada en los tags es qwen3_5_moe, familia de mezcla de expertos de Qwen. El modelo deriva de un linaje de cuantización: Qwen/Qwen3.6-35B-A3B → HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (un fine-tuning «descensurado») → esta conversión de hletrd para Tenstorrent. La cuantización aplicada es de tipo block-floating-point (bfloat4_b), es decir, bloques de 4 bits con factor de escala compartido, orientada a reducir el tamaño del checkpoint y a mapearse eficientemente sobre las unidades Tensix de Tenstorrent a través de las bibliotecas tt-metal y ttnn.

No se dispone de información sobre la composición del dataset de entrenamiento del modelo base, número de tokens, ni detalles del proceso de alineación original (RLHF/DPO) ni del fine-tuning «uncensored». Tampoco se documentan innovaciones técnicas concretas en la información proporcionada.

## Capacidades
- Generación de texto multimodal imagen-texto (etiqueta image-text-to-text).
- Generación de texto y conversación multi-turno (tags text-generation y conversational).
- Razonamiento y codificación: capacidades heredadas del modelo base Qwen, no verificadas explícitamente en los datos disponibles.
- Respuesta sin filtros de contenido («uncensored»), orientada a ámbitos profesionales donde los rechazos innecesarios resultan problemáticos.
- Multiidioma: no disponible en los metadatos, aunque se presupone herencia del modelo base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento/«thinking»: no disponible.

## Casos de uso
- Generación de descripciones a partir de imágenes: el modelo tiene pipeline image-text-to-text, lo que permite generar pies de foto, alt-text y descripciones técnicas de imágenes de productos o catálogos, procesando la entrada multimodal en un solo paso.
- Asistentes internos sobre contenido sensible: al ser una variante «uncensored», resulta adecuado para redacción de contenidos en dominio legal, médico, periodístico o de seguridad donde los modelos alineados rechazan preguntas legítimas; el desarrollador debe añadir sus propias salvaguardas a nivel de aplicación.
- Inferencia local en hardware Tenstorrent: al estar empaquetado con tt-metal y ttnn, permite ejecutar un MoE de tamaño medio-alto en aceleradores Tensix sin CUDA, útil para laboratorios que quieran validar pipelines de IA abierta.
- Prototipado de chatbots conversacionales multi-turno: el tag conversational y la naturaleza MoE (coste de inferencia reducido si la nomenclatura «A3B» refleja parámetros activos) lo hacen apto para servir respuestas con menor consumo computacional que un modelo denso del mismo tamaño.
- Evaluación comparativa de técnicas de cuantización: el formato bfloat4_b permite analizar el impacto de la cuantización por bloques a 4 bits en calidad de generación frente al checkpoint original en fp16/bf16.
- Investigación sobre decensura y seguridad de modelos: el linaje (base Qwen → versión «Aggressive» → conversión Tenstorrent) ofrece un caso de estudio para medir derivas de seguridad tras operaciones de fine-tuning y cuantización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no disponible en la información proporcionada; el tamaño del repo es de 69,3 GB, lo que da una cota aproximada del almacenamiento del checkpoint completo.
- GPU recomendadas: no disponible. El modelo está orientado al hardware Tensorrent (unidades Tensix) con las pilas tt-metal y ttnn; la ejecución en GPU CUDA no está garantizada por los metadatos.
- Cabe en GPU consumer: no confirmado; el tamaño del repo excluye el ajuste completo en GPUs de 24 GB salvo cuantizaciones adicionales no documentadas.
- Opciones de despliegue: tt-metal/ttnn (Tenstorrent), transformers (la librería declarada es transformers, pesos en safetensors), y cualquier runtime que soporte la arquitectura qwen3_5_moe; vLLM, llama.cpp u Ollama no figuran en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix (este) | MoE, block-floating-point bfloat4_b, Tenstorrent | 35B/A3B según nombre (no verificado) | no disponible | Apache 2.0 | Hugging Face gated |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | MoE «uncensored» (modelo base) | 35B/A3B según nombre | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | MoE base de Qwen | 35B/A3B según nombre | no disponible | no disponible | Hugging Face |
| no disponible (otras alternativas Tenstorrent) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Al ser una variante «uncensored», el modelo puede producir contenido sensible, ofensivo o inapropiado; no está alineado con filtros de seguridad estándar. Añadir moderación de salida en producción.
- Se desconoce el impacto de la cuantización bfloat4_b en la calidad frente al modelo original; los errores numéricos pueden agravarse en tareas de razonamiento largo.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan datos específicos.
- Contexto, idiomas y parámetros activos no están documentados en los metadatos; cualquier dimensionamiento de infraestructura debe validarse empíricamente.
- Licencia Apache 2.0 declarada en el repo, pero el modelo base y el fine-tuning intermedios pueden tener condiciones distintas; revisar las fichas de los modelos origen antes de uso comercial.
- Acceso gated: requiere aceptar condiciones en Hugging Face; no es de descarga anónima.
- El modelo está orientado a hardware Tenstorrent; no hay garantía de ejecución correcta en CUDA sin conversiones adicionales.
- Fecha de creación y última actualización del repo indican actividad reciente, pero la verificación de parámetros está marcada como no verificada por la propia fuente.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- Modelo base (fine-tuning uncensored): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Tenstorrent (tt-metal): https://github.com/tenstorrent/tt-metal (no enlazado en la ficha original; referencia general de la pila citada en los tags)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
