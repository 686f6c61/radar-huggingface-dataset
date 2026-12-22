# IxaOne/Muse-Glimmer-1.5-30B-Unbound-EXL3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-EXL3-4.0bpw es una cuantizacion en formato EXL3 de 4.0 bits por peso (bpw) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por el usuario IxaOne. El modelo original es un modelo de tipo imagen-texto-a-texto (image-text-to-text) de aproximadamente 30.000 millones de parametros, disenado para tareas conversacionales con entrada de imagenes y texto. Esta version cuantizada reduce el peso del decodificador a 4.0 bpw manteniendo el codificador de vision a 16 bpw para preservar la calidad de la percepcion visual.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~30B en GPUs con menos VRAM de la que requeriria el modelo en precision completa (el repositorio ocupa 20,2 GB, con 10.070.229.888 parametros en los metadatos del Hub). La cuantizacion se realizo con ExLlamaV3 sobre una GPU Blackwell PRO 6000 y esta pensada para servirse con ExLlamaV3 o xe-serve.

La ficha se basa exclusivamente en la informacion disponible en el Hub y en la model card; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el decodificador se cuantiza en EXL3 y el codificador de vision se mantiene a 16 bpw) |
| Parametros totales | 10.070.229.888 (metadatos del Hub; el nombre del modelo indica ~30B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (decodificador), head bits 6, codificador de vision 16 bpw, codebook mul1, calibracion con 4096 columnas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.) en la informacion proporcionada. Por el pipeline declarado (image-text-to-text) y la presencia de un codificador de vision cuantizado a mayor precision (16 bpw frente a los 4.0 bpw del decodificador), se trata de un modelo multimodal que procesa imagenes y texto y genera texto.

Respecto al proceso de cuantizacion, la model card indica que se uso ExLlamaV3 sobre una GPU Blackwell PRO 6000, con un objetivo de 4.0 bpw en el decodificador, 6 bits en las cabezas (head bits), codebook mul1 y calibracion con 4096 columnas. El codificador de vision se mantuvo a 16 bpw mediante el parametro `-vb 16`, una decision tecnica destinada a evitar la degradacion de la calidad visual que produciria cuantizar la vision a 4 bits. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional (pipeline declarado: image-text-to-text, etiqueta conversational).
- Comprension de imagenes combinada con texto (entrada multimodal).
- Cuantizacion EXL3 optimizada para inferencia con ExLlamaV3 y xe-serve.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener dialogos en los que el usuario adjunta imagenes y formula preguntas sobre ellas, gracias a su pipeline image-text-to-text y a su codificador de vision mantenido a 16 bpw.
- Descripcion y etiquetado de imagenes en lote: integrado en un pipeline con ExLlamaV3/xe-serve, puede generar descripciones o metadatos textuales a partir de imagenes para catalogos, archivos o bases de datos.
- Atencion al cliente con soporte visual: en escenarios donde el cliente envia capturas de pantalla o fotos de productos, el modelo puede interpretar la imagen y responder en texto dentro de una conversacion.
- Analisis de documentos escaneados o capturas: extraccion de informacion textual a partir de imagenes de documentos, formularios o pantallas, siempre que la tarea se formule como pregunta en lenguaje natural.
- Prototipado de aplicaciones multimodales en local: al ocupar 20,2 GB el repositorio cuantizado, es viable desplegarlo en entornos con GPU de gama alta consumer o profesional para pruebas de concepto sin depender de APIs externas.
- Evaluacion de cuantizacion: util como referencia para comparar la calidad de EXL3 a 4.0 bpw frente al modelo base sin cuantizar en tareas de vision y texto.
- Servicio de inferencia self-hosted: despliegue con xe-serve para exponer el modelo como endpoint de chat multimodal en infraestructura propia bajo licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en disco; se requiere al menos esa cantidad de VRAM mas el espacio para cache KV y buffers de inferencia, por lo que se estima un minimo practico en torno a 24 GB de VRAM (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: la cuantizacion se genero en una Blackwell PRO 6000; para inferencia se recomiendan GPUs con 24 GB o mas (por ejemplo, RTX 4090, RTX 5090, A6000, L40S, A100, H100), segun la longitud de contexto efectiva.
- Cabe en consumer GPU: si, en GPUs consumer de 24 GB como la RTX 4090, siempre que la ventana de contexto y el tamano de lote se mantengan moderados.
- Opciones de despliegue: ExLlamaV3 y xe-serve (libreria declarada en el Hub). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IxaOne/Muse-Glimmer-1.5-30B-Unbound-EXL3-4.0bpw | 10.070.229.888 (metadatos Hub) | no disponible | EXL3 4.0 bpw (safetensors) | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (modelo base) | no disponible | no disponible | no disponible (pesos sin cuantizar) | Apache 2.0 (segun la model card de la cuantizacion) | Hugging Face |
| Otras cuantizaciones EXL3 de modelos multimodales ~30B | no disponible | no disponible | EXL3 | variable | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la version cuantizada.

## Limitaciones y advertencias

- La cuantizacion a 4.0 bpw del decodificador puede introducir perdida de calidad frente al modelo base; no se han publicado evaluaciones que cuantifiquen esta degradacion.
- El codificador de vision se mantiene a 16 bpw, pero no hay datos sobre el impacto de la cuantizacion en tareas visuales especificas.
- Existe una discrepancia entre el nombre del modelo (~30B) y los parametros declarados en los metadatos del Hub (10.070.229.888); no se aclara en la informacion disponible.
- No se declaran idiomas soportados, por lo que no se puede garantizar un rendimiento multilingue adecuado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se dispone de evaluaciones especificas.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar cualquier archivo NOTICE del modelo original al redistribuir, segun indica la model card.
- El modelo solo es compatible con el ecosistema ExLlamaV3/xe-serve, lo que limita las opciones de despliegue frente a formatos como GGUF.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion.
- La informacion disponible es escasa: no hay datos de arquitectura, contexto, entrenamiento ni benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/IxaOne/Muse-Glimmer-1.5-30B-Unbound-EXL3-4.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
