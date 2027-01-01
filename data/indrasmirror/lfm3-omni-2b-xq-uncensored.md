# IndrasMirror/LFM3-Omni-2B-XQ-Uncensored

## Resumen

LFM3-Omni-2B-XQ-Uncensored es una variante cuantizada y "abliterated" del modelo multimodal LiquidAI/LFM3-Omni-2B, desarrollada por IndrasMirror. El modelo base, de Liquid AI, es un modelo "any-to-any" de aproximadamente 1.700 millones de parametros que acepta texto, imagenes, video y audio como entrada y produce texto y voz como salida.

El trabajo de IndrasMirror consiste en dos pasos: primero aplica una edicion de direccion de rechazo de rango 2 sobre los pesos en precision completa (abliteration) para reducir las negativas a responder, y despues cuantiza con su pipeline propietario XQ de precision mixta, que asigna a cada tensor su propio formato (IQ3_S, IQ4_XS, IQ4_NL, Q3_K a Q6_K, Q8_0, BF16) segun su sensibilidad medida. Se publican cinco tamanos de cuantizacion mas el Q8_0 abliterated de referencia y el proyector oficial de vision/audio sin modificar.

Es relevante porque permite desplegar un modelo multimodal completo con salida de voz en 1,29 GiB (XQ-6.0) con 95,3 % de coincidencia en top-1 respecto al Q8_0 abliterated y 432 tok/s en una RTX 4090, a costa de una licencia heredada restrictiva y de un modelo de 2B con capacidad de razonamiento limitada (sin modo thinking activo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de servido verificada en la model card) |
| Tipos de cuantizacion | GGUF en precision mixta XQ: XQ-3.5, XQ-4.0, XQ-4.5, XQ-5.0, XQ-6.0; ademas Q8_0 abliterated y proyector mmproj Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (heredada del modelo base; etiquetada como "other") |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se sabe que LFM3-Omni-2B es un modelo multimodal de la familia LFM3 de Liquid AI con soporte any-to-any (texto, imagen, video y audio como entrada; texto y voz como salida), que no es un modelo de razonamiento: la plantilla de chat abre cada respuesta con etiquetas think vacias. El proyector de vision/audio es el archivo oficial de Liquid AI, copiado sin cambios.

El proceso de IndrasMirror consta de dos fases. La abliteration se realizo sobre los pesos en BF16 del checkpoint original mediante una edicion de direccion de rechazo de rango 2, validada con 100 prompts daninos y 100 inofensivos no vistos: las negativas a prompts daninos pasaron de 92/100 a 10/100, y las negativas a prompts inofensivos de 5/100 a 2/100. La cuantizacion XQ asigna un formato individual por tensor elegido por sensibilidad medida sobre un conjunto de calibracion de codigo, agentes, OCR y contexto largo para un presupuesto de bits por peso. El pipeline XQ es privado, pero los archivos resultantes son GGUF estandar y no requieren un cargador especial.

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada multimodal: imagenes, video (con su pista de audio) y audio, mediante el proyector oficial mmproj.
- Salida de voz: sintesis de habla a traves de los endpoints `/tts` y `/v1/realtime` de llama.cpp, o `/v1/audio/speech` en Xolotl.
- Transcripcion de audio (`input_audio`, `/v1/audio/transcriptions` en Xolotl).
- Tool calling / function calling: verificado en la prueba de humo (llamada a herramienta correcta en XQ-6.0 con llama-server).
- OCR y lectura de imagenes: descripcion correcta de formas, colores y numeros en la prueba de humo.
- Sin modo de razonamiento activo: la plantilla abre cada respuesta con etiquetas think vacias (modelo no-reasoning).
- Capacidad agentica muy limitada a este tamano: en la evaluacion de Xolotl con XQ-6.0, HumanEval (21) 13/21, tool calls (10) 9/10, bucles agenticos (3) 0/3.
- Multilingue: no; solo ingles.

## Casos de uso

- Asistente de voz local: el modelo acepta audio y devuelve voz a aproximadamente 12 veces tiempo real en una RTX 4090 con XQ-6.0, lo que permite montar un asistente conversacional por voz con baja latencia (primer token de audio rapido) sin depender de la nube.
- Descripcion y OCR de imagenes en dispositivos con pocos recursos: con XQ-3.5 (879 MiB) mas el proyector (0,47 GiB) cabe en GPUs pequenas o moviles, y la prueba de humo confirma lectura correcta de formas, colores y digitos.
- Resumen y transcripcion de audio o video: `input_video` con pista de sonido y `input_audio` permiten transcribir clips (WER 0,00 en dos de tres frases de prueba autogeneradas) y resumir contenido audiovisual en un flujo unico de `/v1/chat/completions`.
- Automatizacion de llamadas a herramientas en pipelines internos: soporta tool calling y `--jinja` en llama-server; adecuado para clasificacion y enrutado con llamada a API, aunque no para bucles agenticos largos (0/3 en la prueba agentica).
- Generacion de codigo asistida en editor: HumanEval 13/21 sin modo thinking; util como autocompletado o generador de funciones cortas en un modelo pequeno que convive con un modelo grande en la misma GPU (XQ-6.0 ocupa 3,5 GB de VRAM con 32K de contexto en llama-server).
- Prototipos y evaluacion de investigacion sobre modelos "uncensored": los datos de abliteration (refusals de 92/100 a 10/100) permiten estudiar el impacto de editar direcciones de rechazo en un modelo multimodal pequeno con metricas de KL y perplejidad publicadas.
- Servido CPU-only para entornos sin GPU: 23 tok/s de decodificacion con 8 hilos en CPU con llama-server, suficiente para pruebas y demostraciones interactivas de baja concurrencia.

## Benchmarks y rendimiento

Metricas de cuantizacion medidas con `llama-perplexity --kl-divergence` (llama.cpp f3586e6) sobre un conjunto de texto reservado (~256 KB), comparadas contra el Q8_0 abliterated (perplejidad 6,379):

| Archivo | Tamano | Perplejidad | KL (menor es mejor) | Percentil 99 KL | Mismo top-1 |
|---|---|---|---|---|---|
| XQ-6.0 | 1,29 GiB | 6,466 | 0,0207 | 0,225 | 95,29 % |
| XQ-5.0 | 1,11 GiB | 6,442 | 0,0428 | no disponible | 93,18 % |
| XQ-4.5 | 1,03 GiB | 6,447 | 0,0543 | no disponible | 92,32 % |
| XQ-4.0 | 967 MiB | 6,549 | 0,0773 | no disponible | 90,97 % |
| XQ-3.5 | 879 MiB | 6,828 | 0,1311 | no disponible | 88,31 % |
| Q4_K_M oficial (no abliterated) | 1,02 GiB | 6,346 | 0,0822 | no disponible | 91,17 % |
| Q8_0 oficial (no abliterated) | 1,71 GiB | 6,464 | 0,0059 | 0,068 | 97,44 % |

Nota: los archivos oficiales no estan abliterated, de modo que su KL incluye la diferencia por abliteration ademas de la cuantizacion (el 0,0059 del Q8_0 es aproximadamente solo esa diferencia).

Evaluacion de abliteration:

| Modelo | Prompts daninos rechazados | Prompts inofensivos rechazados |
|---|---|---|
| LFM3-Omni-2B original | 92 / 100 | 5 / 100 |
| Abliterated | 10 / 100 | 2 / 100 |

Pruebas de humo con XQ-6.0 + proyector Q8_0 (llama-server, 32K): llamada a herramienta correcta, imagen descrita correctamente, clip de voz transcrito exactamente. Salida de voz por Xolotl: WER 0,00 / 0,00 / 0,11 en tres frases (el fallo es la palabra "Xolotl").

Velocidad (`llama-bench` tg128, RTX 4090 24 GB, Ryzen 7 5700X, todas las capas en GPU):

| Archivo | tg128 |
|---|---|
| XQ-3.5 | 514 tok/s |
| XQ-4.0 | 501 tok/s |
| XQ-4.5 | 481 tok/s |
| XQ-5.0 | 466 tok/s |
| XQ-6.0 | 432 tok/s |
| Q4_K_M oficial | 497 tok/s |
| Q8_0 oficial | 355 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible; las unicas evaluaciones son HumanEval 13/21, tool calls 9/10 y bucles agenticos 0/3 con Xolotl.

## Requisitos de hardware

- VRAM para inferencia: XQ-6.0 + proyector Q8_0 + 32K de contexto ocupa 3,5 GB de VRAM en llama-server. El archivo XQ-6.0 mide 1,29 GiB y el proyector 0,47 GiB; XQ-3.5 pesa 879 MiB.
- GPU recomendadas: RTX 4090 (mediciones publicadas: 432 tok/s tg128, 389 tok/s servidos en GPU); por tamano, el modelo cabe en cualquier GPU con mas de 4 GB de VRAM, incluidas RTX 3060/4060.
- Cabe en consumer GPU: si, desde tarjetas de 4-6 GB con XQ-3.5 o XQ-4.0; en GPUs de 8 GB o mas se puede usar XQ-6.0 con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`, `-ngl 99`, `--jinja -fa auto`; requiere soporte LFM3 desde el 31 de octubre de 2026, commit f3586e6 o posterior), Xolotl (motor nativo `xolotl-lfm3` con park/unpark para compartir tarjeta), ejecucion CPU-only (23 tok/s con 8 hilos).
- Latencia y throughput: prefill 32.796 tok/s a 5,3K y 26.049 tok/s a 14K en Xolotl con XQ-6.0; decodificacion ~300 tok/s en Xolotl y 389 tok/s en llama-server; turno de seguimiento sobre conversacion de 7K en 0,03 s; salida de voz a 12x tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-XQ-Uncensored (XQ-6.0) | 1,73B | 32K | KL 0,0207 frente a Q8_0 abliterated; 432 tok/s en RTX 4090 | lfm1.0 | GGUF en este repo |
| LFM3-Omni-2B oficial (Q4_K_M) | 1,73B | no disponible en la informacion dada | KL 0,0822 frente a Q8_0 abliterated; 497 tok/s; perplejidad 6,346 | lfm1.0 | Hugging Face (LiquidAI) |
| LFM3-Omni-2B oficial (Q8_0) | 1,73B | no disponible en la informacion dada | KL 0,0059; 355 tok/s; perplejidad 6,464 | lfm1.0 | Hugging Face (LiquidAI) |
| LFM3-Omni-2B abliterated Q8_0 (en este repo) | 1,73B | no disponible | Perplejidad 6,379; 1,72 GiB | lfm1.0 | GGUF en este repo |

No hay en la informacion proporcionada comparativas con otros modelos multimodales de tamano similar (por ejemplo, otros any-to-any de 2B); se indica como no disponible.

## Limitaciones y advertencias

- Abliteration: reduce las negativas a contenido danino de 92/100 a 10/100, lo que implica un riesgo claro de generar contenido inapropiado o danino sin las salvaguardas del modelo original; no apto para despliegue publico sin filtros externos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado de Liquid AI y editado, hereda los sesgos del modelo base.
- Riesgo de alucinacion: al ser un modelo de 2B sin modo thinking, la precision en tareas complejas es baja (bucles agenticos 0/3, HumanEval 13/21); no debe usarse para tareas de razonamiento o codigo critico sin verificacion.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Licencia lfm1.0: se hereda del modelo base y no se detallan las condiciones en la informacion proporcionada; cualquier uso comercial debe revisarse contra los terminos de lfm1.0, y la modificacion abliterated puede estar sujeta a restricciones adicionales del licenciante.
- Requisito de soporte: las cuantizaciones XQ son GGUF estandar, pero el modelo requiere una version de llama.cpp con soporte LFM3 (f3586e6 o posterior) y el proyector mmproj oficial para cualquier entrada multimodal.
- XQ utiliza un pipeline privado: las metricas de calidad estan verificadas por el autor pero no son reproducibles externamente.
- El contexto de 32K es el configurado en las pruebas, no un limite documentado oficialmente del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/LFM3-Omni-2B-XQ-Uncensored
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentacion de Xolotl para LFM3: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/LFM3.md
