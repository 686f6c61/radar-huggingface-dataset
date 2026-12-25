# naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-M-rad

## Resumen

DeepSeek-V4.1-Flash-1214-IQ2R-V4-M-rad es una cuantización de precisión mixta (principalmente 2 bits) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario naghs en formato `.rad` para el motor de inferencia Radiance. El modelo base es un modelo multimodal de tipo imagen-texto-a-texto con arquitectura de mezcla de expertos (MoE), que incluye torre de visión, expertos enrutados, expertos compartidos, tablas Engram y un borrador especulativo DSpark.

La variante IQ2R-V4-M introduce un cambio concreto respecto a la build IQ2R-V4: en 17 de las 40 capas (6-11, 14, 15 y 24-32), la mitad `down` de cada experto enrutado se almacena con códigos de 3 bits en lugar de 2 bits. Según el autor, esto reduce la divergencia KL frente a la API de DeepSeek de 0,1949 a 0,1599 nats con solo un 2,8 % más de tamaño de fichero y una pérdida de velocidad de decodificación de entre el 2 % y el 8 %.

Es relevante para desarrolladores e investigadores que necesiten ejecutar localmente un modelo de gran tamaño con calidad cercana al original en hardware de gama profesional (el autor lo probó en 3 GPU AMD Radeon AI PRO R9700 de 32 GB con tensor parallel), a costa de un fichero de 367,6 GB dividido en 8 partes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con expertos enrutados y compartidos, torre de visión y borrador especulativo DSpark; arquitectura base no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor mide prefill y decodificación con contextos de 60K y 100K tokens, pero no se especifica el máximo oficial) |
| Tipos de cuantizacion | IQ2R-V4 (2 bits sobre trellis calculado, escala f32 por fila, rotación Hadamard de 128, GPTQ) en expertos enrutados capas 1-39; 3 bits en `down` de capas 6-11, 14, 15 y 24-32; `iq2_xxs` en expertos enrutados de capa 0; `iq4_nl` en borrador DSpark (bloques 40-42); `q6_K`/`q5_K` en atención; `q6_K`/`q8_0` en expertos compartidos; `q6_K` en `engram_kv`, `token_embd` y `output`; FP8 E4M3 con escalas e8m0 en tabla Engram (`per_layer_token_embd`); f32/bf16 sin cuantizar en normas, routers, compresores, indexadores, pesos de hiperconexión y lineares del borrador |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), dividido en 8 partes por debajo de 50 GB; 367.592.218.624 bytes (342,35 GiB) |

## Arquitectura y entrenamiento

No se proporcionan datos sobre el entrenamiento del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (tokens, composición del dataset, RLHF/DPO). La información disponible describe únicamente el proceso de cuantización de esta build.

La cuantización utilizada, IQ2R-V4, aplica códigos de 2 bits sobre un trellis calculado, una escala f32 por fila, una rotación Hadamard de 128 y GPTQ a los expertos enrutados. La innovación de esta variante IQ2R-V4-M es la elevación selectiva a 3 bits de la mitad `down` de los expertos enrutados en 17 capas; el autor las eligió midiendo cuánto bajaba la KL al pasar cada par de capas a 3 bits. La capa 0 se mantiene en `iq2_xxs` porque, con expertos en trellis también en esa capa, la KL era un 1,3 % menor pero las respuestas podían variar según el historial del servidor; con `iq2_xxs` en capa 0, 13 prompts repetidos en distinto orden sobre dos cargas dieron el mismo resultado. El resto de pesos son idénticos byte a byte a la build IQ2R-V4.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con torre de visión incluida (lineares tal como se distribuyen, normas en f32).
- Razonamiento y conversación multi-turno (el autor evaluó con el razonamiento desactivado en la API de referencia).
- Generación de código, documentación y prosa (evaluado en el conjunto de calibración del autor con 161.261 posiciones de prosa, código, documentación y respuestas de chat).
- Decodificación especulativa con el borrador DSpark incluido (bloques 40-42 en `iq4_nl`), aunque el autor indica que no lo usa porque la especulación resultó más lenta en su configuración.
- Soporte de contextos largos medido empíricamente: prefill y decodificación con prompts de 60K y 100K tokens.
- Tool calling, function calling, agentes y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo de frontera en hardware de gama profesional: con 3 GPU AMD Radeon AI PRO R9700 de 32 GB en tensor parallel (tp 3) y 256 GB de DDR5, se obtienen 63,3 tok/s en decodificación de un chat y 140,0 tok/s agregados con 8 chats simultáneos, lo que permite servir cargas de trabajo reales sin depender de API externas.
- Procesamiento de documentos largos y multimodal: el modelo acepta imagen y texto y mantiene un rendimiento sostenido con contextos de 60K a 100K tokens (49,9 tok/s de decodificación a ~60K y prefill de 1.757 tok/s con un prompt de 62K tokens), adecuado para resumir informes extensos con capturas o escaneos adjuntos.
- Servicio de chat multi-usuario: los 140,0 tok/s agregados con 8 chats concurrentes permiten atender una cola moderada de conversaciones en una máquina única con 3 GPU.
- Evaluación de cuantizaciones y reproducibilidad de la inferencia: la capa 0 en `iq2_xxs` garantiza respuestas deterministas entre cargas con el mismo prompt repetido en distinto orden (verificado con 13 prompts), útil para pruebas de regresión y pipelines de evaluación.
- Despliegue con Radiance 2.13.0 o superior: el formato `.rad` está soportado por el motor Radiance, por lo que el modelo se integra directamente en flujos que ya usen ese runtime, sin conversión adicional.
- Investigación sobre cuantización de precisión extrema: las métricas publicadas (KL frente a la API de DeepSeek y frente a una build casi full-precision) permiten usar esta build como referencia para estudiar el impacto de esquemas de 2 y 3 bits en modelos MoE con visión.
- Generación de código asistida en local: la KL media frente a una build casi full-precision en código, documentación y chat es de 0,0273 nats (frente a 0,0306 de IQ2R-V4), lo que indica degradación muy baja en ese dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que "no task benchmarks were run on this file". Sí se publican métricas de fidelidad frente al modelo de referencia y velocidades medidas.

**Fidelidad frente a la API de DeepSeek** (OpenRouter, solo DeepSeek, razonamiento desactivado; 96 pasajes de WikiText-2, 28.194 posiciones en 95 respuestas):

| Metrica | IQ2_XXS | IQ2R-V4 | Este fichero |
|---|---|---|---|
| KL media (nats) | 0,2927 | 0,1949 | 0,1599 |
| KL mediana | 0,0104 | 0,0016 | 0,0013 |
| KL percentil 99 | 3,622 | 2,736 | 2,291 |
| KL percentil 99,9 | 6,274 | 5,279 | 4,507 |
| Coincidencia top-1 | 85,49 % | 88,91 % | 89,95 % |
| Perplejidad en respuestas de DeepSeek (referencia: 1,245) | 1,679 | 1,509 | 1,459 |

**Fidelidad frente a una build casi full-precision del autor** (expertos enrutados en `q8_0`, pesos densos en bf16; 161.261 posiciones):

| Metrica | IQ2_XXS | IQ2R-V4 | Este fichero |
|---|---|---|---|
| KL media, todo el texto | 0,1494 | 0,0969 | 0,0813 |
| KL media, prosa | 0,3328 | 0,2282 | 0,1883 |
| KL media, código, documentación y chat | 0,0568 | 0,0306 | 0,0273 |

Frente a IQ2R-V4, la KL media baja 0,035 nats (intervalo del 95 %: 0,030 a 0,040) y la coincidencia top-1 sube 1,0 punto (0,7 a 1,4).

**Velocidad medida** (3 x AMD Radeon AI PRO R9700 de 32 GB, dos en PCIe 5.0 x8 y una en PCIe 5.0 x4, 256 GB DDR5, tensor parallel tp 3, Radiance 2.13.0, sin especulación):

| Metrica | IQ2R-V4 | Este fichero |
|---|---|---|
| Decodificación, un chat | 64,8 tok/s | 63,3 tok/s |
| Decodificación, un chat, media sobre 8 prompts | 60,9 tok/s | 58,1 tok/s |
| Decodificación, 8 chats a la vez | 145,2 tok/s totales | 140,0 tok/s totales |
| Prefill, prompt de 62K tokens | 1.670 tok/s | 1.757 tok/s |
| Prefill, prompt de 100K tokens | 1.644 tok/s | 1.706 tok/s |
| Decodificación, un chat a ~60K de contexto | 54,0 tok/s | 49,9 tok/s |
| Decodificación, un chat a ~100K de contexto | 53,5 tok/s | No disponible (cifra cortada en la información proporcionada) |
| Tamano de fichero | 357,8 GB | 367,6 GB |

Las cifras a 60K y 100K de contexto varían unos 2 tok/s entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 367,6 GB, dividido en 8 partes por debajo de 50 GB. El autor lo ejecutó con tensor parallel sobre 3 GPU de 32 GB (96 GB de VRAM total), lo que implica que el modelo no cabe íntegro en VRAM y se reparte entre memoria de GPU y memoria del sistema (256 GB DDR5 en la configuración de prueba).
- GPU recomendadas: 3 x AMD Radeon AI PRO R9700 de 32 GB (configuración medida por el autor). No hay datos publicados para A100, H100, RTX 4090 u otras GPU.
- GPU de consumo: no disponible; con 342,35 GiB de pesos, no es viable en una GPU de consumo individual.
- Opciones de despliegue: Radiance 2.13.0 (formato `.rad` nativo). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: 63,3 tok/s de decodificación con un chat y 140,0 tok/s agregados con 8 chats en la configuración anterior; prefill de 1.757 tok/s con un prompt de 62K tokens.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Tamano | KL frente a API DeepSeek | Decodificacion (1 chat) | Licencia |
|---|---|---|---|---|---|
| IQ2_XXS build (naghs) | `.rad`, IQ2_XXS | 370,8 GB | 0,2927 | 68,4 tok/s | MIT |
| IQ2R-V4 build (naghs) | `.rad`, IQ2R-V4 2 bits | 357,8 GB | 0,1949 | 64,8 tok/s | MIT |
| Este fichero (IQ2R-V4-M) | `.rad`, 2 bits con `down` a 3 bits en 17 capas | 367,6 GB | 0,1599 | 63,3 tok/s | MIT |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Pesos originales | No disponible | Referencia | No disponible | No disponible |

La build IQ2R-V4-M se sitúa entre IQ2R-V4 e IQ2_XXS en tamaño y ofreces la menor divergencia KL de las tres build comparadas, con una penalización de velocidad de decodificación de aproximadamente el 2 % respecto a IQ2R-V4.

## Limitaciones y advertencias

- No se han ejecutado benchmarks de tareas; las métricas publicadas son de fidelidad de distribución (KL) y velocidad, no de capacidad real en tareas concretas.
- La selección de las 17 capas se hizo sobre el mismo texto de calibración empleado para medir la KL en código, documentación y chat, y la parte de prosa es la misma que la del primer test; ninguna de las dos es un conjunto de prueba no visto. El autor aporta una comprobación dividiendo las respuestas por mitades: elegir las capas con la primera mitad da las mismas 17, y con la segunda bajan la KL un 17 %.
- La cuantización a 2 bits sobre expertos enrutados implica una degradación no nula frente al modelo original: la coincidencia top-1 con la API de DeepSeek es del 89,95 %, y el percentil 99,9 de KL alcanza 4,507 nats.
- En la build con expertos en trellis también en la capa 0 se observó no determinismo en las respuestas según el historial del servidor; esta build evita ese problema con `iq2_xxs` en la capa 0, pero conviene verificar el comportamiento en otras configuraciones de servidor.
- El borrador especulativo DSpark está incluido pero el autor no lo usa porque resultó más lento en su configuración; su rendimiento en otros entornos es desconocido.
- La licencia MIT se aplica a esta build; no se ha indicado en la información disponible la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, por lo que conviene verificarla antes de uso comercial.
- La longitud máxima de contexto oficial no está indicada; las mediciones llegan a 100K tokens, pero no se documenta el límite del modelo base.
- Los idiomas soportados no están disponibles.
- La build está dividida en 8 ficheros por debajo de 50 GB; es necesario reconstruir o cargar todas las partes para usar el modelo.
- No hay información sobre sesgos conocidos del modelo base ni sobre su riesgo de alucinación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-M-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build IQ2R-V4: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-rad
- Build IQ2_XXS: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2_XXS-rad
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
