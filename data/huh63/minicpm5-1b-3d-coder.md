# hUh63/MiniCPM5-1B-3D-Coder

## Resumen

MiniCPM5-1B-3D-Coder (v2) es un modelo de generación de código especializado en crear páginas HTML autónomas con Three.js que renderizan un activo 3D low-poly y permiten exportarlo como archivo GLB válido. Lo publica el usuario hUh63 en Hugging Face bajo licencia Apache-2.0, y parte del checkpoint XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled.

La arquitectura es LlamaForCausalLM con 1.080.632.832 parámetros, 24 capas, dimensión oculta 1536, atención GQA 16/2, vocabulario de 130.560 tokens y contexto de 131.072 tokens. El modelo se entrenó con SFT mediante LoRA y un ajuste posterior con DPO (aunque este último se revirtió al checkpoint de SFT), sobre un total de 158.973.894 tokens en 76.300 filas.

Su relevancia radica en que demuestra que un modelo de 1.080 millones de parámetros puede resolver una tarea de generación de código 3D verificable en navegador (12/12 páginas de activos exportaron GLB válido en Chromium headless) sin degradar capacidades generales, gracias a una puerta de no-regresión medida con PPL neutral, MMLU y ReasoningGym.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA 16/2) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF con cuantización mixta a 4.795 bpw (652,8 MB); también safetensors |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Capas | 24 |
| Dimensión oculta | 1536 |
| Vocabulario | 130.560 tokens |
| Tokenizer y chat template | los del modelo base, sin cambios |
| EOS requeridos en generación | `</s>` (id 1) y `<|im_end|>` (id 130073) |
| Tamaño del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de la familia Llama (LlamaForCausalLM), con 24 capas, dimensión oculta de 1536, atención con GQA 16/2 y vocabulario de 130.560 tokens. Hereda el tokenizer y la plantilla de chat del modelo base sin modificaciones.

El entrenamiento se realizó íntegramente en CPU (un runner de 24 núcleos y 48 GiB, sin CUDA disponible) con pesos en bf16. La fase de SFT empleó LoRA con r=32, α=64 y dropout 0.05 sobre las siete proyecciones lineales (22.413.313 parámetros entrenables), learning rate 1e-4, AdamW, grad-clip 1.0, longitud de secuencia 512 y batch efectivo de 24 ventanas por paso. Se ejecutaron 449 pasos de optimizador (5.517.312 tokens) en 307 minutos, con pérdida de 1,6549 a 1,2888 y NLL de validación 3D de 1,4953 a 0,9483. La fase de DPO comparó cadenas de razonamiento originales frente a otras infladas con hedging o repetición (372 pares, 122 pasos, β=0.1, lr 5e-6), pero se revirtió al checkpoint de SFT porque el NLL de validación 3D empeoraba (0,87943 a 0,88065). Los pesos publicados son solo de SFT.

Los datos de entrenamiento suman 158.973.894 tokens en 76.300 filas, de las cuales 75.790 se usaron para entrenar y 510 son de validación oficial. La composición es: `gen_threejs` (50.000 filas, 57,6 %), `threejs_glb` (3.807 filas, 19,7 %), `threejs_scene` (1.849 filas, 11,5 %), `coding` (3.207 filas, 6,8 %), `reasoninggym` (14.253 filas, 3,5 %), `v41_flash_1214` (241 filas, 0,5 %) y `neutral_lm` (2.943 filas, 0,3 %). Se añadieron 50.000 muestras cortas generadas (CSS ≤ 8 líneas, JS 81 % de los tokens) para compensar la longitud mediana de 7.484 tokens de las respuestas reales. Las sondas neutrales (wikitext-2, Wikipedia en chino, MMLU test, HumanEval, ReasoningGym) se tomaron de corpus ausentes del entrenamiento. La versión v2 corrige los fallos de v1: el muestreo de ventanas solo cubría los primeros 512 tokens (el bloque ``), se descartaba el bloque de razonamiento de los datasets 3D y no había datos con respuesta verificable. Se aplicó un peso de pérdida ×0,3 a tokens de hedging y repetición, y se estableció una puerta de no-regresión (PPL neutral +3 %, MMLU −2 puntos, ReasoningGym) que aborta la publicación si se degrada alguna capacidad general.

## Capacidades

- Generación de código Three.js: produce páginas HTML autónomas con un botón "Export GLB" que descarga un binario glTF válido.
- Generación de activos 3D low-poly y escenas Three.js renderizables con WebGL.
- Razonamiento con cadena de pensamiento (etiquetas think), entrenado explícitamente sobre el bloque de razonamiento de los datasets 3D.
- Generación de código general (dataset `coding` de 10,78 millones de tokens) y tareas de razonamiento verificable (ReasoningGym).
- Conversación multi-turno con la plantilla de chat del modelo base.
- Capacidad multilingüe limitada a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Generación de escenas 3D para prototipado web: a partir de una petición de una línea, el modelo produce una página HTML con Three.js que renderiza un activo low-poly y permite exportarlo como GLB, útil para maquetas rápidas en un navegador.
- Herramientas de autoría de activos 3D en pipelines internos: el GLB exportado puede alimentar visores, editores o motores de juego sin modelado manual, dado que 12/12 páginas de activos de entrenamiento exportaron GLB válido en Chromium headless.
- Generación de escenas Three.js con WebGL: 4/4 páginas de escena de entrenamiento renderizaron sin errores de JavaScript, lo que permite usarlo para demos interactivas o catálogos de producto.
- Asistente de código para desarrolladores web: el dataset `coding` (3.207 filas, 10,78 millones de tokens) y el DPO de cadenas de razonamiento lo hacen apto para completar fragmentos de JavaScript y HTML.
- Despliegue en portátil o entornos sin GPU: el GGUF mixto de 4.795 bpw ocupa 652,8 MB, por lo que puede ejecutarse en CPU con llama.cpp u Ollama para prototipado local.
- Evaluación de razonamiento verificable: el modelo mejora la tasa de respuesta exacta en ReasoningGym de 5/60 a 13/60, lo que lo hace útil como base para tareas con respuesta comprobable.
- Generación de contenido en inglés y chino: soporta ambos idiomas con PPL neutral medido (25,806 en inglés y 24,063 en chino tras SFT).

## Benchmarks y rendimiento

Resultados medidos por el autor en la misma máquina (base vs. tras SFT vs. final):

| Prueba | Base | Tras SFT | Final |
|---|---:|---:|---:|
| NLL de validación 3D (32 ventanas fijas, semilla 777) | 1,33775 | 0,87943 | 0,87943 |
| PPL neutral, inglés (wikitext-2) | 36,138 | 25,806 | 25,806 |
| PPL neutral, chino (zhwiki) | 25,099 | 24,063 | 24,063 |
| MMLU, 100 preguntas | 45/100 | 45/100 | 45/100 |
| ReasoningGym respuesta exacta, 60 tareas | 5/60 | 13/60 | 13/60 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que el GGUF mixto de 4.795 bpw ocupa 652,8 MB y que el modelo es "suficientemente pequeño para un portátil".
- GPU recomendadas: no disponible; el entrenamiento se realizó en CPU (24 núcleos, 48 GiB), lo que sugiere que la inferencia también es viable en CPU.
- Cabe en GPU de consumo: sí, por el tamaño del GGUF (652,8 MB) y los 1.080 millones de parámetros; no se especifican modelos concretos de GPU.
- Opciones de despliegue: transformers, llama.cpp, Ollama y text-generation-inference (tags del repositorio); también endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled comparte arquitectura (LlamaForCausalLM, 1.080.632.832 parámetros, 24 capas, contexto 131.072, Apache-2.0) y tokenizer, pero no se han publicado comparativas de rendimiento frente a otros modelos de generación de código 3D.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos específicos más allá de las limitaciones de idioma (inglés y chino).
- Riesgo de alucinación: el modelo puede generar código Three.js que no funcione; la verificación en navegador se realizó sobre muestras de entrenamiento (12/12 activos y 4/4 escenas), no sobre salidas arbitrarias.
- Limitaciones de contexto o idioma: solo inglés y chino; el contexto de 131.072 tokens es el del modelo base, pero el entrenamiento usó secuencias de 512 tokens, por lo que el rendimiento en contextos largos no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datasets tienen sus propias licencias que deben revisarse.
- Caveats para producción: es obligatorio pasar ambos EOS (`</s>` = 1 y `<|im_end|>` = 130073) en generación; los pesos publicados son solo de SFT (el DPO se revirtió); el modelo es una reentrenamiento de v1 y la versión anterior tenía 0 de 7 generaciones funcionales, por lo que conviene fijar la versión v2; el rendimiento general (MMLU 45/100) es modesto y el modelo está especializado en 3D, no en tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-3D-Coder
- Modelo base: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Dataset ccore/ThreeJS-3D-GLB-Assets: https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets
- Dataset ccore/ThreeJS-3D-Scenes-v2: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
- Dataset Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset AJ-Gonzalez/deepseek-4.1-1214-250x-plus-sec: https://huggingface.co/datasets/AJ-Gonzalez/deepseek-4.1-1214-250x-plus-sec
- Dataset nvidia/Nemotron-RL-ReasoningGym-v1: https://huggingface.co/datasets/nvidia/Nemotron-RL-ReasoningGym-v1
