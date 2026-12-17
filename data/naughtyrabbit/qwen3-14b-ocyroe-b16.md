# naughtyrabbit/Qwen3-14B-Ocyroe-b16

## Resumen

Qwen3-14B-Ocyroe-b16 es un modelo borrador (*draft model*) para decodificación especulativa basada en árboles, diseñado para acelerar la inferencia de `Qwen/Qwen3-14B`. Lo desarrolla el autor de Hugging Face `naughtyrabbit` en el marco del método Ocyroe (*Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding*), publicado en arXiv:2612.26162. No es un modelo de chat: es un componente auxiliar que propone árboles de tokens candidatos que el modelo objetivo verifica en paralelo.

El modelo tiene 1.841.984.768 parámetros (1,84B) en BF16 (3,68 GB) y se construye sobre un backbone Qwen3 de 5 capas inicializado desde `deepseek-ai/dflash_qwen3_14b_block7`, al que se añade una cabeza condicional GRU inicializada a cero. Soporta `block_size=16` con un árbol por defecto de 32 nodos. Su relevancia radica en que reporta aceleraciones de hasta 4,12× frente a decodificación autorregresiva en MATH-500 sobre una sola H100, con longitudes aceptadas (τ) de hasta 6,48 tokens.

La licencia es Apache-2.0 y los pesos se distribuyen en safetensors. El modelo está pensado para integrarse en SGLang y en el repositorio de Ocyroe, no para uso directo como generador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 de 5 capas con doble cabeza DominoTree (cabeza base + cabeza condicional GRU, `gru_hidden_dim=1024`, `emb_dim=256`) |
| Parametros totales | 1.841.984.768 (1,84B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (heredados del modelo objetivo Qwen3-14B, no documentados en la ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-14B (modelo objetivo) |
| Inicializacion | deepseek-ai/dflash_qwen3_14b_block7 + cabeza GRU a cero |
| Block size / arbol | `block_size=16`, arbol por defecto de 32 nodos |
| Checkpoint seleccionado | Paso 31.000 (`val_advance=5.99`, `val_kl=1.54`) |
| Tamano del repo | 3,7 GB |

## Arquitectura y entrenamiento

El modelo es un borrador de 5 capas Qwen3 con una arquitectura de doble cabeza denominada DominoTree: una cabeza base y una cabeza condicional GRU con dimensión oculta 1.024 y dimensión de embedding 256. La cabeza GRU se inicializa a cero para no perturbar el backbone al arrancar el entrenamiento. El backbone procede de `deepseek-ai/dflash_qwen3_14b_block7`, un checkpoint de borrador ya entrenado para Qwen3-14B.

El entrenamiento destila conjuntamente ambas cabezas a partir de distribuciones suaves del modelo objetivo sobre trayectorias completas de razonamiento (*thinking*), con 49.965 trayectorias de entrenamiento y 1.999 de validación. El modo evaluado es *thinking*, con temperatura 1,0 y concurrencia 1. El checkpoint publicado corresponde al paso 31.000, seleccionado por `val_advance=5.99` y `val_kl=1.54`. La innovación principal es el árbol de borrador verificado a lo largo de horizontes largos de decodificación especulativa, que permite aceptar secuencias más largas que un borrador autorregresivo convencional.

## Capacidades

- Generación de árboles de tokens candidatos para decodificación especulativa sobre Qwen3-14B.
- Verificación conjunta mediante doble cabeza (base + GRU condicional) para proponer ramas condicionadas por la ruta.
- Soporte de modo *thinking* (trayectorias de razonamiento largas), que es el modo con el que se entrenó y evaluó.
- Integración con SGLang y con el repositorio Ocyroe para despliegue en servidor.
- Aceleración de tareas de razonamiento matemático, código y agentes SWE (según los benchmarks reportados).
- No es un modelo de propósito general: no genera respuestas finales por sí mismo, solo borradores que el modelo objetivo valida.
- Capacidades multilingües: no documentadas de forma específica; dependen del modelo objetivo Qwen3-14B.

## Casos de uso

- Servicio de inferencia de Qwen3-14B en producción: desplegar el borrador junto al modelo objetivo en SGLang para reducir la latencia por token en cargas de razonamiento, con aceleraciones reportadas de 2,91× a 4,12× según benchmark.
- Razonamiento matemático de largo horizonte: en MATH-500, AIME 2024 y AIME 2025 el modelo alcanza 361,5, 324,3 y 331,9 tok/s respectivamente, adecuado para pipelines que resuelven problemas con cadenas de pensamiento extensas.
- Generación de código asistida: en LiveCodeBench v6 reporta 295,1 tok/s (3,44× frente a AR), útil en asistentes de código que necesitan baja latencia interactiva.
- Agentes de resolución de incidencias software: en SWE-bench (replay) alcanza 255,6 tok/s (3,00× frente a AR), aplicable a agentes que iteran sobre repositorios con muchas llamadas al modelo.
- Evaluación de preguntas científicas de opción múltiple: en GPQA-Diamond reporta 254,5 tok/s (2,91× frente a AR, τ=4,52), para pipelines de QA técnica con verificación.
- Investigación en decodificación especulativa: el modelo sirve como referencia reproducible para comparar árboles de borrador frente a borradores autorregresivos o DSpark, con código y configuración públicos en el repositorio Ocyroe.
- Reducción de coste en clústeres GPU: al multiplicar el throughput por 3-4× sobre una H100, permite servir más peticiones por GPU sin cambiar el modelo objetivo.

## Benchmarks y rendimiento

Evaluación en una sola H100, modo *thinking*, T=1,0, C=1:

| Benchmark | Throughput (tok/s) | Speedup vs. AR | Speedup vs. DSpark | Longitud aceptada (τ) |
|---|---:|---:|---:|---:|
| MATH-500 | 361,5 | 4,12× | 1,40× | 6,48 |
| AIME 2024 | 324,3 | 3,81× | 1,33× | 5,96 |
| AIME 2025 | 331,9 | 3,93× | 1,36× | 6,15 |
| GPQA-Diamond | 254,5 | 2,91× | 1,18× | 4,52 |
| LiveCodeBench v6 | 295,1 | 3,44× | 1,31× | 5,38 |
| SWE-bench (replay) | 255,6 | 3,00× | 1,24× | 4,77 |

No se han publicado resultados de benchmarks de precisión del modelo objetivo en la información disponible; las métricas son de throughput y longitud aceptada del borrador.

## Requisitos de hardware

- VRAM para el borrador: 3,68 GB en BF16 (1,84B parámetros). Debe sumarse a la VRAM del modelo objetivo Qwen3-14B, que no se detalla en la ficha.
- GPU recomendadas: la evaluación se realizó en una sola H100. No se documentan pruebas en A100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: el borrador por sí solo ocupa menos de 4 GB en BF16, pero el requisito real depende del modelo objetivo Qwen3-14B y del motor de inferencia.
- Opciones de despliegue: SGLang (etiqueta del repo) y el repositorio Ocyroe (`scripts/evaluate.py` con configuración `ae/configs/models/qwen3-14b.toml`, método `ocyroe`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 254,5-361,5 tok/s según benchmark en H100 con T=1,0 y C=1; no se reportan latencias por petición ni pruebas con concurrencia mayor que 1.

## Comparativa con modelos similares

| Modelo | Objetivo | Modo | Parámetros | MATH-500 (H100, T=1) | Licencia |
|---|---|---|---:|---|---|
| Qwen3-4B-Ocyroe-b16 | Qwen3-4B | Thinking | 588M | 644,3 tok/s (2,89× AR, τ=6,41) | Apache-2.0 |
| Qwen3-4B-Ocyroe-NonThinking-b16 | Qwen3-4B | Non-thinking | 588M | 909,2 tok/s (3,92× AR, τ=8,67) | Apache-2.0 |
| Qwen3-8B-Ocyroe-b16 | Qwen3-8B | Thinking | 1,10B | 524,0 tok/s (3,58× AR, τ=6,46) | Apache-2.0 |
| Qwen3-14B-Ocyroe-b16 (este) | Qwen3-14B | Thinking | 1,84B | 361,5 tok/s (4,12× AR, τ=6,48) | Apache-2.0 |

Frente a DSpark, el otro método de referencia en la evaluación, este borrador reporta entre 1,18× y 1,40× de mejora en throughput según benchmark. No se dispone de datos de otros borradores comparables (por ejemplo, borradores EAGLE o Medusa para Qwen3-14B) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere Qwen3-14B y un motor compatible (SGLang/Ocyroe) para producir texto final.
- Entrenado y evaluado en modo *thinking*; el rendimiento en modo no-thinking para este tamaño no está documentado (sí existe una variante NonThinking para Qwen3-4B).
- Las métricas reportadas son de throughput y longitud aceptada, no de calidad de las respuestas; la calidad final depende del modelo objetivo.
- Evaluación limitada a una sola H100, temperatura 1,0 y concurrencia 1; el comportamiento con lotes grandes o mayor concurrencia no está documentado.
- Longitud de contexto del borrador no disponible; depende de la configuración del modelo objetivo y del motor.
- Idiomas soportados no documentados de forma explícita.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy incipiente, lo que implica menor validación comunitaria.
- Licencia Apache-2.0 permite uso comercial, pero el modelo objetivo Qwen3-14B tiene sus propios términos que deben verificarse por separado.
- Riesgo de alucinación: no aplica directamente al borrador, pero los borradores incorrectos reducen la longitud aceptada y, en configuraciones mal ajustadas, pueden degradar el throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naughtyrabbit/Qwen3-14B-Ocyroe-b16
- Colección Ocyroe: https://huggingface.co/collections/naughtyrabbit/ocyroe-6b222710b5da0b60e4f001a9
- Modelo objetivo Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Backbone de inicialización: https://huggingface.co/deepseek-ai/dflash_qwen3_14b_block7
- Repositorio Ocyroe: https://github.com/hzeng2000/Ocyroe
- Paper: https://arxiv.org/abs/2612.26162
- Variante Qwen3-4B-Ocyroe-b16: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-b16
- Variante Qwen3-4B-Ocyroe-NonThinking-b16: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-NonThinking-b16
- Variante Qwen3-8B-Ocyroe-b16: https://huggingface.co/naughtyrabbit/Qwen3-8B-Ocyroe-b16
