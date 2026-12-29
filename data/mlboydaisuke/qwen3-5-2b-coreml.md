# mlboydaisuke/qwen3.5-2B-CoreML

## Resumen

`mlboydaisuke/qwen3.5-2B-CoreML` es una conversión a Core ML del modelo base `Qwen/Qwen3.5-2B`, optimizada para ejecutarse en el Neural Engine (ANE) de chips Apple Silicon (A18 y posteriores). El autor, mlboydaisuke, divide el modelo en cuatro chunks INT8 más un sidecar de embeddings en fp16 para que cada fragmento encaje en el límite de compilación de un solo mlprogram en el ANE de un iPhone.

El modelo resuelve el problema de ejecutar un LLM de 2B parámetros completamente en dispositivo en iOS 18+ y macOS 15+, sin depender de la GPU ni de la memoria unificada de Metal. Según las mediciones del autor en un iPhone 17 Pro (A18), alcanza 17 tokens por segundo en decodificación con unos 200 MB de `phys_footprint` y un 91 % de colocación de operadores en el ANE.

Es relevante porque demuestra una ruta práctica de despliegue on-device de un transformer híbrido (Gated DeltaNet + GQA) en hardware móvil, con una licencia permisiva Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + GQA, 24 capas intercaladas `[L L L F] × 6` (18 de atención lineal, 6 de atención completa) |
| Parametros totales | 2B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`max_seq=2048`) |
| Tipos de cuantizacion | INT8 en los cuatro chunks del cuerpo; embeddings en fp16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (4 chunks) + `embed_weight.bin` fp16 crudo (248320 × 2048) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención completa de tipo GQA. De las 24 capas, 18 son de atención lineal y 6 de atención completa, intercaladas en el patrón `[L L L F] × 6`. La dimensión oculta es 2048, el vocabulario 248320 tokens, `head_dim` de atención completa 256, rotación parcial 0.25 (`rotary_dim=64`), `rope_theta=1e7` y longitud máxima de secuencia 2048.

La conversión a Core ML mantiene 48 tensores de estado (24 capas × 2 estados cada una) dentro de los mlpackages. Los estados de atención lineal tienen forma `(1, 6144, 4)` y `(1, 16, 128, 128)`; los de atención completa, `(1, 2, 2048, 256)`. No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto autoregresiva en dispositivo (decodificación token a token con caché KV y estados recurrentes).
- Conversación multi-turno mediante gestión manual del historial de mensajes y reinicio de estado con `llm.reset()`.
- Ejecución íntegra en el Neural Engine de Apple Silicon (A18 y posteriores), con un 91 % de colocación de operadores en el ANE.
- Streaming de tokens en Swift mediante `AsyncSequence` (`for await chunk in stream`).
- Carga bajo demanda de la tabla de embeddings mediante `mmap`, manteniendo las páginas no usadas fuera de la memoria residente.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Asistentes conversacionales en apps iOS/macOS sin conexión: el modelo se carga con `CoreMLLLM.load(repo:)` y gestiona historial multi-turno con hasta 2048 tokens de contexto, manteniendo la inferencia local sin enviar datos a la nube.
- Autocompletado y redacción en editores móviles: la decodificación a 17 tok/s en iPhone 17 Pro permite sugerencias en tiempo real con un consumo de memoria de ~200 MB, compatible con apps que ya usan otros recursos.
- Chatbots integrados en apps de productividad: al ejecutarse en el ANE con 0 GB de heap sostenido en Metal, no compite con la GPU por el renderizado de la interfaz.
- Prototipado de pipelines on-device en Python/Mac: el bucle de referencia en `conversion/qwen35_2b_chunks_parity.py` permite validar la paridad numérica de la conversión antes de portar a Swift.
- Clasificación y resumen de texto local en macOS 15+: el modelo puede procesar prompts cortos y devolver resúmenes sin salir del dispositivo, útil para cumplimiento de privacidad.
- Generación de texto en entornos con conectividad intermitente: al descargar el bundle una sola vez a `Documents/Models/`, las llamadas posteriores reutilizan la copia en disco y funcionan offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de despliegue medidas en un iPhone 17 Pro (A18):

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | 17 tok/s |
| Memoria residente (`phys_footprint`) | ~200 MB |
| Heap sostenido en Metal | 0 GB |
| Colocacion de operadores en ANE | ~91 % en los 4 chunks |
| Tiempo de compilacion inicial en ANE | ~15 min (cacheado despues) |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,8 GB en disco; en ejecución, el autor reporta ~200 MB de `phys_footprint` en iPhone 17 Pro, gracias al `mmap` de la tabla de embeddings (1,02 GB en disco) y a los estados gestionados dentro de los mlpackages.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para el Neural Engine de Apple Silicon. El autor cita específicamente iPhone 17 Pro (A18).
- Compatibilidad con GPU de consumo: no está pensado para GPUs NVIDIA/AMD; requiere Apple Silicon con ANE.
- Plataformas soportadas: iOS 18+ y macOS 15+ según el paquete Swift `CoreML-LLM`.
- Opciones de despliegue: paquete Swift `CoreMLLLM` (rama `main` de `john-rocky/CoreML-LLM`), o carga directa con `coremltools` en Python/Mac.
- Latencia y throughput: 17 tok/s de decodificación medidos en iPhone 17 Pro; el primer arranque requiere ~15 minutos de compilación ANE por chunks (luego cacheado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mlboydaisuke/qwen3.5-2B-CoreML` | 2B | 2048 | Core ML (4 chunks INT8 + embed fp16) | Apache 2.0 | Optimizado para ANE en iOS/macOS |
| `Qwen/Qwen3.5-2B` | 2B | no disponible en esta ficha | safetensors (formato original) | Apache 2.0 | Modelo base; requiere runtime tipo transformers/vLLM |
| Otras conversiones Core ML del mismo autor | no disponible | no disponible | Core ML | Apache 2.0 (heredada) | El autor mantiene un zoo de 46 modelos en Core ML |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto máximo de 2048 tokens: insuficiente para tareas que requieran ventanas largas (documentos extensos, conversaciones muy prolongadas).
- No incluye tokenizer: es obligatorio descargarlo del modelo base `Qwen/Qwen3.5-2B` con `AutoTokenizer.from_pretrained`.
- No incluye `model_config.json`: las formas de entrada/salida están serializadas en cada `.mlpackage`; cualquier herramienta externa debe respetar esa convención.
- Los cinco archivos (cuatro chunks y `embed_weight.bin`) son obligatorios y deben encadenarse manualmente en el bucle de decodificación; no hay un wrapper de alto nivel salvo el paquete Swift.
- Primera carga costosa: ~15 minutos de compilación ANE por chunks en el dispositivo (cacheada después).
- Dependencia de hardware Apple Silicon con ANE: no es desplegable en GPUs NVIDIA/AMD ni en entornos Linux.
- Riesgo de alucinación: no se documenta evaluación de fidelidad; como todo LLM de 2B, es propenso a errores factuales.
- Sesgos e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/qwen3.5-2B-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio CoreML-LLM: https://github.com/john-rocky/CoreML-LLM
- Script de paridad Python: https://github.com/john-rocky/CoreML-LLM/blob/main/conversion/qwen35_2b_chunks_parity.py
- Ejemplo Swift: https://github.com/john-rocky/CoreML-LLM/blob/main/Examples/CoreMLLLMChat/CoreMLLLMChat/Qwen35Generator.swift
- Colección Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Solicitudes de exportación on-device: https://github.com/john-rocky/on-device-requests
