# IsValorum/MiniCPM5-15B-A2.5B-APEX-I-NanoPlus-V2.1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-APEX-I-NanoPlus-V2.1-GGUF es una cuantizacion GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token. La cuantizacion la publica IsValorum bajo la serie "APEX Quantization", un trabajo independiente realizado con clusters de computo en la nube financiados por el propio autor. El resultado es un unico archivo GGUF de 5,11 GiB (tier NanoPlus) pensado para ejecutarse en llama.cpp y en el agente de escritorio V-Agent.

El modelo resuelve el problema de desplegar un MoE de 15B en hardware de consumo: frente al tier MiniPlus (6,17 GiB), la variante NanoPlus comprime los expertos enrutados a precisiones IQ2_S, IQ2_XXS e IQ3_XXS, manteniendo las proyecciones de atencion y los expertos compartidos en Q4_K, Q6_K y Q8_0. La model card incluye un mapa de cuantizacion por tensor auditado directamente del GGUF fisico, lo que permite verificar que capas se han degradado y cuales se han preservado.

Es relevante porque combina un modelo base orientado a tool calling y razonamiento multi-paso con un empaquetado que cabe en GPU de consumo y se integra en un agente local con servidores MCP. La licencia del modelo base es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos compartidos y enrutados |
| Parametros totales | 15.002.556.640 |
| Parametros activos | 2.500 millones (aproximado, segun nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta por tensor: Q4_K, Q6_K, Q8_0, IQ2_S, IQ2_XXS, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 28 bloques (blk.0 a blk.27). El bloque 0 contiene una FFN densa (ffn_down, ffn_gate, ffn_up), mientras que los bloques 1 a 27 incorporan expertos compartidos (ffn_*_shexp) y expertos enrutados (ffn_*_exps). La atencion incluye una compuerta (attn_gate) ademas de las proyecciones q, k, v y output, un patron propio de arquitecturas con atencion condicionada. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion relevante de esta publicacion es la cuantizacion quirurgica: los expertos enrutados de las capas centrales (blk.5 a blk.23) se comprimen a IQ2_S e IQ2_XXS, mientras que los de las capas perifericas (blk.1 a blk.4 y blk.24 a blk.27) se mantienen en IQ3_XXS. Las proyecciones de atencion q, k y v quedan en Q4_K, la salida de atencion en Q6_K y la compuerta de atencion en Q8_0. La matriz de salida (output.weight) se conserva en Q6_K y los embeddings en Q4_K. Segun el autor, la cuantizacion se calculo con matrices de importancia (imatrix).

## Capacidades

- Generacion de texto conversacional en formato chat.
- Tool calling y function calling, segun los tags del modelo y la orientacion del modelo base.
- Razonamiento multi-paso y flujos de agente, integrable en V-Agent con siete servidores MCP.
- Ejecucion local en llama.cpp con backends CUDA, Vulkan y CPU.
- Compatibilidad con endpoints (tag endpoints_compatible) para su uso como servicio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de escritorio local: cargar el GGUF en V-Agent y usar los servidores MCP de ficheros, comandos y busqueda web para automatizar tareas del sistema sin enviar datos a la nube.
- Asistente de programacion offline: integrar el modelo en llama.cpp con tool calling para consultar el arbol de ficheros, ejecutar comprobaciones de sintaxis y proponer parches en un repositorio local.
- Automatizacion de busqueda y lectura web: combinar el modelo con los MCP de DuckDuckGo y lectura de paginas para resumir resultados y extraer datos estructurados en un pipeline de investigacion.
- Chat multi-turno con contexto gestionado por el agente: V-Agent declara gestion y recuperacion de contexto, lo que permite conversaciones largas aunque el contexto nativo del modelo base no este documentado.
- Despliegue en estaciones de trabajo sin GPU dedicada: el tier NanoPlus de 5,11 GiB permite inferencia en CPU via llama.cpp para tareas de clasificacion, extraccion y resumen por lotes.
- Prototipado de agentes con herramientas HTTP: usar los MCP de descargas HTTP y Hugging Face para construir flujos que consulten APIs y descarguen artefactos con verificacion SHA-256.
- Evaluacion comparativa de cuantizaciones: el mapa por tensor permite medir el impacto de IQ2 frente a Q4 en tareas de tool calling usando el tier MiniPlus como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5 a 6,5 GB para el archivo de 5,11 GiB mas cache KV y overhead del runtime.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; A100 y H100 para despliegues multiusuario.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM; con 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent, y cualquier frontend compatible con GGUF como LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B APEX-I NanoPlus V2.1 (este) | 15B totales / 2,5B activos | no disponible | GGUF mixta, 5,11 GiB | Apache 2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B APEX-I MiniPlus V2.1 | 15B totales / 2,5B activos | no disponible | GGUF mixta, 6,17 GiB | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_S e IQ2_XXS en los expertos enrutados centrales degrada la precision frente al modelo base; el impacto en tool calling y razonamiento no esta medido publicamente.
- El modelo base es una referencia de openbmb sobre la que no se documentan sesgos, datos de entrenamiento ni evaluaciones de alucinacion en la informacion disponible.
- La longitud de contexto nativa no esta documentada, lo que impide planificar ventanas largas sin pruebas previas.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles y el chino es incierto.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar los terminos del modelo base original antes de redistribuir.
- Es una cuantizacion de terceros: el autor no es openbmb y no hay garantia de soporte ni de paridad funcional con el modelo original.
- El repo tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion comunitaria del resultado.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/MiniCPM5-15B-A2.5B-APEX-I-NanoPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Tier MiniPlus: https://huggingface.co/IsValorum/MiniCPM5-15B-A2.5B-APEX-I-MiniPlus-V2.1-GGUF
- Mapa por tensor: https://huggingface.co/IsValorum/MiniCPM5-15B-A2.5B-APEX-I-NanoPlus-V2.1-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
