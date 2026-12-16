# litert-community/LFM3-1.7B-Base-LiteRT

## Resumen

LFM3-1.7B-Base-LiteRT es la conversion a LiteRT-LM del checkpoint base LiquidAI/LFM3-1.7B-Base, realizada por la comunidad litert-community con el objetivo de ejecutar el modelo en dispositivos de borde (moviles, SoC y hardware con aceleracion TFLite). El modelo original lo desarrolla Liquid AI y emplea una arquitectura hibrida de 1,73 mil millones de parametros repartidos en 24 capas: 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con un vocabulario de 128.000 tokens y soporte para 16 idiomas.

La relevancia de esta ficha radica en que demuestra como un modelo de casi 2.000 millones de parametros puede comprimirse a ficheros de 1,44 GB (int4 mixto) o 1,80 GB (int8) y ejecutarse en un movil con velocidades de decodificacion de 32,4-32,6 tokens/s en GPU (Galaxy S26, LiteRT-LM 0.19.1). Es un checkpoint base, no instruido: Liquid AI lo recomienda solo para ajuste fino intensivo (asistentes de dominio, datos propietarios, nuevos metodos de post-entrenamiento), y remite a LFM3-1.7B para chat, tool calling y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 o 4.096 tokens segun fichero (KV cache `ekv2048` / `ekv4096`) |
| Tipos de cuantizacion | int8 por canal; int4 mixto (gate y up del MLP en int4 blockwise de 32 pesos por bloque, resto en int8) |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | `.litertlm` (TFLite con seccion TFLiteWeights) |
| Tamano de fichero | 1,44 GB (int4 mixto) / 1,80 GB (int8) |
| Vocabulario | 128.000 tokens |
| Firma de prefill | 1.024, 256, 64, 16, 4 y 1 tokens |
| Runtime | LiteRT-LM 0.19.1 (backend GPU o CPU) |

## Arquitectura y entrenamiento

El modelo sigue el diseno hibrido de Liquid AI para LFM3: combina convoluciones cortas con compuerta (13 capas) con atencion de ventana deslizante (5 capas) y atencion global (6 capas), lo que reduce el coste cuadratico de la atencion pura y favorece la inferencia en dispositivos con memoria limitada. El vocabulario es de 128.000 tokens y cubre 16 idiomas.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: la model card de esta conversion no los detalla y el checkpoint es la version base (pre-entrenamiento) del modelo LFM3-1.7B. La conversion se realizo con litert-torch (commit f61d0b7) y litert-lm-builder 0.18.1, y posteriormente se reempaquetaron los pesos con las herramientas de pesos externos de LiteRT y litert-lm-builder 0.18.0 para situarlos en una seccion TFLiteWeights. Los ficheros conservan el `tokenizer.json` del repositorio original byte a byte, la plantilla de chat de LFM3-1.7B con las ediciones descritas en las notas de conversion y un canal de pensamiento con etiquetas think.

## Capacidades

- Generacion de texto y continuacion de texto (modelo base, sin instrucciones).
- Aprendizaje en contexto mediante prompts few-shot (pares `Question: ...\nAnswer: ...`).
- Razonamiento aritmetico basico: en pruebas internas de la conversion, el fichero int8 respondio correctamente 72,3 de 100 preguntas de GSM8K de media; el int4 mixto, 69,0 (el modelo original en bfloat16: 69).
- Multilingue en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Canal de pensamiento (etiquetas think) heredado de la plantilla de chat de LFM3-1.7B, activado por defecto en `create_conversation()` y desactivable con `ThinkingConfig(enable_thinking=False)`.
- No incluye, por ser un checkpoint base, capacidades de tool calling, agentes o razonamiento multi-paso instruido; Liquid AI remite a LFM3-1.7B para esos usos.
- Inferencia en dispositivo con backend GPU (activaciones fp16) o CPU (multihilo, por ejemplo `Backend.CPU(thread_count=4)`).

## Casos de uso

- Ajuste fino para asistentes de dominio: el checkpoint base es el punto de partida recomendado por Liquid AI para entrenar asistentes especializados en un idioma o sector con datos propietarios, aprovechando su vocabulario de 128.000 tokens y su soporte de 16 idiomas.
- Continuacion de texto en aplicaciones moviles sin conexion: con el fichero int4 mixto (1,44 GB) y `--no-template`, el modelo completa textos en el propio dispositivo a 32,4-32,6 tokens/s en GPU de Galaxy S26, sin depender de la nube.
- Clasificacion y extraccion few-shot en el borde: usando prompts con ejemplos resueltos y cortando la respuesta en el siguiente `\nQuestion:`, se pueden construir clasificadores ligeros o extractores de campos ejecutados localmente.
- Investigacion en post-entrenamiento: el modelo permite probar nuevas tecnicas de ajuste (SFT, DPO, RLHF) sobre una arquitectura hibrida de convoluciones y atencion, con un coste de inferencia bajo en hardware de consumo.
- Evaluacion de cuantizacion en produccion: los pares int8 / int4 mixto y `ekv2048` / `ekv4096` permiten medir el compromiso entre precision (98 % de acuerdo en el token top frente al modelo fuente para int8, 93 % para int4 mixto) y velocidad en el hardware objetivo.
- Prototipado de asistentes multilingues en dispositivos Android: la plantilla de chat y el canal de pensamiento permiten experimentar con el formato conversacional de LFM3-1.7B antes de pasar al checkpoint instruido `litert-community/LFM3-1.7B-LiteRT`.
- Generacion de texto en entornos con memoria muy restringida: el fichero int8 de 1,80 GB o el int4 mixto de 1,44 GB caben en moviles de gama alta y en SoC con NPU/GPU, con prefill de 1.024 tokens en 1,39 s (int8 en CPU) o 3,16 s (int4 mixto en CPU) segun las mediciones de la conversion.

## Benchmarks y rendimiento

Datos publicados en la model card de la conversion (mediciones del autor):

| Metrica | int8 | int4 mixto | Fuente bfloat16 |
|---|---|---|---|
| Acuerdo en token top con el modelo fuente | 98 % | 93 % | 100 % |
| GSM8K (aciertos de 100, media) | 72,3 | 69,0 | 69 |
| Decodificacion GPU Galaxy S26 (tokens/s) | 28,61 | 32,48 (32,40-32,63 en 4 ejecuciones, 2026-11-18) | no disponible |
| Decodificacion CPU Galaxy S26 (tokens/s) | 31,13 | 35,11 | no disponible |
| Prefill CPU Galaxy S26 (tokens/s) | 752,2 | 329,6 | no disponible |
| Tiempo hasta el primer token tras prefill de 1.024 tokens en CPU | 1,39 s | 3,16 s | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,44 GB para el fichero int4 mixto y 1,80 GB para el int8, mas el espacio de la cache KV (2.048 o 4.096 tokens).
- GPU recomendadas: no hay una lista oficial; las mediciones publicadas corresponden a la GPU de un Galaxy S26 (movil) y a su CPU. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por el tamano de los ficheros (1,44-1,80 GB), aunque no hay mediciones publicadas en tarjetas de escritorio.
- Opciones de despliegue: LiteRT-LM 0.19.1 mediante la CLI (`litert-lm run ... --backend gpu|cpu`) o la API de Python (`litert_lm.Engine`, `create_session`, `run_prefill`, `run_decode`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.litertlm`.
- Latencia y throughput: 32,40-32,63 tokens/s en GPU de Galaxy S26 con el fichero int4 mixto de cache 2.048 tras un prefill de 1.024 tokens (cuatro ejecuciones, 2026-11-18); en CPU, 35,11 tokens/s de decodificacion con int4 mixto y 31,13 con int8. El fichero `ekv4096` decodifica mas lento que `ekv2048` en el Galaxy S26.
- Nota de runtime: los ficheros no declaran sampler ni tipo de activacion; LiteRT-LM elige el token mas probable en cada paso y, en GPU, ejecuta activaciones fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-LiteRT (esta ficha) | 1,73B | 2.048 / 4.096 | `.litertlm` / LiteRT-LM | lfm1.0 | Checkpoint base convertido para dispositivo |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible en esta ficha | safetensors (modelo fuente) | lfm1.0 | Modelo original en bfloat16; referencia de precision |
| litert-community/LFM3-1.7B-LiteRT | 1,73B (misma base) | no disponible en esta ficha | `.litertlm` / LiteRT-LM | lfm1.0 | Version instruida para chat, tool calling y agentes |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible en esta ficha | safetensors | lfm1.0 | Checkpoint instruido recomendado por Liquid AI para produccion conversacional |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base: no esta instruido y no es adecuado para chat, tool calling ni agentes sin ajuste previo; Liquid AI recomienda explicitamente usar LFM3-1.7B para esos casos.
- Un modelo base rara vez termina un texto por si mismo: segun la model card, escribe hasta llenar el contexto de `--max-num-tokens` (prompt incluido), por lo que conviene limitar la salida.
- Riesgo de alucinacion y de continuaciones incoherentes en prompts sin ejemplos; el uso previsto son continuaciones de texto y prompts few-shot.
- La cuantizacion int4 mixto reduce la fidelidad frente al modelo fuente (93 % de acuerdo en token top y 69,0 en GSM8K frente a 98 % y 72,3 del int8).
- El fichero `ekv4096` es mas lento que `ekv2048` en el Galaxy S26; conviene usar `ekv2048` si 2.048 tokens son suficientes.
- La licencia lfm1.0 (license: other) puede imponer restricciones para uso comercial; debe revisarse el fichero LICENSE del repositorio antes de desplegar en produccion.
- Limitaciones de runtime: los ficheros no declaran sampler ni tipo de activacion; en GPU se usan activaciones fp16 y la seleccion de token es greedy. El autor indica que la velocidad aun se esta ajustando y que hay problemas conocidos de runtime relacionados con la seccion TFLiteWeights.
- La model card de la conversion no detalla sesgos conocidos ni la composicion del dataset de entrenamiento del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Version instruida en LiteRT-LM: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Version instruida original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LICENSE
