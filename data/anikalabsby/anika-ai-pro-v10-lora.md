# anikalabsby/anika-ai-pro-v10-lora

## Resumen

Anika AI Pro v1.0 es un adaptador LoRA (checkpoint de la fase 1) publicado por anikalabsby sobre el modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una version cuantizada en 4 bits de Gemma 4 E2B ajustada con Unsloth. El adaptador se ha entrenado con PEFT sobre las capas de texto del modelo, dejando congeladas las capas de vision y audio, con el objetivo de reforzar el comportamiento en bielorruso, ruso e ingles, incluyendo generacion de codigo.

El entrenamiento de esta fase cubre 300 pasos y 4.800 ejemplos, aproximadamente el 2,3 % del dataset `anikalabsby/anika-mega-dataset-v10` (211.858 filas), ejecutado en una Tesla T4 durante 52,3 minutos con una perdida media de entrenamiento de 1,069 y una perdida de evaluacion de 1,146 al paso 300 sobre un conjunto balanceado de 50 ejemplos en bielorruso, 50 en ruso y 50 en ingles.

Su relevancia es limitada pero util como referencia: se trata de un checkpoint intermedio publicado junto a las instrucciones y el script para continuar el entrenamiento (fase 2), por lo que sirve para reproducir el proceso y como base para ajustes posteriores en idiomas eslavos orientales. No es un modelo listo para produccion: el propio autor reconoce que el bielorruso aun es debil tras solo el 2,3 % de la epoca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E2B; capas de texto entrenadas, vision y audio congeladas |
| Parametros totales | 5.152.613.920 en el modelo base; 48.316.416 parametros entrenables en el adaptador (0,94 %) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors; Unsloth activo float32 en el entrenamiento |
| Idiomas soportados | Bielorruso (be), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base requiere su propia carga en 4 bits |

## Arquitectura y entrenamiento

El adaptador se aplica mediante Unsloth `FastModel` sobre `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` con configuracion LoRA de rango 32 y alpha 64, entrenando unicamente las capas de texto y manteniendo congeladas las capas de vision y audio. El entrenamiento usa `train_on_responses_only` con los marcadores de turno `<|turn>user\n` y `<|turn>model\n`, de modo que la perdida se calcula solo sobre las respuestas del asistente.

Esta fase 1 cubre 300 pasos y 4.800 ejemplos del dataset `anikalabsby/anika-mega-dataset-v10` (211.858 filas en total), es decir, alrededor del 2,3 % de la epoca. La perdida de entrenamiento promedio fue de 1,069 y la de evaluacion de 1,146 al paso 300 (evaluacion sobre 150 ejemplos: 50 bielorruso, 50 ruso, 50 ingles). Unsloth aplico automaticamente proteccion en float32 frente a overflow en la Tesla T4, elimino el doble token BOS y restauro `added_tokens_decoder`. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto en bielorruso, ruso e ingles, con especial enfasis en conversacion.
- Generacion de codigo, verificado con una funcion Python de fusion de intervalos (`merge_intervals`) con comprobacion de entrada vacia y ordenacion por inicio.
- Conversacion multi-turno con marcadores de turno propios de Gemma 4.
- Estilo de respuesta conversacional y de apoyo emocional (documentado en una prueba en ruso sobre cansancio laboral).
- Capacidades multimodales del modelo base (vision y audio) presentes pero congeladas durante el adaptador, por lo que no se han ajustado.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion y autocompletado de codigo en Python: el adaptador produce funciones completas con validacion de entradas y ordenacion, util como asistente en editores para desarrolladores. El propio checkpoint incluye una prueba satisfactoria de `merge_intervals`.
- Chat de apoyo conversacional en ruso: el modelo mantiene un tono empatico y multi-turno, demostrado en la prueba de soporte por cansancio; adecuado para prototipos de asistentes de bienestar.
- Base para continuar el ajuste en idiomas eslavos orientales: el autor documenta el script `train_anika_pro_v10_live.py` con `--shard-start 4800` para la fase 2, de modo que el checkpoint sirve como punto de partida reproducible.
- Experimentos academicos sobre entrenamiento LoRA de bajo rango: con r=32, alpha=64 y 48,3 M de parametros entrenables (0,94 %), permite estudiar la eficiencia de adaptadores pequenos sobre Gemma 4.
- Experimentos de entrenamiento en GPU de consumo: el ajuste se completo en una Tesla T4 en 52,3 minutos para 300 pasos, por lo que es viable en hardware modesto para validar pipelines.
- Ajuste adicional con conjuntos propios bielorrusos: el autor menciona `belarusian.txt` y `anika_own_40k` como fuentes para reforzar el bielorruso, lo que convierte este adaptador en base para correcciones ortograficas especificas.
- Prototipos de asistentes multilingues europeos: cubre tres idiomas (be, ru, en) con una licencia permisiva Apache 2.0, adecuada para demos que necesiten incluir bielorruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta las metricas de entrenamiento y evaluacion siguientes:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento promedio (300 pasos) | 1,069 |
| Perdida de entrenamiento al paso 300 | 0,874 |
| Perdida de evaluacion al paso 100 (150 ejemplos) | 1,194 |
| Perdida de evaluacion al paso 200 (150 ejemplos) | 1,154 |
| Perdida de evaluacion al paso 300 (150 ejemplos) | 1,146 |
| Tiempo de entrenamiento (Tesla T4) | 52,3 minutos |
| Parametros entrenables | 48.316.416 (0,94 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base se carga en 4 bits sobre 5,15 mil millones de parametros, por lo que se espera un consumo del orden de 3 a 4 GB en el modelo base, mas el adaptador (0,2 GB en disco).
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; el autor indica que la fase 2 completa del dataset requiriria unas 30 horas en T4 o 6-8 horas en A100.
- GPU de consumo: el modelo base en 4 bits y el adaptador son compatibles con GPU de consumo con al menos 8 GB de VRAM, aunque no se documenta una prueba explicita en RTX 4090 ni similares.
- Opciones de despliegue: PEFT y Unsloth para cargar el adaptador sobre el modelo base en 4 bits; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Anika AI Pro v1.0 LoRA | 5,15 M base + 48,3 M adaptador | No disponible | be, ru, en | Apache 2.0 | Checkpoint fase 1 (2,3 % del dataset) |
| Gemma 4 E2B it (base) | 5,15 M | No disponible | No disponible | No disponible en la informacion | Modelo base sin ajuste en eslavo |
| Adaptadores LoRA sobre Gemma 4 | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas publicas comparables en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (ajustes LoRA multilingues sobre Gemma 4) en terminos de benchmarks, contexto o rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: solo cubre 300 pasos y 4.800 ejemplos (2,3 % del dataset), por lo que el ajuste es parcial y la calidad final no esta garantizada.
- Bielorruso debil: el propio autor reconoce que la explicacion ortografica en bielorruso aun es "cruda" y que se necesita continuar el entrenamiento con `belarusian.txt` y `anika_own_40k` para un dominio satisfactorio.
- Multimodalidad no ajustada: las capas de vision y audio estan congeladas, por lo que las capacidades visuales y de audio no se han mejorado.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; el modelo es un Gemma 4 E2B cuantizado en 4 bits, sujeto a errores factuales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador deben respetar tambien la licencia del modelo Gemma 4 subyacente, que no se detalla en la informacion proporcionada.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines automatizados con funciones.
- Despliegue: no se documentan instrucciones para servidores de inferencia estandar (vLLM, TGI, llama.cpp), por lo que la integracion en produccion requeriria trabajo adicional.
- Reputacion del repositorio: 0 descargas y 0 likes en el momento de la publicacion, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anikalabsby/anika-ai-pro-v10-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/anikalabsby/anika-mega-dataset-v10 (referencia en la model card; no se proporciona URL completa, se deduce del ID citado)
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (referencia en la model card; no se proporciona URL completa, se deduce del ID citado)
- Script de continuacion (fase 2): `train_anika_pro_v10_live.py` citado en la model card, sin enlace publico disponible
