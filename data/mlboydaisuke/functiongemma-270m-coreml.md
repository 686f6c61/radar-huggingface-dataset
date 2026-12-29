# mlboydaisuke/functiongemma-270m-coreml

## Resumen

FunctionGemma-270m-coreml es una conversión a Core ML de `google/functiongemma-270m-it`, realizada por el usuario mlboydaisuke mediante el pipeline CoreML-LLM. Se trata de un modelo de lenguaje de 270 millones de parámetros especializado en function calling, empaquetado como decodificador con estado (fp16, 840 MB) listo para ejecutarse en dispositivos Apple con iOS 26 / macOS 26 mediante `MLModel(contentsOf:)` o el paquete Swift CoreML-LLM.

La relevancia de esta conversión reside en su optimización para el Apple Neural Engine: según la model card, el 99,42 % de las operaciones (1893 de 1904) se despachan en ANE, verificado con `MLComputePlan` en macOS 26, quedando solo 11 operaciones en CPU por límites de entrada (token gather, argmax y scalar squeeze). Esto permite ejecutar inferencia de function calling completamente en dispositivo, sin conexión a la nube ni GPU dedicada.

El repositorio incluye el modelo compilado `model.mlmodelc/`, metadatos de configuración del bundle, el tokenizador y la plantilla de chat con formato de function calling, además de tablas RoPE precalculadas. El modelo hereda la licencia Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Gemma 3), convertido a Core ML con estado (`MLState` para KV cache) |
| Parametros totales | 270 millones (modelo base `google/functiongemma-270m-it`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16 (pesos del `model.mlmodelc`, 840 MB); el modelo base es una cuantizacion de `google/functiongemma-270m-it` |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Gemma terms of use (Google) |
| Formato de pesos | Core ML (`model.mlmodelc/` compilado), `model_config.json`, `hf_model/` (tokenizador y plantilla de chat), tablas RoPE `cos_*.npy` / `sin_*.npy` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder de la familia Gemma 3 con 270 millones de parámetros, orientado a generación de llamadas a funciones. La conversión a Core ML expone un contrato de entrada concreto: `input_ids (1,1) int32`, `position_ids (1,) int32`, `causal_mask (1,1,1,ctx) fp16` y `update_mask (1,1,ctx,1) fp16`, junto con un estado `kv_cache_0` de dimensiones `(2*L, kv_heads, ctx, head_dim)`. El bundle emplea tablas RoPE precalculadas (`cos_*.npy`, `sin_*.npy`) y una plantilla de chat específica para el formato de function calling.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card solo documenta el proceso de conversión a Core ML y no el entrenamiento del modelo base. La innovación técnica destacable de esta versión es la residencia en ANE (99,42 % de operaciones despachadas al Neural Engine) y el uso de estado interno para la KV cache, que evita recomputar el contexto en cada paso de decodificación.

## Capacidades

- Generación de texto con plantilla de chat (chat-templated generation), según el ejemplo `fg.generate(...)` del paquete Swift.
- Generación de llamadas a funciones en formato JSON mediante `generateFunctionCall(tools:userMessage:)`, que devuelve un único objeto JSON.
- Integración con esquemas de herramientas pasados como `[String: Any]`.
- Ejecución en dispositivo con Apple Neural Engine (99,42 % de operaciones).
- Compatibilidad con iOS 18+ / macOS 15+ vía el paquete CoreML-LLM, y objetivo iOS 26 / macOS 26 para el bundle.
- Capacidad multilingüe limitada al inglés (tag `en`).
- No se documentan capacidades de visión, audio, tool calling encadenado ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistentes de voz en iOS: el modelo puede interpretar comandos del usuario y devolver una llamada a función JSON (por ejemplo, "Turn on the flashlight") con latencia baja al residir en ANE, sin salida a red.
- Automatización de acciones del sistema en macOS: integración con `Shortcuts` o scripts que traducen lenguaje natural a llamadas de API locales mediante `generateFunctionCall`.
- Aplicaciones de salud o finanzas con privacidad estricta: al ejecutarse íntegramente en el dispositivo, los datos del usuario no salen del terminal, cumpliendo requisitos de confidencialidad.
- Robótica de consumo o domótica local: parseo de instrucciones en lenguaje natural a esquemas de control de dispositivos con un modelo de 270 M ejecutable en un iPhone o Mac sin GPU dedicada.
- Prototipado de agentes embebidos: uso del paquete Swift CoreML-LLM para validar pipelines de function calling en entornos Apple antes de escalar a modelos mayores.
- Aplicaciones offline para campo: dispositivos sin conectividad que necesitan resolución de comandos estructurados (por ejemplo, inspección industrial o logística) con un bundle de 840 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado es la residencia en ANE: 1893 de 1904 operaciones despachadas al Apple Neural Engine (99,42 %), verificado con `MLComputePlan` en macOS 26. No se aportan cifras de latencia, throughput ni tokens por segundo.

## Requisitos de hardware

- VRAM/almacenamiento: el bundle `model.mlmodelc/` en fp16 ocupa 840 MB; el repositorio completo ocupa 1,4 GB.
- Hardware objetivo: Apple Neural Engine en chips Apple (iPhone, iPad, Mac con Apple Silicon) bajo iOS 26 / macOS 26; el paquete Swift declara soporte para iOS 18+ / macOS 15+.
- No requiere GPU dedicada NVIDIA; se ejecuta en hardware Apple con ANE.
- Opciones de despliegue: Core ML (`MLModel(contentsOf:)` o `MLComputePlan`), paquete Swift CoreML-LLM (`FunctionGemma.downloadAndLoad`), y descarga del bundle mediante `Gemma3BundleDownloader`.
- Latencia y throughput: no disponibles en la información proporcionada.
- La conversión no está pensada para vLLM, llama.cpp, Ollama ni TGI, al estar en formato Core ML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| FunctionGemma-270m-coreml | 270 M | no disponible | Core ML (mlmodelc) | Gemma terms | Apple ANE (iOS 26 / macOS 26) |
| google/functiongemma-270m-it | 270 M | no disponible | safetensors (Hugging Face) | Gemma terms | GPU/CPU con frameworks estándar |
| Otros modelos Core ML del Core ML Model Zoo | variable | no disponible | Core ML | variable | Apple ANE |

No se dispone de datos comparativos de benchmarks entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente en inglés; no hay garantía de funcionamiento correcto en castellano u otros idiomas.
- Al ser un modelo de 270 M de parámetros, la capacidad de razonamiento y la precisión en function calling son limitadas frente a modelos de mayor tamaño; se recomienda validar el esquema de salida en producción.
- Riesgo de alucinación en la generación de argumentos JSON: la salida puede no ajustarse exactamente al esquema proporcionado.
- La licencia Gemma terms of use impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de desplegar en producto.
- El objetivo declarado es iOS 26 / macOS 26; el comportamiento en versiones anteriores (iOS 18 / macOS 15) no está verificado explícitamente en la model card.
- La longitud de contexto no está documentada, lo que dificulta dimensionar el estado KV cache en aplicaciones con conversaciones largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/functiongemma-270m-coreml
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Pipeline CoreML-LLM: https://github.com/john-rocky/CoreML-LLM
- API Swift de FunctionGemma: https://github.com/john-rocky/CoreML-LLM/blob/main/Sources/CoreMLLLM/Gemma3FunctionGemma.swift
- Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Solicitudes de conversión: https://github.com/john-rocky/on-device-requests
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
