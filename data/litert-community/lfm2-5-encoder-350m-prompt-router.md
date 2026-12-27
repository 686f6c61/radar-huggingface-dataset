# litert-community/LFM2.5-Encoder-350M-Prompt-Router

## Resumen

LFM2.5-Encoder-350M-Prompt-Router es un modelo encoder de 350 millones de parámetros desarrollado por LiquidAI, especializado en enrutamiento zero-shot de prompts: dado un texto y un conjunto de categorías o "carriles" definidos en lenguaje natural, el modelo puntúa el prompt contra cada carril y devuelve una distribución de probabilidad. Esta versión concreta, publicada por la comunidad litert-community, es una conversión a LiteRT (`.tflite`) del modelo original para inferencia en dispositivo (on-device) en móviles y equipos de escritorio.

El modelo resuelve un problema práctico de enrutamiento en pipelines de IA: clasificar la intención de un prompt para dirigirlo al agente, modelo o herramienta adecuados sin entrenar un clasificador específico. Al aceptar las categorías como texto libre, permite definir los carriles en tiempo de inferencia en lugar de en tiempo de entrenamiento, con hasta 8 carriles simultáneos y dos ventanas de contexto (128 y 512 tokens).

Su relevancia actual radica en su despliegue: el archivo int8 (`wi8fc`) de 365 MB ejecuta una pasada completa en CPU, lo que lo hace viable en móviles (iPhone 17 Pro: 145 ms en `route_512`) y equipos de escritorio (Apple M4 Max: 34,5 ms en `route_128`). La versión fp16 (713 MB) está destinada a CPU de escritorio y NPU Snapdragon (Hexagon). La licencia es LFM 1.0 (tipo `other`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (basado en LiquidAI/LFM2.5-Encoder-350M-Prompt-Router) |
| Parametros totales | 350 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 o 512 tokens (dos firmas: `route_128` y `route_512`) |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`, 365 MB) y fp16 (713 MB) |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (`other`, con archivo LICENSE en el repo) |
| Formato de pesos | LiteRT / TFLite (`.tflite`); tokenizer en `tokenizer.json` |
| Pipeline | text-classification |
| Libreria | litert |
| Tamano del repo | 3.1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder de 350 M de parámetros, derivado de LiquidAI/LFM2.5-Encoder-350M-Prompt-Router y cuantizado a LiteRT. La conversión produce dos artefactos: un modelo int8 dynamic-range (`wi8fc`), donde las capas lineales y el embedding están en int8 y las convoluciones en float, y un modelo fp16 con pesos en fp16 y cómputo float. La familia LFM2 de LiquidAI se caracteriza por arquitecturas híbridas; en esta variante concreta se emplea un encoder con dos vistas.

La interfaz admite dos firmas, `route_128` y `route_512` (S = 128 o 512, batch 1, padding por la derecha y hasta 8 carriles). Cada pasada recibe `input_ids` en el formato `Categories:\n- <carril 1>\n- <carril 2>...\n\nText:\n<prompt>`, una `attention_mask` binaria y dos matrices de pesos para pooling por media: `text_pool` (los tokens del prompt) y `category_pool` (los tokens de cada carril). La salida es un vector de 8 logits, uno por carril; la softmax se aplica solo sobre los N carriles reales, porque las filas de pooling a cero generan un logit de sesgo constante que debe ignorarse. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación zero-shot de prompts en carriles definidos por texto libre (hasta 8 carriles simultáneos).
- Enrutamiento de intención hacia agentes, modelos o herramientas en pipelines de LLM.
- Puntuación completa del prompt contra todos los carriles en una sola pasada de CPU.
- Salida probabilística interpretable (softmax sobre los carriles reales).
- Ejecución on-device en Android, iOS y CPU de escritorio mediante LiteRT.
- Dos ventanas de contexto seleccionables (128 y 512 tokens) para equilibrar latencia y longitud del texto.
- No dispone de generación de texto redes libre, tool calling ni razonamiento multi-paso más allá del que aporta el propio prompt.

## Casos de uso

- Enrutamiento de consultas en un asistente multiagente: el modelo lee el prompt del usuario y asigna un carril ("coding question", "travel planning", "medical advice", "small talk") con una probabilidad, y el orquestador envía la petición al agente correspondiente sin entrenar un clasificador específico.
- Filtrado previo de seguridad: definir carriles como "petición legítima" o "petición sensible" para derivar el tráfico a revisión humana antes de llegar al modelo principal.
- Aplicaciones móviles sin conexión: la versión int8 ejecuta `route_128` en 34,5 ms en un M4 Max y `route_512` en 145 ms en un iPhone 17 Pro, lo que permite clasificar intención localmente sin enviar el prompt a la nube.
- Triaje de tickets de soporte: clasificar la consulta entrante en carriles como "facturación", "acceso a cuenta" o "error técnico" con una sola pasada de CPU para asignarla a la cola adecuada.
- Selección de modelo en un enrutador de inferencia: puntuar si un prompt requiere un modelo grande de razonamiento, uno pequeño de generación rápida o una herramienta externa, minimizando coste de cómputo.
- Clasificación de contenido en tiempo real en dispositivos de borde: etiquetar mensajes de chat o comentarios en un dispositivo con XNNPACK sin depender de un servicio en la nube.
- Investigación de intención en logs: procesar lotes de prompts históricos con los carriles definidos ad hoc para analizar la distribución de intenciones de un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se publican mediciones de rendimiento de inferencia con el archivo int8 (`wi8fc`) en CPU:

| Dispositivo | Hilos | `route_128` | `route_512` |
|---|---|---|---|
| Apple M4 Max (macOS) | 8 | 34,5 ms | 112,3 ms |
| iPhone 17 Pro | 6 | no medido | 145 ms |

Las cifras de Mac corresponden a la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 (XNNPACK) y la máquina en reposo. La cifra de iPhone procede de la comprobación en dispositivo con la API C de TFLite.

## Requisitos de hardware

- **VRAM/RAM estimada**: el archivo int8 ocupa 365 MB en disco y un espacio de memoria comparable en ejecución, apto para móviles; el fp16 ocupa 713 MB y está pensado para CPU de escritorio y NPU Snapdragon (Hexagon, compilado AOT).
- **GPU recomendadas**: no se documenta uso de GPU; el modelo se ejecuta en CPU con XNNPACK y en la NPU Hexagon de Snapdragon.
- **GPU de consumidor**: no aplica; el despliegue es exclusivamente en CPU o NPU.
- **Opciones de despliegue**: LiteRT (`ai-edge-litert`), TFLite C API y SignatureRunner de LiteRT en Android/iOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 34,5 ms en `route_128` y 112,3 ms en `route_512` en Apple M4 Max; 145 ms en `route_512` en iPhone 17 Pro. No se publica throughput en lote.
- **Requisitos de software**: `ai-edge-litert`, `numpy`, `tokenizers<1` y `huggingface_hub`.

## Comparativa con modelos similares

No se han encontrado en la información disponible alternativas directamente comparables de enrutamiento zero-shot en formato LiteRT. Como referencia de la misma familia y problema:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/LFM2.5-Encoder-350M-Prompt-Router (este) | 350 M | 128 / 512 tokens | LiteRT int8 y fp16 | LFM 1.0 | Hugging Face, 388 descargas |
| LiquidAI/LFM2.5-Encoder-350M-Prompt-Router | 350 M | no disponible | pesos originales (safetensors) | LFM 1.0 | Hugging Face |

No se dispone de modelos comparables de otras familias con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: es un encoder clasificador y devuelve logits por carril, no respuestas.
- Las filas de `category_pool` a cero producen un logit de sesgo constante que hay que descartar aplicando la softmax solo a los N carriles reales; si no se hace, las probabilidades quedan sesgadas.
- El máximo de carriles es 8 y el texto total (categorías más prompt) debe caber en 128 o 512 tokens según la firma; se lanza un error si se excede.
- La cuantización int8 dynamic-range puede degradar la separación entre carriles con textos ambiguos o muy cortos; no se han publicado evaluaciones de precisión.
- No hay datos sobre sesgos, idiomas soportados ni cobertura multilingüe.
- La licencia LFM 1.0 es de tipo `other`: debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- La versión fp16 presenta límites de memoria en CPU de móvil por la descarga fp32 por firma de XNNPACK; en móviles debe emplearse el archivo int8.
- La model card está incompleta en la información disponible (no constan datos de entrenamiento, evaluación ni composición del dataset).

## Enlaces

- [litert-community/LFM2.5-Encoder-350M-Prompt-Router en Hugging Face](https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Prompt-Router)
- [Modelo base: LiquidAI/LFM2.5-Encoder-350M-Prompt-Router](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Prompt-Router)
- [Demo Space de prompt routing](https://huggingface.co/spaces/LiquidAI/prompt-routing)
- [Licencia LICENSE en el repositorio](https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Prompt-Router/blob/main/LICENSE)
