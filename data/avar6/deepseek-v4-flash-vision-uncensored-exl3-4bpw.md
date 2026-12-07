# avar6/DeepSeek-V4-Flash-Vision-Uncensored-exl3-4bpw

## Resumen

DeepSeek-V4-Flash-Vision-Uncensored-exl3-4bpw es una cuantización EXL3 (trellis) de 4 bits por peso del modelo orcarouter/DeepSeek-V4-Flash-Vision-Uncensored, publicada por el usuario avar6. Se trata de un modelo de lenguaje y visión de arquitectura MoE (mixture of experts) con 78.083.656.894 parámetros totales, orientado a tareas de razonamiento, conversación e image-text-to-text. La cuantización está pensada específicamente para TabbyAPI y exllamav3, con soporte para descarga de expertos MoE a CPU.

El interés de esta ficha radica en que permite ejecutar un modelo de casi 78.000 millones de parámetros en un entorno de 56 GB de VRAM repartidos en dos GPU, algo inviable con los pesos en fp16 (el repositorio original ocupa 156,3 GB). El autor reporta un rendimiento medido de aproximadamente 23 tokens por segundo con todas las capas MoE descargadas a CPU, lo que lo convierte en una opción práctica para inferencia local de un modelo multimodal de gran tamaño.

La licencia es MIT, lo que facilita su uso comercial, aunque el modelo base incorpora la etiqueta "Uncensored" y no se dispone de información detallada sobre su composición de datos de entrenamiento ni sobre los idiomas soportados. La model card es escueta y se centra en las notas de despliegue, no en las capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision tower; identificador deepseek_v4 |
| Parametros totales | 78.083.656.894 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (verificado en la configuracion de referencia); valores superiores requieren mas VRAM |
| Tipos de cuantizacion | EXL3 trellis 4 bpw (expert linears 4 bits, output head 6 bits, MTP/DSpark draft 4 bits, vision tower 6 bits, embeddings fp16 sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (23 shards, ~146 GB, bitrate final medido 4,04 bpw) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con torre de visión, identificado en los tags como deepseek_v4. La cuantización conserva la estructura de 40 capas MoE con 64 expertos por capa, de los cuales 64 quedan residentes en VRAM y 192 se descargan a CPU por capa en la configuración verificada por el autor. Incluye un componente MTP/DSpark draft cuantizado a 4 bits, lo que sugiere decodificación especulativa o multi-token prediction integrada en el modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Tampoco hay detalles sobre la innovación técnica del modelo base más allá de lo que revela la estructura de cuantización. El codebook utilizado es mul1, requisito de exllamav3 para que los tensores de expertos puedan descargarse a CPU mediante cpu_moe_split_experts; los packs construidos con el codebook mcg no admiten esta descarga.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con torre de visión cuantizada a 6 bits.
- Razonamiento (tag reasoning en la model card), presumiblemente con modo de pensamiento extendido, aunque no se detalla.
- Arquitectura MoE con 40 capas y 64 expertos residentes por capa, orientada a eficiencia computacional.
- Soporte de decodificación especulativa mediante el componente MTP/DSpark draft.
- Capacidades multilingües: no disponibles.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo multimodal de gran tamaño: con 56 GB de VRAM en dos GPU y descarga de expertos a CPU, se puede ejecutar un modelo de 78.000 millones de parámetros en hardware de gama alta para consumidor o estaciones de trabajo, algo imposible con los pesos en fp16.
- Análisis de documentos con imágenes: la torre de visión permite procesar capturas, diagramas o páginas escaneadas junto con texto, útil para extracción de información estructurada en pipelines internos.
- Asistentes conversacionales de contexto largo: la ventana de 131.072 tokens permite mantener conversaciones con historiales extensos o procesar documentos completos sin truncar.
- Prototipado de aplicaciones de razonamiento multimodal: el modo de razonamiento del modelo base permite experimentar con cadenas de pensamiento sobre entradas visuales y textuales en entornos de investigación.
- Despliegue en TabbyAPI para equipos pequeños: la integración con exllamav3 y la descarga de expertos MoE a CPU permiten servir el modelo en estaciones con dos GPU de 24-28 GB, reduciendo el coste frente a soluciones en la nube.
- Evaluación de modelos sin censura para investigación: la variante Uncensored permite estudiar el comportamiento del modelo en dominios donde los filtros de seguridad estándar limitan la experimentación, siempre con las cautelas éticas y legales correspondientes.
- Generación de descripciones de imágenes y alt-text a escala: el pipeline image-text-to-text permite automatizar el etiquetado de imágenes en catálogos o repositorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es el reportado por el autor en las notas de despliegue: aproximadamente 23 tokens por segundo de generación con 56 GB de VRAM en dos GPU, cpu_moe_split_experts a 192, cpu_moe_threads a 16 y cache_size de 131.072, con las 40 capas MoE descargadas y 64 expertos residentes y 192 en CPU por capa.

## Requisitos de hardware

- VRAM estimada: 56 GB verificados por el autor en una configuración de dos GPU, con descarga de expertos MoE a CPU. El repositorio completo ocupa 156,3 GB en disco.
- GPU recomendadas: dos GPU con un total de 56 GB de VRAM (por ejemplo, 2x RTX 4090 de 24 GB no alcanzan; se requieren 2x A6000, 2x RTX 6000 Ada, 2x L40S o similares). No se especifica el modelo exacto de GPU usado en la verificación.
- Cabe en GPU de consumidor: no en una sola unidad; requiere reparto entre al menos dos GPU de gama alta o profesionales.
- Opciones de despliegue: TabbyAPI con exllamav3 y soporte de cpu_moe_split_experts. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: ~23 tok/s de generación en la configuración verificada. No se reportan datos de latencia de prefill ni de throughput en batch.
- Limitación de contexto: max_seq_len superior a 131.072 requiere más VRAM de la disponible en el reparto de dos GPU con estos ajustes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-Vision-Uncensored-exl3-4bpw (este) | 78,1 B (MoE) | 131.072 | EXL3 4 bpw | MIT | Hugging Face, 64 descargas |
| orcarouter/DeepSeek-V4-Flash-Vision-Uncensored (base) | 78,1 B (MoE) | no disponible | fp16 (156,3 GB) | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; la variante "Uncensored" implica que los filtros de alineamiento del modelo base pueden estar reducidos o eliminados, con el riesgo asociado de generar contenido inapropiado, ofensivo o dañino.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable en modelos de este tamaño, especialmente en tareas de razonamiento multimodal.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del inglés o del chino sin evaluación previa.
- La cuantización a 4 bpw introduce pérdida de precisión respecto al modelo base; no se han publicado comparativas de calidad entre ambos.
- El formato EXL3 está atado a exllamav3 y TabbyAPI; no es portable a vLLM, llama.cpp u otros motores sin reconversión.
- El codebook mul1 es obligatorio para la descarga de expertos a CPU; packs con mcg no funcionan con cpu_moe_split_experts.
- La ventana de contexto está limitada a 131.072 tokens en la configuración de referencia; ampliarla requiere más VRAM.
- El modelo tiene solo 64 descargas y 0 likes en el momento de la ficha, lo que indica poca validación comunitaria.
- Aunque la licencia es MIT, el uso comercial debe evaluar el cumplimiento normativo en materia de contenido generado y las posibles restricciones derivadas del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/avar6/DeepSeek-V4-Flash-Vision-Uncensored-exl3-4bpw
- Modelo base: https://huggingface.co/orcarouter/DeepSeek-V4-Flash-Vision-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
