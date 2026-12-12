# IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion GGUF del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por IsValorum dentro de su serie APEX de cuantizaciones quirurgicas. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token, derivado de la familia Qwen4 y orientado a tareas de razonamiento, conversacion y procesamiento multimodal imagen-texto. Esta version concreta es la variante MicroPlus, el escalon mas comprimido de la familia VAL-APEX, con un peso en disco de 9,94 GiB, lo que la hace apta para GPUs de consumo con VRAM limitada.

El interes de esta publicacion reside en su estrategia de cuantizacion por tensor: en lugar de aplicar un esquema uniforme, el autor asigna precisiones diferenciadas segun la sensibilidad de cada componente. Las proyecciones de atencion de ciertas capas y las compuertas MoE se mantienen en Q8_0, mientras que las proyecciones QKV combinadas bajan a Q4_K y los tensores globales usan Q4_K y Q6_K. El resultado es un archivo de menos de 10 GiB que preserva las rutas mas delicadas del modelo.

La ficha se publica con licencia Apache 2.0 heredada del modelo base y esta pensada para ejecutarse con llama.cpp y con el agente de escritorio V-Agent del mismo autor. Es relevante para quienes necesitan desplegar un MoE de 35B en hardware modesto sin renunciar por completo a la calidad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con rutas SSM/recurrentes (tensores ple_conv1d, ple_key) |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base); nominal 35B segun nomenclatura |
| Parametros activos | Aproximadamente 3B por token (segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | iq2_xs, iq2_xxs, Q4_K, Q5_K, Q6_K, Q8_0, BF16 (mezcla por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con componentes recurrentes de tipo SSM, tal como revela el mapa de tensores auditado: aparecen pesos `ple_conv1d` y `ple_key` en BF16 dentro del bloque 1, ademas de proyecciones de atencion convencionales (`attn_q`, `attn_k`, `attn_v`, `attn_output`) y una proyeccion combinada `attn_qkv_gate` presente en 30 capas. La nomenclatura 35B-A3B indica 35B parametros totales con unos 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. La model card del repositorio cuantizado no incluye estos detalles y se limita a documentar el proceso de cuantizacion. La innovacion tecnica destacable de esta publicacion es la cuantizacion quirurgica por tensor: las proyecciones de atencion de las capas 3, 7, 11 y sucesivas hasta la 39 se mantienen en Q8_0, la proyeccion `attn_q` en Q5_K, las proyecciones QKV combinadas en Q4_K, la capa de salida en Q6_K y los embeddings en Q4_K, equilibrando tamano y fidelidad.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Razonamiento explicito, con soporte de modo de pensamiento segun la etiqueta `reasoning`.
- Procesamiento multimodal imagen-texto, segun el pipeline `image-text-to-text`.
- Generacion de codigo y matematicas, capacidades habituales en la familia Qwen4 (no verificadas en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: el modelo esta integrado en el agente V-Agent, que ofrece flujos con servidores MCP, pero no se detalla si el modelo en si soporta llamadas a herramientas de forma nativa.
- Capacidades multilingues: no disponible.
- Modo de pensamiento con etiquetas think: la etiqueta `reasoning` sugiere su presencia, aunque no se detalla el formato exacto.

## Casos de uso

- Asistente conversacional local en equipos de sobremesa: con 9,94 GiB en disco y un MoE de 3B activos, el modelo puede ejecutarse en una GPU de consumo de 12-16 GB y mantener conversaciones multi-turno sin conexion a la nube.
- Agente de escritorio con herramientas: integrado en V-Agent, el modelo puede gestionar flujos con busqueda web, lectura de paginas, comandos y descargas mediante los siete servidores MCP incluidos, lo que lo hace util para automatizacion de tareas en Windows.
- Analisis de documentos e imagenes: al soportar entrada imagen-texto, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados en un pipeline local.
- Prototipado de razonamiento paso a paso: el modo de razonamiento permite usarlo en tareas de resolucion de problemas y generacion de explicaciones intermedias antes de la respuesta final.
- Desarrollo asistido en entornos con VRAM limitada: al ser un MoE con pocos parametros activos, ofrece una relacion calidad-coste adecuada para autocompletado y generacion de codigo en portatiles con GPU de gama media.
- Evaluacion de cuantizaciones extremas: la serie APEX y sus variantes MiniPlus, NanoPlus y MicroPlus permiten comparar el impacto de distintas estrategias de compresion sobre el mismo modelo base, util para investigadores que estudian tecnicas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB con la cuantizacion MicroPlus (9,94 GiB de pesos mas overhead de contexto y cache KV).
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4070, RTX 4080, RTX 4090; en el ambito profesional, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM; en configuraciones de 8 GB seria necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan y CPU), V-Agent (agente de escritorio del autor con cuatro motores locales), y cualquier frontend compatible con GGUF como Ollama o LM Studio.
- Latencia y throughput estimados: no disponibles; al ser un MoE con unos 3B parametros activos, se espera un throughput superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B VAL-APEX MicroPlus V3 | 35B (55,5B reales) | ~3B | no disponible | Apache 2.0 | GGUF | Variante mas comprimida de la familia APEX |
| Swift-Qwen4-35B-A3B VAL-APEX NanoPlus V3 | 35B (55,5B reales) | ~3B | no disponible | Apache 2.0 | GGUF | 11,58 GiB, mayor fidelidad que MicroPlus |
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus V3 | 35B (55,5B reales) | ~3B | no disponible | Apache 2.0 | GGUF | 14,39 GiB, la variante de mayor tamano de la familia |
| Swift-Qwen4-35B-A3B (base) | 35B (55,5B reales) | ~3B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |

Las tres variantes de la familia comparten el mismo modelo base y se diferencian unicamente en el nivel de compresion y en la asignacion de precisiones por tensor. No se dispone de datos de benchmarks que permitan comparar su calidad relativa de forma objetiva.

## Limitaciones y advertencias

- La cuantizacion MicroPlus es la mas agresiva de la familia y emplea precisiones de 2 bits (iq2_xs, iq2_xxs) en algunos tensores, lo que puede degradar la calidad en tareas de razonamiento complejo frente a variantes de mayor tamano.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; la compresion extrema puede incrementarlo en tareas que requieren precision factual.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar despliegues con ventanas largas.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar el archivo LICENSE del repositorio original.
- El modelo esta pensado para ejecutarse con llama.cpp y con el agente V-Agent; otros motores pueden requerir builds personalizados para soportar la arquitectura MoE con componentes SSM.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria significativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Variante MiniPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MiniPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante NanoPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus abliterated: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Mapa de tensores por capa: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF/blob/main/tensor-map.tsv
- Agente V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
