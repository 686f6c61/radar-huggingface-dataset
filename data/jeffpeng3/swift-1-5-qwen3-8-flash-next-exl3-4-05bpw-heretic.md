# jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-EXL3-4.05bpw-heretic

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-EXL3-4.05bpw-heretic es una cuantización EXL3 de 4,05 bits por peso del modelo jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic, un derivado afinado del modelo base Qwen3.8-Flash-Next. El autor, jeffpeng3, publica esta variante en formato ExLlamaV3 para inferencia eficiente en GPUs de consumo y profesionales, con un tamaño de repositorio de 107,8 GB y 34.283.300.720 parámetros totales según el recuento real de safetensors.

El modelo pertenece a la familia de arquitecturas MoE (mezcla de expertos) de Qwen, con capacidades multimodales de imagen a texto y un enfoque declarado de "reasoning-efficient" (razonamiento eficiente). La etiqueta "heretic" y "abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo para eliminar el comportamiento de censura del modelo original, lo que lo orienta a usos sin restricciones de contenido.

Esta ficha se centra en la variante cuantizada EXL3 de 4,05 bpw, pensada para desplegarse con la librería exllamav3. El acceso está restringido (gated) en Hugging Face y requiere aceptar las condiciones de la licencia swift-open-license-1.0. La información pública disponible es limitada: no se han publicado resultados de benchmarks ni detalles completos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer multimodal imagen-texto |
| Parametros totales | 34.283.300.720 (34,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,05 bits por peso (variante cuantizada del modelo base) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | swift-open-license-1.0 (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors, EXL3 (exllamav3) |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE) con capacidades multimodales de imagen a texto, según la etiqueta `image-text-to-text` y la pipeline declarada. El modelo base es jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic, que a su vez deriva de Qwen3.8-Flash-Next. La etiqueta `qwen4_exp` sugiere una variante experimental de la familia Qwen, aunque no se dispone de detalles sobre la configuración exacta de expertos, el número de parámetros activos por token ni la profundidad de la red.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La etiqueta `abliterated` y el sufijo `heretic` indican que se ha realizado una ablación de las direcciones de rechazo en el espacio de activaciones para eliminar el comportamiento de censura, una técnica habitual en modelos "uncensored". La etiqueta `reasoning-efficient` apunta a un ajuste orientado a reducir el coste computacional del razonamiento, pero no se detalla el mecanismo. Esta variante concreta es una cuantización EXL3 de 4,05 bpw del modelo heretic, no un entrenamiento nuevo.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen a texto (image-text-to-text): descripción de imágenes y respuesta a preguntas sobre contenido visual.
- Razonamiento eficiente: la etiqueta `reasoning-efficient` indica un modo de razonamiento optimizado, sin detalles públicos sobre su funcionamiento.
- Comportamiento sin censura (abliterated): el modelo ha sido modificado para reducir rechazos ante peticiones que el modelo original bloquearía.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y chino según los tags; no se declaran otros idiomas.
- Capacidades especiales (visión, audio, thinking mode): visión confirmada por la pipeline; audio y modo thinking no disponibles.

## Casos de uso

- Descripción y análisis de imágenes en pipelines de catalogación: el modelo acepta entrada de imagen y texto y puede generar descripciones o responder preguntas sobre el contenido visual, adecuado para etiquetado automático de productos o documentos escaneados.
- Asistencia conversacional en inglés y chino: con 34,3 mil millones de parámetros totales en arquitectura MoE, puede mantener conversaciones multi-turno en ambos idiomas, útil para soporte bilingüe en mercados asiáticos y angloparlantes.
- Generación de contenido sin restricciones editoriales: la variante abliterated permite generar texto creativo o de ficción sin los rechazos del modelo alineado original, adecuado para escritura narrativa que aborde temas sensibles.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio para analizar el efecto de la ablación de direcciones de rechazo en el comportamiento del modelo, comparándolo con el base alineado.
- Despliegue local en GPU con ExLlamaV3: la cuantización EXL3 de 4,05 bpw reduce el peso a aproximadamente 107,8 GB de repositorio, lo que permite ejecutarlo en configuraciones de una o varias GPUs de gama alta con la librería exllamav3.
- Prototipado de asistentes multimodales: para equipos que necesitan un modelo imagen-texto en inglés o chino con licencia permisiva y sin restricciones de contenido, esta variante ofrece un punto de partida para validar flujos de trabajo antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 107,8 GB en formato EXL3 a 4,05 bpw. La VRAM necesaria para inferencia es aproximadamente ese tamaño más el overhead de caché KV y contexto, por lo que se requieren al menos 110-120 GB de VRAM en total, dependiendo de la longitud de contexto configurada.
- GPU recomendadas: configuraciones multi-GPU con 2x RTX 4090 (48 GB), 2x A100 80 GB, 1x H100 80 GB no es suficiente por sí sola para los pesos completos, o 4x RTX 4090 para mayor holgura de contexto.
- GPU de consumo: no cabe en una única GPU de consumo (24 GB). Requiere al menos dos RTX 4090 o una RTX 6000 Ada (48 GB) con contexto reducido.
- Opciones de despliegue: ExLlamaV3 (exllamav3) es la librería nativa para este formato EXL3. No se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura MoE con 34,3 mil millones de parámetros totales sugiere un throughput superior al de un modelo denso del mismo tamaño, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-EXL3-4.05bpw-heretic | 34,3 mil millones | no disponible | swift-open-license-1.0 | EXL3, safetensors | Gated en Hugging Face |
| Qwen3.8-Flash-Next (base original) | no disponible | no disponible | no disponible | no disponible | no disponible |
| jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic (sin cuantizar) | 34,3 mil millones (presumible) | no disponible | swift-open-license-1.0 | safetensors | Gated en Hugging Face |
| Modelos MoE de ~30B de la familia Qwen (genericos) | ~30B | no disponible | variable | safetensors, GGUF | Hugging Face |

La información disponible no permite comparar rendimiento con alternativas concretas, ya que no se han publicado benchmarks ni datos de contexto. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información proporcionada; al derivar de un modelo Qwen, es probable que herede sesgos de los datos de entrenamiento originales, pero no se detallan.
- Riesgo de alucinación: no cuantificado. Como todo modelo generativo, puede producir información falsa con aparente seguridad; la ausencia de benchmarks impide estimar su fiabilidad.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Restricciones de licencia: la licencia swift-open-license-1.0 es una licencia personalizada ("other") y el acceso está restringido (gated), por lo que es imprescindible revisar los términos antes de cualquier uso comercial. No se confirma que permita uso comercial sin condiciones adicionales.
- Comportamiento sin censura: la ablación de rechazo puede incrementar el riesgo de generar contenido dañino, ilegal o difamatorio; requiere filtros externos si se despliega en producción orientada al público.
- Sin benchmarks públicos: no hay datos verificables de MMLU, HumanEval, GSM8K ni otras métricas, lo que dificulta evaluar su calidad frente a alternativas.
- Compatibilidad limitada: el formato EXL3 solo es compatible con exllamav3; no se declara soporte para otras librerías de inferencia.
- Contexto desconocido: no se ha publicado la longitud máxima de contexto, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-EXL3-4.05bpw-heretic
- Modelo base (heretic, sin cuantizar): https://huggingface.co/jeffpeng3/Swift-1.5-Qwen3.8-Flash-Next-heretic
- Librería exllamav3: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
