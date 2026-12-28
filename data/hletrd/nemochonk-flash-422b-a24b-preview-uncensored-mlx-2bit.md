# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit es una cuantizacion en 2 bits para MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, un modelo de lenguaje de tipo mezcla de expertos (MoE) con arquitectura Mistral Large 5 y 422,1 mil millones de parametros totales, de los cuales 24,1 mil millones estan activos. Lo publica el usuario hletrd sobre el trabajo original de la familia Mistral 5 (NemoChonk), un modelo de vision-lenguaje con capacidad de recibir texto e imagen y generar texto, con una ventana de contexto de 1 millon de tokens.

Esta version concreta es una cuantizacion MLX de 2 bits pensada para ejecutarse en Apple Silicon con 128 GB de memoria unificada, lo que reduce de forma notable el requisito de hardware frente a las 8xH100 o 4xH200 recomendadas por el modelo original. El modelo base esta "uncensored", es decir, con la alineacion de rechazo reducida mediante tecnicas de abliteration: segun la model card, los rechazos pasaron de 24/24 a 1/24 en HarmBench y a 0/12 en XSTest, con una divergencia KL de 0,0187 respecto al original.

Su relevancia ahora es que permite ejecutar un modelo de 422B parametros en un Mac con memoria unificada, aunque a costa de una degradacion medible de fidelidad (KL medio 0,3176, Top-1 del 81,2% frente a 95,1% en la cuantizacion de 4 bits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral Large 5 (mezcla de expertos, transformer) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2-bit (MLX), repo de 125,4 GB; existen variantes 3-bit y 4-bit |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | safetensors + MLX, tokenizer tekken.json |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |
| Tokenizer | n4-v6 (~262k vocabulario), tekken.json |
| Hardware recomendado del original | 8xH100, 4xH200, 2xB200 o 2xB300 |
| Tamano del repo | 125,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mistral Large 5 de mezcla de expertos con 422,1B parametros totales y 24,1B activos, con un tokenizer de ~262k entradas (n4-v6) y capacidad multimodal de entrada texto-imagen. El modelo original fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition, segun la model card filtrada del modelo base. Incluye multiples niveles de esfuerzo de razonamiento (low, high, max) que permiten intercambiar tiempo de respuesta por precision por peticion.

El modelo concreto que nos ocupa es una cuantizacion post-entrenamiento a 2 bits en formato MLX realizada por hletrd sobre la variante "uncensored/abliterated" del base. La model card reporta que la abliteration redujo los rechazos de 24/24 a 1/24 en HarmBench y a 0/12 en XSTest, con una KL de 0,0187 respecto al original antes de cuantizar. La cuantizacion a 2 bits introduce degradacion adicional: KL medio de 0,3176 (WikiText-2: 0,4435; chat: 0,1604; prose retenida: 0,3488) y una coincidencia Top-1 del 81,2% frente al modelo MXFP4 + BF16 original. Detalles de datos de entrenamiento (numero de tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Entrada multimodal: imagenes y texto como entrada, texto como salida.
- Codigo y workloads agenticos de multiples pasos, segun la model card del base.
- Uso de herramientas (tool calling / function calling) en flujos agenticos.
- Tareas de largo horizonte y documentos extensos gracias a la ventana de 1M tokens.
- Soporte multilingue en 48 idiomas, incluido castellano.
- Modo de razonamiento controlable por peticion (campo `reasoning_effort`).
- Ejecucion en Apple Silicon mediante MLX (loader propio `mlx_mistral_large5`).

## Casos de uso

- Copiloto de codigo y agentes: el modelo soporta tool calling y tareas de varios pasos; con 1M de contexto puede mantener sesiones agenticas largas y descomponer tareas en pasos explicitos.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar contratos, informes o libros completos en una sola pasada sin chunking agresivo.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y, al estar abliterado, menor tasa de rechazos ante consultas variadas.
- Analisis de imagenes en local: al admitir entrada texto-imagen, puede usarse para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un Mac con memoria unificada.
- Desarrollo en portatil Apple Silicon: es una de las pocas opciones que permite ejecutar un modelo de 422B en un Mac con 128 GB de memoria unificada, util para prototipado y trabajo offline.
- Investigacion en seguridad/alineacion: por su naturaleza uncensored y su tamano, sirve para estudiar tasas de rechazo, red-teaming y efectos de la abliteration.
- Evaluacion de cuantizaciones: las variantes 2/3/4-bit publicadas permiten comparar precision y memoria para elegir un punto de operacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion y de la abliteration:

| Metrica | Valor |
|---|---|
| Rechazos HarmBench (antes -> despues de abliteration) | 24/24 -> 1/24 |
| Rechazos XSTest | 0/12 |
| KL respecto al original (abliteration) | 0,0187 |

Metricas de fidelidad de las cuantizaciones MLX:

| Pesos | Tamano (GB) | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 2-bit | 125,390 | 0,3176 | 0,4435 | 0,1604 | 0,3488 | 81,2% |
| MLX 3-bit | 198,480 | 0,0685 | 0,0923 | 0,0342 | 0,0790 | 91,2% |
| MLX 4-bit | 236,530 | 0,0187 | 0,0192 | 0,0155 | 0,0213 | 95,1% |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: ~125,4 GB de pesos en 2 bits; requiere aproximadamente 128 GB de memoria unificada segun la model card.
- GPU recomendadas para el modelo original: 8xH100, 4xH200, 2xB200 o 2xB300 (segun especificaciones de Mistral 5 Flash Preview).
- Consumer GPU: no cabe en una RTX 4090 de 24 GB; su objetivo es Apple Silicon de alta capacidad (Mac Studio/Mac Pro con 128 GB o mas).
- Opciones de despliegue: MLX con el loader incluido `mlx_mistral_large5`; `mlx-lm` aun no soporta este modelo segun la model card. No hay soporte mencionado para vLLM/llama.cpp/Ollama.
- Dependencias: `mlx`, `mistral-common`, `huggingface-hub`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este (NemoChonk Flash 2-bit MLX) | 422,1B | 24,1B | 1M | Top-1 81,2%; KL 0,3176 | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX) |
| NemoChonk Flash 3-bit MLX | 422,1B | 24,1B | 1M | Top-1 91,2%; KL 0,0685 | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX) |
| NemoChonk Flash 4-bit MLX | 422,1B | 24,1B | 1M | Top-1 95,1%; KL 0,0187 | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX) |
| NemoChonk Flash Preview Uncensored (base) | 422,1B | 24,1B | 1M | referencia | Mistral 5 Ecosystem Open-Weight | Hugging Face |

Otras alternativas de otros fabricantes no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion 2-bit agresiva: degradacion considerable (KL medio 0,3176, Top-1 81,2%); la model card recomienda implicitamente 3-bit o 4-bit si la precision es critica.
- Estado "uncensored/abliterated": reduce la alineacion de seguridad (rechazos HarmBench 1/24), puede producir contenido sensible y no es apta para entornos con requisitos de moderacion.
- Riesgo de alucinacion: especialmente acentuado por la cuantizacion 2 bits; requiere validacion sobre tareas factuales.
- Licencia: Mistral 5 Ecosystem Open-Weight License; conviene revisar `LICENSE.md` antes de uso comercial o redistribucion.
- Modelo "Preview": la propia documentacion indica que no esta disenado para diagnostico medico, asesoria legal ni decisiones de alto riesgo sin revision humana.
- Soporte experimental: `mlx-lm` aun no soporta el modelo; se requiere el loader propio, lo que introduce fragilidad en produccion.
- Requisito de hardware alto: ~128 GB de memoria unificada; no es viable en GPU consumer.
- Datos de entrenamiento y benchmarks estandar no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Modelo base (uncensored): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Variante 3-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Variante 4-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Informe de benchmarks (BENCHMARKS.md en el repo): https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/resolve/main/BENCHMARKS.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
