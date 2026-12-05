# mazuj2/Qwen3.8-27b-merged-qwopus-thinkingcap-swift1.5

## Resumen

Qwen3.8-27b-merged-qwopus-thinkingcap-swift1.5 es un modelo de lenguaje de 27.781 millones de parámetros creado por el usuario mazuj2 mediante la fusión de tres fine-tunes sobre la base Qwen/Qwen3.8-27B. El objetivo declarado del proyecto es combinar las fortalezas complementarias de tres modelos especializados en código y razonamiento —Qwopus3.8-27B-Coder-Flash, Swift-1.5-Qwen3.8-27b y ThinkingCap-Qwen3.8-27B— en un único checkpoint que mantenga la cabeza nativa de decodificación especulativa Multi-Token Prediction (MTP).

La fusión se realizó con mergekit usando el método DARE-TIES, con pesos de 0,60, 0,25 y 0,15 respectivamente, y densidades de 0,75, 0,45 y 0,35. Tras la fusión se inyectó la plantilla ChatML con etiquetas think en el tokenizer y se trasplantaron los 15 tensores `mtp.*` / `blk.64.nextn.*` desde el modelo base, de modo que el checkpoint conserva la decodificación especulativa nativa sin necesidad de un modelo borrador separado.

El modelo está pensado para generación de código de un solo paso en aplicaciones complejas (videojuegos, utilidades multi-herramienta, interfaces HTML/CSS/JS), razonamiento estructurado y despliegue local en llama.cpp. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, aunque la model card no documenta capacidades de visión específicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza MTP de decodificación especulativa (familia Qwen3.8) |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (IQ3_S a BF16 según el repo RiderJones); Q8_0 imatrix mencionado en la model card |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF en repo derivado |
| Pipeline declarado | image-text-to-text |
| Tamaño del repo | 55,6 GB |
| Método de fusión | DARE-TIES sobre Qwen/Qwen3.8-27B |
| Descargas / likes | 316 / 2 |

## Arquitectura y entrenamiento

El modelo es una fusión DARE-TIES de tres fine-tunes sobre Qwen/Qwen3.8-27B, que actúa como ancla neutra. DARE-TIES combina la poda aleatoria de deltas (DARE) con la selección de signos de TIES para reducir interferencias entre tareas al fusionar pesos. Los tres modelos aportados son:

- **Jackrong/Qwopus3.8-27B-Coder-Flash** (densidad 0,75, peso 0,60): modelo de código destilado, orientado a planificación arquitectónica, casos límite y estética front-end. Aporta la estructura de razonamiento paso a paso y las matemáticas espaciales/físicas 2D.
- **ukisai/Swift-1.5-Qwen3.8-27b** (densidad 0,45, peso 0,25): variante destilada con RL para eliminar bucles de autocorrección y fallos tempranos de lógica. Actúa como estabilizador de ejecución.
- **bottlecapai/ThinkingCap-Qwen3.8-27B** (densidad 0,35, peso 0,15): fine-tune para podar la verbosidad excesiva del chain-of-thought. Se mantiene a bajo peso para no truncar la planificación compleja.

Tras la fusión se aplicaron dos pasos: inyección de la plantilla ChatML + etiquetas think en `tokenizer_config.json`, y trasplante de los 15 tensores MTP desde el modelo base a `model-mtp-head.safetensors`, registrados en `model.safetensors.index.json`. La fusión usa `normalize: true` e `int8_mask: true` en bfloat16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del RLHF de los modelos componentes.

## Capacidades

- Generación de código de un solo paso para aplicaciones complejas: videojuegos (Choplifter, Space Invaders), utilidades multi-herramienta y dashboards HTML/CSS/JS.
- Razonamiento estructurado con etiquetas think, con un uso de 20–30 % más de tokens de razonamiento que fine-tunes podados, destinado a planificación arquitectónica.
- Física y matemáticas espaciales 2D (inercia, colisiones, parallax, máquinas de estado).
- Generación de interfaces front-end con proporciones y estética limpias sin prompting adicional.
- Decodificación especulativa nativa mediante cabeza MTP, sin modelo borrador externo.
- Soporte de plantilla ChatML para conversación multi-turno.
- Capacidades de visión: el pipeline declarado es image-text-to-text, pero la model card no documenta funciones de imagen; considérese no verificado.
- Tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades multilingües: limitadas a inglés según el campo `language`.

## Casos de uso

- **Generación de videojuegos 2D en un solo paso**: el modelo está optimizado para completar builds de un solo archivo con física, colisiones y máquinas de estado (Choplifter, Space Invaders), lo que lo hace adecuado para prototipado rápido de juegos en HTML5/JS.
- **Prototipado de dashboards y UI**: genera interfaces responsivas en HTML/CSS/JS con estética cuidada sin necesidad de instrucciones de estilo, útil para wireframes funcionales en equipos de producto.
- **Utilidades multi-herramienta**: creación de scripts que combinan varias operaciones (parseo, transformación, exportación) en una sola pasada, gracias a su planificación arquitectónica previa.
- **Asistente de código en IDE local**: con decodificación MTP y cuantizaciones GGUF (IQ3_S a BF16), puede desplegarse en llama.cpp en estaciones de trabajo para autocompletado y generación de funciones con 40–60 t/s en código.
- **Generación de texto general**: con 25–40 t/s en llama.cpp, sirve para tareas conversacionales y redacción técnica en inglés donde se prioriza velocidad y despliegue local.
- **Razonamiento paso a paso auditable**: el uso de etiquetas think con planificación top-down permite revisar la traza de razonamiento antes de aceptar la salida, útil en revisión de código y depuración.
- **Despliegue en pipelines de CI/CD**: al conservar la cabeza MTP y estar disponible en GGUF, puede integrarse en flujos de generación de código con latencia controlada y sin dependencias de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta métricas de inferencia y perplejidad:

| Métrica | Valor |
|---|---|
| Throughput en HTML/código (llama.cpp, Q8_0 imatrix) | 40–60 t/s con MTP nativo |
| Throughput en texto general | 25–40 t/s |
| Perplejidad (calibración BF16) | 3,4195 ± 0,02407 |

## Requisitos de hardware

- **VRAM en BF16**: aproximadamente 55,6 GB de pesos, por lo que requiere al menos 60–64 GB de VRAM (A100 80 GB, H100 80 GB, 2× RTX 4090 en paralelo).
- **VRAM en Q8_0**: en torno a 28–30 GB; cabe en una RTX 5090 (32 GB) o A100 40 GB.
- **VRAM en IQ3_S**: aproximadamente 12–14 GB; viable en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB).
- **Consumer GPU**: sí, con cuantizaciones GGUF de IQ3_S a Q6_K en GPUs de 16–24 GB; BF16 no cabe en consumer.
- **Opciones de despliegue**: llama.cpp (soporte MTP nativo), Ollama, vLLM y TGI para el checkpoint safetensors; transformers con `device_map="auto"`.
- **Latencia y throughput**: 40–60 t/s en generación de código y 25–40 t/s en texto general en llama.cpp con Q8_0 imatrix, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27b-merged-qwopus-thinkingcap-swift1.5 | 27,8 B | no disponible | Apache 2.0 | HF (316 descargas), GGUF en RiderJones | Fusión DARE-TIES con MTP preservado |
| Qwen/Qwen3.8-27B (base) | 27 B aprox. | no disponible | Apache 2.0 | HF oficial | Base; la model card indica fallos en builds complejos y bucles think |
| Jackrong/Qwopus3.8-27B-Coder-Flash | 27 B aprox. | no disponible | no disponible | HF | Componente principal del merge; código y UI |
| ukisai/Swift-1.5-Qwen3.8-27b | 27 B aprox. | no disponible | no disponible | HF | Componente; estabilización RL |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27 B aprox. | no disponible | no disponible | HF | Componente; poda de chain-of-thought |

## Limitaciones y advertencias

- Modelo de la comunidad (usuario mazuj2), sin validación independiente de benchmarks; el rendimiento declarado procede de la propia model card.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Longitud de contexto no documentada; no se debe asumir la ventana nativa de Qwen3.8 sin comprobación empírica.
- Riesgo de alucinación inherente a modelos de 27 B y a la fusión de pesos; la combinación DARE-TIES puede producir comportamientos impredecibles en dominios no cubiertos por los componentes.
- La cabeza MTP debe cargarse correctamente desde `model-mtp-head.safetensors`; si el runtime no la registra, se pierde la ventaja de velocidad y puede fallar la carga.
- Capacidades de visión no verificadas pese al pipeline image-text-to-text declarado.
- Tool calling y uso como agente no documentados; requieren validación antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero los modelos componentes pueden tener condiciones adicionales no detalladas; conviene revisar cada uno.
- El repo pesa 55,6 GB y las descargas son bajas (316), por lo que el soporte comunitario y la reproducibilidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mazuj2/Qwen3.8-27b-merged-qwopus-thinkingcap-swift1.5
- GGUF (RiderJones): https://huggingface.co/RiderJones/Qwen3.8-27b-merged-Qwopus-Thinkingcap-Swift1.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Componente Qwopus: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- Componente Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Componente ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- mergekit: https://github.com/arcee-ai/mergekit
