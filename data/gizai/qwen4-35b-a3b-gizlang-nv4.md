# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una cuantización y empaquetado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario gizai. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision-lenguaje, orientado a tareas de image-text-to-text y conversación. Esta variante concreta se distribuye en formato NVFP4 (FP4 de NVIDIA) junto con un mecanismo propietario de decodificación especulativa denominado DFlash 2, empaquetado en un único paquete de 33,65 GB bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que el autor afirma haber construido todo el stack de inferencia en un lenguaje compilado propio (Gizlang, Apache-2.0), sin Python, PyTorch ni CUDA toolkit, y ofrece cifras de rendimiento muy altas en GPUs de consumo: hasta 1.921 tok/s en una RTX 5090 en single-stream y 8.569 tok/s en lote de 32, además de 1.677 tok/s en una RTX 4070 Ti SUPER de 16 GB mediante caché LFU de expertos en VRAM y RAM fijada.

Conviene señalar una discrepancia importante: el nombre del modelo indica 35B-A3B, pero el recuento real de parámetros en safetensors es de 20.212.075.520 (unos 20,2 mil millones), no 35 mil millones. El dato de parámetros activos no está disponible en la información proporcionada. Las cifras de rendimiento proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidades vision-lenguaje (tag `qwen4_moe`, `vision-language`) |
| Parametros totales | 20.212.075.520 (~20,2 B según safetensors; el nombre indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor nominal; la model card menciona pools KV de 204K–687K en RTX 5090 y 8K–94K en otras GPUs |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), con variantes `bf16Nv` en el backend AMD; tag `8-bit` |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado NVFP4 + DFlash 2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidad multimodal de entrada image-text-to-text. Esta variante de gizai no reentrena el modelo, sino que lo cuantiza a NVFP4 y lo empaqueta junto con el motor de inferencia Gizlang y el mecanismo DFlash 2 de decodificación especulativa. El paquete incorpora además caché de expertos por LFU (least frequently used) en VRAM, memoria fijada (pinned RAM) para desbordamiento y kernels específicos por arquitectura (`sm_120` en Blackwell, `sm_89` en Ada, `gfx1151` con `word_wmma` en ROCm/HIP).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card se centra en el rendimiento del motor de inferencia y no en el entrenamiento del modelo base. La innovación técnica destacable es el empaquetado único que se adapta automáticamente a distintos niveles de GPU sin conversión, manteniendo en el caso de la RTX 4070 Ti SUPER una diferencia de logits declarada de 0,000000 respecto a la referencia (bit-exact).

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, visión-lenguaje).
- Razonamiento y matemáticas (capacidades heredadas del modelo base, sin benchmarks publicados en la información disponible).
- Generación de código (no se detalla soporte específico en la model card).
- Tool calling / function calling: la model card menciona compatibilidad con MCP y APIs compatibles con OpenAI y Anthropic, lo que habilita el uso de herramientas.
- Soporte de agentes: el enfoque en alta concurrencia (hasta 32 sesiones simultáneas) y el monitor de 32 sesiones apuntan a cargas multi-agente.
- Capacidades multilingües: inglés, chino, coreano, japonés y multilingüe general.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Decodificación especulativa DFlash 2 integrada en el paquete.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a los pools KV de hasta 687K tokens en RTX 5090, y el soporte de 32 slots concurrentes permite atender a muchos usuarios en una sola GPU de consumo.
- Despliegue de agentes multi-paso en estaciones de trabajo: con tool calling vía MCP y APIs compatibles con OpenAI y Anthropic, se puede integrar en orquestadores de agentes existentes sin adaptadores adicionales.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, sirve para extraer información de capturas, formularios escaneados o gráficos combinados con instrucciones textuales.
- Inferencia de bajo coste en hardware de consumo: una RTX 4070 Ti SUPER de 16 GB alcanza 1.677 tok/s en lote de 32 según el autor, lo que hace viable servir un modelo MoE multimodal en un equipo de sobremesa.
- Generación de código en pipelines de CI/CD: la compatibilidad con APIs estándar permite conectarlo a herramientas de revisión o generación de parches, aunque el soporte específico de código no está documentado.
- Asistente local con privacidad: el paquete se ejecuta sin telemetría ni login y con binarios locales, adecuado para entornos donde los datos no pueden salir de la máquina.
- Investigación sobre decodificación especulativa: el paquete DFlash 2 y las métricas de brecha de logits permiten estudiar el equilibrio entre velocidad y fidelidad numérica en cuantización FP4.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor (temperature=0) y no han sido verificados de forma independiente.

| Hardware | Single-stream (C=1) | Alta concurrencia | Pool KV | TTFT corto |
|---|---|---|---|---|
| RTX 5090 (32 GB) | 393–1.921 tok/s | 8.569 tok/s (C=32), pico 9.303 | 204K–687K | 24–31 ms |
| RTX 4090 (24 GB) | 324–449 tok/s | no medido | 16K–48K | 41–67 ms |
| RTX 4070 Ti SUPER (16 GB) | 340,5–459 tok/s | 1.677,3 tok/s (C=32) | 73,6K–94K+ | 40–65 ms |
| AMD Radeon 8060S (40 GiB UMA) | 245,5–248,8 tok/s | 577,9 tok/s (C=8) | 32K+ | 24–46 ms |
| RTX 4060 Laptop (8 GB) | 114,5 tok/s | 60,2 tok/s (C=4) | 8K+ | 708 ms (prefill 1K) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 33,65 GB; en RTX 4090 se reportan 21,5 GiB residentes al 100 % en GPU, y en RTX 4070 Ti SUPER se mantienen 124–134 de 257 expertos en VRAM con desbordamiento a RAM fijada.
- GPU recomendadas: RTX 5090 (32 GB) para máxima concurrencia y contexto; RTX 4090 (24 GB) para residencia total; RTX 4070 Ti SUPER o RTX 5080 (16 GB) con caché LFU; RTX 4060 Laptop (8 GB) con `pack_mma` por niveles.
- Cabe en GPU de consumo: sí, desde 8 GB con degradación de rendimiento y contexto reducido.
- Opciones de despliegue: el paquete está diseñado para el motor Gizlang (`giz serve`, instalación vía `npm install -g @gizai/cli` o instalador nativo). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 24–31 ms en RTX 5090 y 708 ms para prefill de 1K en RTX 4060 Laptop; throughput según la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | ~20,2 B (nombre indica 35B) | pools KV hasta 687K | Apache-2.0 | Motor Gizlang propietario |
| Qwen4-35B-A3B (base) | 35B-A3B según nombre | no disponible | Apache-2.0 | Ecosistema estándar (vLLM, TGI, etc.) |
| Alternativas MoE multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B-A3B) y el recuento real de safetensors (~20,2 B): conviene verificar la arquitectura antes de planificar recursos.
- Las cifras de rendimiento proceden únicamente del autor y no han sido replicadas de forma independiente; trátelas como orientativas.
- El motor de inferencia (`@giz/llm`, `@giz/ai-media`) son binarios cerrados gratuitos, aunque el lenguaje Gizlang sea Apache-2.0; esto limita la auditabilidad del stack.
- El paquete solo se ejecuta con el CLI `giz`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que reduce la portabilidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: aunque la licencia es Apache-2.0 y permite uso comercial, el soporte lingüístico declarado se limita a en, zh, ko, ja y multilingüe; el rendimiento en castellano no está documentado.
- En GPUs de 8–16 GB el modelo depende de desbordamiento a RAM fijada, con impacto en latencia y concurrencia.
- La fecha de creación (2026-12-07) y el nombre Qwen4 deben tratarse con cautela; verifique la disponibilidad real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Demos de inferencia: https://gizstack.com/inference
- Arquitectura y benchmarks de Qwen4: https://gizstack.com/qwen4
- Instalador: https://gizstack.com/install
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
