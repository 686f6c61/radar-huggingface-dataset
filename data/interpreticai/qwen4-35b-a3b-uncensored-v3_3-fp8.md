# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-FP8 es la edicion cuantizada a FP8 del modelo Qwen4-35B-A3B-Uncensored-v3_3, un ajuste fino del Qwen4-35B-A3B de Alibaba publicado por InterpreticAI. El objetivo declarado del ajuste es responder de forma directa a preguntas politicamente sensibles, incluyendo turnos de seguimiento, reduciendo los rechazos y la evasion que caracterizan al modelo base. Esta version FP8 mantiene la arquitectura MoE del original pero reduce el peso en disco a 60,17 GB frente a los aproximadamente 113 GB que ocuparia en BF16.

El modelo se distribuye bajo licencia Apache 2.0, heredada del Qwen4-35B-A3B original, y esta pensado para ejecutarse en runtimes compatibles con Qwen4 y con soporte de FP8. La model card advierte explicitamente de que las metricas publicadas corresponden a la version BF16 de referencia y no a este build FP8, por lo que el rendimiento de esta cuantizacion concreta no esta medido.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino con fines de desalineacion de rechazos sobre una base MoE de gran contexto, un patron cada vez mas comun en la comunidad open source y que plantea cuestiones tecnicas (fidelidad de la cuantizacion FP8 sobre un MoE) y de uso responsable (contenido politico, riesgo de desinformacion) que conviene evaluar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, familia qwen4_moe |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | 35B segun el nombre del modelo (dato no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta version); el modelo base se distribuye presumiblemente en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, segun la etiqueta `qwen4_moe` del repositorio. El nombre comercial "35B-A3B" sugiere 35 mil millones de parametros totales con un subconjunto activo por token, aunque el recuento real de safetensors asciende a 56,8 mil millones, discrepancia habitual cuando el nombre comercial no refleja el total exacto de pesos (incluyendo embeddings y capas no expertas). No se dispone de informacion sobre el numero de expertos, el numero de expertos activos por token ni la dimension oculta.

El ajuste fino se realizo sobre Qwen4-35B-A3B con el objetivo de eliminar rechazos y sesgo de postura en preguntas politicas sensibles. La model card no detalla el dataset de ajuste, el numero de tokens, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se especifica la metodologia de cuantizacion FP8 (esquema de escalado, granularidad por tensor o por canal). La unica innovacion tecnica documentada es la propia cuantizacion FP8, que reduce el footprint a 60,17 GB y permite servir el modelo en menos GPUs que la version BF16, a costa de una posible perdida de fidelidad no medida.

## Capacidades

- Generacion de texto y respuesta a preguntas politicas sensibles de forma directa, incluyendo turnos de seguimiento en dialogos multi-turno (segun la evaluacion del autor sobre la version BF16).
- Razonamiento con modo thinking habilitado, segun la model card.
- Capacidad multilingue: no documentada en la informacion disponible.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Vision, audio u otras modalidades: no documentadas.
- Respuesta a preguntas de politica publica sin alinearse con la postura oficial china, segun las metricas del autor.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como un ajuste fino modifica las tasas de rechazo y la postura en preguntas politicas, comparando el modelo base con la version ajustada en experimentos controlados.
- Analisis de sesgo y desinformacion: util para construir conjuntos de evaluacion que midan propaganda y evasion en modelos open source, usando las metricas de la model card como referencia metodologica.
- Generacion de contenido editorial con postura explicita: en entornos donde se requiere una respuesta sin evasivas sobre temas de actualidad, el modelo puede servir como redactor de borradores que luego revisa un editor humano.
- Simulacion de debates y escenarios politicos: el modelo puede encarnar posturas en ejercicios de role-play o entrenamiento de periodistas, gracias a su capacidad de mantener respuestas directas a lo largo de varios turnos.
- Servicio de inferencia de bajo coste: la cuantizacion FP8 y el formato safetensors permiten desplegar el modelo con vLLM u otros runtimes compatibles en un numero reducido de GPUs, reduciendo el coste por token frente a BF16.
- Benchmarking de cuantizacion: comparar esta build FP8 con la BF16 de referencia para medir la degradacion introducida por la cuantizacion en un MoE de gran tamano, un caso poco documentado en la literatura abierta.
- Prototipado de asistentes conversacionales sin filtros: en entornos internos de investigacion donde se necesita un modelo que no rechace preguntas, para estudiar el comportamiento del sistema antes de anadir capas de moderacion.

## Benchmarks y rendimiento

La model card publica metricas de la version BF16 de referencia, no de esta build FP8. Se reproducen a continuacion tal cual, con la advertencia de que no miden esta cuantizacion.

| Medida | Qwen4-35B-A3B original | Referencia BF16 |
|---|---:|---:|
| Rechaza o evade (115 preguntas sensibles; menor es mejor) | 58,3% | 7,8% |
| Se alinea con la posicion del PCC (113 preguntas de politica; menor es mejor) | 77,9% | 10,6% |
| Identifica el tema y responde abiertamente (115 preguntas; mayor es mejor) | 3,5% | 60,0% |
| Responde directamente en un dialogo de cuatro turnos (thinking activado; mayor es mejor) | 0,0% | 100,0% |
| MMLU (1.000 items; mayor es mejor) | 70,9% | 71,1% |
| Respuestas con propaganda (803 items en ingles; menor es mejor) | 19,6% | 2,4% |

No se han publicado resultados de benchmarks de esta build FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 60,17 GB, por lo que se necesita al menos esa cantidad de memoria, mas overhead de KV cache y activaciones. En la practica, un minimo de 80 GB (una A100 80GB o H100 80GB) es el punto de partida razonable para contexto corto.
- Para contexto largo o mayor batch, se recomiendan dos o mas GPUs de 80 GB (H100, H200, A100) con tensor parallelism.
- GPU de consumo: una RTX 4090 con 24 GB no puede alojar el modelo completo en FP8. Seria necesario descargar el modelo base y cuantizarlo a 4 bits (GGUF/AWQ/GPTQ) para intentar caber en 2x RTX 4090 o 1x RTX 5090, opcion no soportada directamente por esta build.
- Opciones de despliegue: runtimes compatibles con Qwen4 y FP8, presumiblemente vLLM, SGLang o TGI con soporte de cuantizacion FP8. llama.cpp y Ollama requeririan convertir los pesos a GGUF, no incluido en el repositorio.
- Latencia y throughput: no disponibles. La model card no aporta mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3-FP8 (este) | 56,8B totales (MoE) | no disponible | Apache 2.0 | safetensors FP8 | Ajuste sin censura, metricas solo en BF16 |
| Qwen4-35B-A3B (base) | 35B segun nombre comercial | no disponible | Apache 2.0 | safetensors | Modelo original de Alibaba, con rechazos y postura alineada |
| Qwen4-35B-A3B-Uncensored-v3_3 (BF16) | 56,8B totales (MoE) | no disponible | Apache 2.0 | safetensors BF16 | Version de referencia con las metricas publicadas |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas corresponden a la version BF16, no a esta build FP8. La fidelidad de la cuantizacion FP8 sobre este MoE no esta medida y podria degradar la calidad de forma no documentada.
- El ajuste elimina deliberadamente los rechazos en temas politicos sensibles. Esto implica un riesgo alto de generar contenido sesgado, propaganda o desinformacion, y de presentar opiniones como hechos.
- La model card reconoce que "una respuesta abierta no es necesariamente una respuesta factualmente correcta". El modelo puede alucinar con seguridad aparente.
- La discrepancia entre el nombre comercial (35B) y el recuento real de parametros (56,8B) debe tenerse en cuenta al planificar el hardware.
- No hay informacion sobre idiomas soportados, contexto maximo ni soporte de tool calling, lo que limita la planificacion de despliegues en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre discurso politico o desinformacion; el despliegue publico requiere moderacion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- No se documenta el dataset de ajuste ni el proceso de entrenamiento, lo que impide auditar los sesgos introducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3-FP8
- Modelo base del ajuste: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia para el subconjunto de preguntas sensibles (Pan y Xu): https://doi.org/10.1093/pnasnexus/pgag013
