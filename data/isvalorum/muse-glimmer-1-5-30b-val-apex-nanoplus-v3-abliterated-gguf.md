# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo multimodal Muse-Glimmer-1.5-30B (desarrollado por meta-models), publicada por el cuantizador independiente IsValorum dentro de su serie APEX. El modelo base es un transformer de aproximadamente 27.850 millones de parametros con pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto. Esta version concreta aplica una cuantizacion selectiva por tensor (NanoPlus, ~11,39 GiB) combinada con una tecnica de "abliteration" que elimina los mecanismos de rechazo del modelo base, dando lugar a una variante sin censura.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~28B con capacidad de vision en hardware de consumo o en una sola GPU profesional, gracias a la compresion GGUF optimizada para llama.cpp. La cuantizacion no es uniforme: el autor documenta un mapa por tensor con precisiones mixtas (Q8_0 en proyecciones de atencion, Q5_K en gates y embeddings, Q6_K en la capa de salida), lo que busca preservar calidad en las capas mas sensibles.

Es importante senalar que se trata de un modelo derivado (quantized + abliterated) con muy poca traccion en el Hub (0 descargas, 1 like en el momento de la consulta) y sin datos publicados de benchmarks, por lo que su evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precision mixta por tensor: Q8_0, Q6_K, Q5_K (variante NanoPlus, ~11,39 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de meta-models, un transformer de ~27,85B de parametros con soporte multimodal (entrada de imagen y texto). La model card de esta cuantizacion no documenta la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion, tipo de vision encoder) ni los datos de entrenamiento del modelo base. Si se observa en el mapa de tensores que el modelo tiene al menos 52 bloques (`blk.{0..51}`), con tensores `attn_gate`, `attn_k`, `attn_output` y `token_embd`/`output`, lo que confirma una pila de 52 capas con proyecciones de atencion y gates.

Sobre el proceso de cuantizacion: la serie APEX de IsValorum emplea cuantizacion selectiva por tensor con precisiones mixtas, calculada con imatrix (matriz de importancia) segun las etiquetas del repo. La variante NanoPlus ocupa 11,39 GiB en disco. Ademas, esta version ha sido sometida a "abliteration" (eliminacion de direcciones de rechazo en los pesos), lo que produce un modelo sin las negativas tipicas ante peticiones sensibles. No se dispone de informacion sobre el metodo exacto de abliteracion, el dataset usado ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`), con generacion de descripciones o respuestas basadas en imagenes.
- Razonamiento y respuesta multi-turno (etiqueta `atomic-chat-lora` sugiere ajuste conversacional del modelo base).
- Comportamiento "uncensored" / abliterated: elimina los rechazos del modelo base ante contenido sensible.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local sin restricciones de contenido: gracias a la abliteration, el modelo responde a peticiones que el modelo base rechazaria, util en entornos de investigacion sobre seguridad de modelos o en aplicaciones creativas sin filtros. Requiere supervision humana por los riesgos asociados.
- Analisis de imagenes en local: al soportar image-text-to-text y caber en ~11,4 GiB, permite describir capturas, extraer texto de imagenes o responder preguntas sobre ellas sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Despliegue en estaciones de trabajo con GPU de consumo: con 11,39 GiB de pesos, puede ejecutarse en GPUs de 16 GB (RTX 4080/4090) o incluso en 12 GB con cuantizaciones mas agresivas de la misma familia (MicroPlus/PicoPlus), integrandose en flujos de trabajo de llama.cpp.
- Prototipado de agentes conversacionales multi-turno: la etiqueta `atomic-chat-lora` y el formato GGUF permiten cargarlo en llama.cpp y construir chatbots con historial, aunque sin datos de contexto maximo debe validarse la ventana real.
- Investigacion sobre alineacion y seguridad: comparar las respuestas de esta variante abliterated frente al modelo base permite estudiar el efecto de la eliminacion de direcciones de rechazo en el comportamiento del modelo.
- Generacion de contenido creativo sin filtros editoriales: escritura de ficcion, guiones o dialogos donde el modelo base aplicaria rechazos, con la advertencia de revisar el cumplimiento legal y etico del caso de uso.
- Evaluacion comparativa de cuantizaciones: el mapa de tensores documentado permite estudiar el impacto de precisiones mixtas (Q8_0/Q6_K/Q5_K) en la calidad de salida frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11,4 GiB de pesos para la variante NanoPlus; con overhead de contexto y KV cache, se recomienda al menos 14-16 GiB para contexto moderado. Las variantes MiniPlus (13,66 GiB), MicroPlus (9,91 GiB) y PicoPlus (9,17 GiB) ofrecen alternativas segun VRAM disponible.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) o GPUs profesionales como A100/H100 para mayor contexto y throughput; en 12 GB puede funcionar con las variantes MicroPlus/PicoPlus y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4080/4090 con la variante NanoPlus; en GPUs de 12 GB con las variantes mas comprimidas.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU, segun la model card), V-Agent (aplicacion de escritorio del autor), y por compatibilidad GGUF cualquier frontend basado en llama.cpp (Ollama, LM Studio, etc., aunque no se mencionan explicitamente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa. A modo orientativo por tamano y formato:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B VAL-APEX NanoPlus Abliterated (este) | ~27,85B | no disponible | Apache 2.0 | GGUF (~11,39 GiB) | Multimodal, abliterated, cuantizacion selectiva |
| Muse-Glimmer-1.5-30B VAL-APEX NanoPlus (base) | ~27,85B | no disponible | Apache 2.0 | GGUF (~11,39 GiB) | Misma cuantizacion sin abliteration |
| Muse-Glimmer-1.5-30B VAL-APEX MiniPlus Abliterated | ~27,85B | no disponible | Apache 2.0 | GGUF (~13,66 GiB) | Mayor footprint, probablemente mayor fidelidad |
| Muse-Glimmer-1.5-30B VAL-APEX MicroPlus Abliterated | ~27,85B | no disponible | Apache 2.0 | GGUF (~9,91 GiB) | Menor footprint, mayor compresion |

## Limitaciones y advertencias

- La abliteration elimina los rechazos del modelo base, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no es apta para produccion sin filtros adicionales y supervision.
- Riesgo de alucinacion: no hay benchmarks que cuantifiquen la calidad del modelo base ni el impacto de la cuantizacion en la fidelidad de las respuestas.
- La cuantizacion mixta agresiva (Q5_K en gates y embeddings, Q6_K en salida) puede degradar sutilmente la calidad frente al modelo en precision completa; no se han publicado evaluaciones comparativas.
- No se dispone de informacion sobre la longitud de contexto real, los idiomas soportados ni el rendimiento multilingue; el uso en produccion con contextos largos debe validarse empiricamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la abliteration pueden conllevar obligaciones o riesgos adicionales no documentados en esta ficha.
- El repo tiene muy poca traccion (0 descargas, 1 like) y fue creado en diciembre de 2026; la fiabilidad del mantenimiento y la calidad de la cuantizacion no estan contrastadas por la comunidad.
- La model card promociona la aplicacion V-Agent del autor; parte del contenido es material promocional y no tecnico.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Modelo base (referenciado): meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa)
- Variante base NanoPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MiniPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante MicroPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Variante PicoPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF/blob/main/tensor-map.tsv
- V-Agent (aplicacion del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
