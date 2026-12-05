# NeelakshSaxena/Tiles-0.5B-v2

## Resumen

Tiles-0.5B v2 es un ajuste fino de parámetros completos del modelo Qwen2.5-0.5B-Instruct, desarrollado por NeelakshSaxena. El objetivo declarado es mejorar la capacidad de llamada a funciones (tool calling) del modelo base sin degradar su rendimiento en matemáticas de nivel escolar. El modelo conserva la arquitectura Qwen2 (transformer decoder-only denso) con 494.032.768 parámetros totales y una ventana de contexto heredada del modelo base.

La relevancia del modelo reside en su economía de entrenamiento: se produjo con un único ajuste fino de una época sobre aproximadamente 7.800 ejemplos en una GPU de portátil de 8 GB en 24 minutos, sin usar LoRA. Según la model card, el ajuste consigue una mejora de unos 33 puntos en la categoría simple de BFCL v3 frente al punto de partida, manteniendo el resto de benchmarks generales dentro del margen de ruido estadístico.

Es importante subrayar que se trata de un derivado, no de un modelo entrenado desde cero, y que sigue siendo un modelo de 0,5B parámetros con las limitaciones propias de su tamaño: no es un asistente de propósito general y comete errores aritméticos y factuales. Está publicado con licencia Apache-2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | bf16 nativo; la model card reporta resultados con Q8_0 simulado (8-bit) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos (full-parameter fine-tune) de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2. Se entrenaron todos los pesos de los bloques transformer, manteniendo congelada la matriz de embeddings y salida (tied embedding/output matrix). No se empleó LoRA. La optimización usó Adafactor con learning rate 3e-4, una época, precisión bf16 y gradient checkpointing.

El conjunto de datos de entrenamiento consta de unos 7.800 ejemplos: 4.077 soluciones matemáticas generadas por el propio modelo para problemas de entrenamiento de GSM8K, conservadas solo cuando la respuesta final coincidía con la referencia (rejection sampling), y 3.764 conversaciones de llamada a función única procedentes del dataset NousResearch/hermes-function-calling-v1 (Apache-2.0, datos sintéticos con generadores no documentados), convertidas al formato de llamada `[func(arg=value)]`. Se eliminaron los ejemplos que coincidían con preguntas del conjunto de test de BFCL. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Llamada a funciones (function calling) en formato `[func_nombre(param=valor)]`, con esquemas de funciones proporcionados como JSON en el mensaje de sistema.
- Razonamiento matemático de nivel escolar (GSM8K), reforzado mediante rejection sampling sobre soluciones propias.
- Cumplimiento de formato estricto en la salida de tool calling cuando se usa la plantilla de chat adecuada.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No se documenta soporte de agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingües: solo inglés.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes ligeros: el modelo puede recibir un esquema JSON de funciones y devolver la llamada correspondiente en formato `[func(...)]`, lo que permite integrarlo como capa de selección de herramienta en un pipeline mayor con un modelo más grande detrás.
- Extracción de intención con salida estructurada: dado un conjunto fijo de funciones disponibles, el modelo genera la llamada con parámetros concretos, útil para prototipos de automatización de tareas repetitivas.
- Despliegue en dispositivos con recursos muy limitados: con 494M parámetros y pesos en bf16 o cuantización de 8 bits, cabe en GPUs de consumo y en entornos de borde, lo que permite ejecutar tool calling local sin depender de la nube.
- Pruebas y evaluación de pipelines de function calling: sirve como modelo de referencia barato para validar harness de evaluación, formato de prompts y checkers antes de pasar a modelos mayores.
- Asistente educativo de matemáticas elementales: puede resolver problemas de aritmética de nivel escolar y mostrar el razonamiento, adecuado para demostraciones y entornos controlados.
- Generación de datos sintéticos de llamadas a función: al estar entrenado en el formato exacto, puede producir ejemplos de tool calling para aumentar datasets de entrenamiento de otros modelos.
- Filtrado o clasificación de consultas con contexto corto: su tamaño permite procesar lotes grandes de peticiones con latencia baja en tareas de formato simple.

## Benchmarks y rendimiento

Resultados de la model card (held-out, 300 preguntas por tarea, decodificación greedy, mismos prompts para todos los modelos; error estándar aproximado de ±2,6 a 2,9 puntos). Son cifras del harness propio del autor, no de leaderboards oficiales.

| Modelo | Parametros | GSM8K (math) | BFCL v3 simple (tool calls) | ARC-Challenge acc_norm |
|---|---|---|---|---|
| SmolLM2-360M-Instruct | 0,36B | 9,0 | 44,7 | 32,7 |
| Qwen2.5-0.5B-Instruct (punto de partida) | 0,49B | 43,7 | 45,7 | 32,0 |
| Tiles-0.5B v2 | 0,49B | 46,0 | 79,0 | 33,7 |
| Tiles-0.5B v2, 8-bit (Q8_0 simulado) | 0,49B | 43,7 | 79,7 | 34,0 |
| SmolLM2-1.7B-Instruct | 1,71B | 47,0 | 62,7 | 42,0 |
| Qwen2.5-1.5B-Instruct | 1,54B | 69,7 | 88,3 | 44,3 |

Benchmarks públicos con lm-evaluation-harness (configuración del autor; 0-shot salvo donde se indique):

| Benchmark | Tiles-0.5B v2 | Qwen2.5-0.5B-Instruct | SmolLM2-360M | SmolLM2-1.7B | Qwen2.5-1.5B |
|---|---|---|---|---|---|
| MMLU (0-shot) | 46,2 | 45,8 | 23,8 | 48,4 | 60,2 |
| ARC-Challenge (acc_norm) | 34,6 | 33,4 | 34,0 | 43,7 | 46,8 |
| HellaSwag (acc_norm) | 52,3 | 52,4 | 56,7 | 71,7 | 68,1 |
| WinoGrande | 55,9 | 56,3 | 57,4 | 68,7 | 63,1 |
| TruthfulQA MC2 | 42,4 | 41,8 | 36,0 | 39,7 | 46,6 |
| GSM8K 5-shot chat, flexible | 34,3 | 33,5 | 8,6 | 46,8 | 56,4 |
| IFEval prompt-strict | 27,4 | 25,9 | 32,3 | 48,4 | 40,7 |

La model card advierte que parte de la ventaja en tool calling se debe a cumplimiento de formato, ya que Tiles se ajustó sobre el mismo formato que exige el prompt de evaluación, y que los modelos mayores no. Frente a Qwen2.5-1.5B-Instruct el modelo es peor en las tres tareas principales.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 1 GB para los pesos (el repositorio ocupa 1,0 GB); con cuantización de 8 bits, alrededor de 0,5 GB más el overhead de runtime.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 2-4 GB de VRAM efectiva; también cabe en CPU y en entornos de borde.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en iGPU con cuantización.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama mediante conversión a GGUF (el autor reporta resultados con Q8_0 simulado), y endpoints compatibles.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL simple) | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tiles-0.5B v2 | 0,49B | no disponible | 79,0 | 46,0 | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,49B | no disponible | 45,7 | 43,7 | Apache-2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71B | no disponible | 62,7 | 47,0 | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | no disponible | 88,3 | 69,7 | Apache-2.0 | Hugging Face |

Tiles-0.5B v2 supera claramente a su modelo base en tool calling y se sitúa por encima de SmolLM2-1.7B-Instruct en esa tarea pese a ser 3,5 veces más pequeño, pero queda por debajo de Qwen2.5-1.5B-Instruct en todas las tareas evaluadas. Los datos de longitud de contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5B parámetros: comete errores aritméticos y factuales y no debe usarse como asistente de propósito general.
- El tool calling se entrenó y evaluó solo con llamadas únicas y un formato fijo; no se evaluaron llamadas múltiples, anidadas ni uso de herramientas multi-turno.
- Solo inglés; no hay soporte multilingüe.
- No se realizó ajuste de seguridad adicional más allá del que ya tenía Qwen2.5-0.5B-Instruct; las salidas no están filtradas.
- Los datos de entrenamiento de tool calling son sintéticos y los generadores no están documentados en la model card del dataset de origen.
- Parte de la ventaja en BFCL puede atribuirse a cumplimiento de formato y no a capacidad nueva, según reconoce el propio autor.
- Los benchmarks son del harness propio del autor, no de leaderboards oficiales; no deben compararse con cifras del Open LLM Leaderboard.
- Es obligatorio usar la plantilla de chat; sin ella la precisión en tool calling se desploma.
- El código y las configuraciones de entrenamiento están en un repositorio de GitHub privado hasta que el propietario lo haga público, lo que limita la reproducibilidad.
- Licencia Apache-2.0, que permite uso comercial, pero se heredan las condiciones y atribuciones del modelo base Qwen2.5-0.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/NeelakshSaxena/Tiles-0.5B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de tool calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Repositorio de código y benchmarks: https://github.com/NeelakshSaxena/Tiles
- Documentación de benchmarks: https://github.com/NeelakshSaxena/Tiles/blob/main/docs/BENCHMARKS.md
