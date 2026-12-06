# julienkay/Qwen3.5-0.8B-sentis-float16

## Resumen

Qwen3.5-0.8B-sentis-float16 es una conversión no oficial del modelo de texto Qwen3.5-0.8B de Qwen al formato `.sentis` propietario de Unity Inference Engine, publicada por el desarrollador julienkay. El objetivo no es ofrecer un modelo nuevo, sino permitir la ejecución del modelo base dentro de proyectos Unity mediante el paquete tools.doji.transformers. Los pesos se han cuantizado a float16 y se ha omitido el codificador de visión, por lo que la entrada es exclusivamente textual.

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que combina capas de atención completa con capas de atención lineal basadas en gated delta rule, lo que reduce el coste computacional en contextos largos. Esta conversión preserva esa estructura: las capas lineales se implementan mediante un nodo personalizado del dominio `ai.doji` llamado `GatedDeltaRule`, incluido en el paquete tools.doji.sentis-utils.

Su relevancia es acotada pero específica: cubre el nicho de inferencia local de un LLM pequeño (0,8B parámetros) dentro del motor de Unity, algo poco habitual en el ecosistema. El repositorio ocupa 2,0 GB y el archivo `model.sentis` pesa 1,88 GiB. La licencia del modelo base es Apache 2.0, que se mantiene en esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + atención lineal con gated delta rule) |
| Parámetros totales | 0,8B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float16 (pesos de rango ≥2 en MatMul, Gemm, Conv, ConvTranspose y Gather); resto en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sentis` (Unity Inference Engine); el modelo base está en safetensors |
| Tamaño del archivo de pesos | 1,88 GiB (`model.sentis`) |
| Tamaño del repositorio | 2,0 GB |
| Versión de Inference Engine | 2.6.1 |
| Opset ONNX de exportación | 17 |
| Revisión del modelo base | `2fc06364715b967f1860aea9cf38778875588b17` |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-0.8B es un transformer híbrido: intercala capas de atención completa (con caché `past_key_values.{i}.key/value`) y capas de atención lineal que usan una causal convolution y una gated delta rule (estados `past_conv.{i}` y `past_recurrent.{i}`). Esta combinación busca reducir el coste de atención en secuencias largas manteniendo la capacidad expresiva de las capas completas. El modelo procesa el prompt y genera token a token, con entradas `input_ids`, `attention_mask`, `position_ids` y los estados recurrentes mencionados.

Sobre el entrenamiento del modelo base no se aporta información en la documentación de esta conversión; la model card remite a la model card original de Qwen para detalles de entrenamiento, ajuste de muestreo y limitaciones. La conversión en sí no implica reentrenamiento: se exportó el modelo de texto a ONNX (opset 17) en float32 desde la revisión indicada, y después se convirtió a `.sentis` con `OnnxModelLoader.Save(..., QuantizationType.Float16)`. Solo los pesos de rango ≥2 que alimentan MatMul, Gemm, Conv, ConvTranspose y Gather se almacenan en float16; el resto permanece en float32. En dispositivo, los pesos float16 se convierten a float32 justo antes de la capa que los lee por primera vez, de modo que solo existen copias float32 de las capas en ejecución. La innovación técnica destacable es el nodo personalizado `GatedDeltaRule` del dominio `ai.doji`, que implementa la gated delta rule de cada capa de atención lineal.

## Capacidades

- Generación de texto autorregresiva con decodificación incremental y caché de estados (atención completa y lineal).
- Conversación multi-turno mediante plantilla de chat (`ApplyChatTemplate`), con opción `enableThinking` para abrir el bloque de razonamiento de la plantilla; por defecto queda vacío.
- Razonamiento en modo thinking, si el modelo base lo soporta (la conversión expone la opción en la plantilla).
- Generación en streaming mediante `TextStreamer`.
- Entrada exclusivamente textual: el codificador de visión no está incluido, por lo que no hay capacidades multimodales.
- No se documenta soporte de tool calling ni de function calling en esta conversión.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales dentro de Unity: el modelo se integra con `AutoModelForCausalLM` y `AutoTokenizer` del paquete tools.doji.transformers, permitiendo añadir un chatbot a una escena o herramienta de editor sin salir del ecosistema Unity.
- Generación de diálogo en juegos y experiencias interactivas: con 0,8B parámetros y pesos float16 (1,88 GiB), es viable ejecutarlo en hardware de gama media para respuestas de NPC o texto dinámico.
- Herramientas de editor para generación de texto: por ejemplo, redacción de descripciones de assets, textos de localización o documentación dentro del propio editor de Unity, usando el modelo de forma local.
- Inferencia offline o en dispositivos sin conectividad: al ejecutarse sobre Unity Inference Engine, no requiere llamadas a API externas, lo que facilita despliegues en entornos aislados.
- Experimentación con arquitecturas híbridas de atención: el nodo `GatedDeltaRule` y los estados `past_conv`/`past_recurrent` permiten estudiar el comportamiento de atención lineal en un runtime de producción como Inference Engine.
- Evaluación comparativa de cuantización float16 en Unity: sirve para medir latencia y calidad de un LLM pequeño en el motor frente a alternativas en otros runtimes.
- Base para pipelines de generación de texto por streaming en UI: el `TextStreamer` permite mostrar tokens a medida que se generan, útil en interfaces de chat dentro de la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 1,88 GiB en float16; dado que los pesos se convierten a float32 antes de cada capa que los lee, el pico de memoria es superior al tamaño del archivo. No se proporciona una cifra exacta de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo (0,8B, 1,88 GiB en float16) sugiere que podría caber en GPUs de consumo con suficiente memoria, pero no hay datos oficiales.
- Opciones de despliegue: exclusivamente Unity Inference Engine 2.6.1 o superior (el archivo se guardó con esa versión; versiones posteriores pueden requerir reconversión), junto con los paquetes tools.doji.sentis-utils y tools.doji.transformers. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.sentis` es específico de Unity.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-sentis-float16 (esta ficha) | 0,8B | no disponible | `.sentis` (float16) | Apache 2.0 | Unity Inference Engine |
| Qwen3.5-0.8B (modelo base) | 0,8B | no disponible | safetensors | Apache 2.0 | Transformers, vLLM, etc. |
| Otras conversiones Sentis de julienkay | no disponible | no disponible | `.sentis` | según modelo base | Unity Inference Engine |

La comparación relevante es con el modelo base: misma arquitectura y pesos, pero distinto formato y runtime. Frente a otras alternativas de 0,8B en el ecosistema Unity no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- El archivo no carga con Inference Engine a secas: requiere el paquete tools.doji.sentis-utils (o tools.doji.transformers, que depende de él) para resolver el nodo `GatedDeltaRule`; sin él, la carga falla con `NotImplementedException: GatedDeltaRule`.
- El codificador de visión no está incluido: el modelo solo acepta texto, aunque el modelo base pudiera tener capacidades multimodales.
- El archivo se guardó con Inference Engine 2.6.1; una versión posterior puede requerir reconversión.
- Es una conversión no oficial; los términos de licencia del modelo original (Apache 2.0) siguen aplicándose.
- Los pesos float16 se convierten a float32 antes de cada capa, lo que aumenta el uso de memoria respecto al tamaño del archivo.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma en esta conversión; se remite a la model card original.
- Solo 98 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria muy limitados.
- No hay datos de benchmarks, latencia ni throughput, lo que dificulta evaluar su idoneidad para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julienkay/Qwen3.5-0.8B-sentis-float16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- tools.doji.sentis-utils: https://github.com/julienkay/tools.doji.sentis-utils
- tools.doji.transformers: https://github.com/julienkay/tools.doji.transformers
- tools.doji.onnx-model-loader: https://github.com/julienkay/tools.doji.onnx-model-loader
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
