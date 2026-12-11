# LoNebula/Nebula-2-wide

## Resumen

Nebula-2-wide es un checkpoint candidato de Nebula 2.0, un modelo base de lenguaje para japones e ingles de aproximadamente 78 millones de parametros, desarrollado desde cero por el autor independiente LoNebula (Nebou Rocket). Se trata de un decoder estilo Qwen3 con QK-norm, 16 capas, dimension oculta de 512 y un vocabulario de 64.000 tokens, entrenado sobre unos 8.000 millones de tokens en una sola pasada.

El modelo forma parte de un plan pre-registrado de seleccion de arquitectura (documentado en `docs/n2-plan.md`), en el que se entrenaron varias variantes (deep, wide, mqa) con el mismo presupuesto de computo y se elige la mejor segun una evaluacion de 14 tareas. Nebula-2-wide es la variante "ancha" (mayor dimension oculta en relacion con la profundidad), y su liberacion se decide por la regla fijada en ese plan.

Su relevancia radica en ser un ejemplo de entrenamiento reproducible de un modelo pequeno bilingue japones/ingles con licencia Apache 2.0, pensado para experimentacion, investigacion en modelos de menos de 100M de parametros y despliegue en hardware muy limitado. No es un modelo de proposito general competitivo: su ventana de contexto es de solo 2.048 tokens y su rendimiento en tareas de conocimiento y matematicas es bajo en terminos absolutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 con QK-norm, RMSNorm, activacion SiLU |
| Parametros totales | 77.873.664 (aprox. 78M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; al ser un modelo de 78M es viable cuantizar a 8 y 4 bits con herramientas estandar, aunque no se documenta) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos de arquitectura: 16 capas, hidden size 512, 8 cabezas de atencion (2 KV), head dim 64, FFN de 1.408, vocabulario de 64.000 tokens con embeddings atados (tied).

## Arquitectura y entrenamiento

Nebula-2-wide es un transformer decoder denso de estilo Qwen3 con normalizacion RMSNorm y QK-norm (normalizacion aplicada a queries y keys antes del producto escalar), activacion SiLU y embeddings atados al proyector de salida. La configuracion "wide" prioriza una dimension oculta mayor (512) frente a la variante "deep", manteniendo el mismo presupuesto de parametros (78M frente a 76M).

El entrenamiento se realizo desde cero sobre aproximadamente 8.000 millones de tokens en una sola pasada, con un corpus bilingue con claro sesgo hacia el japones: 55% fineweb-2-edu-japanese, 10% Wikipedia en japones, 30% fineweb-edu en ingles, 2% finemath y 2% Wikipedia en ingles. Se usaron 15.265 pasos con batch de 256 y secuencias de 2.048 tokens, optimizador AdamW con LR pico de 0.003, schedule WSD (1% warmup, 20% decay) y weight decay de 0.1. La funcion de perdida combina entropia cruzada de siguiente token con destilacion de logits desde el checkpoint v15_jaheavy (alpha 0.5, temperatura 2.0), una innovacion destacable para un modelo de este tamano. La perdida de validacion sobre 40.260.174 tokens retenidos es de 2.991 global (3.125 en ingles, 2.918 en japones).

## Capacidades

- Generacion de texto autoregresiva en japones e ingles como modelo base (no afinado para instrucciones).
- Modelado de lenguaje y continuacion de texto con contexto de hasta 2.048 tokens.
- Razonamiento basico y respuesta a preguntas de conocimiento general a nivel de modelo pequeno (MMLU en torno al 27%).
- Capacidades limitadas de matematicas y codigo: GSM8K en torno al 0,5%, sin entrenamiento especifico de codigo documentado.
- Soporte de tool calling / function calling: no disponible (modelo base sin post-entrenamiento).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues limitadas a japones e ingles.
- Capacidad especial: ninguna documentada (sin vision, audio ni modo thinking).

## Casos de uso

- Investigacion en modelos pequenos: sirve como punto de partida reproducible para estudiar el efecto de la forma de la arquitectura (wide frente a deep) con un presupuesto fijo de 8B tokens y licencia permisiva.
- Experimentacion con destilacion de logits: el checkpoint documenta destilacion desde un modelo mayor, lo que permite reproducir y analizar la tecnica en un entorno de menos de 100M de parametros.
- Prototipado de completado de texto en japones: util para generar continuaciones o borradores en dominios educativos y enciclopedicos, dado el peso del corpus japones de fineweb-2-edu y Wikipedia.
- Fine-tuning ligero para tareas concretas: al ser un modelo base de 78M con licencia Apache 2.0, se puede ajustar en una sola GPU de consumo para clasificacion, extraccion o generacion acotada en japones o ingles.
- Despliegue en entornos con recursos minimos: cabe en CPU y en GPU de gama baja, adecuado para demos, pruebas de concepto o entornos embebidos con requisitos de latencia moderados.
- Evaluacion comparativa de modelos diminutos: sirve como linea base en suites como lm-evaluation-harness para contrastar con SmolLM2, MobileLLM o llm-jp en tareas bilingues.
- Generacion de texto educativo en japones: con contexto de 2.048 tokens puede producir parrafos explicativos o resumenes de fragmentos cortos, siempre con revision humana.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13 bajo una configuracion fija (misma semilla, dtype y batch para todos los modelos). Valores en porcentaje.

| Modelo | Parametros | MMLU | ARC-e | ARC-c | HellaSwag | WinoGrande | PIQA | LAMBADA | GSM8K | MMLU-ja | JComQA | JNLI | XWinograd-ja | Belebele-ja | MGSM-ja | Avg (en) | Avg (ja) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nebula-2-wide | 78M | 27,0 | 41,2 | 23,3 | 28,5 | 50,4 | 57,9 | 21,6 | 0,5 | 26,8 | 47,4 | 42,0 | 53,2 | 24,3 | 1,2 | 31,3 | 32,5 |
| Nebula-2-deep | 76M | 26,0 | 41,5 | 23,5 | 28,7 | 48,4 | 59,6 | 22,5 | 0,6 | 26,2 | 52,1 | 40,6 | 54,2 | 22,7 | 1,2 | 31,3 | 32,8 |
| Nebula-2-mqa | 79M | 26,3 | 41,9 | 22,7 | 28,6 | 51,5 | 58,4 | 20,7 | 0,4 | 25,5 | 60,6 | 42,6 | 55,3 | 22,9 | 0,8 | 31,3 | 34,6 |
| SmolLM2-135M | 135M | 25,2 | 58,4 | 30,0 | 43,0 | 53,0 | 68,3 | 42,9 | 1,4 | 26,4 | 23,1 | 44,7 | 51,6 | 22,9 | 1,2 | 40,3 | 28,3 |
| MobileLLM-R1-140M-base | 140M | 23,8 | 50,0 | 24,7 | 34,1 | 50,7 | 62,9 | 31,2 | 19,0 | 25,3 | 22,0 | 49,9 | 52,2 | 21,4 | 1,6 | 37,1 | 28,7 |
| llm-jp-3-150m | 152M | 25,8 | 38,3 | 24,7 | 31,6 | 50,0 | 60,9 | 28,2 | 0,2 | 25,9 | 56,7 | 46,7 | 55,0 | 24,2 | 1,2 | 32,5 | 35,0 |
| gemma-3-270m | 268M | 26,5 | 57,2 | 28,1 | 41,4 | 53,6 | 67,8 | 42,9 | 1,3 | 27,3 | 46,1 | 38,4 | 55,2 | 23,1 | 1,2 | 39,8 | 31,9 |
| SmolLM2-360M | 362M | 25,1 | 68,1 | 38,1 | 56,2 | 59,7 | 72,0 | 53,2 | 4,2 | 26,0 | 26,6 | 49,3 | 51,5 | 28,2 | 2,0 | 47,1 | 30,6 |
| LFM2-700M | 742M | 49,4 | 71,0 | 46,9 | 57,5 | 59,1 | 71,0 | 45,1 | 46,4 | 42,6 | 65,1 | 29,8 | 58,9 | 44,2 | 12,4 | 55,8 | 42,2 |
| sarashina2.2-0.5b | 793M | 27,3 | 37,0 | 26,7 | 35,8 | 54,8 | 58,1 | 35,1 | 19,4 | 27,8 | 72,7 | 30,3 | 66,0 | 27,3 | 23,6 | 36,8 | 41,3 |

Nebula-2-wide obtiene un promedio en ingles de 31,3 y en japones de 32,5, en linea con las otras variantes de Nebula 2.0 y con llm-jp-3-150m en japones, pero por debajo de modelos mas grandes como SmolLM2-360M o LFM2-700M en tareas en ingles. El autor advierte explicitamente que la perdida de validacion no es un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 160 MB en fp16 para los 78M de parametros, mas el coste de activaciones y cache KV (pequeno con contexto de 2.048 tokens); en int8 alrededor de 80 MB y en int4 alrededor de 40 MB.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100 sin problema. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en placas integradas.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles; al ser un modelo pequeno tambien es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg (en) | Avg (ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nebula-2-wide | 78M | 2.048 | 31,3 | 32,5 | Apache 2.0 | Hugging Face |
| llm-jp-3-150m | 152M | no disponible | 32,5 | 35,0 | no disponible | Hugging Face |
| SmolLM2-135M | 135M | no disponible | 40,3 | 28,3 | no disponible | Hugging Face |
| MobileLLM-R1-140M-base | 140M | no disponible | 37,1 | 28,7 | no disponible | Hugging Face |
| gemma-3-270m | 268M | no disponible | 39,8 | 31,9 | no disponible | Hugging Face |

Nebula-2-wide compite en el segmento de menos de 100M de parametros con licencia permisiva y enfoque bilingue japones/ingles. Frente a llm-jp-3-150m queda ligeramente por debajo en japones pese a tener la mitad de parametros, y frente a SmolLM2-135M pierde claramente en ingles pero gana en japones. La ventaja principal es su tamano reducido y su licencia Apache 2.0.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento (sin RLHF, DPO ni instrucciones): no sigue instrucciones de forma fiable y no debe usarse directamente como asistente conversacional.
- Riesgo alto de alucinacion: con 78M de parametros y 8B tokens de entrenamiento, el conocimiento factual es muy limitado.
- Contexto corto de 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura linguistica restringida a japones e ingles; el rendimiento en castellano no esta soportado ni evaluado.
- Rendimiento muy bajo en matematicas (GSM8K 0,5%, MGSM-ja 1,2%) y sin capacidades de codigo documentadas.
- Sesgos potenciales heredados de fineweb-edu, finemath y Wikipedia, no evaluados por el autor.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no esta pensado para produccion sin fine-tuning y evaluacion previa.
- Los resultados de benchmarks son mediciones del propio autor bajo una configuracion fija; no han sido replicados de forma independiente.
- El checkpoint es un candidato de un plan de seleccion de arquitectura, no una version final estable de Nebula 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoNebula/Nebula-2-wide
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Plan de arquitectura Nebula 2.0: `docs/n2-plan.md` (referenciado en la model card, no se proporciona URL publica)
- lm-evaluation-harness 0.4.13: no se proporciona enlace en la informacion disponible
