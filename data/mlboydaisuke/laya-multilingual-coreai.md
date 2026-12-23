# mlboydaisuke/Laya-Multilingual-CoreAI

## Resumen

Laya-Multilingual-CoreAI es una exportación a Core AI (el runtime on-device de Apple para iOS 27 y macOS 27) del modelo `convaiinnovations/laya`, en su subcarpeta `multilingual/`. Se trata de un modelo de decisión tipada basado en un encoder mmBERT-base (arquitectura ModernBERT) de 321.908.998 parámetros, que en una sola pasada hacia delante responde preguntas estructuradas de tipo `choice` (elegir entre opciones nombradas), `score` (escala ordenada) o `noul` (sí/no), devolviendo una probabilidad por opción en lugar de generar texto.

El modelo está pensado para ejecución local en Apple Silicon, tanto en Mac (GPU) como en iPhone 17 Pro, con ventanas de 256 o 512 tokens y lote de tamaño 1. Su relevancia radica en que permite clasificación y toma de decisiones calibradas sin bucle de generación ni caché KV, con latencias del orden de 10 a 20 ms por decisión en Mac M4 Max y unos 53 ms en iPhone 17 Pro (excluyendo la tokenización).

La ficha corresponde a un "zoo card" dentro de CoreAI-Model-Zoo, con receta de host, contrato de grafo y ficheros de paridad (`reference.json`) incluidos en el repositorio. La licencia es Apache-2.0 y el modelo base pertenece a `convaiinnovations/laya`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder mmBERT-base (layout ModernBERT): 22 capas, hidden 768, 12 cabezas × 64, MLP GLU 1152 con GELU exacto, atención sin sesgo, LayerNorm sin sesgo (ε 1e-5); atención global en capas 0, 3, …, 21 y ventana deslizante de radio inclusivo 64 en el resto; RoPE θ 160.000. Después: type embedding (choice/score/noul), dos capas transformer pre-norm (768, 12 cabezas, ReLU 3072), scorer (LayerNorm → Linear → GELU → Linear) por posición y una cabeza `act` |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 o 512 tokens (elección en tiempo de exportación); S = 256 o 512, batch = 1 |
| Tipos de cuantizacion | Variantes exportadas `wfp16` y `fp32` (todos los pesos en F16 salvo el buffer de temperatura de tres valores) |
| Idiomas soportados | Multilingüe, inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodel` (bundle Core AI con dos funciones: `main` y `act`); modelo base en safetensors (`model.safetensors`, `encoder/config.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder de decisión, no un generador. La secuencia de entrada sigue la receta del editor: `[CLS 2] <type> question: <instructions> [SEP 1] [MASK 4] option … [MASK 4] option … [SEP 1] <state> [SEP 1]`, construida con `build_sequence` de laya (texto de opción ≤ 48 tokens, presupuesto de cabecera de 256, estado truncado por la derecha a la ventana). Cada pieza de texto se tokeniza sin tokens especiales con el `tokenizer.json` del checkpoint (BPE estilo Gemma con fallback de bytes).

El grafo exportado tiene dos funciones. `main` recibe `input_ids` [1, S] int32 (padding a la derecha con PAD 0), `attention_mask` [1, S] int32 y `qtype_onehot` [1, 3] fp32 (choice/score/noul), y devuelve `token_logits` [1, S] fp32 (el scorer en cada posición, leído en los marcadores de opción) y `pooled_cls` [1, 768] fp32. `act` recibe `pooled_cls` y `feats` [1, 4] fp32 (top1, top1 − top2, entropía / ln max(K,2), max(K,2) / 255) y devuelve `act_logits` [1, 2] fp32, donde la clase 0 significa "responder directamente". El host reúne los logits en los marcadores (K logits), aplica softmax en crudo para las cuatro `feats`, ejecuta `act`, divide los K logits por la temperatura de la pregunta (agrupada primero por tipo y K, luego por tipo) y aplica softmax para la respuesta. `metadata.json` incluye las temperaturas del checkpoint (T = 1) y la calibración ajustada publicada por el port LiteRT (`temperature`, `temperature_by_options`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo base es `convaiinnovations/laya` (revisión `1c5edc17…`, laya 0.3.4), y esta exportación se generó con Apple `coreai-torch` (`coreai.llm.export`) como bundle estático `.aimodel`. Al ser un encoder, no emplea caché KV ni bucle de muestreo, y se ejecuta mediante llamadas directas a `AIModel`, no a través del motor de Apple para modelos de lenguaje (`coreai-sequential` y `coreai-pipelined`).

## Capacidades

- Decisión tipada en una sola pasada: `choice` (elegir una entre opciones nombradas), `score` (escala ordenada) y `noul` (sí/no).
- Devuelve una probabilidad por opción, no texto generado.
- Clasificación de texto multilingüe (multilingüe, inglés y japonés).
- Puntuación calibrada con temperaturas por tipo de pregunta y por número de opciones.
- Cabeza auxiliar `act` que decide si responder directamente o abstenerse.
- Ejecución on-device en Apple Silicon (GPU y Neural Engine), sin caché KV ni muestreo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de clasificación.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de correo y mensajes en el dispositivo: dado un email o mensaje y una pregunta `choice` con etiquetas (por ejemplo, departamento o prioridad), el modelo devuelve una distribución de probabilidad sobre las opciones en una sola pasada de encoder, con latencia de milisegundos en Mac y decenas de milisegundos en iPhone.
- Moderación y clasificación de contenido en local: con preguntas `noul` (sí/no) sobre un mensaje, se obtiene una probabilidad calibrada sin enviar datos a la nube, aprovechando la ventana de 256 o 512 tokens y el soporte multilingüe (en/ja).
- Extracción de campos de registros JSON: usando el estado como registro JSON y preguntas `choice` o `score`, se clasifican campos (categoría, nivel de riesgo, sentimiento ordenado) sin generar texto, lo que simplifica la validación en producción.
- Triage de conversaciones multi-turno: el estado puede ser una conversación completa dentro de la ventana de 512 tokens; el modelo responde preguntas tipadas sobre intención o urgencia en una pasada, sin bucle de generación.
- Sistemas de decisión calibrada con abstención: la cabeza `act` permite decidir si responder directamente o derivar a un humano cuando la confianza (top1, margen top1 − top2, entropía) es baja, útil en flujos de atención al cliente.
- Evaluación de preguntas y respuestas en pipelines de datos: puntuación `score` de respuestas candidatas o de relevancia de documentos, con paridad verificada frente al modelo original (201 filas de referencia por ventana en `reference.json`).
- Aplicaciones iOS/macOS con privacidad por diseño: al ejecutarse como `.aimodel` en Core AI (iOS 27 / macOS 27), se integra en apps nativas que requieren inferencia local en GPU o Neural Engine sin dependencias de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican mediciones de paridad y latencia del export:

| Variante | S | Cómputo | Argmax (choice + score) | Max \|Δp\| a T=1 | Marker max \|Δ\| | Act relativo | Deriva por repetición | Carga | Mediana en caliente |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| wfp16 | 256 | GPU | 81/81 | 4,47e-6 | 5,53e-5 | 2,60e-6 | 0 | 570 ms | 12,1 ms |
| wfp16 | 512 | GPU | 81/81 | 4,59e-6 | 1,00e-4 | 3,47e-6 | 0 | 589 ms | 19,5 ms |
| fp32 | 256 | GPU | 81/81 | 4,47e-6 | 5,53e-5 | 2,60e-6 | 0 | 853 ms | 10,4 ms |
| fp32 | 512 | GPU | 81/81 | (dato truncado en la información disponible) | (dato truncado) | (dato truncado) | (dato truncado) | (dato truncado) | (dato truncado) |

Mediciones en Mac (Apple M4 Max), macOS 27.0 build 26A428, coreai-build 3600.83.1, `.aimodel` JIT, 2026-09-23. Cada fila corresponde a las 201 filas de su ventana por el pipeline completo (`main` → features de host → `act`), 3 ejecuciones por fila y luego 40 preguntas en caliente; el tiempo en caliente es una pregunta completa, incluyendo E/S de NumPy. La opción `cpu_only` es la de paridad y sus milisegundos se tomaron con otros trabajos usando la CPU de la máquina: son valores de referencia, no una afirmación de velocidad.

En iPhone 17 Pro (GPU, 2026-09-23), las 201 filas de pregunta a ventana de 256 tokens quedan dentro de 1e-3 respecto a las probabilidades del editor, con 53 ms de mediana por decisión excluyendo la tokenización.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 5,2 GB; los pesos son 321.908.998 parámetros en F16 (variante `wfp16`) o FP32 (variante `fp32`). No se detalla el consumo de memoria en ejecución.
- GPU recomendadas: Apple Silicon (medido en Apple M4 Max); también ejecutable en iPhone 17 Pro. No hay datos para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon y en iPhone 17 Pro; no hay datos sobre otras GPU de consumo.
- Opciones de despliegue: Core AI (iOS 27 / macOS 27) mediante bundles `.aimodel` y llamadas a `AIModel`; exportación con `coreai-torch` (`coreai.llm.export`). Existe un port LiteRT en `litert-community/Laya-Multilingual-LiteRT`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,1 ms (wfp16, S=256, GPU) y 19,5 ms (wfp16, S=512, GPU) de mediana en caliente por pregunta completa en M4 Max; 10,4 ms en fp32 S=256; 53 ms por decisión en iPhone 17 Pro (sin tokenización). Carga del bundle: 570 ms (wfp16 S=256), 589 ms (wfp16 S=512), 853 ms (fp32 S=256). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya-Multilingual-CoreAI | 321.908.998 | 256 o 512 tokens | Encoder de decisión tipada (choice/score/noul) | Apache-2.0 | Hugging Face (bundle `.aimodel`), CoreAI-Model-Zoo |
| `convaiinnovations/laya` (base) | No disponible en la información | No disponible | Modelo de decisión tipada (origen del export) | Apache-2.0 | Hugging Face |
| `litert-community/Laya-Multilingual-LiteRT` | No disponible | No disponible | Port LiteRT del mismo modelo, con calibración publicada | No disponible en la información | Hugging Face |
| Modelos de decisión previos en CoreAI-Model-Zoo | No disponible | No disponible | Modelos de lenguaje leídos tras un prefill | No disponible | CoreAI-Model-Zoo |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un generador: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; solo responde preguntas tipadas.
- Ventana limitada a 256 o 512 tokens; el estado se trunca por la derecha y las opciones están limitadas a 48 tokens cada una.
- Idiomas soportados: multilingüe, inglés y japonés; no hay datos sobre cobertura en castellano.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea cuando la confianza es baja; la cabeza `act` está pensada para detectar esos casos.
- La calibración publicada proviene del port LiteRT (`temperature`, `temperature_by_options`) y se aplica en el host; sin ella, las probabilidades no están calibradas.
- La ejecución está ligada a Core AI en iOS 27 / macOS 27 y a Apple Silicon; no hay soporte documentado para otras plataformas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base pertenece a `convaiinnovations/laya` y conviene verificar sus condiciones adicionales.
- El repositorio ocupa 5,2 GB, lo que puede ser relevante para despliegues con espacio limitado.
- Los tiempos `cpu_only` son valores de referencia tomados con la CPU compartida, no una afirmación de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Laya-Multilingual-CoreAI
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Port LiteRT: https://huggingface.co/litert-community/Laya-Multilingual-LiteRT
- Zoo card, receta y transcripción de gates: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/laya-multilingual/README.md
- CoreAI-Model-Zoo: https://github.com/john-rocky/coreai-model-zoo
- DeviceMark (leaderboard on-device): https://devicemark.github.io/
