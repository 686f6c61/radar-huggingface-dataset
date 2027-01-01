# Nanthasit/sakthai-context-0.5b-tools-sft-v8

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v8 es un adaptador LoRA (QLoRA con rango 16 y rslora) afinado por el usuario Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su objetivo concreto es mejorar el comportamiento de llamada a herramientas (tool calling y function calling) en un modelo de 0,5B de parámetros, un tamaño pensado para entornos con recursos muy limitados (edge, portátiles, GPUs de consumo). El problema que aborda es la fiabilidad en la selección de herramientas y la generación de argumentos correctos, habitualmente débil en modelos tan pequeños.

La relevancia actual radica en que publica métricas externas verificables en el Berkeley Function Calling Leaderboard v3 (BFCL v3, no verificado por terceros pero medido sobre el conjunto oficial de 1.240 filas), además de un benchmark propio (sakthai-bench-v2). Es un adaptador, no pesos completos: requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el adaptador PEFT. El entrenamiento se realizó en Google Colab sobre una Tesla T4 en fp16, con 10.930 pares de entrenamiento y 494 de evaluación, lo que da una idea del bajo coste computacional del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA/rslora (QLoRA, r=16) |
| Parametros totales | 0,5B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la secuencia de entrenamiento fue de 1536 tokens |
| Tipos de cuantizacion | no especificados; el adaptador se entrenó en QLoRA (base cuantizada) y se evaluó en fp16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); incluye tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante QLoRA con rango 16 y rslora sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B de parámetros. El conjunto de datos es Nanthasit/sakthai-cycle-suite-v1 (versión 1.4.0), en inglés y sometido a comprobación de fugas (leak-checked). El entrenamiento se llevó a cabo en Google Colab con una Tesla T4, precisión fp16, batch 2x8, longitud de secuencia 1536, 2 épocas, tasa de aprendizaje 0,0002 y sobremuestreo paralelo x3.

Se procesaron 10.930 pares de entrenamiento y 494 de evaluación durante 4.248,6 segundos, sin eventos NaN. La mejor precisión de token en evaluación fue del 87,42% (checkpoint-592). El repositorio incluye los pesos del adaptador y su configuración, el tokenizer, la plantilla de chat, el registro de entrenamiento (`train_log.json`) y el fichero de evaluación (`v8_t4_fp16_eval.json`). No se menciona uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y conversación en inglés (pipeline text-generation, etiqueta conversational).
- Llamada a herramientas y function calling: selección de funciones y generación de argumentos, objetivo principal del ajuste.
- Soporte de agentes y razonamiento multi-paso en la medida en que el modelo base de 0,5B lo permite.
- Evaluado específicamente en preguntas de irrelevancia (BFCL v3 Irrelevance incluida en el conjunto non-live), es decir, decidir cuándo no debe llamarse a ninguna herramienta.
- Capacidad de llamadas paralelas a herramientas: el entrenamiento aplica sobremuestreo paralelo x3, aunque las métricas publicadas no desglosan paralelismo.
- Capacidades multilingües: no disponibles; el modelo está declarado solo en inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo decide qué función invocar a partir de un esquema JSON, con un 77,69% de selección macro en BFCL v3 non-live; adecuado para ejecutarse en dispositivos con poca memoria.
- Automatización de hogar o IoT en edge: con 0,5B y ejecución en torno a 1 GB en cuantización baja (según la ficha del modelo hermano merged), puede integrarse en Raspberry Pi o mini-PC para traducir lenguaje natural a comandos de dispositivo.
- Agentes de consulta a APIs internas: como capa de selección de endpoint y extracción de parámetros en pipelines donde el coste por token importa, aceptando un 47,56% de AST macro (argumentos exactos) como techo actual.
- Filtro previo a modelos mayores: usar el modelo para descartar peticiones que no requieren herramienta (detección de irrelevancia) y delegar solo las que sí la requieren en un modelo mayor, reduciendo latencia y coste.
- Prototipado y pruebas de pipelines de function calling: al ser un adaptador PEFT ligero, permite iterar sobre el formato de herramientas y mensajes sin reentrenar el modelo base, útil en investigación de agentes.
- Demos educativas de tool calling en portátil: el ajuste se entrenó en una T4, de modo que cualquier GPU de consumo reproduce el flujo de inferencia y evaluación en local.
- Clasificación de intención con salida estructurada: la selección de herramienta es en la práctica una clasificación sobre un conjunto de funciones dadas, aplicable a triaje de tickets o formularios.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2, 500) | Overall Selection | 84,4% |
| SakThai Bench v2 | Overall Strict / Args | 32,0% |
| SakThai Bench v2 | Partial Arguments | 42,7% |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0% |
| BFCL v3 non-live (AST + Irrelevance, n=1240) | Non-Live Selection (macro) | 77,69% |
| BFCL v3 non-live | Non-Live AST (macro) | 47,56% |
| BFCL v3 | Overall Selection (micro) | 75,24% |
| BFCL v3 | Overall AST (micro) | 50,73% |

La ficha del autor indica 0 respuestas degeneradas en la evaluación de SakThai Bench v2 en fp16 fusionado.

## Requisitos de hardware

- VRAM estimada: el adaptador se aplica sobre un modelo de 0,5B; en fp16 el base ocupa aproximadamente 1 GB de pesos. La ficha del modelo hermano merged indica ejecución en torno a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con contexto de 1536; Tesla T4, RTX 3060, RTX 4090, A100 y H100 son válidas, aunque el modelo está claramente orientado a las dos primeras.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU con cuantización.
- Opciones de despliegue: al ser un adaptador PEFT, carga con `peft` sobre transformers; para despliegue en servidor se puede fusionar el adaptador y servir con vLLM o TGI; para CPU y edge, fusionar y convertir a GGUF con llama.cpp u Ollama. No se publica GGUF de este adaptador concreto (sí de modelos hermanos merged).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v8 (este) | 0,5B | Adaptador LoRA | 47,6% | 84,4% | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | Apache 2.0 |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | Pesos completos | no disponible | no disponible | Apache 2.0 |

El modelo comparte puntuación con su versión fusionada (merged-v8), ya que esta deriva del mismo adaptador. Frente a modelos de la misma familia de mayor tamaño, la selección de herramienta es competitiva (84,4% frente a 90,6% del 1,5B y 86,0% del 3B), pero la exactitud de argumentos (AST) cae notablemente conforme baja el tamaño: 47,6% frente a 65,6% y 86,5%.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe documentado.
- Baja precisión de argumentos: el 32,0% en Overall Strict de SakThai Bench v2 y el 47,56% de AST en BFCL v3 implican que, aunque la herramienta elegida sea correcta, los argumentos fallan con frecuencia. No es apto para ejecución de acciones sensibles sin validación.
- Métricas no verificadas: los resultados del model-index están marcados como no verificados y provienen de evaluación del propio autor; el benchmark SakThai Bench v2 es propio.
- Requiere el modelo base: es un adaptador PEFT, no un modelo autónomo; hay que cargarlo junto con Qwen/Qwen2.5-0.5B-Instruct y la plantilla de chat incluida.
- Riesgo de alucinación propio de un modelo de 0,5B: puede generar nombres de herramientas inexistentes o argumentos inventados; la evaluación de irrelevancia mitiga, pero no elimina, este riesgo.
- Contexto no especificado: la ventana de contexto del base Qwen2.5-0.5B-Instruct no se documenta en esta ficha y el entrenamiento se limitó a 1536 tokens; contextos mucho mayores pueden degradar la selección de herramientas.
- Licencia Apache 2.0: permisiva para uso comercial, pero debe conservarse el aviso de licencia y verificar las condiciones del modelo base.
- Tamaño de repositorio declarado de 0,0 GB: coherente con un adaptador pequeño, no con pesos completos; no esperar inferencia directa sin fusionar o aplicar el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo hermano fusionado (0.5B, pesos completos): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo hermano 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo hermano 3B (flagship): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Berkeley Function Calling Leaderboard (BFCL): https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard
