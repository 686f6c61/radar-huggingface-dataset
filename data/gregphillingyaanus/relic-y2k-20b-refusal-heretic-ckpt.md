# GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-ckpt

## Resumen

Relic-Y2K-20B-refusal-heretic-ckpt es un checkpoint derivado de Relic-Y2K-20B-Chat, un modelo de lenguaje conversacional de 20.356.438.400 parámetros (~20,36 B) publicado por el usuario GregPhillingyaanus a partir del modelo base de GeneralReasoning. Se distribuye en formato safetensors con licencia Apache 2.0 y está etiquetado como `qwen3` dentro de la librería transformers, lo que indica que hereda la arquitectura de la familia Qwen3 con modificaciones propias del modelo base.

La particularidad de este checkpoint es que ha sido sometido a una reducción de rechazos (refusal reduction) mediante la herramienta Heretic, que modifica directamente los pesos del modelo para disminuir las negativas ante peticiones que el modelo original rechazaría. Incluye un archivo de código personalizado (`modeling_relic.py`) que debe revisarse antes de cargarlo con `trust_remote_code=True`, y el repositorio ocupa 40,7 GB.

Su relevancia es limitada en términos de adopción (0 descargas y 0 likes en el momento de la consulta), pero resulta interesante como ejemplo de intervención quirúrgica sobre pesos para alterar el comportamiento de seguridad de un modelo, y como caso de estudio de los riesgos asociados a checkpoints comunitarios que modifican alineamiento sin documentación exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3 en transformers) |
| Parametros totales | 20.356.438.400 (~20,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión completa; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 40,7 GB), con código personalizado `modeling_relic.py` |

## Arquitectura y entrenamiento

El modelo se etiqueta con la arquitectura `qwen3` y se distribuye mediante `transformers` con `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` y la ejecución del archivo `modeling_relic.py` incluido en el repositorio. El tamaño de pesos (20,36 B) y el tamaño del repo (40,7 GB) son coherentes con un modelo denso en precisión de 16 bits, aunque no se especifica si existen variantes cuantizadas.

El entrenamiento original corresponde a GeneralReasoning/Relic-Y2K-20B-Chat, del cual este checkpoint es un fine-tune derivado. Sobre ese modelo base se aplicó una modificación de pesos con Heretic orientada a reducir el comportamiento de rechazo (refusal). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otras técnicas de alineamiento en el modelo base o en el checkpoint derivado.

## Capacidades

- Generación de texto conversacional en formato chat, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta multi-turno, heredados del modelo base Qwen3.
- Capacidad de seguir instrucciones con un comportamiento de rechazo reducido respecto al modelo original, lo que amplía el rango de peticiones que atiende.
- Soporte de tool calling y function calling: no disponible (no se documenta en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas soportados).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el checkpoint permite estudiar cómo la modificación de pesos con Heretic altera la tasa de rechazos frente al modelo base, comparando respuestas en un conjunto controlado de prompts.
- Evaluación de robustez de filtros de contenido: sirve para probar sistemas de moderación de entrada/salida frente a un modelo con menor tendencia a negarse, midiendo si las capas de seguridad externas compensan la reducción de rechazos.
- Generación de texto creativo sin restricciones excesivas: en entornos controlados de escritura o guionización donde el modelo base rechaza temas sensibles legítimos, el checkpoint puede ofrecer respuestas más fluidas, siempre con revisión humana.
- Benchmarking de modelos comunitarios: útil para comparar el rendimiento de un fine-tune de pesos modificados frente al modelo base en tareas estándar de generación y razonamiento.
- Estudio de degradación por edición de pesos: permite medir si la intervención de Heretic introduce regresiones en coherencia, factualidad o seguimiento de instrucciones respecto al modelo original.
- Desarrollo de pipelines de chat con transformers: al ser compatible con `text-generation-inference` y `endpoints_compatible`, puede desplegarse en infraestructura estándar de inferencia para experimentos internos, revisando antes el código personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 40-42 GB solo para pesos, más overhead de activaciones y KV cache, por lo que se recomienda al menos 48 GB de VRAM.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con tensor parallelism).
- En cuantización a 8 bits: ~20-22 GB de VRAM, viable en una RTX 4090 de 24 GB con margen ajustado.
- En cuantización a 4 bits: ~10-12 GB de VRAM, viable en GPUs consumer como RTX 3090, RTX 4080 o RTX 4090.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), text-generation-inference (declarado en tags), endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM, y la presencia de `modeling_relic.py` puede complicar la conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Relic-Y2K-20B-refusal-heretic-ckpt | ~20,36 B | no disponible | Apache 2.0 | Checkpoint con reducción de rechazos vía Heretic |
| GeneralReasoning/Relic-Y2K-20B-Chat | ~20,36 B | no disponible | no disponible en la información | Modelo base sin modificación de rechazos |
| Modelos Qwen3 de tamano comparable | ~20 B (familia Qwen3) | no disponible | Apache 2.0 (según familia) | Arquitectura de referencia etiquetada en el modelo |

La comparación detallada con alternativas de la misma categoría no está disponible en la información proporcionada; los datos de contexto, benchmarks y licencias del modelo base no se especifican.

## Limitaciones y advertencias

- La reducción de rechazos implica que el modelo puede atender peticiones que el modelo base rechazaría, con el consiguiente riesgo de generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción sin capas de moderación externas.
- Requiere `trust_remote_code=True` y la ejecución de `modeling_relic.py`, código no auditado por el ecosistema estándar de transformers; es imprescindible revisar ese archivo antes de cargar el modelo.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni benchmarks; el efecto de la edición de pesos sobre la coherencia y la precisión factual es desconocido.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- El modelo tiene 0 descargas y 0 likes, sin validación comunitaria ni mantenimiento documentado; el autor es un usuario individual y no hay garantías de soporte.
- Aunque la licencia es Apache 2.0, el uso comercial del checkpoint modificado debe evaluarse con cautela por la ausencia de documentación sobre el impacto de la edición de pesos y por la posible herencia de restricciones del modelo base.
- El tamaño del repositorio (40,7 GB) y la ausencia de cuantizaciones oficiales dificultan el despliegue en hardware consumer sin trabajo adicional de conversión.

## Enlaces

- Hugging Face: https://huggingface.co/GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-ckpt
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
