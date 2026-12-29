# DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf

## Resumen

Esta ficha describe `DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf`, una cuantizacion GGUF de 13 GB del modelo `google/gemma-4-31B-it`. No es un modelo nuevo, sino un experimento de cuantizacion agresiva con tipos IQ3_NT e IQ4_NT generado por el usuario DZgas, pensado para ejecutar en CPU en equipos con 16 GB de RAM. El repositorio se publico el 29 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar la ficha.

La cuantizacion distribuye los pesos de la siguiente manera: `token_embd` y todas las capas de atencion en IQ4_NT, y las capas de feed-forward (FFN) en IQ3_NT, usando `estimate-imatrix` como metodo de calibracion. El autor indica que, a pesar del tamano reducido, la calidad observada es sorprendentemente buena y que el formato IQx_NT requiere AVX2 en la CPU. El tiempo de cuantizacion documentado fue de aproximadamente 9 horas y 52 minutos.

El modelo base, Gemma-4 31B it, es la variante instruccional de 31 mil millones de parametros de Google. No se dispone de informacion detallada sobre arquitectura, longitud de contexto o datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 31B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_NT (FFN), IQ4_NT (`token_embd` y atencion); versiones hermanas IQ4_NT e IQ5_K disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (13 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, una variante instruccional de 31 mil millones de parametros. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

El trabajo de cuantizacion realizado por DZgas sigue un analisis de sensibilidad por capas documentado en la model card. Segun sus notas, el orden de sensibilidad de mayor a menor es: atencion global, atencion local, `token_embd`, FFN up/gate y FFN down. El autor advierte de que cuantizar la atencion global o local por debajo de Q3 inutiliza el modelo, y que bajar `token_embd` a Q3 o menos hace que el modelo deje de reconocer palabras. Tambien senala que `estimate-imatrix` (implementado en ik_llama.cpp) mejora notablemente la calidad, incluso con IQ5_K, y no introduce sesgo de idioma.

## Capacidades

- Generacion de texto y conversacion instruccional (heredadas del modelo base `google/gemma-4-31B-it`).
- Razonamiento y codigo (capacidades del modelo base, sin validacion especifica en esta cuantizacion).
- Soporte multilingue no confirmado en la cuantizacion: el autor advierte de que los idiomas distintos del ingles son los mas perjudicados por la cuantizacion Q3-Q4.
- Contexto largo teoricamente soportado por el modelo base, pero el autor recomienda no usar cuantizacion de KV cache y mantener el contexto en f16 para preservar calidad.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Ejecucion local en CPU con 16 GB de RAM: pensado para usuarios sin GPU que quieran ejecutar un modelo de 31B; requiere compilar `ik_llama.cpp` manualmente con soporte AVX2.
- Prototipado e investigacion de cuantizacion: sirve como referencia para estudiar el impacto de IQ_NT en modelos grandes, con tabla de sensibilidad por capa publicada por el autor.
- Evaluacion comparativa de formatos: el repositorio ofrece tres variantes (IQ3_NT, IQ4_NT, IQ5_K) que permiten medir el compromiso entre tamano y calidad.
- Experimentos academicos con hardware modesto: util para validar tecnicas de cuantizacion no lineal en entornos sin acelerador.
- Pruebas de pipelines de inferencia en `ik_llama.cpp`: los ficheros solo son compatibles con este fork, no con `llama.cpp` estandar, por lo que sirven para validar integraciones con este runtime.
- Escenarios de baja exigencia en ingles: el autor sugiere que la calidad es "sorprendentemente buena", aunque no recomienda su uso en produccion con contexto largo o idiomas distintos del ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen (`unslop-test.png`) sin datos numericos, y el autor menciona observaciones cualitativas sobre calidad, pero no cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/RAM estimada: 13 GB de pesos en disco y en memoria para la version IQ3_NT. Con KV cache en f16 y contexto moderado cabe en un equipo de 16 GB de RAM.
- GPU recomendadas: no disponibles en la documentacion. El repositorio esta orientado a CPU, especificamente con la configuracion del autor (Ryzen 5 7600, AVX512 habilitado).
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16 GB de VRAM o mas (e.g. RTX 4080, RTX 4090, RTX 5080) usando `ik_llama.cpp` con backend CUDA, aunque no esta documentado por el autor.
- Requisito critico: la CPU debe soportar AVX2 como minimo, por los formatos IQx_NT.
- Despliegue: solo con `ik_llama.cpp` compilado manualmente; no es compatible con `llama.cpp` estandar, Ollama, vLLM ni TGI. Dentro de `ik_llama.cpp` funciona con backend CPU y, segun el fork, CUDA.
- Latencia y throughput: no disponibles. El autor solo menciona que se ejecuta en su Ryzen 5 7600 con AVX512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime | Tamano |
|---|---|---|---|---|---|---|
| gemma-4-31B-it-ik-IQ3_NT (este) | 31B | no disponible | GGUF IQ3_NT/IQ4_NT | Apache 2.0 | ik_llama.cpp | 13 GB |
| gemma-4-31B-it-ik-IQ4_NT | 31B | no disponible | GGUF IQ4_NT | Apache 2.0 | ik_llama.cpp | 18 GB |
| gemma-4-31B-it-ik-IQ5_K | 31B | no disponible | GGUF IQ5_K | Apache 2.0 | ik_llama.cpp | 22 GB |

No se dispone de datos de modelos alternativos de otros autores para comparar calidad o rendimiento, ya que no se han encontrado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: el autor advierte de que los idiomas distintos del ingles y el contexto largo son las areas mas degradadas con Q3-Q4.
- No usar cuantizacion de KV cache: el autor recomienda mantener el contexto en f16 para preservar calidad.
- Requisito AVX2: sin soporte AVX2 en la CPU, el modelo no funciona; el build debe hacerse con indicadores adecuados.
- Compatibilidad limitada: solo funciona con `ik_llama.cpp`, no con el `llama.cpp` estandar ni con otros runtimes (Ollama, TGI, vLLM). Requiere compilacion manual.
- Sensibilidad de capas: no bajar la atencion global o local por debajo de Q3 o el modelo se vuelve inutilizable; no bajar `token_embd` a Q3 o el modelo deja de reconocer palabras.
- Riesgo de alucinacion: aplica el riesgo del modelo base, que no es evaluable en esta cuantizacion por falta de benchmarks.
- Licencia Apache 2.0 en este repositorio, aunque la licencia del modelo base Google Gemma puede tener condiciones adicionales que el autor del modelo cuantizado no detalla; se recomienda revisar la licencia del modelo original antes de uso comercial.
- Repositorio sin adopcion: 0 descargas y 0 likes; no hay validacion externa de la calidad de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante IQ5_K: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ5_K.gguf
- Variante IQ4_NT: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf
- Fork de runtime: `ik_llama.cpp` (repositorio no enlazado en la model card).
