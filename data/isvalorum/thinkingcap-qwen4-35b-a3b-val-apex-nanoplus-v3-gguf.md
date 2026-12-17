# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF es una cuantización GGUF de la serie APEX, publicada por IsValorum, del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B. Se trata de una variante "NanoPlus" orientada a reducir el peso en disco y en memoria hasta aproximadamente 11,57 GiB, manteniendo una asignación de precisión quirúrgica por tensor (mezcla de Q8_0, Q6_K, Q5_K, Q4_K y BF16 en capas seleccionadas) en lugar de una cuantización uniforme.

El modelo base pertenece a la familia Qwen4-35B-A3B, una arquitectura híbrida con mezcla de expertos (MoE) y componentes de estado recurrente/SSM, con un enfoque declarado de "token-efficient / efficient-thinking". La cuantización está pensada para ejecutarse en llama.cpp y en el agente de escritorio V-Agent del propio autor, con el objetivo de hacer viable un modelo de 35B parámetros (A3B activos) en hardware de consumo.

Su relevancia radica en la combinación de tres factores: una ventana de cuantización agresiva (~11,57 GiB) que permite cargar el modelo en GPUs de gama alta para consumidor, una tabla de precisión por tensor auditada y publicada, y una licencia Apache 2.0 que facilita el uso comercial. No obstante, la información pública disponible sobre el modelo base es muy limitada, por lo que muchos datos técnicos deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE con componentes de estado recurrente/SSM (según el mapa de tensores: `attn_*`, `attn_qkv_gate`, `ple_conv1d`, `ple_key`) |
| Parametros totales | 35B (según el identificador `Qwen4-35B-A3B`); recuento no verificado |
| Parametros activos | A3B (~3B activos, según el identificador); no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mezcla por tensor: Q8_0, Q6_K, Q5_K, Q4_K, BF16; etiquetas de la familia: IQ3_XXS, IQ2_S, IQ2_XXS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla de expertos (MoE) con un total de 35B parámetros y aproximadamente 3B activos por token, combinada con capas de atención y componentes de estado recurrente. El mapa de tensores auditado del GGUF confirma la presencia de proyecciones de atención (`attn_q`, `attn_k`, `attn_v`, `attn_output`), una proyección combinada `attn_qkv_gate` presente en 30 capas, y tensores del camino recurrente (`ple_conv1d`, `ple_key`), lo que apunta a un diseño híbrido transformer + SSM/recurrente. La nomenclatura "Qwen4" sugiere una generación posterior de la familia Qwen, aunque no se dispone de documentación oficial del modelo base en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones de decodificación especulativa o atención lineal más allá de lo que implica la arquitectura híbrida. La cuantización APEX de IsValorum introduce una asignación de precisión por tensor: los tensores globales `output.weight` y `token_embd.weight` se mantienen en Q6_K y Q5_K respectivamente, las proyecciones de atención críticas (`attn_k`, `attn_v`, `attn_output`) en Q8_0, y las proyecciones `attn_q` y `attn_qkv_gate` en Q4_K, con tensores del camino recurrente en BF16. Esta estrategia busca preservar la calidad en las capas más sensibles mientras reduce el peso total.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente ("efficient-thinking", "token-efficient" según las etiquetas del autor).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), lo que indica capacidades multimodales de entrada.
- Arquitectura MoE con ~3B parámetros activos, orientada a un coste de inferencia reducido por token.
- Soporte de cuantización GGUF para ejecución en llama.cpp (CUDA, Vulkan, CPU).
- Integración con el agente V-Agent, que incluye servidores MCP para ficheros, comandos, búsqueda web, navegador autónomo y herramientas de escritorio.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: implícitas por la integración con V-Agent, pero no verificadas en la model card.

## Casos de uso

- Asistente local de escritorio con herramientas: el modelo puede ejecutarse en llama.cpp dentro de V-Agent y conectarse a los siete servidores MCP integrados (ficheros, comandos, búsqueda DuckDuckGo, navegador, descargas HTTP) para tareas de automatización en Windows 10/11 sin depender de la nube.
- Inferencia en GPU de consumo: con un peso de ~11,57 GiB, el modelo cabe en GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090) y permite ejecutar un MoE de 35B parámetros en local, algo inviable con cuantizaciones de mayor tamaño.
- Procesamiento de documentos con imagen y texto: al declarar `image-text-to-text`, puede emplearse para extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Automatización de tareas de desarrollo: integrado en pipelines locales mediante llama.cpp, puede generar y revisar código, ejecutar comprobaciones de sintaxis y HTML (según las capacidades de V-Agent) y gestionar ficheros en espacios de trabajo aislados.
- Búsqueda y resumen web asistido: a través de los servidores MCP de búsqueda y lectura de páginas, el modelo puede resumir resultados y responder preguntas con contexto recuperado.
- Prototipado de agentes multi-paso: la combinación de MoE eficiente en tokens y modo de pensamiento permite experimentar con cadenas de razonamiento y uso de herramientas en entornos de investigación con presupuesto de cómputo limitado.
- Evaluación de cuantizaciones: la publicación de un mapa de tensores auditado convierte este repositorio en un caso de estudio para comparar estrategias de cuantización por tensor frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11,57 GiB de pesos en la variante NanoPlus, más overhead de contexto KV y buffers de llama.cpp; se recomienda al menos 16 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para ejecución completa en GPU; A100/H100 para despliegues de mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o superiores; en GPUs de 12 GB requeriría reducir contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (escritorio Windows), y potencialmente otros motores compatibles con GGUF; no se documenta soporte específico para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B VAL-APEX NanoPlus V3 (este) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en HF | Cuantización ~11,57 GiB, mapa de tensores auditado |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MiniPlus V3 | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en HF | ~14,39 GiB, mayor precisión media |
| ThinkingCap-Qwen4-35B-A3B VAL-APEX MicroPlus V3 | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en HF | ~9,94 GiB, menor huella |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | HF | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otras familias.

## Limitaciones y advertencias

- La información sobre el modelo base (contexto, idiomas, datos de entrenamiento, benchmarks) no está disponible, lo que impide evaluar su calidad de forma rigurosa.
- El recuento de parámetros (35B totales, ~3B activos) procede del identificador del modelo y no ha sido verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización agresiva (Q4_K en proyecciones de atención y mezcla con Q8_0/Q6_K) puede degradar la calidad en tareas sensibles, especialmente en razonamiento complejo y generación de código.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- No se especifican sesgos conocidos ni limitaciones idiomáticas, pero la ausencia de datos sobre idiomas soportados es una advertencia para despliegues multilingües.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al artefacto de cuantización; deben verificarse las condiciones del modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, cuya licencia no se indica en la información disponible.
- El repositorio ocupa 118,5 GB, lo que incluye múltiples variantes y ficheros; el tamaño de descarga real depende de los ficheros seleccionados.
- La integración con V-Agent es específica de Windows 10/11 y del ecosistema del autor; no hay garantía de soporte en otros entornos.
- No se documenta soporte de tool calling ni de agentes fuera del ecosistema V-Agent.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante MiniPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante NanoPlus Abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
