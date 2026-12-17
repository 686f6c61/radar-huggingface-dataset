# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF es una cuantización GGUF del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por IsValorum dentro de su serie APEX. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, orientado a un razonamiento eficiente en tokens (etiquetas think compactas) y con soporte de entrada imagen-texto, según el pipeline declarado image-text-to-text.

La contribución de esta ficha no es el modelo original, sino el proceso de cuantización: una asignación quirúrgica de precisión por tensor (por ejemplo, Q8_0 en proyecciones de atención de ciertas capas, Q6_K en output.weight, Q4_K en token_embd.weight y BF16 en parámetros recurrentes) que comprime el modelo hasta un footprint de 9,94 GiB en la variante MicroPlus, permitiendo ejecutarlo en GPU de consumo con llama.cpp.

Es relevante ahora porque demuestra que un MoE de 35B con solo 3B activos puede caber en menos de 10 GiB manteniendo capas críticas en alta precisión, lo que abre la puerta a agentes locales con herramientas (MCP), búsqueda web y visión en equipos de escritorio. La licencia Apache 2.0 y el formato GGUF facilitan su integración en ecosistemas locales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con componentes recurrentes/SSM (tensores ple_conv1d, ple_key) |
| Parámetros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con mezcla por tensor: Q8_0, Q6_K, Q5_K, Q4_K, BF16; tags iq2_xs e iq2_xxs (variantes de muy baja precisión) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parámetros totales con 3B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. La model card del repositorio cuantizado menciona tensores recurrentes (ple_conv1d, ple_key) en el bloque 1, lo que sugiere un componente híbrido SSM/recurrente además de la atención estándar. El mapa de tensores auditado indica 40 bloques (blk.0 a blk.39), con proyecciones de atención diferenciadas (attn_qkv_gate en 30 capas y attn_q, attn_k, attn_v, attn_output en 10 capas con patrón cada 4 bloques).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Los tags indican "token-efficient" y "efficient-thinking", lo que apunta a un modo de razonamiento con etiquetas think optimizado para consumir menos tokens de cadena de pensamiento.

La innovación destacable de esta publicación es la cuantización quirúrgica: en lugar de aplicar un único tipo de cuantización uniforme, se asignan precisiones distintas por tensor (Q8_0 en proyecciones de atención críticas, Q6_K en la capa de salida, Q4_K en embeddings y en attn_qkv_gate, BF16 en parámetros recurrentes), con el objetivo de preservar calidad en las capas sensibles mientras se reduce el tamaño total a 9,94 GiB en la variante MicroPlus.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades de visión.
- Soporte de mezcla de expertos con activación dispersa (3B activos de 35B).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card, aunque el ecosistema V-Agent del autor integra servidores MCP.
- Razonamiento multi-paso y uso como agente: inferido por el diseño del ecosistema V-Agent, no confirmado por el modelo en sí.
- Capacidades especiales: cuantización por tensor con precisión diferenciada; variantes "Abliterated" en la familia (eliminación de rechazos).

## Casos de uso

- Agente local de escritorio con herramientas: el modelo puede ejecutarse en llama.cpp dentro de V-Agent con servidores MCP para ficheros, comandos, búsqueda web y navegador, aprovechando su footprint de 9,94 GiB para caber en GPU de consumo.
- Asistente de código en estación de trabajo: con 3B parámetros activos y cuantización Q4_K/Q5_K en proyecciones, es viable para autocompletado y refactorización local sin depender de la nube.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o páginas escaneadas en flujos de oficina.
- Razonamiento con presupuesto de tokens ajustado: el modo "efficient-thinking" reduce el coste de cadenas de pensamiento en tareas de clasificación, extracción y resumen donde no se necesita razonamiento extenso.
- Despliegue en equipos con 12-16 GB de VRAM: la variante MicroPlus (9,94 GiB) permite cargar el modelo completo en una RTX 4070 Ti o 4080, dejando margen para el contexto KV.
- Investigación sobre cuantización selectiva: el mapa de tensores auditado sirve como referencia para estudiar el impacto de precisiones diferenciadas en MoE híbridos.
- Servicio de inferencia en edge con llama.cpp: al no requerir vLLM ni GPUs de datacenter, encaja en entornos con CPU + GPU integrada o GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,94 GiB para la variante MicroPlus (según la tabla de la familia); 11,57 GiB para NanoPlus y 14,39 GiB para MiniPlus. El repositorio completo ocupa 115,0 GB por incluir todas las variantes y ficheros.
- GPU recomendadas: RTX 4070 Ti / 4080 / 4090 para MicroPlus con contexto moderado; A100 o H100 no son necesarias para esta cuantización, pero permitirían contextos más largos y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM para MicroPlus; NanoPlus y MiniPlus requieren 16 GB o más.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (cliente de escritorio del autor), Strata/PolyStrata y Strata Rust/RustingStrata (motores propios del ecosistema V-Agent). vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MicroPlus V3 (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF | Cuantización quirúrgica por tensor, 9,94 GiB, visión |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX NanoPlus V3 | 35B / 3B | No disponible | Apache 2.0 | GGUF | 11,57 GiB, misma familia |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus V3 | 35B / 3B | No disponible | Apache 2.0 | GGUF | 14,39 GiB, misma familia |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B / 3B | No disponible | No disponible | No disponible | Modelo original sin cuantizar |

No se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B/3B) proviene del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La cuantización IQ2_XS e IQ2_XXS (mencionada en tags) puede degradar notablemente la calidad en tareas de razonamiento; la variante MicroPlus usa mezcla Q4_K/Q5_K/Q6_K/Q8_0, pero conviene validar en el caso de uso concreto.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de error.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible; planificar despliegues con contexto conservador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B no tiene licencia declarada en esta ficha; verificar antes de producción.
- El repositorio ocupa 115,0 GB por incluir múltiples variantes; descargar solo el fichero GGUF necesario.
- Las variantes "Abliterated" eliminan mecanismos de rechazo; no usar en producción sin filtros adicionales.
- El ecosistema V-Agent es un proyecto personal del autor de la cuantización; su madurez y soporte no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante MiniPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus Abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
- Mapa de tensores: ./tensor-map.tsv (relativo al repositorio de Hugging Face)
