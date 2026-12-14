# mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF es la versión cuantizada en formato GGUF del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4. El autor de la cuantización es mradermacher, un conocido publicador de cuantizaciones GGUF en Hugging Face, mientras que el modelo base original fue desarrollado por OS-Software. El modelo se presenta como una variante "uncensored", "decensored", "abliterated" y "heretic", lo que indica que se ha sometido a técnicas de eliminación o reducción de los mecanismos de rechazo y alineación de seguridad del modelo original.

El modelo cuenta con 56.376.690.560 parámetros totales según los metadatos del Hub, lo que corresponde a la denominación comercial "35B-A3B" (35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, típico de una arquitectura MoE con expertos dispersos). El repositorio ocupa 413 GB e incluye múltiples cuantizaciones estáticas en formato GGUF, desde Q2_K hasta Q8_0, además de suplementos multimodales (mmproj). La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y japonés.

La relevancia de esta ficha radica en que se trata de la única distribución GGUF disponible de este modelo concreto, lo que permite su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. Sin embargo, la información pública sobre el modelo base es muy limitada: no se dispone de datos sobre arquitectura interna detallada, composición del dataset de entrenamiento, resultados de benchmarks ni detalles del proceso de "abliteration" aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Qwen4; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | aproximadamente 3B (según denominación "A3B"); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (en la variante i1-GGUF); mmproj Q8_0 y f16 |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura es de tipo MoE (Mixture of Experts), según las etiquetas del repositorio y la denominación "35B-A3B", que sugiere aproximadamente 35 mil millones de parámetros totales con alrededor de 3 mil millones activos por token. El modelo deriva de la familia Qwen4, aunque no se dispone de información detallada sobre el número de expertos, la estrategia de enrutamiento ni la dimensión de las capas. Los metadatos del Hub indican 56.376.690.560 parámetros totales, una cifra superior a los 35 mil millones que sugiere el nombre, lo que podría deberse a la inclusión de capas adicionales o a una denominación comercial no exacta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Las etiquetas "uncensored", "decensored", "abliterated" y "heretic" indican que el modelo ha sido modificado para reducir o eliminar los mecanismos de rechazo y alineación de seguridad, probablemente mediante técnicas de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) o fine-tuning con datos no filtrados. No se detalla el método exacto ni el alcance de estas modificaciones. El repositorio incluye suplementos multimodales (mmproj), lo que sugiere capacidades de visión, aunque no se confirma en la model card.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y respuesta a instrucciones (modelo de tipo conversacional según la etiqueta "conversational").
- Capacidades multimodales potenciales: el repositorio incluye archivos mmproj (Q8_0 y f16), lo que indica soporte de entrada visual, aunque no se detalla en la model card.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos y restricciones de contenido, lo que puede afectar a la utilidad en tareas creativas o de investigación que requieran respuestas sin filtros.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y japonés según los metadatos.
- Modo "thinking" o razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo "abliterated" frente a su versión original, comparando respuestas ante prompts sensibles y analizando qué tipos de contenido se han desbloqueado.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas adultas o controvertidas, aprovechando la naturaleza "uncensored" del modelo.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en GPUs con 24-48 GB de VRAM o en configuraciones multi-GPU, gracias al formato GGUF y a llama.cpp.
- Procesamiento de documentos en japonés e inglés: traducción, resumen y análisis de textos en ambos idiomas, aunque sin datos de benchmarks que confirmen su calidad.
- Experimentación con arquitecturas MoE: el modelo sirve como caso de estudio para evaluar el rendimiento de un MoE de ~56B parámetros con ~3B activos en tareas de inferencia local.
- Análisis de sesgos y contenido dañino: investigadores pueden utilizar el modelo para generar contenido potencialmente dañino en entornos controlados y estudiar sus patrones, siempre con las salvaguardas éticas y legales correspondientes.
- Prototipado de asistentes conversacionales: integración en pipelines de llama.cpp u Ollama para pruebas de concepto de chatbots en inglés y japonés, con la advertencia de que la falta de alineación puede producir respuestas inapropiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB
  - Q3_K_M: 29,6 GB
  - Q3_K_L: 31,0 GB
  - Q4_K_S: 35,3 GB
  - Q4_K_M: 36,7 GB
  - Q5_K_S: 40,8 GB
  - Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - mmproj Q8_0: 0,7 GB; mmproj f16: 1,0 GB (adicionales para multimodal)
- GPU recomendadas:
  - Q4_K_M: RTX 4090 (24 GB) no es suficiente; se requiere RTX 6000 Ada (48 GB), A6000 (48 GB) o dos RTX 4090 en paralelo.
  - Q8_0: A100 80 GB o H100 80 GB.
  - Cuantizaciones Q2-Q3: posibles en GPUs de 24-32 GB (RTX 3090/4090, A5000) con margen ajustado.
- Cabe en consumer GPU: solo las cuantizaciones Q2_K y Q3_K_S en GPUs de 24 GB, con riesgo de degradación de calidad; Q4_K_M requiere 48 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para la variante multimodal se requiere un runtime que soporte mmproj (llama.cpp con soporte multimodal).
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B parámetros activos, se espera un throughput superior al de un modelo denso de 56B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | ~56B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | GGUF | Variante uncensored/abliterated; solo en/y ja |
| Qwen4-35B-A3B (original, si existe) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo base alineado; no disponible en la información |
| Modelos MoE de tamaño similar (p. ej. Mixtral 8x7B) | 46,7B totales, ~12,9B activos | 32k | Apache 2.0 | safetensors, GGUF | Referencia de la categoría; contexto y benchmarks conocidos |

No se dispone de datos de rendimiento comparativo para el modelo evaluado. La comparativa se limita a parámetros, licencia y formato, sin poder contrastar calidad ni benchmarks.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": se han eliminado o reducido los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ofensivo, ilegal o sexualmente explícito. No es apto para aplicaciones de producción dirigidas al público general sin filtros adicionales.
- Riesgo de alucinación: no se dispone de datos sobre la fiabilidad factual del modelo; al ser una variante modificada, la degradación de capacidades respecto al modelo original es posible.
- Idiomas limitados: solo inglés y japonés según los metadatos; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: no se ha publicado la longitud de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento legal del contenido generado; el usuario es responsable del uso que haga del modelo.
- Falta de transparencia: no hay información sobre el dataset de entrenamiento, el proceso de abliteration ni los benchmarks, lo que dificulta evaluar su calidad objetiva.
- El repositorio ocupa 413 GB, lo que requiere espacio de almacenamiento considerable para descargar todas las cuantizaciones.
- Los suplementos mmproj sugieren capacidades multimodales, pero no se documenta su funcionamiento ni su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Uncensored-Heretic-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
