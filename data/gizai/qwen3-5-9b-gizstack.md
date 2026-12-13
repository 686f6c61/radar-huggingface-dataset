# gizai/Qwen3.5-9B-gizstack

## Resumen

Qwen3.5-9B-gizstack es un paquete de pesos preconvertidos del modelo Qwen/Qwen3.5-9B, publicado por el usuario gizai bajo licencia Apache-2.0. No se trata de un checkpoint estándar en safetensors, GGUF ni NVFP4/FP8: es un formato propietario denominado gizstack, diseñado para ejecutarse exclusivamente sobre el motor de inferencia `@giz/llm` de la plataforma GizStack. El paquete empaqueta el modelo base Qwen3.5-9B (arquitectura híbrida con 24 capas Gated DeltaNet de atención lineal, 8 capas de atención completa, cabeza MTP de predicción multi-token y torre de visión nativa) en 7,43 GB, con lineales en 4 bits por codebook, LM head en 6 bits y decodificación especulativa MTP integrada.

El objetivo declarado es reducir el checkpoint BF16 original de ~19 GB en un factor de 2,6× para que los pesos y una caché KV de más de 120.000 posiciones en 4 bits quepan en una única GPU de consumo de 8 GB, como una RTX 4060 Laptop. El modelo conserva la pipeline image-text-to-text del base, por lo que mantiene capacidades de visión, y expone APIs compatibles con OpenAI y Anthropic, además de soporte MCP.

Es relevante porque ejemplifica una tendencia de empaquetado y cuantización agresiva orientada a hardware de gama baja, aunque con una contrapartida importante: el formato no es cargable por vLLM, Transformers ni llama.cpp, y el motor de inferencia que lo ejecuta es un binario cerrado distribuido gratuitamente bajo una licencia propia (GizStack Inference Free License). El número de parámetros reportado en safetensors es de 5.425.826.960, inferior a los 9B que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Gated DeltaNet (atención lineal) + 8 capas de atención completa + cabeza MTP + torre de visión; clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 5.425.826.960 (según safetensors); el nombre comercial indica 9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 131.072 posiciones configurable; ~118K–122,5K posiciones de caché KV en 4 bits dentro de 8 GB de VRAM |
| Tipos de cuantizacion | Lineales en 4 bits por codebook, LM head en 6 bits, caché KV en 2, 4 u 8 bits (`--kv 2/4/8`); formato propietario gizstack |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (pesos); el motor de inferencia `@giz/llm` es binario cerrado bajo GizStack Inference Free License |
| Formato de pesos | gizstack (ramas `cb4`/`main`); no compatible con safetensors estándar, GGUF, NVFP4 ni FP8 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina 24 capas Gated DeltaNet de atención lineal con 8 capas de atención completa, sumando 32 capas más una capa MTP de predicción multi-token. Incorpora además una torre de visión nativa que habilita la pipeline image-text-to-text. La cabeza MTP actúa como mecanismo de decodificación especulativa integrado, con una tasa de aceptación reportada del 56 % en el hardware de referencia. El paquete gizstack almacena los tensores del modelo en `model.safetensors` (6.510.158.272 bytes) más `visual.safetensors` (912.053.704 bytes), con lineales cuantizados en 4 bits mediante codebook y LM head en 6 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. El autor tampoco detalla el proceso de cuantización más allá de la mención a codebook y a transformadas de Hadamard (etiqueta `hadamard`) para el empaquetado. La innovación destacable es el propio formato gizstack y su motor: compilación nativa sin Python, PyTorch ni CUDA toolkit, kernel IR propio (GizHW), decodificación especulativa MTP y gestión de caché KV en 2/4/8 bits.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.5-9B.
- Comprensión de imágenes mediante torre de visión nativa (pipeline image-text-to-text).
- Entrada de vídeo a través de las APIs compatibles con OpenAI y Anthropic (añadido en v0.2.2).
- Tool calling y function calling, con reporte de capacidades vía `/v1/models` (`vision`, `video`, `tool_calling`, `reasoning`).
- Soporte de agentes y razonamiento multi-paso a través del protocolo MCP.
- Modo de razonamiento (thinking) con etiquetas think, preservado por la opción `--script-guard`.
- Capacidades multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Decodificación especulativa MTP integrada para acelerar la generación.
- APIs compatibles con OpenAI y Anthropic, lo que facilita la integración con clientes existentes.

## Casos de uso

- Asistente conversacional local en GPU de 8 GB: el modelo permite mantener conversaciones multi-turno con contexto de hasta ~118K posiciones en una RTX 4060 Laptop, gracias a la caché KV en 4 bits y a los pesos de 7,43 GB.
- Análisis de documentos e imágenes en el puesto de trabajo: la torre de visión nativa y la ventana de contexto larga permiten procesar capturas, diagramas o páginas escaneadas junto con texto en un único flujo image-text-to-text.
- Automatización de agentes con MCP: la compatibilidad con el protocolo MCP y el tool calling permiten conectar el modelo a servidores de herramientas y orquestar tareas multi-paso en local.
- Integración en pipelines existentes compatibles con OpenAI o Anthropic: al exponer endpoints equivalentes, se puede sustituir un proveedor en la nube por este modelo local sin reescribir los clientes.
- Procesamiento de vídeo para resumen o descripción: la entrada de vídeo añadida en la versión v0.2.2 permite generar descripciones o extraer información de clips cortos.
- Desarrollo y pruebas offline: el motor funciona sin login, sin telemetría y con descargas verificadas por SHA-256, lo que facilita entornos aislados o con requisitos de privacidad estrictos.
- Despliegue en hardware AMD o Apple Silicon: las builds para ROCm/HIP (Strix Halo) y Metal permiten ejecutar el modelo en equipos sin GPU NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta métricas de rendimiento de inferencia en su hardware de referencia:

| Hardware | Configuración | Decodificación mono-stream | Multi-stream / prefill | Capacidad KV en VRAM |
|---|---|---|---|---|
| RTX 4060 Laptop (8 GB, sm_89) | `--slots 4 --context 65536 --kv 4` | ~193 tok/s (MTP, 56 % aceptación) frente a 51 tok/s sin draft | 359 tok/s (c2); 1.532 tok/s (prefill 1K) | 118K–122,5K posiciones con 1,47 GB libres |
| AMD Radeon 8060S (Strix Halo, gfx1151) | `--slots 4 --context 32768 --kv 4` | ~48 tok/s (greedy) | 886–895 tok/s (prefill 1K) | Contexto UMA completo |

## Requisitos de hardware

- VRAM estimada: 8 GB suficientes para pesos (6,51 GB) más caché KV de ~118K–122,5K posiciones en 4 bits, con 1,47 GB libres.
- GPU recomendadas: RTX 4060 Laptop, RTX 3060 Ti, RTX 4070 Laptop para el perfil de 8 GB; GPUs de 12–24 GB para mayor concurrencia (`--slots 16`) y caché KV en 8 bits.
- Cabe en GPU de consumo: sí, en el perfil de 8 GB con cuantización 4 bits y caché KV en 4 bits.
- Opciones de despliegue: exclusivamente el motor `@giz/llm` mediante el CLI `giz` (instalable vía `npm install -g @gizai/cli` o binario directo en Linux, macOS y Windows). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: ~193 tok/s en decodificación mono-stream con MTP en RTX 4060 Laptop; 1.532 tok/s de prefill a 1K en la misma GPU; ~48 tok/s en Radeon 8060S.
- Soporte de aceleración: CUDA (sm_89 y Ada), ROCm/HIP (gfx1151, Strix Halo) y Metal (Apple Silicon).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3.5-9B-gizstack | 5,43B (safetensors); nombre 9B | Hasta 131.072 | gizstack (4 bits codebook) | Apache-2.0 (pesos); motor cerrado | Solo `@giz/llm` |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible en la información | safetensors BF16 (~19 GB) | Apache-2.0 | vLLM, Transformers, TGI, etc. |
| gizai/Qwen4-35B-A3B-gizstack | no disponible | no disponible | gizstack | Apache-2.0 (pesos); motor cerrado | Solo `@giz/llm` |

La comparación con alternativas de la misma categoría (modelos de ~9B con visión y contexto largo) no está disponible en la información proporcionada. El propio autor referencia `gizai/Qwen4-35B-A3B-gizstack` como opción MoE de mayor tamaño dentro del mismo ecosistema.

## Limitaciones y advertencias

- El formato gizstack no es un checkpoint estándar: vLLM, Transformers y llama.cpp no pueden cargarlo, lo que limita la portabilidad y ata el modelo al motor de GizStack.
- El motor de inferencia `@giz/llm` es un binario cerrado distribuido bajo la GizStack Inference Free License, no bajo Apache-2.0; solo el compilador, runtime, kernel IR y CLI son de código abierto.
- El recuento real de parámetros en safetensors (5,43B) difiere del nombre comercial (9B); conviene verificar la equivalencia con el modelo base antes de asumir capacidades.
- No hay datos publicados de benchmarks de calidad, sesgos, tasas de alucinación ni evaluación multilingüe.
- La cobertura de idiomas se limita a en, zh, ko, ja y multilingual; el castellano no figura explícitamente entre los idiomas soportados.
- La licencia Apache-2.0 de los pesos no cubre el uso del motor cerrado, cuyos términos deben revisarse por separado para uso comercial.
- El rendimiento reportado depende del hardware y de la tasa de aceptación MTP, que varía según el dominio del prompt; las cifras de 193 tok/s corresponden a un caso concreto en RTX 4060 Laptop.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.5-9B-gizstack
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación del formato gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del motor: https://gizstack.com/license#gizstack-inference
- Repositorio gizlang: https://github.com/gizai/gizlang
- Changelog: https://gizstack.com/changelog
- GizBench: https://bench.gizstack.com
- Modelo MoE relacionado: https://huggingface.co/gizai/Qwen4-35B-A3B-gizstack
- Plataforma giz.ai: https://giz.ai
