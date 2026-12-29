# hirokidesuyo/Neutrino-2-GGUF

## Resumen

Neutrino-2-GGUF es una conversión no oficial del modelo Neutrino-2, desarrollado por Fermion Research, a formato GGUF empaquetado. Neutrino-2 es, a su vez, un modelo derivado de Thinking Machines' Inkling-2-Mini, orientado a tareas de razonamiento conversacional. Esta conversión ha sido realizada por el usuario hirokidesuyo y publicada en Hugging Face dentro de la cuenta `hirokidesuyo/Neutrino-2-GGUF`.

El interés de esta ficha reside en el formato de empaquetado: aunque el modelo lógico dispone de 26,4B parámetros (52,14 GB en pesos de 16 bits), esta versión comprimida ocupa solo 5,23 GB gracias a un esquema Trellis de expertos a ~1,34 bits por peso y atención en formato Normal-Float de 3,4 o 5 bits. Es un ejemplo relevante de empaquetado agresivo para ejecución en GPU de gama consumidora.

La conversión es únicamente de formato: no se han modificado los pesos salvo la transformación a GGUF empaquetado. Se distribuye junto a una cabeza de decodificación especulativa (`neutrino-2-draft.gguf`, 233 MiB). Requiere kernels CUDA personalizados y no funciona en versiones estándar de llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismo de razonamiento (según los tags `reasoning`; detalles internos no disponibles) |
| Parametros totales | 26,4B (lógicos, según Fermion Research); ~1,67B entradas de tensor empaquetadas según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 64K probado en la práctica (prueba needle con 58.071 tokens); longitud máxima nominal no disponible |
| Tipos de cuantizacion | Formato empaquetado: expertos Trellis ~1,34 bpw; atención Normal-Float de 3, 4 o 5 bits. No compatible con cuantizaciones GGUF convencionales (Q4, Q5, etc.) |
| Idiomas soportados | No disponible de forma explícita; se mencionan pruebas en inglés, japonés y matemáticas |
| Licencia | Fermion Community License 1.1 (gratuita para uso personal, investigación, educación y organizaciones con <1M USD de ingresos y <1M USD de financiación; uso comercial mayor requiere licencia de Fermion) |
| Formato de pesos | GGUF empaquetado (Trellis + Normal-Float); ficheros `neutrino-2-packed.gguf` (5,23 GB) y `neutrino-2-draft.gguf` (233,4 MiB) |

## Arquitectura y entrenamiento

Neutrino-2 es una adaptación de Fermion Research sobre el modelo base Thinking Machines' Inkling-2-Mini. Según los metadatos, el modelo dispone de 26,4B parámetros lógicos con pesos de 16 bits que totalizan 52,14 GB. Esta conversión GGUF empaqueta esos pesos mediante expertos codificados con Trellis a ~1,34 bits por peso y una atención Normal-Float de 3, 4 o 5 bits, lo que reduce el almacenamiento a 5,23 GB. Se incluye además una cabeza de decodificación especulativa que acelera la generación en inglés, matemáticas y código.

El proceso de conversión, realizado con `convert_neutrino2_to_gguf.py` del repositorio `danslo/neutrino2-vulkan` en modos `packed` y `draft`, toma como entrada los pesos del servidor publicado por Fermion Research (`neutrino-2-server.weights` de 4.795.427.584 bytes y `neutrino-2-draft-server.weights` de 136.455.910 bytes, ambos verificados por SHA-256). No se ha modificado nada más que el formato. Los datos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional (etiquetado como `reasoning` y `conversational`).
- Capacidad de decodificación especulativa mediante cabeza draft incluida, con ganancias en inglés, matemáticas y código.
- Manejo de contexto largo verificado en pruebas needle a 8K, 32K y 64K tokens.
- Capacidades multilingües parciales: las pruebas del autor incluyen inglés y japonés, con rendimiento superior en inglés.
- Soporte de funcionamiento en endpoints compatibles (`endpoints_compatible` en los tags).
- Configuraciones sin cabeza draft disponibles para casos donde la decodificación especulativa degrada otros idiomas.

## Casos de uso

- Razonamiento en local sobre GPU de gama media: el modelo cabe en 6 GB de VRAM a 32K contexto (pico ~5,3 GB), lo que permite razonamiento en un portátil con RTX 3060 Laptop o equivalente sin depender de APIs externas.
- Asistentes conversacionales con contexto largo: la ventana de hasta 64K tokens permite mantener sesiones extensas e incluir documentos completos en el prompt, útil en investigación personal o prototipado.
- Análisis de documentación técnica en inglés: el modelo maneja inglés con velocidad superior al japonés (55,7 vs 59,4 tok/s en pruebas cortas), adecuado para resúmenes y Q&A sobre documentación.
- Decodificación especulativa para código y matemáticas: la cabeza draft incluida permite acelerar generación en dominios verificados (inglés, matemáticas, código), útil en iteración rápida de prompts.
- Experimentación con cuantizaciones empaquetadas: como ejemplo práctico de empaquetado Trellis a 1,34 bpw, útil para investigadores que estudian técnicas de compresión extrema y sus efectos sobre la fidelidad.
- Herramientas de evaluación en GPU consumidora: sirve de banco de pruebas para kernels CUDA personalizados (`hirokidesuyo/neutrino2-cuda` y PolyStrata) en entornos con LLM local.
- Chat multilingüe ligero (inglés/japonés) en portátiles sin elite hardware, sacrificando fidelidad factual para reducir huella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se han publicado velocidades medidas en RTX 3060 Laptop 6 GB con 16 GB RAM, Windows 11 + WSL2, usando el build PolyStrata del autor:

| Escenario | Resultado |
|---|---|
| 8K contexto, decode | 53–56 tok/s |
| 8K contexto, prefill | 424–442 tok/s (hasta ~591 tok/s tras optimización Stage 2B) |
| 32K needle FP8 (29.081 tokens) | acierto; decode 42,8 tok/s |
| 64K needle Q4_0 (58.071 tokens) | acierto; decode 37,5 tok/s |
| Chat corto en inglés | 55,7 tok/s |
| Chat corto en japonés | 59,4 tok/s |
| Llama.cpp del autor, 32K/q4_0 | 38,4 tok/s |
| Referencia: presets Q2 de Inkling-2-Mini | 48,67 tok/s (≈40 tok/s en uso real) |

## Requisitos de hardware

- VRAM estimada: pico ~5,3 GB a 32K contexto; el autor lo ha probado en RTX 3060 Laptop 6 GB con 16 GB RAM.
- GPU recomendadas: RTX 3060 Laptop 6 GB es el mínimo validado. No hay datos publicados para A100, H100, RTX 4090 u otras GPUs.
- Cabe en GPU consumidora: sí, al menos en GPUs con ≥6 GB de VRAM (validado en RTX 3060 Laptop).
- Opciones de despliegue: NO funciona en llama.cpp, Ollama ni LM Studio estándar. Requiere llama.cpp parcheado (`hirokidesuyo/neutrino2-cuda`) o el build PolyStrata (`bin-neutrino2`, puerto 8198).
- Latencia y throughput: según las mediciones del autor, decode 53–56 tok/s a 8K y 37,5 tok/s a 64K; prefill hasta ~591 tok/s. El decode decae al llenarse el contexto; el prefill se mantiene rápido.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables con especificaciones verificables en la misma categoría (modelos MoE empaquetados a ~1,34 bpw con razonamiento). Como referencia interna, el autor menciona que su preset diario Inkling-2-Mini (Q2) rinde a 48,67 tok/s, pero no se dispone de tabla comparativa con otras alternativas.

## Limitaciones y advertencias

- Fidelidad factual comprometida por la compresión: el autor documenta errores como responder 3.976 m a la altura del monte Fuji.
- Riesgo de alucinación elevado en hechos concretos; adecuado para razonamiento y conversación, no para consultas factuales críticas.
- La cabeza draft mejora inglés, matemáticas y código pero ralentiza japonés; las configuraciones por defecto la omiten.
- La GPU alcanza 85 °C en cargas sostenidas de 58K tokens.
- Compatibilidad restringida: requiere kernels CUDA personalizados; no funciona en llama.cpp, Ollama ni LM Studio estándar.
- Licencia de uso: Fermion Community License 1.1. Uso comercial permitido solo bajo umbrales (<1M USD ingresos y <1M USD financiación); organizaciones mayores necesitan licencia comercial. Prohibido usar las salidas del modelo para entrenar o destilar otros modelos.
- Redistribución permitida solo bajo la misma licencia e incluyendo atribución.
- Conversión no oficial: no está afiliada a Fermion Research ni a Thinking Machines.
- Idiomas soportados no documentados formalmente; solo se han probado inglés y japonés.
- Número de parámetros activos y arquitectura interna detallada no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hirokidesuyo/Neutrino-2-GGUF
- Modelo base (Fermion Research): https://huggingface.co/FermionResearch/Neutrino-2
- Modelo base original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversor: https://github.com/danslo/neutrino2-vulkan
- Kernels CUDA y conversión GGUF: https://github.com/hirokidesuyo/neutrino2-cuda
