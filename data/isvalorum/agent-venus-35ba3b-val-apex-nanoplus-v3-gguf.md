# IsValorum/Agent-Venus-35BA3B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

Agent-Venus-35BA3B-VAL-APEX-NanoPlus-V3-GGUF es una cuantizacion GGUF del modelo inclusionAI/Agent-Venus-35BA3B, publicada por el usuario IsValorum dentro de su serie APEX. Se trata de la variante NanoPlus de la familia VAL-APEX, con un peso en disco de 11,58 GiB, construida con cuantizacion por tensor e imatrix y orientada a ejecucion local en llama.cpp.

El modelo base es de tipo MoE (etiqueta moe), con un total de 35.000 millones de parametros y aproximadamente 3.000 millones activos segun la nomenclatura 35BA3B, aunque la model card disponible no detalla esos datos explicitamente. El pipeline declarado es image-text-to-text, lo que implica soporte multimodal de entrada de imagen y texto. La arquitectura del modelo base combina atencion y modulos recurrentes tipo SSM, segun se deduce del mapa de tensores auditado (tensores ssm_a, ssm_beta_alpha, ple_conv1d).

Su relevancia practica radica en que permite ejecutar un modelo MoE de 35B totales con un peso de 11,58 GiB en hardware de gama alta para consumidores, algo imposible con los pesos en BF16. La cuantizacion es selectiva: mantiene en precision alta las proyecciones de atencion mas sensibles (Q8_0 en attn_k, attn_v y attn_output) y los parametros del camino recurrente (F32 en ssm_a, BF16 en el resto), mientras comprime las proyecciones QKV y las puertas a Q4_K. La licencia declarada es apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes recurrentes tipo SSM (hibrida atencion + SSM), segun el mapa de tensores |
| Parametros totales | 35B (segun nomenclatura 35BA3B; no detallado en la model card) |
| Parametros activos | ~3B (segun nomenclatura 35BA3B; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF APEX NanoPlus: Q4_K, Q5_K, Q6_K, Q8_0, BF16, F32 (por tensor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Agent-Venus-35BA3B presenta una arquitectura MoE hibrida. El mapa de tensores auditado del GGUF muestra 40 bloques (blk.0 a blk.39) con dos patrones alternos: bloques con proyeccion fusionada attn_qkv_gate.weight (Q4_K) y bloques con proyecciones separadas attn_q, attn_k, attn_v y attn_output, presentes cada cuatro capas (3, 7, 11... 39). Ademas, los bloques con proyeccion fusionada incorporan parametros del camino recurrente: ssm_a en F32, ssm_beta_alpha.weight en BF16, y un bloque 1 con parametros ple_conv1d, ple_key y ple_value en BF16, lo que confirma un diseño hibrido atencion + SSM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion APEX ha sido calculada de forma independiente por IsValorum con clusters de computacion en la nube financiados por el autor, usando imatrix y un reparto de precision por tensor documentado en tensor-map.tsv. No se detalla la innovacion tecnica especifica del modelo base mas alla de lo observable en el mapa de tensores.

## Capacidades

- Generacion de texto y razonamiento multiturno (capacidad declarada por el pipeline image-text-to-text y la etiqueta agent).
- Procesamiento de imagen y texto como entrada (pipeline image-text-to-text).
- Modo agente y flujos multi-paso, segun la denominacion Agent-Venus y las etiquetas agent-venus.
- Arquitectura MoE con activacion dispersa, lo que reduce el coste de inferencia respecto a un modelo denso de 35B.
- Soporte de tool calling: no documentado de forma explicita en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidades de codigo, matematicas o thinking mode: no documentadas en la informacion disponible.

## Casos de uso

- Agente local de escritorio en Windows: integrado en V-Agent (aplicacion del mismo autor), el modelo puede ejecutar flujos con los siete servidores MCP incluidos (ficheros, comandos, busqueda web, navegador autonomo, descargas HTTP y Hugging Face) con inferencia 100% local y sin telemetria.
- Automatizacion de tareas de oficina con documentos e imagenes: el soporte image-text-to-text permite procesar capturas, PDF escaneados o imagenes junto a instrucciones de texto para extraer informacion o generar documentos.
- Asistente de investigacion con busqueda web: conectado al servidor MCP de DuckDuckGo y lectura de paginas de V-Agent, el modelo puede planificar busquedas, leer resultados y sintetizar respuestas en un flujo multi-paso.
- Desarrollo sobre hardware de consumo: al pesar 11,58 GiB en esta variante NanoPlus, cabe en una GPU consumer de 16 GB o en una de 24 GB con contexto amplio, permitiendo prototipar agentes sin coste de API.
- Despliegue en entornos con requisitos de privacidad: la inferencia local con llama.cpp evita el envio de datos a servicios externos, adecuado para documentos sensibles o entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: al existir cuatro niveles (MiniPlus 14,39 GiB, NanoPlus 11,58 GiB, MicroPlus 9,94 GiB, PicoPlus 8,75 GiB) del mismo modelo base, es util para medir la degradacion de calidad frente al ahorro de memoria en un pipeline concreto.
- Navegacion autonoma asistida: el servidor MCP de navegador autonomo de V-Agent permite al modelo ejecutar acciones en paginas web con aprobaciones por accion y espacios de trabajo aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de la variante NanoPlus pesa 11,58 GiB; con overhead de contexto y KV cache, se recomienda un minimo de 13-14 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A100 40 GB o H100 para contexto largo; tambien cabe en GPU de 16 GB con cuantizaciones menores de la familia (PicoPlus 8,75 GiB, MicroPlus 9,94 GiB).
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores para NanoPlus; PicoPlus y MicroPlus amplian el margen a tarjetas de 12 GB.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicacion de escritorio del autor con cuatro motores locales: llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional). No se menciona soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B VAL-APEX NanoPlus (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | 11,58 GiB, cuantizacion selectiva APEX |
| Agent-Venus-35BA3B VAL-APEX MiniPlus | 35B / ~3B | no disponible | Apache 2.0 | GGUF | 14,39 GiB, mayor precision |
| Agent-Venus-35BA3B VAL-APEX MicroPlus | 35B / ~3B | no disponible | Apache 2.0 | GGUF | 9,94 GiB, menor huella |
| Agent-Venus-35BA3B VAL-APEX PicoPlus | 35B / ~3B | no disponible | Apache 2.0 | GGUF | 8,75 GiB, minimo de la familia |

No se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion publicada es escasa: no se documentan longitud de contexto, idiomas, benchmarks ni datos de entrenamiento, lo que dificulta evaluar el modelo con rigor antes de integrarlo.
- La cuantizacion a Q4_K en proyecciones QKV y puertas puede degradar la precision frente al modelo base en tareas sensibles, como razonamiento numerico o generacion de codigo.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks publicados no es posible estimar la fiabilidad en tareas de conocimiento factual.
- Las etiquetas de razonamiento del modelo base, si existen, no se detallan; el autor no especifica el chat template recomendado para llama.cpp.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan las condiciones del modelo base inclusionAI/Agent-Venus-35BA3B mas alla de la heredada en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- El modelo está etiquetado como multimodal (image-text-to-text), pero el soporte de vision en llama.cpp dependera del build y del proyector; no se detalla en la model card.
- El peso total del repositorio (63,4 GB) agrupa varias cuantizaciones y archivos auxiliares; hay que descargar solo los ficheros GGUF necesarios para evitar consumir espacio innecesario.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Familia VAL-APEX MiniPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-MiniPlus-V3-GGUF
- Familia VAL-APEX MicroPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-MicroPlus-V3-GGUF
- Familia VAL-APEX PicoPlus: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-PicoPlus-V3-GGUF
- Aplicacion V-Agent en GitHub: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
