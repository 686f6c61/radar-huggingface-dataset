# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/Qwythos-9B-Claude-Mythos-5-1M, una variante afinada por SFT a partir de Qwen/Qwen3.5-9B. La publica el usuario ggufvault con el objetivo de ofrecer pesos listos para ejecutar en entornos locales mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPUs de centro de datos.

El modelo cuenta con 8.953.803.264 parametros en los metadatos del Hub (la model card declara 9,41B) y una arquitectura Qwen3_5ForConditionalGeneration con plantilla de chat ChatML y soporte de etiquetas think. Destaca por su ventana de contexto declarada de 1M tokens, su enfoque en razonamiento, tool calling y uso como agente, y una licencia Apache 2.0 permisiva para uso comercial.

Su relevancia actual reside en que combina un tamano de 9B, facil de alojar en GPUs de consumo, con capacidades de contexto largo y llamada a funciones, lo que lo hace atractivo para pipelines de agentes locales y prototipado sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 8.953.803.264 (metadatos Hub) / 9,41B (model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1M tokens (declarado en el nombre y tags) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); iQuants disponibles en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo base en transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3_5ForConditionalGeneration, un transformer decoder-only de la familia Qwen3.5 con 9,41B de parametros. El modelo base empero-ai/Qwythos-9B-Claude-Mythos-5-1M se ha afinado mediante SFT (segun el tag `sft`) sobre Qwen/Qwen3.5-9B, con un enfoque declarado en razonamiento, tool calling y contexto largo. La plantilla de chat es ChatML con soporte de etiquetas think y de bloques `<tool_call>` para function calling.

La cuantizacion la realiza ggufvault con llama.cpp mediante K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito mediante etiquetas think (modo thinking-ready).
- Tool calling y function calling con bloques `<tool_call>` en la plantilla.
- Uso como agente y razonamiento multi-paso (declarado en tags como `tool-use`, `reasoning`).
- Contexto largo declarado de hasta 1M tokens (segun nombre y tags).
- Soporte de codigo y matematicas (el corpus de calibracion incluye gsm8k y codigo Python).
- Capacidades multimodales: la plantilla Jinja incluye manejo de imagenes y videos (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque los tags del modelo no declaran vision como capacidad activa; conviene verificar en el modelo base.
- Modelo declarado como "uncensored" en tags; no se especifica el alcance real de ese ajuste.

## Casos de uso

- Agentes locales de automatizacion: el modelo soporta tool calling con bloques `<tool_call>` y puede orquestar llamadas a APIs o funciones locales en pipelines de agentes ejecutados con llama.cpp u Ollama.
- Asistente conversacional multi-turno en local: con plantilla ChatML y ventana declarada de 1M tokens, es adecuado para mantener historiales largos en aplicaciones de escritorio o entornos sin conexion.
- Analisis de documentos largos: la ventana de contexto extendida permite procesar informes, contratos o bases de codigo extensas en una sola pasada, siempre que el hardware lo permita.
- Generacion y revision de codigo: el SFT sobre instrucciones Python y el soporte de tool calling lo hacen util para asistentes de programacion integrados en IDEs locales (por ejemplo, con LM Studio o Jan).
- Razonamiento matematico asistido: el modo thinking y el entrenamiento sobre gsm8k permiten usarlo en tutoria o resolucion paso a paso de problemas.
- Prototipado rapido de aplicaciones LLM: al estar disponible en GGUF con cuantizaciones Q4_K_M a Q8_0, permite validar ideas en una RTX 4090 o incluso en equipos con menos VRAM antes de migrar a un modelo mayor o a una API.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local via llama.cpp/Ollama, es apto para casos donde los datos no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion (`bartowski_v6`) y los parametros de conversion, sin cifras de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parametros, sin contar KV cache):
  - Q8_0: ~10 GB
  - Q6_K: ~7,7 GB
  - Q5_K_M: ~6,7 GB
  - Q4_K_M: ~5,7 GB
  - El KV cache crece con el contexto; usar 1M tokens requiere hardware de centro de datos (A100/H100 con 80 GB o configuraciones multi-GPU).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 4080/4070 Ti (12-16 GB) para Q5_K_M o Q4_K_M; A100/H100 para contextos muy largos o despliegue concurrente.
- Cabe en GPU de consumo: si, en tarjetas con 8-24 GB segun cuantizacion y longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien declara compatibilidad con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-GGUF | 8,95B (9,41B segun card) | 1M tokens (declarado) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B | ~9B | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | 9,41B | 1M tokens (declarado) | Apache 2.0 | Hugging Face (pesos base) |
| Llama 3.1 8B Instruct | 8B | 128K tokens | Llama 3.1 Community License | Hugging Face / GGUF ampliamente disponible |

El modelo se posiciona como una alternativa GGUF de un Qwen3.5-9B afinado para razonamiento y tool calling, con contexto declarado muy superior al de Llama 3.1 8B (1M frente a 128K). No hay datos de benchmarks que permitan comparar rendimiento real frente a esos modelos.

## Limitaciones y advertencias

- Solo declara soporte de ingles (`language: en`); el rendimiento en castellano no esta verificado.
- Contexto de 1M tokens declarado en nombre y tags, pero no hay evaluacion publicada que lo confirme; ademas, alcanzarlo exige hardware de gran VRAM.
- El modelo se etiqueta como "uncensored"; su comportamiento en temas sensibles puede ser impredecible y requiere evaluacion propia antes de produccion.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks publicados, no se conoce su fiabilidad en tareas factuales.
- La model card declara 9,41B parametros mientras los metadatos del Hub indican 8.953.803.264; la discrepancia debe tenerse en cuenta al estimar VRAM.
- La plantilla Jinja incluye manejo de imagenes y videos, pero los tags no declaran vision como capacidad activa; conviene verificar antes de asumir soporte multimodal.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y el afinado provienen de terceros (Qwen y empero-ai); revisar sus condiciones originales.
- Es una cuantizacion de terceros (ggufvault); la calidad puede variar respecto al modelo base en funcion de la cuantizacion elegida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio iQuant: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
