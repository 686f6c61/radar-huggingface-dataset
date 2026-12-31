# gizai/Qwen3.5-9B-Gizlang-Q4

## Resumen
Qwen3.5-9B-Gizlang-Q4 es una cuantización de 4 bits del modelo multimodal Qwen3.5-9B de Alibaba (publicado como Qwen/Qwen3.5-9B), difundida por el usuario gizai en el repositorio vok-sh/Qwen3.5-9B-Vok-Q4. La cuantización emplea codebooks de 4 bits (cb4) con cabecera LM de 6 bits y un cabecera MTP nativa para decodificación especulativa, empaquetada en el formato de pesos propio de Vok, un motor de inferencia local.

El modelo es un transformer multilingüe con capacidad de visión (pipeline image-text-to-text) entrenado por Alibaba sobre Qwen3.5-9B, con 5.425.826.960 parámetros de pesos y una ventana de contexto configurable según el runtime: hasta 65 536 posiciones con 4 bits de KV en GPU de 8 GB o 131 072 con 8 bits de KV en GPU de 12–24 GB. La cuantización ocupa 7,43 GB en disco (6,51 GB de modelo más 912 MB de torre de visión cargada bajo demanda) y permite ejecutarlo en una GPU de 8 GB, algo relevante para desarrolladores que quieren un modelo multimodal de 9 B en hardware de consumo.

Su relevancia práctica reside en el tamaño reducido combinado con capacidades agénticas: expone API compatible con OpenAI, con Anthropic (/v1/messages) y con MCP, e incluye cabecera MTP que acelera la generación. En VokBench con una RTX 4090 se han medido 170 tokens/s en prosa y 219 tokens/s en código para una sola conversación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + texto), con etiqueta del repo `deltanet` y cabecera MTP nativa |
| Parámetros totales | 5.425.826.960 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 65 536 tokens con KV de 4 bits (GPU de 8 GB); hasta 131 072 con KV de 8 bits (GPU de 12–24 GB); 32 768 en ROCm/Metal |
| Tipos de cuantización | Codebook de 4 bits (`cb4`) en lineales; cabecera LM de 6 bits; KV cache opcional de 4 u 8 bits |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe (según metadatos) |
| Licencia | Apache-2.0 (pesos, toolchain y @vok/llm) |
| Formato de pesos | Safetensors en layout Vok (no cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`); rama `cb4` y `main` con pesos idénticos |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.5-9B, un transformer multimodal de Alibaba orientado a entrada de imagen y texto (pipeline image-text-to-text). La cuantización de Vok mantiene la torre de visión en `visual.safetensors`, que se carga solo cuando se solicita (el flag `--no-vision` desactiva la modalidad visual y reduce memoria). Las capas lineales se almacenan como codebook de 4 bits (`cb4`) con transformada de Hadamard, y la cabecera de salida del LM se guarda a 6 bits.

La cabecera MTP (multi-token prediction) nativa actúa como drafter para decodificación especulativa: predice tokens hacia adelante y el modelo principal los verifica, un mecanismo que acelera la generación y está habilitado por defecto (se desactiva con `--drafts 0`). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La tarjeta indica que la cuantización fue convertida desde Qwen/Qwen3.5-9B manteniendo la relación `quantized`.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de hasta 131 072 tokens según configuración.
- Razonamiento y matemáticas (heredados del modelo base; sin benchmarks específicos disponibles).
- Generación y asistencia de código.
- Capacidad de visión: interpretación de texto en imágenes, entrada image-text-to-text; la torre de visión se carga bajo demanda.
- Soporte de visión desactivable (`--no-vision`) para despliegues solo texto con menor consumo.
- Tool calling y function calling mediante endpoints compatibles con OpenAI.
- Compatibilidad nativa con Anthropic API (`/v1/messages`), configuración de Claude Code mediante `vok connect claude`.
- Servidor MCP integrado (`/mcp`) para integración con herramientas externas.
- Capacidades agénticas: `/v1/responses`, gestión de slots (`--slots`) para concurrencia y liberación de VRAM (`/v1/sleep`, `/v1/wake` en Linux CUDA; `/api/models/unload` en cualquier OS).
- Multilingüe con cobertura declarada de en, zh, ko, ja.
- Decodificación especulativa integrada mediante cabecera MTP nativa.
- Endpoints nativos `/monitor` para observabilidad local.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65 536 tokens de contexto en 8 GB de VRAM (o 131 072 con KV de 8 bits en 12–24 GB), lo que permite mantener historiales largos y documentos de referencia en la misma ventana.
- Generación de código en producción: expone `/v1/chat/completions` y `/v1/responses`, lo que facilita su integración en pipelines de CI/CD con clientes ya existentes de OpenAI sin reescribir el código de cliente.
- Agentes autónomos y flujos MCP: el servidor MCP integrado (`/mcp`) permite conectar herramientas locales y servidores MCP externos para tareas multi-paso con razonamiento y ejecución de acciones.
- Asistente de escritorio para uso personal con imagen: con la torre de visión carga imágenes (capturas, diagramas, documentos escaneados) y una GPU de 8 GB (RTX 4060 / 3060 Ti / 4070M) deja ~1,4 GB libres para el compositor del escritorio.
- Extracción de información en documentos con contexto largo: 65 536–131 072 tokens de ventana permiten procesar contratos, informes o transcripciones extensas sin trocear, con la modalidad de visión para PDFs escaneados.
- Despliegue local en entornos sin nube: instalación offline con archivos verificados por SHA-256 desde vok.sh/packages y ejecución en Linux, Windows x64 y macOS (Apple Silicon o Intel), sin llamadas externas salvo las que el propio usuario configure.
- Integración con Claude Code mediante `vok connect claude` y endpoint `/v1/messages`, alternativa local al uso de la API de Anthropic para generación de código asistida.

## Benchmarks y rendimiento

| GPU | Tarea | Tokens/s (una conversación) | Medición |
|---|---|---:|---|
| RTX 4090 | Prosa | 170 (rango 162–182 en tres rondas) | Vok 0.6.7 pre-release, 2026-12-31 |
| RTX 4090 | Código | 219 (rango 203–244 en tres rondas) | Vok 0.6.7 pre-release, 2026-12-31 |

Datos de rendimiento de VokBench correspondientes a una sola petición. El número de tokens/s se refiere al motor Vok ejecutando esta cuantización; no se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM mínima: 8 GB para la cuantización `cb4` con ~4,4 GB en lineales residentes y ~118 000–122 500 posiciones de KV en 4 bits.
- KV cache: 4 bits en GPU de 8 GB; 8 bits requiere 12–24 GB o más.
- GPU de consumo soportadas y probadas: RTX 4060, RTX 3060 Ti, RTX 4070M (8 GB) con el preset indicado `--slots 4 --context 65536 --kv 4 --rows 512`.
- GPU de 12–24 GB+ recomendadas: RTX 4090, RTX 5090, RTX PRO 6000, H100 con `--slots 16 --context 131072 --kv 8`.
- ROCm/HIP y Apple Silicon (Metal): preset con `--context 32768 --kv 4`.
- Placas reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark, M4 Pro.
- No soportadas actualmente: Intel Arc (issue abierto), Windows on ARM; Alpine Linux e Intel Mac en modo CPU.
- Opciones de despliegue: únicamente motor Vok (>= 0.4.6, Apache-2.0) mediante `vok serve`; no es cargable directamente por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.
- Latencia y throughput: 170 tokens/s en prosa y 219 tokens/s en código en RTX 4090; el resto de GPUs no tiene mediciones publicadas en la tarjeta.
- Ajustes para reducir memoria: disminuir `--slots`, `--context` o `--kv`, o añadir `--drafts 0 --no-vision`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.5-9B-Gizlang-Q4 (este) | 5,43 B (metadatos) | 65 536–131 072 | Safetensors en layout Vok, cb4 4 bits, LM head 6 bits | Apache-2.0 | Vok |
| Qwen/Qwen3.5-9B (base) | No disponible en la información | No disponible en la información | Safetensors 16 bits (no confirmado) | Apache-2.0 | transformers, vLLM, SGLang, llama.cpp |
| Alternativas de 9 B multimodal similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos equivalentes en la información proporcionada para establecer una comparativa cuantitativa; la única comparación documentada es con el modelo base Qwen/Qwen3.5-9B, del que esta cuantización deriva.

## Limitaciones y advertencias
- Solo es ejecutable con el motor Vok (>= 0.4.6); no es directamente cargable por `transformers`, `vLLM`, `SGLang` ni `llama.cpp`, lo que implica dependencia de un runtime propietario en su layout de pesos.
- Licencia Apache-2.0 (permite uso comercial con atribución y avisos), aunque la reproducibilidad de los pesos y del formato depende del proyecto Vok.
- No se han publicado benchmarks de calidad en la información disponible, por lo que se desconoce la degradación de precisión respecto al modelo base.
- La cuantización de 4 bits en lineales con codebook y Hadamard puede introducir pérdidas en tareas sensibles (razonamiento matemático fino, código complejo) que no están medidas.
- El formato Vok no es interoperable con las herramientas de cuantización estándar (GGUF, bitsandbytes, etc.), lo que dificulta comparar calidad o integrar en stacks habituales.
- Idiomas declarados: en, zh, ko, ja y multilingüe; no hay datos de calidad por idioma.
- La torre de visión añade 912,1 MB al download y debe cargarse bajo demanda; con `--no-vision` se pierde la capacidad visual.
- Riesgo de alucinación inherente a un modelo de 9 B sin datos de evaluación publicados; se recomienda medir antes de uso en producción.
- Concurrencia limitada por VRAM: el preset para 8 GB usa `--slots 4`, insuficiente para cargas de producción de alta concurrencia.
- El repo no presenta likes ni descargas altas (242 descargas, 0 likes), por lo que la validación de la comunidad es limitada.
