# IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF es una cuantizacion GGUF del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por IsValorum dentro de su serie de cuantizaciones APEX. El modelo base es una variante de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) y capacidad multimodal image-text-to-text, orientada a razonamiento y conversacion. Esta publicacion concreta corresponde al tier MiniPlus, con un peso en disco de 14,39 GiB.

El interes de esta ficha reside en que se trata de una cuantizacion quirurgica: el autor aplica precisiones distintas por grupo de tensores (Q8_0 en proyecciones de atencion seleccionadas, Q5_K y Q4_K en otras, Q6_K en embeddings y capa de salida, BF16 en parametros del camino recurrente) con el objetivo de preservar la calidad del modelo original reduciendo el espacio a una fraccion del peso completo. El repositorio incluye ademas un mapa de cuantizacion por tensor auditado a partir del GGUF fisico.

La relevancia practica es que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante llama.cpp y otros motores compatibles, con licencia Apache 2.0. No obstante, la informacion publicada sobre el modelo base es muy escasa: no hay datos de benchmarks, composicion del dataset de entrenamiento ni lista de idiomas soportados en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con componentes de atencion y camino recurrente/SSM (tensores `ple_conv1d`, `ple_key`) |
| Parametros totales | 55.518.065.792 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q8_0, Q6_K, Q5_K, Q4_K, BF16; tags del repo mencionan IQ3_S e IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 55.518.065.792 parametros totales y un diseno hibrido que combina capas de atencion con un camino recurrente tipo SSM, a juzgar por los tensores `ple_conv1d` y `ple_key` presentes en el mapa de cuantizacion. El mapa de tensores auditado muestra 40 bloques (blk.0 a blk.39) con proyecciones de atencion `attn_qkv_gate` en 30 capas y proyecciones separadas `attn_q`, `attn_k`, `attn_v` y `attn_output` en un subconjunto de capas (blk.3 a blk.39 cada 4). Tambien se aprecian tensores de embeddings y salida (`token_embd.weight`, `output.weight`) cuantizados a Q6_K.

Sobre el entrenamiento no hay informacion disponible: no se documenta el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card del repositorio se centra exclusivamente en el proceso de cuantizacion y en la integracion con la herramienta V-Agent del autor, no en el entrenamiento del modelo base. La innovacion tecnica destacable de esta publicacion es la cuantizacion selectiva por tensor con precisiones diferenciadas segun la sensibilidad de cada grupo (atencion, camino recurrente, embeddings), apoyada en un mapa auditado del GGUF final.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Razonamiento: el tag `reasoning` sugiere soporte de modo de pensamiento con etiquetas think, aunque no se detalla su funcionamiento.
- Procesamiento de imagen y texto combinados (entrada multimodal image-text-to-text).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes multi-paso: la model card menciona integracion con V-Agent, un agente de escritorio con servidores MCP, lo que implica uso en flujos agenticos.
- Capacidades multilingues: no disponible.
- Capacidades especiales: cuantizacion optimizada para ejecucion local en llama.cpp (CUDA, Vulkan, CPU) y motores alternativos (Strata/PolyStrata, Strata Rust, Project Maya).

## Casos de uso

- Ejecucion local de un modelo MoE grande en equipos de consumo: el tier MiniPlus ocupa 14,39 GiB, lo que permite cargarlo en GPUs con 16-24 GB de VRAM mediante llama.cpp con backend CUDA o Vulkan, manteniendo un modelo de 55.500 millones de parametros totales.
- Agente de escritorio con herramientas: la integracion documentada con V-Agent (siete servidores MCP para ficheros, comandos, busqueda web, navegador autonomo y descargas) permite usar el modelo como motor de razonamiento en flujos agenticos con aprobaciones por accion.
- Asistencia conversacional con entrada de imagenes: al ser image-text-to-text, puede emplearse en tareas de descripcion de capturas, analisis de documentos escaneados o soporte tecnico que requiera interpretar imagenes junto con texto.
- Prototipado e investigacion en local: con licencia Apache 2.0 y formato GGUF, es adecuado para experimentar con tecnicas de cuantizacion, comparar tiers de la familia APEX o evaluar el impacto de la precision por tensor en tareas de razonamiento.
- Despliegue en entornos sin conectividad: al ejecutarse con llama.cpp en CPU, Vulkan o CUDA, puede operar en maquinas aisladas sin acceso a APIs externas, util para entornos con requisitos de privacidad.
- Educacion y divulgacion: sirve para demostrar en talleres como se ejecuta un MoE cuantizado de forma quirurgica, usando el mapa de tensores auditado como material didactico sobre precisiones por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,39 GiB para el fichero MiniPlus, mas overhead de contexto y cache KV; se recomienda reservar 16-20 GB para margen.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) con contexto moderado; A100 y H100 sobradas para el tier MiniPlus.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con contexto contenido; en 12 GB seria necesario recurrir a los tiers NanoPlus (11,58 GiB) o MicroPlus (9,94 GiB).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (con motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya opcional); otros motores compatibles con GGUF como Ollama o LM Studio no se mencionan explicitamente pero deberian funcionar al ser formato estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus (esta ficha) | 55.518.065.792 | no disponible | Apache 2.0 | GGUF | MoE multimodal, cuantizacion por tensor |
| Swift-Qwen4-35B-A3B VAL-APEX NanoPlus | mismo base | no disponible | Apache 2.0 | GGUF | 11,58 GiB, mayor compresion |
| Swift-Qwen4-35B-A3B VAL-APEX MicroPlus | mismo base | no disponible | Apache 2.0 | GGUF | 9,94 GiB, mayor compresion |
| Swift-Qwen4-35B-A3B VAL-APEX MiniPlus Abliterated | mismo base | no disponible | Apache 2.0 | GGUF | Variante sin rechazos |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- La cuantizacion agresiva por tensor puede degradar tareas de razonamiento complejo frente al modelo en BF16; el autor no publica comparativas de calidad entre tiers.
- No se especifican idiomas soportados; el rendimiento en castellano es incierto.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original en su repositorio.
- El repositorio tiene 0 descargas y solo 5 likes, por lo que no hay evidencia de comunidad ni validacion externa del rendimiento real.
- La model card esta centrada en promocionar la herramienta V-Agent del autor; parte del contenido es material comercial y no tecnico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Variante Abliterated MiniPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/Swift-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (ultima release): https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
