# 999Cirno999/Qwen3-0.6B-CoT-Summary

## Resumen

Qwen3-0.6B-CoT-Summary es un ajuste fino de Qwen/Qwen3-0.6B-Base (596 millones de parametros, 28 capas) desarrollado por el usuario 999Cirno999. Su proposito no es razonar, sino resumir en tiempo real las trazas de razonamiento (chain-of-thought) de otros modelos, convirtiendo fragmentos de texto interno en actualizaciones de progreso concisas en chino, con estilo similar al de los asistentes comerciales.

El modelo implementa un protocolo causal de streaming con tres acciones: PHASE (encabezado de fase), STEP (frase de avance iniciada por "我在") y SKIP (descarte de relleno, repeticiones y calculos triviales). Esta entrenado para no filtrar etiquetas think y para mantener el prefijo KV, lo que permite emitir actualizaciones incrementales mientras el modelo de razonamiento sigue generando.

Su relevancia practica radica en la relacion rendimiento/tamano: con 596M de parametros alcanza un Macro-F1 de 68,93% en validacion, frente a 67,01% de su hermana MiniCPM5-1B-CoT-Summary (1,08B) y cerca del 69,50% de MiniCPM5-2B-CoT-Summary (2,5B), con una perplejidad de validacion de 7,28 frente a 7,83 del modelo de 1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), 28 capas, 16 cabezas de atencion / 8 KV |
| Parametros totales | 596.049.920 (Qwen3-0.6B-Base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 nativo (safetensors y GGUF); el autor indica que el GGUF BF16 sirve de base para cuantizacion personalizada |
| Idiomas soportados | Chino (zh) e ingles (en); la salida de resumen es en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, configs, tokenizer) y GGUF (Qwen3-0.6B-cot-summary-bf16.gguf, 310 tensores) |
| Tamano del repositorio | ~2,4 GB |
| Modelo base | Qwen/Qwen3-0.6B-Base |
| Token de parada | `<|im_end|>` (id 151645) como EOS primario; `<|endoftext|>` (id 151643) como secundario |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only Qwen3 de 596M de parametros y 28 capas, con una relacion de cabezas de 16 cabezas de consulta y 8 de clave/valor (GQA). No incorpora modificaciones estructurales respecto a Qwen3-0.6B-Base: el ajuste es de conduccion de salida, no de arquitectura.

El entrenamiento consistio en SFT completo en BF16 nativo sobre Qwen3-0.6B-Base, durante 3 epocas con LR coseno de 4,0e-5, 5% de warmup, batch efectivo de 32 y optimizador paged_adamw_8bit. La perdida es de entropia cruzada solo sobre el turno del asistente, con terminacion exacta en `<|im_end|>` (id 151645). El mejor checkpoint se selecciono en la epoca 2.0 (paso 1928, eval_loss 1,9845, PPL 7,28). No hay RLHF ni DPO.

El dataset de destilacion tiene 32.280 muestras (30.837 de entrenamiento y 1.443 de validacion disjunta por trayectoria), generado conjuntamente por Gemini 4 Neon High y ChatGPT 6.3 Astra High a partir de trayectorias de razonamiento de cinco modelos abiertos (DeepSeek-V4.1-Flash-1214, Qwen4-35B-A3B, GLM-5.3-Flash, MiMo-V2.6-Flash y Hy4.1-Flash) en benchmarks de razonamiento y bucles de codigo con agentes. El dataset no se redistribuye. El checkpoint unico proyecta a los modos zh_wozai (solo frases) y zh_outline (solo encabezados) sin romper la cache de prefijo KV.

## Capacidades

- Resumen incremental en tiempo real de trazas de chain-of-thought ajenas, actuando como narrador de progreso en una tuberia de streaming.
- Protocolo de tres acciones: PHASE (~17% de las salidas), STEP (~52%) y SKIP (~31%), con deteccion de reversiones mediante el prefijo "转折：".
- Retencion de anclas concretas en los resumenes: nombres de ficheros, funciones, variables y formulas.
- Filtrado de relleno, titubeos y verificaciones aritmeticas triviales mediante la accion SKIP.
- Cumplimiento de formato del 99,86% (1.441 sobre 1.443 ejemplos) y tasa de fuga de etiquetas think del 0%.
- Tasa de duplicado frente a actualizaciones recientes del 0% y media de longitud de resumen de 30 caracteres.
- Tres modos de visualizacion derivados del mismo checkpoint: zh_hybrid (completo), zh_wozai (solo frases) y zh_outline (solo encabezados).
- Generacion de texto bilingue zh/en como capacidades heredadas del modelo base, aunque la tarea especifica de resumen es en chino.
- Compatibilidad de endpoints (tag endpoints_compatible) y despliegue en llama.cpp y transformers.
- No dispone de tool calling, agentes propios, vision, audio ni modo thinking nativo: se evalua explicitamente con enable_thinking=False.

## Casos de uso

- Narracion de progreso en asistentes de codigo con modelos de razonamiento abiertos: el proxy cot-summary-proxy (repositorio companion del autor) intercepta el stream del modelo razonador, reenvia fragmentos al summarizer y este emite inferencias PHASE/STEP/SKIP a la interfaz del usuario mientras la generacion continua.
- Interfaz TUI para agentes de codigo en terminal: cada chunk de CoT se traduce en una linea de menos de 35 caracteres, legible en un panel estrecho, gracias a la mediana de 30 caracteres y al filtrado de duplicados.
- Observabilidad de pipelines de agentes multi-paso: registrando la secuencia de acciones PHASE/STEP/SKIP se obtiene una traza estructurada y comprensible de en que fase trabajo el agente y donde cambio de estrategia ("转折："), lo que facilita la depuracion posterior de ejecuciones largas.
- Despliegue en el borde o en maquinas de desarrollo sin GPU dedicada: el modelo pesa ~1,1 GiB en BF16 y cabe en cuantizacion de 4 bits en menos de 1 GB de RAM, por lo que puede coexistir con otros procesos en portatiles.
- Evaluacion comparativa de modelos razonadores: el ratio entre acciones SKIP y STEP sobre un mismo trace permite estimar cuanto de la salida cruda era relleno redundante, util para medir verbosidad de candidatos a modelo.
- Postprocesado de datasets de razonamiento: proyectando el checkpoint a modo zh_outline se extraen encabezados de fase que sirven como etiquetas automaticas para segmentar trayectorias largas en etapas.
- Filtrado previo de logs antes de mostrarlos o almacenarlos, descartando los fragmentos marcados como SKIP para reducir volumen de registro.
- Prototipos educativos sobre destilacion de salida y protocolos de streaming causal, al ser un fine-tune pequeno con documentacion detallada de hiperparametros y evaluacion.

## Benchmarks y rendimiento

Evaluacion sobre 1.443 ejemplos de validacion disjunta por trayectoria, decodificacion greedy, enable_thinking=False.

| Metrica | Qwen3-0.6B-CoT-Summary (596M) | MiniCPM5-1B-CoT-Summary (1,08B) | MiniCPM5-2B-CoT-Summary (2,5B) |
|---|---|---|---|
| Modelo base | Qwen/Qwen3-0.6B-Base (28L) | openbmb/MiniCPM5-1B-SFT (24L) | openbmb/MiniCPM5-2B-SFT (42L) |
| Mejor val loss / PPL | 1,9845 / 7,28 | 2,0577 / 7,83 | 1,5865 / 4,89 |
| Cumplimiento de formato | 99,86% (1.441/1.443) | 100,0% | 100,0% |
| Fuga de etiquetas think | 0 (0,00%) | 0 (0,00%) | 0 (0,00%) |
| Tasa de duplicado vs recientes | 0,0% | 0,0% | 0,0% |
| Mediana de longitud de resumen | 30 caracteres | 30 caracteres | 30 caracteres |
| Precision global 3 acciones | 70,62% | 70,48% | 73,18% |
| Macro-F1 (PHASE/STEP/SKIP) | 68,93% | 67,01% | 69,50% |
| PHASE precision / recall / F1 | 73,33% / 61,60% / 66,96% | 85,03% / 50,00% / 62,97% | 91,89% / 54,40% / 68,34% |
| STEP precision / recall / F1 | 75,79% / 74,71% / 75,24% | 70,41% / 83,66% / 76,47% | 69,88% / 91,18% / 79,12% |
| SKIP precision / recall / F1 | 61,10% / 68,48% / 64,58% | 65,00% / 58,53% / 61,60% | 75,09% / 51,42% / 61,04% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona un desglose por modelo fuente de razonamiento (5 modelos), pero los valores no estan incluidos en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16: ~1,11 GiB de pesos en safetensors y ~1,12 GiB en GGUF BF16; sumando cache KV y overhead, el consumo practico se situa en torno a 2-3 GB de VRAM o RAM.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y tambien en tarjetas integradas o en CPU exclusiva con llama.cpp, dado que la huella es inferior a 2 GB en cuantizacion de 4 bits.
- Para lotes grandes o contexto muy largo se recomienda una GPU de gama media (16-24 GB) para acomodar la cache KV, aunque el autor no proporciona cifras de contexto.
- Opciones de despliegue: transformers/Accelerate (checkpoint nativo), llama.cpp y llama-server (GGUF BF16 incluido, con opcion de cuantizar a Q8_0, Q6_K o Q4_K_M), y cualquier runtime compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se publican cifras de latencia ni throughput. Por el tamano y la naturaleza de la tarea (resumenes de ~30 caracteres), cabe esperar generaciones muy cortas, pero no hay mediciones en la informacion disponible.
- El EOS esta alineado a `<|im_end|>` (151645) en config.json, generation_config.json y tokenizer_config.json, lo que garantiza la parada correcta tanto en transformers como en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Val PPL | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-CoT-Summary | 596M | Qwen/Qwen3-0.6B-Base | 7,28 | 68,93% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| MiniCPM5-1B-CoT-Summary | 1,08B | openbmb/MiniCPM5-1B-SFT | 7,83 | 67,01% | No disponible | Hugging Face |
| MiniCPM5-2B-CoT-Summary | 2,5B | openbmb/MiniCPM5-2B-SFT | 4,89 | 69,50% | No disponible | Hugging Face |

Frente a la variante de 1B, el modelo reduce parametros en cerca de un 45% y mejora la perplejidad y el Macro-F1, con mayor recall en PHASE (61,60% frente a 50,00%) y en SKIP (68,48% frente a 58,53%), aunque con menor precision en PHASE (73,33% frente a 85,03%). Frente a la variante de 2,5B, queda 0,57 puntos por debajo en Macro-F1 con menos de una cuarta parte de los parametros, mientras que el modelo grande conserva mejor precision en PHASE y SKIP y mejor recall en STEP. No hay otros modelos comparables publicados en la informacion disponible.

## Limitaciones y advertencias

- La salida del resumen es en chino; el idioma de entrada es zh/en, pero no hay evidencia de salida en castellano ni en otros idiomas.
- El modelo no razona ni resuelve tareas: es un narrador de trazas. Usarlo como generador general produce resultados muy limitados.
- La fuga de etiquetas think es 0% en el conjunto de validacion, pero no hay garantia fuera de distribucion ni con longitudes de contexto muy distintas de las vistas en entrenamiento.
- Precision de SKIP de 61,10% y recall de PHASE de 61,60%: puede descartar informacion relevante o no marcar como cambio de fase algunas reversiones de direccion.
- La tasa de precision global (70,62%) implica que casi un 30% de las acciones no coincide con la etiqueta de referencia en validacion, aunque la tolerancia humana a un resumen de progreso puede ser mayor.
- Requiere un prompt con un protocolo muy especifico (tarea, fase, actualizaciones recientes y chunk de razonamiento); sin ese formato el comportamiento degrada. El autor no documenta el prompt exacto en la informacion disponible.
- El dataset de entrenamiento es privado y no se redistribuye, lo que impide reproducir el ajuste o auditar la composicion efectiva fuera de la descripcion textual.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B-Base impone sus propias condiciones; conviene revisarlas antes de distribuirlo.
- El proyecto tiene 0 descargas y 0 me gusta en el momento del registro, y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni de mantenimiento posterior.
- No se publican datos de contexto maximo, latencia, throughput ni consumo en produccion.
- Al ser un modelo de 596M entrenado con datos destilados de modelos comerciales de terceros (Gemini 4 Neon High, ChatGPT 6.3 Astra High), existen dudas razonables sobre la situacion de los derechos sobre los datos de entrenamiento que conviene evaluar antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/999Cirno999/Qwen3-0.6B-CoT-Summary
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo hermano MiniCPM5-1B-CoT-Summary: https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary
- Modelo hermano MiniCPM5-2B-CoT-Summary: https://huggingface.co/999Cirno999/MiniCPM5-2B-CoT-Summary
- Proxy y TUI de streaming (repositorio companion): https://github.com/shuiyue-cmyk/cot-summary-proxy

No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
