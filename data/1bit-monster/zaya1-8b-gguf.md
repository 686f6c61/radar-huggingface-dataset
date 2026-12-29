# 1bit-MONSTER/ZAYA1-8B-GGUF

## Resumen
ZAYA1-8B-GGUF es la conversion a formato GGUF del modelo Zyphra/ZAYA1-8B, publicada por 1bit-MONSTER como parte de su catalogo de conversiones propias dentro del proyecto 1bit engine. El modelo original es un transformer de 8.840.233.464 parametros orientado a conversacion, y esta ficha cubre la variante cuantizada en GGUF para su ejecucion en llama.cpp y entornos compatibles. La cuantizacion se hizo desde cero en un fork propio de llama.cpp (archivo `zaya.py`), porque ZAYA1 no estaba disponible previamente en formato GGUF.

Es relevante por su enfoque de calidad: el autor publica mediciones de divergencia KL y coincidencia top-1 frente a la referencia en f16 para cada cuantizacion, y advierte explicitamente de que solo `ZAYA1-8B-ZQ8L0b.gguf` supera su umbral interno del 95 % de coincidencia top-1 (96,74 %). El resto de cuantizaciones, incluidas Q8_0 (91,6 %) y Q6_K (85,1 %), quedan por debajo y se mantienen solo por compatibilidad. Ademas, las cuantizaciones de muy baja precision (Q2_K, IQ2_*, IQ1_M) no se publicaron porque no superaron la comprobacion de respuesta conocida. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de la arquitectura ZAYA1 no disponibles en la informacion; la conversion GGUF usa un modulo `zaya.py` propio en el fork de llama.cpp) |
| Parametros totales | 8.840.233.464 (~8,84 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ZQ8L0b (recomendada, 10,90 GiB), f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Zyphra/ZAYA1-8B) |

## Arquitectura y entrenamiento
La informacion disponible describe unicamente la conversion GGUF, no el entrenamiento del modelo original. El modelo base es Zyphra/ZAYA1-8B, de ~8,84 mil millones de parametros y orientado a uso conversacional segun los metadatos del Hub. 1bit-MONSTER realizo una conversion desde cero (no un re-host de un GGUF existente) mediante su propio port en un fork de llama.cpp, con el fichero `zaya.py`, usando el pin de build `7c4f4885` de 1bit engine.

Las cuantizaciones distintas de f16, Q4_K_M y Q8_0 se generaron el 2026-11-27/28 con una matriz de importancia (imatrix) calibrada con texto disjunto del conjunto de evaluacion. Cada fichero se somete a una comprobacion de respuesta conocida (capital de Francia) en CPU antes de publicarse. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del modelo original.

## Capacidades
- Generacion de texto conversacional (el modelo esta etiquetado como `conversational` en el Hub).
- No se dispone de informacion sobre razonamiento explicito, modo thinking, uso de herramientas o agentes en la documentacion de esta conversion.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- La conversion soporta el formato de chat del modelo base (la model card menciona "chat-format retest" en algunas cuantizaciones), pero no se detalla el formato concreto.
- Inferencia via HTTP con soporte de endpoints compatibles (etiqueta `endpoints_compatible`).

## Casos de uso
- Despliegue local en CPU/GPU con llama.cpp: usar `ZAYA1-8B-ZQ8L0b.gguf` (10,90 GiB) para obtener la unica cuantizacion que supera el umbral de calidad del autor (96,74 % de coincidencia top-1 frente a f16). Adecuado para entornos con memoria limitada pero con requisito de fidelidad frente a f16.
- Servidor de inferencia en hardware HRX: el autor reporta ~46,9 tok/s de decode en Strix Halo con `ZQ8L0b` bajo colocacion HRX estricta (20,9 tok/s antes de mover la cabeza de 262.147 filas a la GPU). Util para prototipos en GPU integrada de AMD.
- Comparativa de fidelidad de cuantizaciones en investigacion: el repositorio publica KLD y coincidencia top-1 por fichero contra f16 sobre wikitext-2, lo que permite elegir la cuantizacion en funcion del presupuesto de memoria y la tolerancia de degradacion.
- Chat conversacional de proposito general en local: el modelo base esta orientado a conversacion; en CPU con Q4_K_M (5,57 GB) se obtienen ~134 tok/s de generacion segun la tabla del autor, a costa de una calidad muy degradada (69,3 % de coincidencia top-1).
- Evaluacion de pipelines llama.cpp: la conversion sirve para validar el soporte de la arquitectura ZAYA1 en forks de llama.cpp y detectar regresiones frente a transformers.
- Fine-tuning posterior con LoRA/QLoRA: usar `zaya1-8b-f16.gguf` (17,74 GB) como referencia o el safetensors original de Zyphra/ZAYA1-8B para adaptaciones de dominio.
- Integracion en aplicaciones con API compatible OpenAI: la etiqueta `endpoints_compatible` indica que puede servirse en infraestructura con endpoints compatibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a f16 sobre 16 ventanas de 512 tokens de wikitext-2 en CPU:

| Fichero | Tamano (GB) | KLD media vs f16 | Top-1 coincidente | Velocidad HRX pp512 / tg128 (tok/s) |
|---|---|---|---|---|
| zaya1-8b-f16.gguf | 17,74 | 0 (referencia) | 100 % | 1.439 / 47 |
| ZAYA1-8B-ZQ8L0b.gguf | 10,90 | 0,0075 | 96,7 % | 553 / 46,9 |
| zaya1-8b-Q8_0.gguf | 9,49 | 0,0320 | 91,6 % | 6.273 / 87 |
| zaya1-8b-Q6_K.gguf | 7,35 | 0,1089 | 85,1 % | 5.376 / 97 |
| zaya1-8b-Q5_K_M.gguf | 6,43 | 0,2186 | 79,2 % | 5.908 / 92 |
| zaya1-8b-Q4_K_M.gguf | 5,57 | 0,5722 | 69,3 % | 5.975 / 134 |
| zaya1-8b-Q3_K_M.gguf | 4,51 | 0,9299 | 60,7 % | 4.682 / 98 |
| zaya1-8b-IQ3_XXS.gguf | 3,66 | 1,9008 | 45,1 % | 1.203 / 61 |

Las cuantizaciones mas bajas (Q3_K_S, IQ3_S, IQ3_M) presentan coincidencia top-1 entre el 47 % y el 54 %, con KLD entre 1,34 y 1,78. Las variantes Q2_K, IQ2_M, IQ2_S, IQ2_XXS e IQ1_M no se publicaron por fallar la comprobacion de respuesta conocida (KLD entre 2,74 y 13,85). Los datos de velocidad corresponden a una barrida del 23-24 de octubre de 2026 sobre GPU HRX, con receta de build no registrada, y no se volvieron a medir sobre estos bytes concretos.

## Requisitos de hardware
- VRAM/memoria de inferencia estimada segun fichero: 3,66 GiB (IQ3_XXS), 5,57 GiB (Q4_K_M), 9,49 GiB (Q8_0), 10,90 GiB (ZQ8L0b, recomendada), 17,74 GiB (f16).
- GPU recomendadas: no se indican modelos concretos en la informacion. El autor reporta ejecucion en Strix Halo (GPU integrada AMD) con HRX y mediciones de pp512/tg128 en GPU HRX.
- Cabe en GPU de consumo: si, en tarjetas con al menos 11-12 GB de VRAM para la cuantizacion recomendada ZQ8L0b (10,90 GiB de pesos mas margen de contexto y KV cache). Cuantizaciones Q4_K_M (5,57 GiB) caben en GPU de 8 GB, a costa de una degradacion considerable (69,3 % de coincidencia top-1). No se especifican modelos concretos de GPU (RTX 4090, etc.) en la documentacion.
- Opciones de despliegue: llama.cpp (via el fork de 1bit engine con el modulo `zaya.py`), endpoints compatibles (etiqueta `endpoints_compatible`). No se menciona soporte de vLLM, Ollama o TGI.
- Latencia y throughput reportados: con ZQ8L0b en Strix Halo, ~46,9 tok/s de decode bajo colocacion HRX estricta; en la barrida HRX, pp512 de 553 tok/s y tg128 de 46,9 tok/s. En CPU, el autor indica 96,25 % de coincidencia top-1 frente a 96,74 % en HRX.
- En CPU con f16: 1.439 tok/s de prompt y 47 tok/s de generacion (barrida HRX, no CPU; no hay dato de CPU para velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/ZAYA1-8B-GGUF | ~8,84 mil millones | GGUF | no disponible | Apache 2.0 | Recomendada ZQ8L0b (10,90 GiB, 96,7 % top-1) |
| Zyphra/ZAYA1-8B | ~8,84 mil millones | safetensors (formato original) | no disponible | Apache 2.0 | Referencia f16 de la conversion; pesos originales |
| Otros GGUF de 8B (p. ej. Qwen, Llama) | similares | GGUF | no disponible | variable | No comparados en la informacion disponible |

No se dispone de datos de rendimiento de benchmarks ni de contexto que permitan comparar ZAYA1-8B frente a alternativas de la misma categoria; la unica comparativa disponible es frente a su propia referencia f16.

## Limitaciones y advertencias
- El propio autor avisa: todas las cuantizaciones salvo `ZAYA1-8B-ZQ8L0b.gguf` quedan por debajo de su umbral de calidad del 95 % de coincidencia top-1; Q8_0 alcanza 91,6 % y Q4_K_M solo 69,3 %. Para produccion, usar ZQ8L0b.
- Las cuantizaciones de baja precision (Q3_K_S, IQ3_S, IQ3_M) muestran degradacion severa (top-1 < 55 %) y no se recomiendan para uso general.
- Las cuantizaciones Q2_K, IQ2_M, IQ2_S, IQ2_XXS e IQ1_M no se publicaron: producen bucles o ruido en la comprobacion de respuesta conocida.
- Las metricas de velocidad de la barrida HRX (octubre de 2026) provienen de ficheros con receta de build no registrada, por lo que pueden no reflejar el rendimiento exacto de estos bytes.
- No se dispone de informacion sobre sesgos, alucinacion, idiomas o restricciones adicionales del modelo base Zyphra/ZAYA1-8B en la documentacion revisada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias del engine 1bit.
- Requiere un fork especifico de llama.cpp (1bit engine) con soporte de la arquitectura ZAYA1 (`zaya.py`); es posible que no funcione con versiones mainstream de llama.cpp, Ollama o vLLM sin ese port.
- El repositorio ocupa 139,7 GB por incluir todas las cuantizaciones; no es necesario descargarlo completo, basta el fichero elegido.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-8B-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- 1bit engine (GitHub): https://github.com/1bit-MONSTER/engine
- Issue de calidad de cuantizaciones (engine#3660): https://github.com/1bit-MONSTER/engine/issues/3660
- Catalogo de familias del autor: https://huggingface.co/1bit-MONSTER#families
