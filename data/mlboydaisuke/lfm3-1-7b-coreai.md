# mlboydaisuke/LFM3-1.7B-CoreAI

## Resumen

LFM3-1.7B-CoreAI es una conversión del modelo LiquidAI/LFM3-1.7B al formato nativo de Apple Core AI (`.aimodel`), orientado a inferencia local en dispositivos Apple: macOS 27 y iOS 27. El modelo base es un transformer híbrido de 1,7B parámetros desarrollado por Liquid AI, con capacidad de razonamiento previo a la respuesta y de llamada a herramientas en XML. La conversión la publica el usuario mlboydaisuke y se distribuye en dos bundles: uno para GPU de Mac (int8, 2,72 GB) y otro compilado específicamente para el Neural Engine del iPhone 18 Pro (2,16 GB).

La relevancia de esta ficha radica en que demuestra un patrón de despliegue on-device real: cuantización por bloques, empaquetado en `.aimodel`, prefill en bloques de 64 tokens y compilación AOT para el Neural Engine. El modelo mantiene una ventana de contexto de 4.096 tokens, lo que lo sitúa en la categoría de asistentes locales con razonamiento y tool calling, no en la de modelos de propósito general de gran contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (capas de atención con ventana deslizante, conv-mixer y MLP), 24 capas |
| Parametros totales | 1,7B (según el nombre del modelo base) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 4.096 tokens (256–4.096 en el bundle de iPhone) |
| Tipos de cuantizacion | Mac: int8 per-block-32 simétrico (MLP y conv-mixer), fp16 en el resto, proyecciones de atención y normas q/k en fp32; iPhone: pesos palettizados de 8 bits (k-means, grupos de 32), gate de atención fp16, cabeza atada como tabla int8 |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.aimodel` (Apple Core AI); bundles `gpu-pipelined/` y `ios-h19p/`; tokenizer en formato del modelo base |
| Tamano del repositorio | 4,9 GB |
| Libreria | coreai |
| Modelo base | LiquidAI/LFM3-1.7B (revisión `ac2586a34f1a1c03329dbdcdefabd8b6478ddaa7`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 24 capas que combina atención con ventana deslizante, capas conv-mixer y bloques MLP. En la conversión para Mac, las lineales de MLP y conv-mixer se cuantizan a int8 por bloques de 32, la cabeza de salida se mantiene sin atar y en int8 simétrico por bloques de 32, las proyecciones de atención (q, k, v, o y gate) y las normas q/k quedan en fp32, y el resto en fp16. El `.aimodel` expone dos funciones sobre los mismos pesos: `main` procesa un token por paso y `prefill` procesa 64; el motor en pipeline envía el prompt por `prefill` en bloques de 64 mientras queden más de 64 tokens y los últimos 1–64 por `main`.

En el bundle para iPhone 18 Pro las mismas 24 capas se reconstruyen con formas fijas, el historial de entrada de cada capa convolucional se guarda en filas propias de la caché KV, la ventana deslizante se implementa con la máscara causal del motor, los pesos se palettizan a 8 bits con k-means en grupos de 32 y la cabeza atada se convierte en una tabla int8. El bundle admite contextos de 256 a 4.096 tokens con consultas de 8, 16 o 64 tokens, y la compilación ubica cada una de sus 30 funciones transformer en una región del Neural Engine. Solo está compilado para `h19p`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base. La model card tampoco detalla innovaciones de decodificación especulativa.

## Capacidades

- Generación de texto en modo conversacional con plantilla de chat del proveedor.
- Razonamiento previo a la respuesta mediante etiquetas think; en las pruebas del autor el bloque de razonamiento se cierra tras 40–237 tokens (mediana de 56).
- Llamada a herramientas en formato XML, integrada con `LanguageModelSession` de Apple y con `ChatSession` de CoreAIKit.
- Soporte de conversaciones multi-turno dentro de la ventana de 4.096 tokens.
- Ejecución on-device en macOS 27 (GPU) y en el Neural Engine del iPhone 18 Pro.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en macOS: integrado mediante `LanguageModelSession` o CoreAIKit, el modelo gestiona turnos multi-turno con hasta 4.096 tokens de contexto y ejecuta tool calls en XML para consultar APIs del sistema o servicios locales sin salida a red.
- Automatización de flujos en iPhone 18 Pro: el bundle compilado para el Neural Engine permite ejecutar razonamiento y llamadas a herramientas dentro de una app iOS con un pico de memoria medido de 2,82 GB y 47,17 tok/s de decodificación, adecuado para asistentes de productividad que deben funcionar sin conexión.
- Clasificación y extracción de información en documentos: con prompts de hasta 1.648 tokens verificados en las pruebas del autor, el modelo puede resumir o extraer campos estructurados de documentos locales antes de pasarlos a una herramienta.
- Enrutado de intenciones y selección de herramientas: el formato XML de tool calling permite usar el modelo como planificador ligero que decide qué función invocar y con qué argumentos en pipelines de agentes pequeños.
- Prototipado de apps con razonamiento visible: el modo con etiquetas think permite mostrar el proceso de razonamiento al usuario en interfaces de depuración o de asistencia paso a paso.
- Evaluación de despliegues on-device: el bundle sirve como referencia para medir latencia, huella de memoria y fidelidad numérica de una conversión a Core AI frente a transformers, MLX o llama.cpp en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad y velocidad de la conversión:

| Metrica | Valor |
|---|---|
| Fidelidad top-1 frente a transformers fp32 (Mac, 17 secuencias, 2.682 posiciones) | 2.639 / 2.682 = 98,40 % |
| Fidelidad top-1 con alimentación token a token | 2.637 / 2.682 |
| Acuerdo de logits en fronteras de bloque | cos ≥ 0,99999 |
| Preguntas con thinking off (greedy) | 8 / 8, mismas veredictos que transformers bf16 |
| Token gate (16 tokens greedy frente a oráculo fp32) | 16 / 16 |
| Preguntas con thinking on (greedy, presupuesto 3.584 tokens, 3 ejecuciones) | 8 / 8 en cada ejecución |
| Prefill en Mac (M4 Max, macOS 27.0, prompt de 1.024 tokens) | 1.234 tok/s |
| Tiempo hasta el primer token en Mac | 0,83 s |
| Decode en Mac | 169,5 tok/s (mediana de 8 ejecuciones) |
| Decode en Mac con compilación AOT | 105,5 tok/s; 1,00 s hasta el primer token |
| Prefill en iPhone 18 Pro (iOS 27.2, prompt de 768 tokens) | 590,6 tok/s |
| Decode en iPhone 18 Pro | 47,17 tok/s (mediana de 6 pruebas) |
| Turno completo en iPhone 18 Pro | 6,71 s |
| Huella pico en iPhone 18 Pro | 2,82 GB |
| Primera carga en iPhone 18 Pro | 34,9 s (app de gate); 32,4 s con CoreAIKit; cargas posteriores de 4,4 s o menos |

Comparación de decode en Mac con el mismo prompt de 1.024 tokens: MLX con pesos int8 de LiquidAI alcanza 189,8 tok/s; llama.cpp con Q8_0, 180,2 tok/s; sus variantes de 4 bits, 286,9 y 242,1 tok/s; bf16 y F16, 113,1 y 111,1 tok/s. Todos llegan al primer token en 0,23–0,26 s.

## Requisitos de hardware

- VRAM/almacenamiento del bundle de Mac: 2,72 GB en disco para el `.aimodel` int8; el repositorio completo ocupa 4,9 GB.
- Bundle de iPhone: 2,16 GB, con 1,48 GB de pesos en `resources.bin`; huella pico medida de 2,82 GB en el iPhone 18 Pro.
- GPU recomendadas: Apple Silicon con macOS 27 (las pruebas se hicieron en M4 Max). No hay datos para GPU NVIDIA, AMD u otras.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con macOS 27; no hay información sobre GPUs de consumo no Apple.
- Opciones de despliegue: motor Core AI de Apple (`.aimodel`), CoreAIKit (`ChatSession`, soporte en la rama main desde el commit `9e9143bc`, aún sin release) y `LanguageModelSession` de Apple. El modelo base LiquidAI/LFM3-1.7B puede ejecutarse con transformers, MLX (mlx-vlm 0.7.11) y llama.cpp (b12001), según las comparaciones de la model card.
- Latencia y throughput: ver la tabla de benchmarks; en Mac, 169,5 tok/s de decode y 0,83 s hasta el primer token; en iPhone 18 Pro, 47,17 tok/s y 590,6 tok/s de prefill.
- Restricción de hardware del bundle iOS: compilado exclusivamente para `h19p` (iPhone 18 Pro); no hay bundles para otros iPhone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-CoreAI (este) | 1,7B | 4.096 | `.aimodel` para macOS 27 e iPhone 18 Pro | lfm1.0 | Conversión on-device con tool calling XML y modo razonamiento |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible en la información | safetensors (inferencia con transformers, MLX, llama.cpp) | lfm1.0 | Modelo original; en Mac decodifica a 180–190 tok/s en int8/Q8_0 según la model card |
| LFM3-1.7B en MLX (int8) | 1,7B | No disponible | MLX | lfm1.0 | 189,8 tok/s de decode en M4 Max según la comparación del autor |
| LFM3-1.7B en llama.cpp (Q8_0) | 1,7B | No disponible | GGUF | lfm1.0 | 180,2 tok/s de decode en M4 Max según la comparación del autor |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 1–2B (por ejemplo, familias Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias

- La licencia lfm1.0 está etiquetada como `other`; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El bundle de iPhone solo funciona en el iPhone 18 Pro (`h19p`); no hay soporte para otros dispositivos iOS.
- El contexto máximo es de 4.096 tokens, insuficiente para tareas de documentos largos o conversaciones extensas.
- El soporte de CoreAIKit para LFM3 está en la rama main desde el commit `9e9143bc` y no en una release; en producción implica fijar una revisión concreta.
- La primera carga del bundle en iPhone 18 Pro tarda entre 32 y 35 segundos; las posteriores bajan a 3,7–4,4 segundos o menos.
- La compilación AOT para GPU de Mac reduce el rendimiento (105,5 tok/s frente a 169,5 tok/s en decode).
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- El modo con razonamiento consume entre 40 y 237 tokens antes de la respuesta, lo que reduce el presupuesto útil dentro de la ventana de 4.096 tokens.
- El repositorio tiene 153 descargas y 0 likes; el ecosistema de validación externa es muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/LFM3-1.7B-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/mlboydaisuke/LFM3-1.7B-CoreAI/blob/main/LICENSE
- CoreAIKit: https://github.com/john-rocky/coreai-kit
- Código de conversión, gates y notas: https://github.com/john-rocky/coreai-model-zoo/tree/main/models/lfm3-1.7b
