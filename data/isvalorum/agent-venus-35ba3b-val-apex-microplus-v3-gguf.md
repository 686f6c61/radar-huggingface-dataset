# IsValorum/Agent-Venus-35BA3B-VAL-APEX-MicroPlus-V3-GGUF

## Resumen

Agent-Venus-35BA3B-VAL-APEX-MicroPlus-V3-GGUF es una cuantizacion GGUF del modelo base inclusionAI/Agent-Venus-35BA3B, realizada por el autor independiente IsValorum dentro de su serie APEX. El modelo base es un modelo MoE (mezcla de expertos) multimodal de tipo image-text-to-text, orientado a tareas de agente, y esta publicado bajo licencia Apache 2.0. La cuantizacion MicroPlus ocupa 9,94 GiB en disco, lo que la situa en el tramo bajo de la familia VAL-APEX y permite ejecutarla en GPU de consumo.

La relevancia de esta ficha radica en que ofrece una version cuantizada con mapa de tensiones auditado (precision por tensor documentada) para un modelo de agentes con capacidades de vision, disenada para ejecutarse en local con llama.cpp. El repositorio completo pesa 61,7 GB porque incluye varias variantes de cuantizacion de la misma familia. No hay datos publicados de benchmarks ni de composicion del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes SSM/recurrentes (segun los tensores auditados: `ssm_a`, `ssm_beta_alpha`, `ple_conv1d`) |
| Parametros totales | 35B (indicado en el nombre del modelo: 35BA3B) |
| Parametros activos | 3B (indicado en el nombre del modelo: 35BA3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precisiones: Q4_K, Q5_K, Q6_K, Q8_0, BF16 y F32 por tensor (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 35B parametros totales con 3B activos, lo que implica un coste de inferencia por token cercano al de un modelo denso de 3B. El mapa de tensiones auditado del GGUF revela componentes de estado recurrente (`ssm_a`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`) junto con proyecciones de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`, `attn_qkv_gate`), lo que apunta a una arquitectura hibrida que combina atencion con capas de tipo SSM o lineal. Los tensores recurrentes se mantienen en BF16 y F32 para preservar la estabilidad numerica, mientras que las proyecciones de atencion se cuantizan a Q8_0 y Q5_K en capas seleccionadas y a Q4_K en el resto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion emplea una estrategia de imatrix con asignacion diferenciada de precision por grupo de tensores (embeddings en Q4_K, `output.weight` en Q6_K, atencion en Q8_0/Q5_K, vias recurrentes en BF16/F32), documentada en el archivo `tensor-map.tsv` del repositorio.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes junto con texto de entrada.
- Capacidades de agente: el modelo base esta orientado a flujos de agente y razonamiento multi-paso.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el nombre y la orientacion a agentes lo sugieren.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Agente local de escritorio: el modelo puede ejecutarse dentro de V-Agent (aplicacion Windows del mismo autor) con llama.cpp como motor local, gestionando tareas de ficheros, comandos y busqueda web mediante servidores MCP. Su tamano de 9,94 GiB en MicroPlus lo hace viable en equipos de consumo.
- Analisis de documentos e imagenes en local: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales sin enviar datos a la nube.
- Automatizacion de flujos de trabajo con herramientas: integrado via llama.cpp en pipelines que requieran function calling para invocar APIs o ejecutar comandos, aprovechando el bajo coste de inferencia de un MoE 35B/3B activos.
- Prototipado de agentes con privacidad: para desarrolladores que necesitan un agente multimodal sin telemetria ni conexion externa, el formato GGUF permite despliegue offline con verificacion SHA-256 de los pesos.
- Evaluacion comparativa de cuantizaciones: el mapa de tensiones auditado permite a investigadores medir el impacto de la precision por tensor en tareas de agente, comparando MicroPlus (9,94 GiB) con MiniPlus (14,39 GiB) o PicoPlus (8,75 GiB).
- Asistente de codigo con contexto visual: para revisar fragmentos de codigo en capturas o diagramas de arquitectura y generar explicaciones o parches, ejecutandose en una GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-11 GiB para la variante MicroPlus (9,94 GiB de pesos mas overhead de contexto KV).
- GPU recomendadas: RTX 4070 Ti / 4080 / 4090 (16-24 GB) para ejecucion comoda; A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090). En 8 GB no cabe la variante MicroPlus; habria que usar PicoPlus (8,75 GiB) con offload parcial.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicacion Windows del autor), y potencialmente otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B MicroPlus (este) | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | 9,94 GiB, multimodal, MoE hibrido |
| Agent-Venus-35BA3B MiniPlus | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | 14,39 GiB, mayor precision |
| Agent-Venus-35BA3B PicoPlus | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | 8,75 GiB, menor huella |
| Modelo base inclusionAI/Agent-Venus-35BA3B | 35B / 3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Pesos sin cuantizar |

No se dispone de comparativas con modelos de otras familias (por ejemplo, Qwen o Llama) porque no hay datos de benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real de esta cuantizacion frente al modelo base no esta documentado.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluaciones de fidelidad en la informacion disponible.
- La cuantizacion agresiva (Q4_K en embeddings y atencion parcial) puede degradar tareas sensibles a precision numerica, especialmente en razonamiento multi-paso.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano u otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas sin verificar el limite real.
- Repositorio de 61,7 GB: descargar solo los ficheros de la variante deseada, no el repo completo.
- Autor independiente con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por separado (inclusionAI/Agent-Venus-35BA3B).

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Agent-Venus-35BA3B-VAL-APEX-MicroPlus-V3-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Mapa de tensiones: ./tensor-map.tsv (dentro del repositorio)
- Apoyo al autor: https://ko-fi.com/isvalorum
