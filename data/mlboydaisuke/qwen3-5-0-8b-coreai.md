# mlboydaisuke/qwen3.5-0.8B-CoreAI

## Resumen

Qwen3.5-0.8B-CoreAI es una conversión del modelo Qwen/Qwen3.5-0.8B al formato `.aimodel` de Apple Core AI, el runtime de inferencia en dispositivo que sucede a Core ML en iOS 27 y macOS 27. Lo publica el usuario mlboydaisuke en Hugging Face y está pensado para ejecutarse en Apple Silicon, aprovechando la GPU o la Neural Engine (ANE) mediante el runtime Core AI.

El modelo base es un transformer híbrido de atención lineal: combina capas de atención completa con capas gated-delta (estilo Mamba), en proporción de tres capas gated-delta por cada capa de atención completa. Con 0,8 mil millones de parámetros, está orientado a inferencia en dispositivo con baja latencia y sin conexión.

Su relevancia radica en que demuestra el flujo de exportación de PyTorch a Core AI (`coreai-torch`, `coreai.llm.export`) y publica bundles verificados por plataforma y unidad de cómputo, con decodificación greedy exacta respecto a la referencia de Hugging Face. Según la model card, alcanza 72 tok/s en iPhone 17 Pro y 210 tok/s en Mac con M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (3 capas gated-delta por cada capa de atención completa) |
| Parametros totales | 0,8 mil millones (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Bundle int8hu (int8 con escalas por bloque de 32, simétrico) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle `.aimodel` de Apple Core AI (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que intercala capas de atención lineal gated-delta, de inspiración Mamba, con capas de atención completa en una proporción de tres a una. Este diseño reduce el coste computacional y de memoria frente a un transformer de atención completa pura, lo que facilita la inferencia en dispositivo.

La conversión a Core AI se realiza con `coreai-torch` mediante `coreai.llm.export`, generando bundles `.aimodel` que se ejecutan en la GPU o en la Neural Engine. El repositorio publica un bundle por plataforma y unidad de cómputo, además de un bundle `gpu-pipelined/` multiplataforma. La decodificación greedy es top-1 exacta respecto a la referencia de Hugging Face. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en dispositivo, sin conexión.
- Razonamiento y conversación multi-turno mediante `ChatSession`, que mantiene el historial de la conversación.
- Decodificación en streaming de tokens mediante `streamResponse(to:)`.
- Ejecución en GPU o Neural Engine de Apple Silicon a través del runtime Core AI.
- Operaciones de alto nivel del kit CoreAIOps, como resumen de texto (`CoreAI.summarize`).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistentes de chat offline en iOS y macOS: el modelo se integra con `ChatSession` y `respond(to:)` para mantener conversaciones multi-turno completamente en dispositivo, sin enviar datos a servidores.
- Resumen de texto en el dispositivo: la operación `CoreAI.summarize` del kit CoreAIOps permite resumir documentos localmente con una sola línea de código, adecuada para apps que procesan contenido sensible.
- Generación de texto en tiempo real en apps móviles: con 72 tok/s en iPhone 17 Pro, es viable para autocompletado, sugerencias y respuestas interactivas con latencia baja.
- Procesamiento por lotes en Mac: con 210 tok/s en M4 Max, puede usarse en flujos de trabajo de escritorio que generan o transforman texto de forma local.
- Prototipado de pipelines de IA en dispositivo: el repositorio sirve como referencia para exportar modelos PyTorch a Core AI y validar la equivalencia top-1 frente a Hugging Face.
- Aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, es adecuado para escenarios donde no se permite el envío de datos a la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificacion en iPhone 17 Pro | 72 tok/s |
| Decodificacion en Mac (M4 Max) | 210 tok/s |
| Equivalencia greedy | Top-1 exacta frente a la referencia de Hugging Face |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Requiere iOS 27 o macOS 27, ya que Core AI se distribuye con el sistema operativo.
- Tamaño de descarga del modelo: aproximadamente 1.338 MB tanto en Mac como en iPhone.
- Hardware objetivo: Apple Silicon con GPU o Neural Engine (ANE).
- Rendimiento medido: 72 tok/s en iPhone 17 Pro y 210 tok/s en Mac con M4 Max.
- Despliegue mediante el runtime Core AI y el kit CoreAIKit 0.8.0 (Swift Package Manager), con el runner ChatDemo (GUI y CLI).
- Compilación recomendada en Release: en Debug el trabajo por token en host es aproximadamente 3 veces más lento.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato `.aimodel` específico de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-CoreAI | 0,8B | No disponible | Apache 2.0 | Bundle `.aimodel` para Core AI |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3-8B (4-bit, Core AI) | 8B | No disponible | No disponible | Bundle Core AI; 94 tok/s en M4 Max GPU |

La model card menciona además una comparación con MLX (90 tok/s bajo el mismo protocolo para Qwen3-8B 4-bit), pero no se dispone de datos equivalentes para el modelo de 0,8B.

## Limitaciones y advertencias

- Requiere iOS 27 o macOS 27; no funciona en versiones anteriores del sistema operativo.
- Los bundles de la versión b1 fallan al cargar en la beta 3 del toolchain de OS 27 con un error de IR versionado; es necesario usar los bundles b2.
- El formato `.aimodel` es específico de Apple Core AI y no es portable a otros runtimes.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- El tamaño reducido (0,8B) implica menor capacidad de razonamiento y conocimiento que modelos de mayor escala.
- Aunque la licencia es Apache 2.0, el uso está condicionado por la disponibilidad del runtime Core AI en el sistema operativo.
- El repositorio ocupa 17,0 GB, muy superior al tamaño de descarga de un bundle individual (aproximadamente 1.338 MB), debido a que incluye múltiples bundles por plataforma y versión.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/qwen3.5-0.8B-CoreAI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio coreai-model-zoo: https://github.com/john-rocky/coreai-model-zoo
- Kit CoreAIKit: https://github.com/john-rocky/coreai-kit
- Cookbook de CoreAIKit: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Benchmark apple-silicon-llm-bench: https://github.com/john-rocky/apple-silicon-llm-bench
- DeviceMark: https://devicemark.github.io/
- Datos de DeviceMark: https://huggingface.co/datasets/devicemark/results
