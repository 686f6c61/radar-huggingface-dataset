# LaMOP/qwen3-8b-medieval-lora

## Resumen
`LaMOP/qwen3-8b-medieval-lora` es un adaptador LoRA/QLoRA desarrollado por LaMOP sobre el modelo base `Qwen/Qwen3-8B`, especializado en reconocimiento de entidades nombradas (NER) en textos en latín y francés medieval. No es un modelo autonomo: requiere cargarse junto al modelo base Qwen3-8B de 8.000 millones de parametros.

El adaptador resuelve un problema concreto de las humanidades digitales: la extraccion estructurada de entidades (PER, LOC, NORP y MISC) en corpus historicos, devolviendo un JSON con los spans detectados. Segun la model card, mejora el F1 micro de todas las etiquetas desde 0,5755 en el modelo base hasta 0,9150 con el adaptador, sobre un conjunto de desarrollo de 348 textos y 322 spans de referencia.

Su relevancia radica en que demuestra que un ajuste QLoRA de bajo coste (1 hora y 23 minutos en una NVIDIA L40S) puede convertir un LLM generalista de 8B en un extractor NER fiable para lenguas y periodos historicos, con 43,6 millones de parametros entrenables (0,53 % del total) y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-8B (transformer decoder-only causal) |
| Parametros totales | 43.646.976 parametros entrenables del adaptador (0,5301 % del modelo base); el base Qwen3-8B cuenta con 8.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en entrenamiento e inferencia segun la model card) |
| Tipos de cuantizacion | QLoRA con NF4 en 4 bits, doble cuantizacion y computo en bf16 para el modelo base; el adaptador se guarda en safetensors |
| Idiomas soportados | latin (la) y frances medieval (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` de 174.655.536 bytes) |

## Arquitectura y entrenamiento
El adaptador se entrena mediante QLoRA sobre el modelo base `Qwen/Qwen3-8B` (revision `b968826d9c46dd6066d109eabc6255188de91218`), con cuantizacion NF4 de 4 bits, doble cuantizacion y computo en bf16. Los modulos objetivo de las matrices LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango 16, alpha 32 y dropout 0,05.

El entrenamiento es de modelizacion causal sobre el corpus, con la perdida de NER enmascarada sobre el prompt para que el modelo aprenda a generar unicamente el JSON de salida. Se realizo 1 epoch con 847 pasos, batch efectivo de 16 (4 por dispositivo con acumulacion de 4), longitud maxima de 2.048 tokens, optimizador `paged_adamw_8bit`, learning rate 2e-4 con scheduler cosinus y warmup del 3 %, y gradiente clipping de 0,3. La ejecucion completa duro 5.006 segundos (aproximadamente 1 hora y 23 minutos) en una NVIDIA L40S de 46 GB, con un pico de memoria de 23,99 GB. La semilla utilizada fue 42, aunque la reproductibilidad bit a bit no esta garantizada.

## Capacidades
- Extraccion de entidades nombradas con etiquetas PER (persona), LOC (lugar), NORP (nacionalidad o grupo politico/religioso) y MISC, segun el prompt de sistema documentado.
- Generacion de salida estructurada en JSON con la forma `{"spans":[{"surface":"...","label":"..."}]}`.
- Procesamiento de texto en latin y frances medieval, incluyendo obras historicas.
- Uso mediante chat template con etiquetas think desactivadas (`enable_thinking=False`), pensado para generacion directa sin razonamiento intermedio.
- Inferencia en modo greedy (`do_sample=False`) reproduciendo los resultados reportados.
- Funciona como modelo complementario: no sustituye al base, es un adaptador que se monta sobre el.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Extraccion NER sobre corpus historicos: procesar ediciones digitalizadas de textos latinos y franceses medievales y obtener lista de entidades con etiqueta, integrandose en pipelines de edicion digital (por ejemplo, para indexacion de colecciones documentales de archivo).
- Analisis de prosopografia historica: identificar menciones de personas (PER) y lugares (LOC) en crónicas y cartularios para construir grafos de relaciones entre individuos y localizaciones geograficas.
- Enriquecimiento de catálogos bibliograficos en humanidades digitales: etiquetar registros de catalogos medievales con NORP y LOC para mejorar la busqueda facetada.
- Investigacion en linguistica historica cuantitativa: extraer frecuencias de menciones de entidades por periodo o region y analizar la evolucion del uso de nombres de lugar.
- Indexacion de ediciones criticas: complementar indices onomasticos y toponimicos impresos generando propuestas automaticas sujetas a revision filologica.
- Formacion o asistencia en paleografia y edicion: ayuda al editor a localizar rapidamente entidades prominentes en transcripciones largas segmentadas en ventanas de 2.048 tokens.
- Evaluacion de LLM sobre lenguas historicas: servir como referencia para medir la capacidad de modelos genericos (Qwen3-8B base u otros) en dominio restringido.

## Benchmarks y rendimiento
Los datos se han evaluado sobre 348 textos de desarrollo con 322 spans de referencia, generacion greedy con `max_new_tokens=256`, y metrica de multiset exacto sobre `surface + label` (multiplicidades contadas; JSON o spans invalidos como falsos positivos).

| Medida | Modelo base Qwen3-8B | Adaptador LoRA |
|---|---:|---:|
| F1 PER+LOC | 0,6907 | 0,9275 |
| F1 PER | 0,7869 | 0,9456 |
| F1 LOC | 0,5375 | 0,8806 |
| F1 NORP | 0,3000 | 0,8780 |
| F1 micro, todas las etiquetas | 0,5755 | 0,9150 |
| Respuesta exacta por texto | 0,6006 | 0,9109 |
| JSON invalidos | 7 | 0 |

Detalle del adaptador sobre el conjunto de desarrollo:

| Etiqueta | Precision | Recall | F1 | Spans de referencia |
|---|---:|---:|---:|---:|
| PER | 0,9375 | 0,9538 | 0,9456 | 173 |
| LOC | 0,8676 | 0,8939 | 0,8806 | 66 |
| NORP | 0,8889 | 0,8675 | 0,8780 | 83 |
| PER+LOC (micro) | 0,9180 | 0,9372 | 0,9275 | 239 |
| Todas (micro) | 0,9108 | 0,9193 | 0,9150 | 322 |

No se han publicado resultados en otros benchmarks publicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- MOdelo base cargado en 4 bits NF4 (configuracion recomendada en la model card): el pico de memoria en entrenamiento fue de 23,99 GB en una NVIDIA L40S de 46 GB; para inferencia en 4 bits el modelo base de 8B ocupa aproximadamente 5-6 GB, mas overhead de contexto y KV cache.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100, RTX 4090 con 24 GB y GPUs consumer similares capaces de alojar el modelo en 4 bits.
- Viabilidad en consumer GPU: si, en GPUs con 12-16 GB o mas cargando Qwen3-8B en NF4; en 8-bit (INT8) requiere aproximadamente 10-12 GB y en bf16 (full precision del base) en torno a 16-18 GB.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (procedimiento documentado), Accelerate para `device_map`, y otras herramientas compatibles con safetensors y PEFT como vLLM o TGI (aunque no se proporcionan guias especificas para ellas en la informacion disponible).
- Latencia y throughput: no disponibles como cifras medidas; la model card solo documenta el tiempo de entrenamiento (1 h 23 min en L40S) y `max_new_tokens=256` para evaluacion.
- Software probado: Python 3.13, PyTorch 2.9.1+cu128, Transformers 4.57.6, PEFT 0.18.1, Accelerate 1.12.0, bitsandbytes 0.48.2 y CUDA 12.8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LaMOP/qwen3-8b-medieval-lora` (adaptador) | 43,6 M entrenables sobre base 8B | 2.048 tokens | la, fr medieval | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3-8B` (base sin adaptar) | 8.000 M | Segun configuracion del base | Multilingue | Apache 2.0 | Hugging Face |
| `LaMOP/qwen3-8b-medieval-lora` sin adaptar en NER (modelo base en la misma tarea) | 8.000 M | 2.048 tokens | la, fr | Apache 2.0 | Hugging Face |

La comparativa principal es frente al modelo base en la misma tarea: el adaptador mejora el F1 micro de todas las etiquetas de 0,5755 a 0,9150 y reduce los JSON invalidos de 7 a 0 sobre el conjunto de desarrollo. No se han identificado en la informacion disponible otros adaptadores NER comparables especificamente para latin o frances medieval.

## Limitaciones y advertencias
- Al ser un adaptador, no puede utilizarse de forma autonoma: requiere cargar `Qwen/Qwen3-8B` y aplicar los pesos LoRA con PEFT.
- La metrica utilizada (`surface + label` con multiset) no garantiza la identificacion de la ocurrencia exacta cuando un nombre se repite o aparece dentro de una palabra mas larga.
- El modelo no produce offsets de caracteres fiables, segun advierte la propia model card.
- Riesgo de alucinacion: el adaptador puede generar superficies, etiquetas o JSON invalidos; se recomienda validacion aplicativa del JSON y verificacion de que cada `surface` aparece realmente en el texto original.
- Posible ruido en las anotaciones y presencia de ejemplos sinteticos en el conjunto de entrenamiento, lo que puede limitar la generalizacion a corpus no vistos.
- La longitud de contexto practica es de 2.048 tokens; los documentos mas largos deben segmentarse, con el riesgo de perder entidades que crucen los limites de fragmento.
- La cobertura linguistica se restringe a latin y frances medieval; no hay datos de rendimiento en espanol, catalan u otras variedades.
- La reproductibilidad bit a bit no esta garantizada (semilla 42 declarada, pero sin garantia explicita).
- El modelo tiene 0 descargas y 0 likes a fecha de creacion: no existe todavia evidencia comunitaria de uso ni validacion independiente.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero debe cumplirse la licencia del modelo base Qwen3-8B y verificar terminos adicionales si aplican.
- No se han documentado evaluaciones out-of-domain, por lo que el rendimiento fuera del dominio medieval puede degradarse.

## Enlaces
- Hugging Face: https://huggingface.co/LaMOP/qwen3-8b-medieval-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper QLoRA: https://arxiv.org/abs/2305.14314
