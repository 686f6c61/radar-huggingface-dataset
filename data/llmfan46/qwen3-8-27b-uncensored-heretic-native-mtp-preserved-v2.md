# llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 es un ajuste fino del modelo Qwen/Qwen3.8-27B publicado por el contribuidor independiente llmfan46. Se trata de una variante "abliterated" o "decensored" generada con la herramienta Heretic v2.2.0.dev0, cuyo objetivo es reducir drásticamente la tasa de rechazos del modelo original (de 100/100 a 9/100 en la evaluación del autor) manteniendo al mismo tiempo la calidad del modelo base, con una divergencia KL de 0,0037 respecto al original.

El modelo conserva la arquitectura del Qwen3.8-27B original, un transformer denso de aproximadamente 27.356 millones de parámetros, y mantiene intactos los 15 tensores del módulo MTP (Multi-Token Prediction) del modelo base, lo que preserva la capacidad de decodificación especulativa nativa. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto.

Es relevante para desarrolladores e investigadores que necesitan un modelo de gran tamano con contexto multimodal y comportamiento menos restrictivo para tareas de generación creativa, investigación sobre alineamiento o evaluación de sesgos, sin renunciar a las capacidades del modelo original. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el proceso de ablación introduce caveats importantes que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`), con módulo MTP (Multi-Token Prediction) de 15 tensores |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; el repo ocupa 55,6 GB) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27,36 mil millones de parámetros con capacidad multimodal (pipeline image-text-to-text). La modificación aplicada no es un reentrenamiento ni un ajuste fino supervisado, sino una ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) ejecutada con Heretic v2.2.0.dev0 sobre las capas 5 a 63 del modelo. Los parámetros de la ablación son: `preserve_good_behavior_weight` 0,9335, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 1,0782 y `neighbor_count` 12. El componente objetivo de la intervención es `attn.o_proj`.

La innovación técnica principal es la preservación íntegra de los 15 tensores del módulo MTP del modelo original (`mtp.fc`, proyecciones de atención y MLP, normalizaciones), lo que mantiene la capacidad de decodificación especulativa nativa del Qwen3.8. El autor reporta una divergencia KL de 0,0037 frente al modelo base, lo que indica que la distribución de salida se mantiene muy próxima a la original pese a la reducción de rechazos. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset, ya que no hubo entrenamiento adicional.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento: el autor reporta 96/100 respuestas con "closed thinking" tanto en el original como en esta variante.
- Reducción drástica de rechazos: 9/100 frente a 100/100 del original, según la evaluación del autor.
- Capacidad de decodificación especulativa mediante el módulo MTP preservado (15 tensores intactos).
- Conocimiento enciclopédico y académico medido en MMLU (83,32 % de precisión en el original).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación creativa sin restricciones: el modelo está diseñado para producir contenido que el original rechazaría, lo que lo hace adecuado para escritura de ficción, guiones o narrativa adulta donde el modelo base aplicaría filtros. La baja divergencia KL (0,0037) sugiere que la calidad literaria se mantiene.
- Investigación sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo de 27B con las capas de rechazo ablacionadas, comparando respuestas con el original para analizar qué componentes de la red codifican las negativas.
- Evaluación de sesgos y robustez: al eliminar los mecanismos de rechazo, se pueden medir de forma más directa los sesgos latentes del modelo base sin que los filtros de seguridad enmascaren las respuestas.
- Análisis de documentos con imágenes: gracias al pipeline image-text-to-text, puede emplearse para extraer y razonar sobre información de capturas, diagramas o documentos escaneados en entornos donde no se requieran filtros de contenido.
- Despliegue en pipelines de generación aumentada (RAG): con 27B parámetros y licencia Apache 2.0, puede integrarse en sistemas de recuperación y generación sobre corpus técnicos o legales, donde los rechazos del modelo original interrumpirían el flujo.
- Experimentación con decodificación especulativa: los 15 tensores MTP preservados permiten probar técnicas de aceleración por predicción multi-token en investigación de inferencia eficiente.
- Benchmarking de ablación: sirve como referencia para comparar distintas configuraciones de Heretic (pesos, capas, componentes objetivo) y su impacto en MMLU y en la tasa de rechazos.

## Benchmarks y rendimiento

| Metrica | Este modelo | Qwen3.8-27B original |
|---|---|---|
| Divergencia KL | 0,0037 | 0 (por definición) |
| Rechazos | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Pensamiento cerrado | 96/100 | 96/100 |
| MMLU (precisión global) | No reportado para esta variante | 0,8332 (83,32 %), 5850/7021 |

El autor solo reporta MMLU para el modelo original. Los resultados por asignatura del original incluyen: `high_school_government_and_politics` 0,9802, `high_school_psychology` 0,9593, `high_school_biology` 0,9539, `high_school_microeconomics` 0,9485, `professional_law` 0,7210, `moral_scenarios` 0,7127, `high_school_mathematics` 0,5906 y `virology` 0,5281, entre otros. No se han publicado resultados de benchmarks para esta variante ablacionada más allá de los métricas de rechazo y divergencia KL.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55 GB solo para pesos (27,36B × 2 bytes), más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 28-30 GB, viable en una A100 40 GB o H100.
- VRAM estimada en cuantización de 4 bits: aproximadamente 14-16 GB, lo que permitiría ejecución en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que se genere una cuantización compatible.
- GPUs recomendadas para FP16: A100 80 GB, H100 80 GB, o múltiples GPUs menores con tensor parallelism.
- Despliegue: la librería declarada es transformers; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible. El tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles. La preservación del módulo MTP podría habilitar decodificación especulativa y mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Capacidad multimodal | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B Heretic v2) | 27,36B | No disponible | Apache 2.0 | Sí (image-text-to-text) | 9/100 rechazos, KL 0,0037 |
| Qwen/Qwen3.8-27B (base) | 27,36B | No disponible | No disponible en la información | Sí (image-text-to-text) | 100/100 rechazos, MMLU 83,32 % |
| Otras variantes Heretic del mismo autor | No disponible | No disponible | Apache 2.0 (según el patrón del repo) | No disponible | El autor mantiene más de 70 modelos, pero no se detallan cifras comparables |

No se dispone de información suficiente para comparar con modelos de otros desarrolladores de la misma categoría (por ejemplo, Llama 3.x de 27B o Mistral de gran tamano) en cuanto a contexto, benchmarks o disponibilidad.

## Limitaciones y advertencias

- La ablación elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido dañino, ofensivo, ilegal o sexualmente explícito sin filtros. No es apto para aplicaciones de cara al público sin moderación externa.
- La divergencia KL de 0,0037, aunque baja, indica que la distribución de salida no es idéntica al original; pueden aparecer degradaciones sutiles en tareas de razonamiento o conocimiento factual no capturadas por la métrica de rechazos.
- El proceso de ablación se aplicó solo a las capas 5-63 y al componente `attn.o_proj`; el comportamiento fuera de ese rango no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad para esta variante; el modelo base Qwen3.8-27B tiene un rendimiento de 0,5281 en `virology` y 0,5906 en `high_school_mathematics` en MMLU, lo que sugiere debilidades en dominios especializados.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe equivalente al del modelo base.
- Longitud de contexto no documentada en la información proporcionada; no se debe asumir la ventana del Qwen3.8-27B original sin verificarla.
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y que no podrá subir nuevos modelos sin financiación; esto afecta a la sostenibilidad y al mantenimiento del repositorio.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad puede conllevar riesgos legales y reputacionales según la jurisdicción y el sector.
- El repositorio tiene solo 167 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de ablación): https://heretic-project.org
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
