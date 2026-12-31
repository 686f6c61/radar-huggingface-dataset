# gizai/Qwen3.8-Flash-Next-gizstack

## Resumen

Qwen3.8-Flash-Next-gizstack es una cuantización en FP4 del modelo Qwen3.8-Flash-Next, publicada por el usuario gizai dentro del ecosistema del motor de inferencia local Vok. Se trata de un modelo de lenguaje y visión de arquitectura MoE (mezcla de expertos) con 125.000 millones de parámetros totales y 6.000 millones activos por token, convertido a partir de la versión NVFP4 de NVIDIA del modelo original de Qwen.

El modelo resuelve el problema de ejecutar un LLM de gran escala en hardware local con memoria limitada: gracias a la cuantización FP4 de expertos enrutados y capas lineales, el repositorio ocupa 103,3 GB y puede servirse con 96 GB de VRAM en una sola GPU o con 32 GB de VRAM más 128 GB de RAM mediante tiering automático. Incluye decodificación especulativa MTP integrada, capacidad multimodal imagen-texto y endpoints compatibles con OpenAI, Anthropic y MCP.

Es relevante ahora porque demuestra que modelos MoE de más de 100.000 millones de parámetros pueden desplegarse en estaciones de trabajo con GPU de consumo de gama alta (RTX 5090) o profesional (RTX PRO 6000), manteniendo soporte multilingüe (inglés, chino, coreano, japonés) y visión, algo que hasta hace poco exigía clústeres de múltiples aceleradores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con soporte de visión; etiquetas qwen3.8, qwen4_exp |
| Parámetros totales | 125.000 millones (125 B) |
| Parámetros activos | 6.000 millones (6 B) por token |
| Longitud de contexto | Hasta 65.536 tokens en configuraciones verificadas (32.768 en tiering de 32 GB; 65.536 con RTX 5090 y 128 GB RAM) |
| Tipos de cuantización | FP4 (expertos enrutados y capas lineales), Q4_0 para n-gramas hash, 8-bit en etiquetas |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja), multilingüe |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (runtime Vok: Apache-2.0) |
| Formato de pesos | safetensors con layout Vok; ramas fp4 (main); no cargable directamente por transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos (MoE) con 125.000 millones de parámetros totales y 6.000 millones activos por token, lo que permite un coste computacional por token equivalente al de un modelo denso de ~6 B mientras mantiene la capacidad de conocimiento de un modelo de 125 B. La conversión pasa por la versión NVFP4 de NVIDIA (nvidia/Qwen3.8-Flash-Next-NVFP4) antes de llegar al formato Vok, lo que preserva la precisión original del checkpoint de NVIDIA.

La cuantización en FP4 se aplica a los expertos enrutados y a las capas lineales, y se complementa con n-gramas hash en Q4_0 (28,80 GB del repositorio). Además, incorpora un drafter MTP (multi-token prediction) de 1,51 GB para decodificación especulativa y un módulo de visión de 898 MB (visual.safetensors), que se carga bajo demanda y puede desactivarse con --no-vision. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino, coreano y japonés.
- Razonamiento y matemáticas (capacidad heredada del modelo base Qwen3.8-Flash-Next, no cuantificada en la información disponible).
- Generación de código y soporte de agentes con llamadas a herramientas.
- Soporte de tool calling y function calling a través de endpoints compatibles con OpenAI (/v1/chat/completions, /v1/responses, /v1/completions) y Anthropic (/v1/messages).
- Integración con MCP (Model Context Protocol) en /mcp para orquestación de herramientas externas.
- Modalidad visión: entrada imagen + texto (pipeline image-text-to-text), con módulo visual cargado bajo demanda.
- Decodificación especulativa mediante MTP integrado (--draft mtp) para acelerar la generación.
- Multi-step reasoning y soporte de agentes mediante endpoints compatibles con Claude Code (vok connect claude).
- Endpoints auxiliares: /monitor local y liberación de VRAM (/v1/sleep, /v1/wake en Linux CUDA; /api/models/unload en cualquier SO).

## Casos de uso

- Atención al cliente automatizada: con hasta 65.536 tokens de contexto, el modelo gestiona conversaciones multi-turno largas con historial completo y documentación de soporte inyectada, manteniendo coherencia en cuatro idiomas.
- Generación de código en producción: soporta tool calling y endpoints compatibles con OpenAI y Anthropic, lo que permite integrarlo en pipelines de CI/CD, asistentes de código (Claude Code) y automatización de revisiones.
- Análisis de documentos con imágenes: la modalidad visión permite extraer información de capturas, diagramas o facturas en flujos de automatización documental, con el módulo visual cargado bajo demanda.
- Agentes autónomos con MCP: la integración nativa con Model Context Protocol permite conectar herramientas externas (bases de datos, APIs, sistemas de archivos) para tareas multi-paso.
- Despliegue en estación de trabajo con GPU de consumo: con una RTX 5090 (32 GB) y 128 GB de RAM, el tiering automático permite servir el modelo a 32K de contexto para prototipado y evaluación local.
- Servicio de inferencia compatible con OpenAI en infraestructura propia: al exponer /v1/chat/completions, se puede sustituir una API en la nube por una instancia local sin cambiar el código cliente.
- Investigación en cuantización y decodificación especulativa: el repositorio incluye MTP y n-gramas hash, útil para estudiar el impacto de FP4 y la decodificación especulativa en modelos MoE grandes.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los únicos datos disponibles son de velocidad medidos en VokBench:

| GPU | Un chat, prosa (tokens/s) | Un chat, código (tokens/s) | Fecha |
|---|---:|---:|---|
| RTX PRO 6000 Blackwell Server Edition | 237,4 | 255,2 | 2026-12-13 |
| RTX 5090 | 94,6 | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 96 GB para residente al 100 % con MTP, o 32 GB de VRAM más 128 GB de RAM (mínimo 96 GB de RAM) con tiering automático de expertos.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para residente; RTX 5090 (32 GB) con RAM adicional para tiering.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con 128 GB de RAM del sistema; otras GPUs de consumo se listan como probadas por usuarios (RTX 5080, RTX 5060 Ti, RTX 3080 Ti, RX 9070 XT) pero sin run público de este modelo concreto.
- Opciones de despliegue: exclusivamente Vok (>= 0.4.6, Apache-2.0), con `vok serve`, `vok pull`, `vok chat`; no es cargable por transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: 237,4 tokens/s en prosa y 255,2 tokens/s en código sobre RTX PRO 6000 Blackwell; 94,6 tokens/s en prosa sobre RTX 5090.
- Configuraciones de contexto: 65.536 tokens con 32 slots y KV en Q8 (1,30M posiciones) en GPU residente; 32.768 tokens con 16 slots y KV en Q4 en tiering.
- Sistemas operativos: Linux (x86-64, ARM64), Windows x64, macOS (Apple Silicon e Intel); AMD vía ROCm en Linux e HIP SDK en Windows; Intel Arc y Windows on ARM no soportados todavía.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Motor de despliegue | Visión |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-gizstack | 125 B | 6 B | hasta 65.536 | NVIDIA Open Model License + Qwen Community 1.0 | Vok | Sí |
| Qwen/Qwen3.8-Flash-Next (base) | 125 B | 6 B | no disponible | Qwen Community License 1.0 | transformers, vLLM, SGLang | Sí |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125 B | 6 B | no disponible | NVIDIA Open Model License | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada. La diferencia principal de esta ficha respecto al base es la cuantización FP4 y el formato Vok, que reducen el peso a 103,3 GB a cambio de una compatibilidad restringida al motor Vok.

## Limitaciones y advertencias

- Formato propietario Vok: no es cargable por transformers, vLLM, SGLang ni llama.cpp; obliga a usar Vok >= 0.4.6, lo que limita la portabilidad y los pipelines existentes.
- Licencia dual restrictiva: NVIDIA Open Model License más Qwen Community License 1.0; es necesario revisar ambas para uso comercial, redistribución o productos derivados.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación, por lo que no hay evidencia cuantitativa de fiabilidad en producción.
- Idiomas: solo se declaran inglés, chino, coreano y japonés; no hay soporte declarado de español, lo que puede degradar la calidad en castellano.
- Contexto limitado en tiering: con 32 GB de VRAM el contexto máximo practicado es de 32.768 tokens, la mitad que en GPU residente.
- Rendimiento dependiente del hardware: las GPUs RTX 20, GTX y RX 6000 son más lentas según la documentación del motor; en tiering con 32 GB se desactiva la decodificación especulativa MTP (--drafts 0) y se recomienda --no-vision.
- Sin datos de entrenamiento: la model card no detalla tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- Adopción muy baja: 113 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado el funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-gizstack
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Versión NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Rama fp4: https://huggingface.co/vok-sh/Qwen3.8-Flash-Next-Vok/tree/fp4
- Repositorio Vok: https://github.com/vok-sh/vok
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- VokBench (velocidad): https://bench.vok.sh/models/qwen3.8-flash-next
- Instalación de Vok: https://vok.sh/install y https://vok.sh/packages
- Issues del motor: https://github.com/vok-sh/vok/issues
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Licencia del modelo: LICENSE en el repositorio de Hugging Face
