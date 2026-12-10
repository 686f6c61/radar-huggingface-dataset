# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF es una cuantizacion GGUF del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por el usuario IsValorum bajo su serie de cuantizaciones APEX. El modelo base es una variante de la familia Qwen4 con arquitectura MoE (mezcla de expertos) y capacidades multimodales de imagen a texto, segun los tags del repositorio. Esta version concreta es la tier MiniPlus de la familia VAL-APEX, con un peso en disco de aproximadamente 14,39 GiB, disenada para ejecucion local en llama.cpp.

La relevancia de esta publicacion reside en su estrategia de cuantizacion quirurgica por tensor: en lugar de aplicar una precision uniforme, el autor asigna precisiones distintas a grupos de tensores segun su sensibilidad (Q8_0 en proyecciones de atencion, Q4_K en proyecciones qkv_gate, BF16 y F32 en parametros del camino recurrente SSM). Esto permite reducir el peso del modelo manteniendo una fidelidad alta en las partes criticas, un enfoque habitual en cuantizaciones de gama alta para modelos MoE.

El repositorio tiene un volumen de descargas muy bajo (16 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que se trata de una publicacion reciente y poco contrastada por la comunidad. La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text, lo que sugiere soporte de entrada de imagenes ademas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes SSM/recurrentes (segun mapa de tensores del GGUF); transformer hibrido |
| Parametros totales | 55.518.065.792 (55,5 mil millones, dato de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS (tags); mezcla quirurgica por tensor: Q6_K, Q8_0, Q5_K, Q4_K, BF16, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 55,5 mil millones de parametros totales y, segun la nomenclatura del nombre (35B-A3B), aproximadamente 3 mil millones de parametros activos por token. El mapa de tensores auditado del GGUF revela una arquitectura hibrida: ademas de las proyecciones de atencion convencionales (attn_q, attn_k, attn_v, attn_output), incluye componentes de tipo SSM/recurrente (ssm_a, ssm_beta_alpha, ssm_conv1d, ssm_dt) y tensores ple_conv1d, ple_key y ple_value. Esta combinacion apunta a un diseno hibrido entre atencion y capas de estado recurrente, similar a las arquitecturas Mamba o híbridas modernas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones como decodificacion especulativa o attention linear mas alla de lo que sugiere la presencia de capas SSM. La cuantizacion de IsValorum aplica una politica de precision por grupo de tensores: Q8_0 en proyecciones de atencion de capas seleccionadas, Q5_K en attn_q, Q4_K en attn_qkv_gate, Q6_K en embeddings y salida, y BF16/F32 en los parametros del camino recurrente (ssm_a, ssm_conv1d, ssm_dt.bias), lo que preserva la estabilidad numerica de las capas de estado.

## Capacidades

- Generacion de texto conversacional (tag conversational).
- Procesamiento de imagen a texto (pipeline image-text-to-text), lo que implica capacidad de vision.
- Razonamiento con modo de pensamiento eficiente (tags thinkingcap, efficient-thinking, token-efficient).
- Soporte de arquitectura MoE con activacion dispersa de expertos.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: no documentado en la model card; el autor promociona su propia aplicacion V-Agent, que integra servidores MCP, pero no se detalla el soporte nativo del modelo.
- Capacidad de ejecucion local en llama.cpp con backend CUDA, Vulkan o CPU.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionar dialogos multi-turno en llama.cpp con un peso de 14,39 GiB, adecuado para equipos con GPU de gama alta de consumo.
- Analisis de imagenes y documentos escaneados: gracias al pipeline image-text-to-text, puede describir, resumir o extraer informacion de capturas y fotografias en un flujo local sin enviar datos a la nube.
- Razonamiento eficiente en tokens: los tags token-efficient y efficient-thinking sugieren un diseno para reducir el coste de generacion en tareas de razonamiento, util en entornos con presupuesto de computo limitado.
- Agente de escritorio con herramientas: integrable en V-Agent (aplicacion del mismo autor) con servidores MCP para busqueda web, lectura de paginas, comandos y gestion de archivos, aprovechando el soporte de llama.cpp.
- Prototipado de pipelines multimodales en investigacion: permite experimentar con un MoE de 55B en hardware de una sola GPU mediante cuantizacion agresiva, sin necesidad de infraestructura de centro de datos.
- Despliegue en estaciones de trabajo sin conectividad: al ser GGUF y Apache 2.0, puede ejecutarse en entornos aislados para tareas de clasificacion, resumen o extraccion de informacion sobre imagenes y texto.
- Evaluacion comparativa de tecnicas de cuantizacion: la serie VAL-APEX ofrece tiers MiniPlus, NanoPlus y MicroPlus con distintos pesos, lo que permite medir el impacto de la precision por tensor en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tier MiniPlus ocupa 14,39 GiB en disco; con overhead de contexto y cache KV, se recomienda al menos 16-18 GB de VRAM para una ventana de contexto moderada.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 Super (16 GB, justo), A100 40 GB, H100 80 GB para contextos largos o mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4090 y en tarjetas de 16 GB con cuantizaciones mas agresivas (NanoPlus 11,57 GiB, MicroPlus 9,94 GiB).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicacion del autor con cuatro motores locales: llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional). No se documenta soporte de vLLM, TGI u Ollama en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus (este) | 55,5B totales (~3B activos) | no disponible | Apache 2.0 | GGUF | Cuantizacion quirurgica por tensor, vision |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX NanoPlus | 55,5B totales | no disponible | Apache 2.0 | GGUF | 11,57 GiB, misma base |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MicroPlus | 55,5B totales | no disponible | Apache 2.0 | GGUF | 9,94 GiB, misma base |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 55,5B totales | no disponible | no disponible | safetensors | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estos tiers ni frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base sin model card detallada, no se pueden evaluar sesgos especificos.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de vision o razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un comportamiento multilingue o ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (bottlecapai/ThinkingCap-Qwen4-35B-A3B), que no se detalla en la informacion.
- Cuantizacion agresiva: el uso de IQ3_S e IQ3_XXS junto con precisiones mixtas puede degradar la calidad en tareas sensibles; se recomienda validar en el caso de uso concreto.
- Madurez: repositorio con 16 descargas y 0 likes, creado en diciembre de 2026; no hay validacion independiente de la calidad de la cuantizacion.
- Soporte de herramientas: la model card promociona V-Agent, pero no confirma soporte nativo de tool calling en el modelo; la integracion depende de la aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Tier NanoPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Tier MicroPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF/blob/main/tensor-map.tsv
- V-Agent (aplicacion del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/isvalorum
