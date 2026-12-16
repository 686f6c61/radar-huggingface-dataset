# litert-community/LFM2-2.6B-Exp

## Resumen

LFM2-2.6B-Exp es un checkpoint experimental de Liquid AI construido sobre LFM2-2.6B, entrenado mediante refuerzo puro (RL) para mejorar el seguimiento de instrucciones, el conocimiento y las matematicas. Este repositorio concreto, mantenido por litert-community, no es el modelo original sino una conversion al formato LiteRT-LM (`.litertlm`) para el runtime LiteRT-LM de Google, pensada para despliegue en dispositivo (edge) y movil.

El modelo base tiene 2.569.272.320 parametros distribuidos en 30 capas (22 convolucionales y 8 de atencion), con embeddings compartidos y un vocabulario de 65.536 tokens. La ventana de contexto original es de 32.768 tokens, aunque en esta conversion se configura a 4.096. Soporta ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.

La relevancia de este repositorio radica en que ofrece artefactos cuantizados (int4 e int8) listos para ejecutarse en GPU y CPU bajo LiteRT-LM, con mediciones de rendimiento en hardware concreto (Mac M4 Max y Galaxy S26), lo que facilita evaluar el modelo en escenarios de inferencia local. La licencia es LFM 1.0 (`lfm1.0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 22 capas convolucionales (ShortConv) + 8 capas de atencion, 30 capas en total, embeddings compartidos |
| Parametros totales | 2.569.272.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 4.096 en esta conversion |
| Tipos de cuantizacion | int4 (blockwise-32 + OCTAV en linears, int8 en lm_head y embedding) e int8 (dinamica en linears + embedding int8, convoluciones en float) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano y espanol |
| Licencia | lfm1.0 (other) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas convolucionales (ShortConv) con capas de atencion: de las 30 capas, 22 son convolucionales y 8 de atencion. Usa embeddings compartidos (tied embeddings) y un vocabulario de 65.536 tokens. Esta mezcla busca reducir el coste computacional de la atencion completa manteniendo capacidad de modelado de secuencias.

Segun la descripcion de Liquid AI, LFM2-2.6B-Exp es un checkpoint experimental construido sobre LFM2-2.6B mediante refuerzo puro (pure reinforcement learning), entrenado en seguimiento de instrucciones, conocimiento y matematicas. La configuracion, el tokenizer y la plantilla de chat coinciden con los de LFM2-2.6B. La model card de Liquid AI no menciona una traza de razonamiento, pero en las pruebas realizadas el modelo en ocasiones escribe una traza entre etiquetas think. Esta conversion a LiteRT-LM se realizo con litert-torch e incluye variantes con "GPU composites" y estado de ShortConv en formato channels-last para optimizar la ejecucion en GPU.

## Capacidades

- Generacion de texto en ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol).
- Seguimiento de instrucciones, conocimiento general y matematicas, reforzados mediante RL.
- Trazas de razonamiento ocasionales entre etiquetas think, aunque no documentadas oficialmente en la model card del checkpoint.
- Tareas agénticas segun la recomendacion de Liquid AI: tareas de agente, extraccion de datos, RAG, escritura creativa y conversaciones multi-turno.
- Procesamiento de contexto de hasta 4.096 tokens en esta conversion (32.768 en el modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados en dispositivo: el modelo puede extraer fechas, entidades o campos concretos de texto libre; en las pruebas documentadas responde correctamente a una tarea de extraccion de fechas, lo que lo hace adecuado para pipelines locales de parseo de documentos.
- Asistente de conversaciones multi-turno en movil: con 4.096 tokens de contexto y artefactos int4 de 1,53 GB, puede gestionar dialogos multi-turno en telefonos (probado en Galaxy S26 GPU a 31,0 tok/s con LiteRT-LM 0.19.1).
- RAG local en edge: la recomendacion explicita de Liquid AI para RAG, junto con el tamano reducido de los artefactos cuantizados, permite montar recuperacion aumentada en dispositivos sin conexion a la nube.
- Escritura creativa asistida: el modelo esta indicado por el autor para escritura creativa, con generacion de texto en ocho idiomas.
- Tareas agénticas de bajo coste: aunque no hay confirmacion de tool calling en la informacion disponible, el autor sugiere el modelo para tareas agénticas y multi-paso.
- Prototipado rapido en Mac con GPU: en un Mac M4 Max con LiteRT-LM 0.20.0, el archivo int4 alcanza 219,6 tok/s y el int8 149,1 tok/s, lo que permite iterar sobre prompts y evaluar el modelo localmente.
- Evaluacion de cuantizacion: el repositorio incluye comparativas int8 vs int4 frente al modelo bf16 en GSM8K (n=100) e IFEval-lite (n=120), util para decidir el compromiso precision/rendimiento en produccion.

## Benchmarks y rendimiento

La model card menciona evaluaciones en GSM8K (n=100) e IFEval-lite (n=120), indicando que los archivos int8 e int4 puntuan dentro de dos items del modelo bf16, pero no se publican los valores numericos concretos en la informacion disponible.

| Metrica | Valor |
|---|---|
| GSM8K (n=100) | no disponible (solo se indica que int8/int4 estan a menos de dos items del bf16) |
| IFEval-lite (n=120) | no disponible (solo se indica que int8/int4 estan a menos de dos items del bf16) |

Rendimiento de decodificacion medido:

| Hardware | Runtime | Archivo | Throughput |
|---|---|---|---|
| Mac M4 Max GPU | LiteRT-LM 0.20.0 | `LFM2-2.6B-Exp_int4_v0200.litertlm` | 219,6 tok/s |
| Mac M4 Max GPU | LiteRT-LM 0.20.0 | `LFM2-2.6B-Exp_int8_v0200.litertlm` | 149,1 tok/s |
| Galaxy S26 GPU | LiteRT-LM 0.19.1 | `LFM2-2.6B-Exp_int4_gpu_composite_v0190.litertlm` | 31,0 tok/s |
| Galaxy S26 GPU | LiteRT-LM 0.19.1 | `LFM2-2.6B-Exp_int4.litertlm` (version anterior a 2026-12-13) | 26,7 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,53 GB para los artefactos int4 y 2,72-2,73 GB para los int8, segun el tamano de los archivos publicados.
- GPU recomendadas: no hay una lista oficial; se ha probado en Mac M4 Max (GPU) y Galaxy S26 (GPU).
- Cabe en GPU de consumo: si, dado que los artefactos int4 ocupan 1,53 GB; se ha verificado en Mac M4 Max y en Galaxy S26, no en iOS ni en otros telefonos.
- Opciones de despliegue: runtime LiteRT-LM (via `litert-lm` de PyPI, requiere Python 3.10 o superior), con backends GPU y CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 219,6 tok/s (int4) y 149,1 tok/s (int8) en Mac M4 Max GPU con LiteRT-LM 0.20.0; 31,0 tok/s (int4) en Galaxy S26 GPU con LiteRT-LM 0.19.1.
- Compatibilidad de versiones: para GPU en LiteRT-LM 0.20.0 usar `LFM2-2.6B-Exp_int4_v0200.litertlm`; en 0.19.0-0.19.2 usar `LFM2-2.6B-Exp_int4_gpu_composite_v0190.litertlm`; para CPU en 0.20.0 usar `LFM2-2.6B-Exp_int8.litertlm`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| LFM2-2.6B-Exp (LiteRT-LM) | 2.569.272.320 | 4.096 (32.768 en base) | 8 idiomas | lfm1.0 | `.litertlm` (LiteRT-LM) |
| LiquidAI/LFM2-2.6B-Exp | 2.569.272.320 | 32.768 | 8 idiomas | lfm1.0 | Pesos originales en Hugging Face |
| LFM2-2.6B | 2.569.272.320 | 32.768 | 8 idiomas | lfm1.0 | Pesos originales en Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El autor desaconseja explicitamente el modelo para tareas intensivas en conocimiento o programacion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo de 2,6B, la fiabilidad en conocimiento factual es limitada.
- El contexto en esta conversion se reduce a 4.096 tokens frente a los 32.768 del modelo base.
- Restricciones de licencia: licencia `lfm1.0` (categoria "other"); deben revisarse los terminos del enlace de licencia antes de uso comercial.
- Inestabilidad de runtime documentada: en LiteRT-LM 0.19.2 con GPU, los archivos `_v0200` int4 e int8 produjeron texto corrupto sin error ni codigo de salida distinto de cero; en 0.20.0 la GPU rechaza `LFM2-2.6B-Exp_int4_gpu_composite_v0190.litertlm`.
- En LiteRT-LM 0.17.1, la version anterior de `LFM2-2.6B-Exp_int8.litertlm` respondio a "What is the capital of France?" como si no se hubiera hecho ninguna pregunta.
- Las versiones anteriores de `LFM2-2.6B-Exp_int4.litertlm` repetian la respuesta en GPU y lineas repetidas en CPU de Mac.
- Los archivos `_v0200` no se han probado en iOS ni en telefonos.
- Las trazas de razonamiento entre etiquetas think aparecen de forma ocasional pero no estan documentadas oficialmente.
- No hay informacion sobre sesgos conocidos en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2-2.6B-Exp
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp
- Licencia: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
