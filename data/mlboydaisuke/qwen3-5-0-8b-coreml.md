# mlboydaisuke/qwen3.5-0.8B-CoreML

## Resumen

`mlboydaisuke/qwen3.5-0.8B-CoreML` es una conversión a Core ML del modelo `Qwen/Qwen3.5-0.8B` de Alibaba, empaquetada para ejecución en Apple Silicon (ANE, GPU y CPU) en dispositivos iOS 18+ y macOS 15+. El modelo base es un híbrido SSM + atención con 24 capas intercaladas (18 de atención lineal basada en Gated DeltaNet y 6 de atención completa), 1024 dimensiones ocultas y un vocabulario de 248 320 tokens. El objetivo de esta conversión es ofrecer inferencia totalmente local en iPhone y Mac sin dependencias de servidor, con un peso por defecto de 754 MB en INT8 paletizado.

La relevancia de esta ficha radica en que expone mediciones reales de rendimiento en iPhone 17 Pro (A18): 170,5 tok/s de prefill con CPU+ANE y 22,1 tok/s de decode, con un heap de Metal de 0 GB en esa configuración. El repositorio no incluye tokenizer ni `model_config.json`; ambos deben obtenerse del modelo base. La licencia es Apache 2.0, heredada del modelo original.

El modelo está pensado para desarrolladores que integran LLMs en apps nativas de Apple mediante el paquete Swift `CoreML-LLM`, y para quienes necesitan una ventana de contexto corta (máximo 128 tokens) con estado recurrente gestionado manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + atención (Gated DeltaNet), 24 capas intercaladas [L L L F] x 6 |
| Parametros totales | 0,8B (según nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq=128 en la conversión) |
| Tipos de cuantizacion | INT8 palettized (decode por defecto), FP16 (decode y prefill) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (pesos embebidos, sin sidecars `.bin`) |
| Libreria | coreml |
| Tamano del repo | 8,6 GB |
| Hidden size | 1024 |
| Vocabulario | 248 320 tokens |
| Cabezas KV (atención completa) | 2 |
| Head dim (atención completa) | 256 |
| Rotary partial | 0,25 (rotary_dim=64) |
| RoPE theta | 1e7 |
| Plataformas | iOS 18+ / macOS 15+ |

## Arquitectura y entrenamiento

La arquitectura es híbrida y combina dos tipos de capa intercalados en patrón `[L L L F] x 6`: 18 capas de atención lineal (Gated DeltaNet) con estado recurrente y 6 capas de atención completa con KV cache. Cada capa de atención lineal mantiene dos tensores de estado: un buffer de convolución de forma `(1, 6144, 4)` y un estado recurrente de forma `(1, 16, 128, 128)`. Las capas de atención completa usan KV cache de forma `(1, 2, 128, 256)`. En total, el grafo expone 48 tensores de estado (`state_0_a` a `state_23_b`) que el runtime debe encadenar paso a paso usando las salidas `new_state_*` como entradas de la siguiente iteración.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO. El modelo base Qwen3.5-0.8B es de Alibaba; esta conversión no documenta cambios en los pesos más allá de la cuantización a INT8 paletizado para el paquete de decode. La innovación técnica destacable de la conversión es el uso de atención lineal para reducir el estado recurrente en 18 de las 24 capas, lo que permite ejecutar el modelo en el Neural Engine de Apple con un presupuesto de compilación compatible con iPhone.

## Capacidades

- Generación de texto autoregresiva con decodificación token a token.
- Conversación multi-turno gestionada por el runtime Swift (`CoreMLLLM.Message` con roles user/assistant y `llm.reset()` para limpiar el KV cache).
- Razonamiento y generación de código heredados del modelo base Qwen3.5-0.8B (no se detallan capacidades específicas en la model card).
- Ejecución en dispositivo sin red: ANE, GPU o CPU según configuración.
- Streaming de tokens mediante `AsyncSequence` en Swift.
- Prefill y decode en un único bucle de token único usando el paquete INT8 por defecto.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en esta conversión.

## Casos de uso

- Asistente conversacional offline en apps iOS: el runtime Swift permite cargar el paquete INT8 (754 MB) y mantener un array de mensajes multi-turno con `llm.reset()` entre conversaciones. Adecuado para apps que deben funcionar sin conectividad y con presupuesto de memoria contenido (0 GB de heap Metal en CPU+ANE).
- Autocompletado y generación de texto en macOS: el paquete `qwen3_5_0_8b_fp16_seq64.mlpackage` (1,5 GB) está pensado para Mac y sirve como referencia monolítica de prefill+head cuando el presupuesto de compilación del ANE del iPhone no es limitante.
- Clasificación y etiquetado local de texto corto: con contexto máximo de 128 tokens, el modelo es apto para tareas de clasificación, extracción de entidades o resumen de fragmentos breves en el dispositivo, sin enviar datos a servidores.
- Prototipado de pipelines LLM en Swift: el paquete `CoreML-LLM` expone `CoreMLLLM.load(repo:)` y `generate(_:maxTokens:)`, lo que permite integrar el modelo en un target iOS/macOS con una sola llamada y reutilizar la copia en disco en llamadas posteriores.
- Evaluación de paridad numérica: los paquetes FP16 (`decode_fp16_mseq128` y `fp16_seq64`) permiten comparar la salida del paquete INT8 contra un oráculo fp32, útil para validar conversiones Core ML propias antes de publicarlas.
- Inferencia en el Neural Engine con bajo consumo: la configuración CPU+ANE recomendada ofrece 170,5 tok/s de prefill y 22,1 tok/s de decode en iPhone 17 Pro (A18) con 0 GB de heap Metal, lo que la hace adecuada para apps que priorizan eficiencia energética sobre velocidad máxima (la configuración CPU+GPU alcanza 267,6 tok/s de prefill y 27,7 tok/s de decode, pero con ~3 GB de heap).

## Benchmarks y rendimiento

Mediciones publicadas en la model card para iPhone 17 Pro (A18):

| Configuración | Prefill tok/s | Decode tok/s | Heap Metal | vs LiteRT-LM |
|---|---|---|---|---|
| CPU+ANE (recomendada) | 170,5 | 22,1 | 0 GB | prefill 3,0x |
| CPU+GPU (bit-exact) | 267,6 | 27,7 | ~3 GB | prefill 4,7x |
| CPU only | roto (bug iOS 26.1) | 20,3 | 0 GB | — |

Precisión: el ANE preserva el estado oculto con coseno ≥ 0,999 respecto a fp32 en las 24 capas. En modo greedy estricto el top-1 coincide en aproximadamente el 40 % de las posiciones, pero el top-1 del oráculo fp32 aparece en el top-3 del ANE en el 100 % de las posiciones probadas (Mac M4 e iPhone A18). En modo muestreo (temp>0, top-K, top-P) la salida es prácticamente indistinguible de fp32.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete INT8 de decode ocupa 754 MB en disco; el paquete FP16 ocupa 1,5 GB. En ejecución con CPU+ANE el heap Metal medido es de 0 GB; con CPU+GPU sube a ~3 GB.
- GPU recomendadas: Apple Silicon (serie M y chips A18 en iPhone 17 Pro). No aplica a GPU NVIDIA/AMD.
- Cabe en dispositivos consumer: sí, en iPhone con A18 y en Mac con Apple Silicon; requiere iOS 18+ o macOS 15+.
- Opciones de despliegue: Core ML (`coremltools` en Python/Mac), runtime Swift `CoreML-LLM` (`CoreMLLLM`), `swift-transformers` para el tokenizer. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 170,5 tok/s prefill y 22,1 tok/s decode en CPU+ANE; 267,6 tok/s prefill y 27,7 tok/s decode en CPU+GPU (iPhone 17 Pro, A18).
- Bug conocido: el prefill en CPU only falla en iOS 26.1 por un bug del runtime Core ML en este grafo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8B-CoreML (este) | 0,8B | 128 | Core ML `.mlpackage` | Apache 2.0 | Hugging Face (304 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors (Transformers) | Apache 2.0 | Hugging Face |
| LiteRT-LM (referencia citada) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card cita LiteRT-LM como término de comparación de throughput (3,0x en prefill con CPU+ANE, 4,7x con CPU+GPU), pero no detalla parámetros, contexto ni licencia de esa alternativa.

## Limitaciones y advertencias

- Ventana de contexto máxima de 128 tokens: insuficiente para conversaciones largas, documentos o razonamiento multi-paso extenso.
- No se incluye tokenizer en el repo; debe cargarse desde `Qwen/Qwen3.5-0.8B` con `AutoTokenizer` o `swift-transformers`.
- No se incluye `model_config.json`; las formas y dtypes de entrada/salida están serializados dentro de `model.mlmodel`.
- La gestión de estado es manual: 48 tensores de estado deben inicializarse a cero y encadenarse paso a paso con las salidas `new_state_*`. Un error en el encadenado produce degradación silenciosa.
- En modo greedy estricto la coincidencia top-1 con fp32 es de ~40 % por fragilidad del argmax sobre el vocabulario de 248 320 tokens; el top-3 coincide al 100 %. Para producción se recomienda muestreo (temp>0, top-K, top-P).
- El prefill en CPU only está roto en iOS 26.1 por un bug del runtime Core ML.
- El paquete monolítico `qwen3_5_0_8b_fp16_seq64.mlpackage` solo es apto para Mac; el presupuesto de compilación del ANE del iPhone lo rechaza.
- Los paquetes `qwen3_5_chunk_a` y `qwen3_5_chunk_b` son experimentales y no los usa el runtime publicado.
- Riesgo de alucinación inherente al modelo base de 0,8B; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; hereda las condiciones del modelo base.
- Dependencia de plataforma: solo Apple Silicon (iOS 18+ / macOS 15+); no ejecutable en Linux, Windows ni GPU no-Apple.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/qwen3.5-0.8B-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime Swift CoreML-LLM: https://github.com/john-rocky/CoreML-LLM
- Ejemplo de app Swift (`Qwen35Generator.swift`): https://github.com/john-rocky/CoreML-LLM/blob/main/Examples/CoreMLLLMChat/CoreMLLLMChat/Qwen35Generator.swift
- Harness de paridad chunked 2B: https://github.com/john-rocky/CoreML-LLM/blob/main/conversion/qwen35_2b_chunks_parity.py
- Documentación de roadmap y precisión: https://github.com/john-rocky/CoreML-LLM/blob/main/docs/QWEN35_ROADMAP.md
