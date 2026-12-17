# IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF es una cuantizacion GGUF de la familia VAL-APEX realizada por IsValorum sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B. Se trata de un modelo MoE (mixture of experts) con 35B parametros totales y aproximadamente 3B activos, derivado de la arquitectura Qwen4, orientado a razonamiento eficiente en tokens y con soporte de entrada imagen-texto segun el pipeline declarado.

Esta variante MiniPlus ocupa 14,39 GiB y emplea una cuantizacion quirurgica por tensor con precisiones mixtas (Q8_0, Q6_K, Q5_K, Q4_K y BF16 en capas recurrentes), disenada para maximizar la calidad por byte en GPUs de consumo. El repo incluye tambien variantes NanoPlus (11,57 GiB) y MicroPlus (9,94 GiB), asi como versiones abliteradas.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con solo ~3B activos en hardware local mediante llama.cpp, con un footprint que cabe en GPUs de 16-24 GB, manteniendo el modo de razonamiento (etiquetas think) del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4 (transformer con capas recurrentes/SSM parciales, segun el mapa de tensores) |
| Parametros totales | 35B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | ~3B (segun denominacion A3B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precision mixta: Q8_0, Q6_K, Q5_K, Q4_K, BF16; tags IQ3_S e IQ3_XXS en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B es un MoE de 35B parametros con ~3B activos. El mapa de tensores auditado del GGUF revela una arquitectura hibrida: capas de atencion con proyecciones separadas (attn_q, attn_k, attn_v, attn_output) combinadas con tensores recurrentes/SSM (ple_conv1d, ple_key) y proyecciones attn_qkv_gate, lo que sugiere un diseno que mezcla atencion clasica con rutas recurrentes o de estado lineal. El modelo esta etiquetado como "token-efficient" y "efficient-thinking", lo que indica un entrenamiento orientado a reducir el coste de tokens en modo razonamiento.

La cuantizacion realizada por IsValorum es quirurgica: los tensores globales (output.weight, token_embd.weight) se mantienen en Q6_K; las proyecciones de atencion de ciertas capas en Q8_0; attn_q en Q5_K; attn_qkv_gate en Q4_K; y los parametros recurrentes de la capa 1 en BF16. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (etiquetas think), con enfasis en eficiencia de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Capacidad de codigo y matematicas inferida de la familia Qwen4, aunque no confirmada en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible.
- Ejecucion local via llama.cpp (CUDA, Vulkan, CPU) e integracion con V-Agent.

## Casos de uso

- Razonamiento local en GPU de consumo: con 14,39 GiB en MiniPlus, el modelo cabe en GPUs de 16 GB (RTX 4080/4090) y permite ejecutar un MoE de 35B con ~3B activos, adecuado para tareas de razonamiento en estaciones de trabajo sin servidor.
- Agentes de escritorio con V-Agent: el autor distribuye V-Agent, un agente Windows open source con siete servidores MCP (ficheros, comandos, busqueda web, navegador, herramientas de escritorio, descargas HTTP y Hugging Face) que carga este GGUF directamente via llama.cpp.
- Asistente de codigo offline: el formato GGUF y la licencia Apache 2.0 permiten integrarlo en flujos de desarrollo local sin dependencia de API, usando el modo thinking para tareas de depuracion.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text habilita tareas de extraccion de informacion de capturas o paginas escaneadas en entornos sin conexion.
- Despliegue en edge con cuantizaciones NanoPlus/MicroPlus: las variantes de 11,57 GiB y 9,94 GiB permiten ejecutar el modelo en GPUs de 12 GB o incluso 8-10 GB con menor calidad.
- Evaluacion comparativa de cuantizaciones: el mapa de tensores auditado y las variantes por tier facilitan estudios de trade-off calidad/memoria en pipelines de investigacion.
- Razonamiento con presupuesto de tokens ajustado: las etiquetas "token-efficient" y "efficient-thinking" lo hacen candidato para entornos con limite de contexto o coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,39 GiB para MiniPlus (V3); 11,57 GiB para NanoPlus; 9,94 GiB para MicroPlus. El repo completo ocupa 124,5 GB por incluir todas las variantes.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para MiniPlus con contexto moderado; GPUs de 12 GB para NanoPlus; GPUs de 10 GB para MicroPlus.
- Cabe en GPU de consumo: si, en RTX 4080/4090 para MiniPlus y en gamas inferiores para NanoPlus/MicroPlus.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (Windows 10/11), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput esperado es superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B MiniPlus (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion quirurgica, 14,39 GiB |
| ThinkingCap-Qwen4-35B-A3B NanoPlus | 35B / ~3B activos | no disponible | Apache 2.0 | GGUF | 11,57 GiB, menor precision |
| ThinkingCap-Qwen4-35B-A3B MicroPlus | 35B / ~3B activos | no disponible | Apache 2.0 | GGUF | 9,94 GiB, menor precision |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B / ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |

No se dispone de datos de benchmarks ni de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (35B totales, ~3B activos) no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion a Q4_K/Q5_K en proyecciones de atencion y Q6_K en tensores globales introduce perdida de calidad frente al modelo base en BF16, especialmente en tareas sensibles a precision.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en contextos largos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modo thinking puede aumentar la longitud de respuesta y el coste.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben verificarse contra la licencia del modelo original de bottlecapai.
- El repo incluye variantes "abliterated" que eliminan mecanismos de rechazo; no deben confundirse con esta version base.
- El pipeline declarado es image-text-to-text, pero no se detalla la arquitectura de vision ni su calidad.
- No se han publicado benchmarks; cualquier afirmacion de rendimiento debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante NanoPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MiniPlus abliterated: https://huggingface.co/IsValorum/ThinkingCap-Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- V-Agent (agente Windows open source): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor: https://ko-fi.com/isvalorum
