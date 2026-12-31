# kingjones777/PhoneLLM-Alpha-1-ROCmFP4-GGUF

## Resumen

PhoneLLM-Alpha-1-ROCmFP4-GGUF es un repositorio de cuantizaciones GGUF en formato ROCmFP4/ROCmFPX del modelo PhoneLLM Alpha 1, desarrollado por el equipo de Pipecat/Daily como un fine-tune de parámetros completos de NVIDIA Nemotron 3 Nano 30B-A3B. El modelo original está diseñado para un propósito muy concreto: como etapa LLM de un pipeline de voz conversacional (voice agent), capaz de invocar la herramienta correcta en el momento adecuado con la latencia propia de una llamada telefónica. La cuantización la firma el usuario kingjones777 y está optimizada para AMD Strix Halo (gfx1151), aunque también es compatible con Vulkan mediante el mismo binario.

Arquitectura híbrida Mamba-Transformer con mezcla de expertos (MoE): 30B parámetros totales, 3,5B activos. El repositorio ofrece una escalera de cuantización de 4, 6 y 8 bits con tamaños desde 15,83 GiB hasta 30,84 GiB, pensada para dejar espacio en un Ryzen AI Max+ 395 (128 GB) donde co-alojar ASR y TTS. Es relevante ahora porque demuestra que un MoE de 30B puede ejecutarse en hardware consumer con aceleración AMD, siempre que se use una build de llama.cpp personalizada (los tipos de tensor ROCmFP4/ROCmFPX no existen en upstream).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer MoE (basada en NVIDIA Nemotron 3 Nano 30B-A3B) |
| Parametros totales | 31.577.940.288 (~30B) |
| Parametros activos | ~3.5B |
| Longitud de contexto | 32.768 tokens (según ejemplo de ejecución) |
| Tipos de cuantizacion | ROCmFP4 4-bit (4.25–4.6 bits/peso), ROCmFPX 6/8-bit, Q8_0 (cabeza de salida) |
| Idiomas soportados | Inglés (en) |
| Licencia | BSD-2-Clause |
| Formato de pesos | GGUF (compatible con llama.cpp con soporte ROCmFP4/ROCmFPX) |

*Nota: el tamaño del repositorio es de 147,2 GB porque incluye todas las variantes.*

## Arquitectura y entrenamiento

El modelo base es un fine-tune de parámetros completos de NVIDIA Nemotron 3 Nano 30B-A3B, que emplea una arquitectura híbrida que combina capas Mamba (modelos de estado recurrente, SSM) con capas Transformer y una mezcla de expertos con 3,5B parámetros activos de 30B totales. Esta combinación reduce el coste computacional en inferencia frente a un Transformer denso de parámetros comparables, lo que lo hace adecuado para entornos con latencia estricta como agentes de voz.

Pipecat/Daily adapta el modelo para tareas de tool calling y agentes conversacionales reales, con un enfoque de inferencia "thinking disabled" (etiquetas think desactivadas vía `chat_template_kwargs`) para minimizar latencia en llamadas. El autor del repositorio aquí publicado solo añade la cuantización ROCmFP4/ROCmFPX diseñada para AMD Strix Halo (gfx1151), junto con mediciones de verificación. Las capas de enrutamiento (routers), normalización (norms) y escalas permanecen en FP32. La cabeza de salida (`output.weight`) se mantiene siempre en Q8_0 porque el `hidden_size` de 2688 no es divisible por el tamaño de superbloque de 256 de los K-quants (`2688 % 256 = 128`), lo que impide usar `q6_K` en esa capa.

## Capacidades

- Generación de texto orientada a conversación multi-turno.
- Tool calling y function calling: las llamadas se devuelven como `tool_calls` estandarizados en `/v1/chat/completions` con `--jinja`.
- Modo agente con razonamiento multi-paso; el modelo está diseñado para desactivar el modo "thinking" y responder directamente.
- Especializado en el rol de LLM dentro de pipelines de voz (Pipecat), con latencia optimizada para interacción telefónica.
- Soporte de contexto de 32.768 tokens.
- Capacidades multilingües: no; solo inglés.
- Capacidades de visión y audio: no disponibles (el modelo es text-in / text-out; requiere STT y TTS externos).

## Casos de uso

- **Atención al cliente telefónica automatizada**: el modelo actúa como la etapa LLM de un pipeline Pipecat, interpretando transcripciones de STT e invocando funciones (`tool_calls`) para consultar pedidos, reservas o bases de datos con baja latencia, gracias a los 3,5B parámetros activos y al modo thinking desactivado.
- **Integración con CRMs y sistemas de ticketing vía function calling**: el modelo traduce una petición hablada del usuario en una llamada a herramienta concreta (crear ticket, actualizar campo, agendar cita) y devuelve la respuesta verbal.
- **Agentes de voz en borde (edge) sobre Ryzen AI Max+ 395**: el archivo flagship de 15,91 GiB (`STRIX_LEAN`) está pensado para ejecutarse junto con modelos de ASR y TTS en una misma máquina con 128 GB, reduciendo costes de nube en despliegues de telefonía.
- **Prototipos de assistentes conversacionales con contexto largo**: la ventana de 32K permite arrastrar el historial de una llamada extensa y las fichas del cliente dentro del contexto sin truncar.
- **Automatización de workflows con múltiples pasos**: usando el modo agente (tiers `AGENT` con mapa de tensores ajustado) el modelo puede encadenar varias invocaciones de herramienta antes de dar una respuesta final.
- **Despliegue de LLMs MoE en GPUs AMD consumer**: el repositorio sirve como punto de referencia para cuantizaciones ROCmFP4 que reducen un 30B a 16 GiB manteniendo el comportamiento de tool calling, con ejemplos de compilación y flags de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible con puntuaciones numéricas tipo MMLU o HumanEval. La model card menciona una "probe" propia para comparar tiers, indicando que los niveles de 30 GiB (Q8) obtienen puntuaciones de herramientas no superiores a los de 4 bits (16 GiB), y recomienda por ello el flagship de 15,91 GiB.

| Observación | Dato de la model card |
|---|---|
| Score de tool calling: Q4 (15,91 GiB `STRIX_LEAN`) | igual o superior a los tiers Q8 de 30 GiB |
| Score de tool calling: Q4 (`FAST`, 15,83 GiB) | mismo score que el flagship |
| Head (`output.weight`) | siempre en q8_0 |
| Comparativas numéricas con modelos similares | no disponibles |

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre ~16 GiB (Q4 ROCmFP4) y ~31 GiB (Q8 ROCmFPX), según el archivo elegido. El flagship (`Q4_0_ROCMFP4_STRIX_LEAN`, 15,91 GiB) deja espacio en 128 GB para co-alojar ASR y TTS.
- **GPU recomendadas**: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) es el objetivo declarado; el repositorio también menciona soporte Vulkan como alternativa. Se menciona una variante oficial NVFP4 para NVIDIA Blackwell (`pipecat-ai/phonellm-alpha-1-nvfp4`).
- **¿Cabe en consumer GPU?** Sí, en hardware con ≥16 GiB dedicados o en un iGPU Strix Halo con memoria unificada. No se especifican otras GPUs consumer concretas en la model card.
- **Opciones de despliegue**: llama.cpp con llama-server, con una build personalizada que incluya `GGML_HIP=ON` y `GGML_VULKAN=ON` y `AMDGPU_TARGETS=gfx1151`. **Es imprescindible verificar que la build soporte los tipos de tensor 100-119**; la versión estándar de llama.cpp no carga estos archivos. Se usan flags como `-dev ROCm0 -fa on -ngl 999 -fit off -np 1 -c 32768 -b 4096 -t 8 --jinja`.
- **Latencia y throughput estimados**: no disponibles numéricamente en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| **PhoneLLM Alpha 1** (fine-tune Nemotron 3 Nano) | 30B totales / 3,5B activos | 32K | BSD-2-Clause | Especializado en voz y tool calling, fine-tune de Pipecat/Daily |
| **NVIDIA Nemotron 3 Nano 30B-A3B** (base) | 30B totales / 3,5B activos | No disponible en la información | No disponible en la información | Modelo base de NVIDIA antes del fine-tune |
| **pipecat-ai/phonellm-alpha-1-nvfp4** | 30B totales / 3,5B activos | No disponible | No disponible en la información | Variante oficial NVFP4 para NVIDIA Blackwell |
| Otros MoE de 30B de propósito general | No disponible en la información | — | — | No comparables de forma directa por la especialización en voz |

## Limitaciones y advertencias

- **Compatibilidad:** requiere una build de llama.cpp con soporte ROCmFP4/ROCmFPX (tipos de tensor 100-119); upstream actualmente llega hasta 43. Sin esa build los archivos no cargan.
- **Riesgo de alucinación:** inherente a un modelo de 3,5B parámetros activos; su uso está pensado para tool calling supervisado, no para respuestas abiertas de alta precisión.
- **Idioma:** solo inglés; no se ha entrenado para otros idiomas.
- **Licencia BSD-2-Clause:** restrictiva y con obligación de atribución; se recomienda revisar la licencia heredada del fine-tune original de Pipecat antes de uso comercial en producción.
- **No incluye componentes de voz:** el modelo es text-in/text-out; necesitas STT y TTS propios en el pipeline.
- **Contexto limitado a 32.768 tokens** en el ejemplo de ejecución; no hay datos sobre extensiones más allá de ese valor.
- **Validación de cuantizaciones:** la model card señala que las pruebas de "probe" mejores fueron las de 4 bits; los tiers de 8 bits no ofrecen mejor rendimiento en tool calling y consumen el doble de recursos.
- **Requisitos de memoria:** las variantes Q8 requieren ~30 GiB, lo que puede impedir co-alojar ASR y TTS en placas con 64 GB o menos.
- **Autoría:** el propio repo indica explícitamente que no es trabajo del autor de la cuantización: el modelo original es de Pipecat/Daily. Para uso en producción conviene referenciar el repo oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-GGUF
- Variante LEAN independiente: https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN-GGUF
- Modelo original (Pipecat/Daily): https://huggingface.co/pipecat-ai/phonellm-alpha-1
- Variante NVFP4 para NVIDIA Blackwell: https://huggingface.co/pipecat-ai/phonellm-alpha-1-nvfp4
- Modelo base (NVIDIA Nemotron 3 Nano 30B-A3B): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Pipecat: https://www.pipecat.ai/
- Daily: https://www.daily.co/
