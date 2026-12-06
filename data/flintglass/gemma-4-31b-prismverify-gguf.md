# flintglass/Gemma-4-31B-PrismVerify-GGUF

## Resumen

Gemma-4-31B-PrismVerify es un modelo especializado en la deteccion de alucinaciones y la verificacion de fidelidad (faithfulness) en pipelines de generacion aumentada por recuperacion (RAG). Lo desarrolla el usuario flintglass como derivado afinado del modelo base Gemma-4, con 30.697.345.596 parametros totales (aproximadamente 31B). Su tarea principal es actuar como juez: dado un contexto recuperado y una respuesta generada, clasifica si la respuesta es fiel al contexto (FAITHFUL) o contiene informacion no sustentada (HALLUCINATED), devolviendo la decision en formato JSON.

El repositorio que nos ocupa contiene unicamente las cuantizaciones GGUF verificadas del modelo original, pensadas para su ejecucion local con llama.cpp y Ollama. El autor declara metricas de evaluacion muy altas en la model card: 98,97% de F1, 97,94% en pares contrafactuales (522/533), 1,13% de falsos positivos benignos y 100% de salida JSON valida.

Es relevante porque aborda uno de los problemas practicos mas acuciantes en sistemas RAG en produccion: la verificacion automatica de que las respuestas no inventan datos respecto al contexto recuperado, con un modelo lo bastante compacto como para ejecutarse en una GPU de 24 GB en cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Gemma-4) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (18 GB), Q5_K_M (21 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo deriva de Gemma-4, la familia de modelos abiertos de Google, y el recuento real de parametros en safetensors es de 30.697.345.596. El autor no especifica si emplea atencion densa o variantes hibridas, ni el numero de tokens de entrenamiento.

Respecto al entrenamiento, la model card solo indica que se trata de un afinado orientado a la verificacion de fidelidad en RAG y a la deteccion de alucinaciones, con salida estructurada en JSON. No se documentan la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. Las cuantizaciones GGUF han sido verificadas en vivo con llama-cli segun el autor.

## Capacidades

- Clasificacion de fidelidad: determina si una respuesta esta sustentada por el contexto (FAITHFUL) o no (HALLUCINATED).
- Deteccion de alucinaciones en respuestas generadas por otros modelos dentro de pipelines RAG.
- Salida estructurada en JSON valida (100% segun el autor), adecuada para integracion programatica.
- Deteccion de pares contrafactuales: identifica discrepancias sutiles entre contexto y respuesta (por ejemplo, cifras alteradas).
- Evaluacion de faithfulness a nivel de respuesta frente a un contexto dado.
- Ejecucion local mediante llama.cpp y Ollama en formato GGUF.
- Capacidad conversacional (tag conversational) heredada del modelo base.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Verificacion en pipelines RAG: tras generar una respuesta con un LLM, se pasa el contexto recuperado y la respuesta a PrismVerify para clasificar si es fiel antes de mostrarla al usuario; su formato JSON facilita el filtrado automatico.
- Moderacion de respuestas en atencion al cliente: interceptar respuestas que contradigan la documentacion recuperada (por ejemplo, cifras o politicas) y bloquearlas o regenerarlas.
- Control de calidad en generacion documental: validar que resumenes o informes generados no introduzcan datos ausentes en las fuentes, aprovechando su deteccion de pares contrafactuales.
- Evaluacion offline de sistemas RAG: usar el modelo como juez automatico para medir la tasa de alucinacion de un pipeline sobre un conjunto de pruebas, con bajo porcentaje de falsos positivos benignos (1,13% declarado).
- Guardrail en agentes: insertar una etapa de verificacion de fidelidad antes de ejecutar acciones o emitir respuestas finales basadas en contexto recuperado.
- Despliegue local y privado: al caber en una GPU de 24 GB en Q4_K_M, permite verificar fidelidad sin enviar datos sensibles a servicios externos.
- Investigacion en deteccion de alucinaciones: servir como baseline o componente de comparacion en estudios sobre faithfulness, dado su enfoque especifico y sus metricas publicadas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| F1 | 98,97% |
| Pares contrafactuales (pairwise) | 97,94% (522/533) |
| Falsos positivos benignos (FPR) | 1,13% (2,8x menor) |
| Salida JSON valida | 100,0% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB para Q4_K_M y 21 GB para Q5_K_M, mas overhead de contexto y cache KV.
- GPU recomendadas: tarjetas con 24 GB o mas (RTX 3090, RTX 4090, A100, H100). El autor indica que Q4_K_M funciona en una GPU de 24 GB.
- Apple Silicon: Q4_K_M cabe en equipos con 32 GB de memoria unificada segun el autor.
- Cabe en GPU de consumo: si, en modelos de 24 GB (RTX 3090/4090) con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de verificacion de fidelidad o deteccion de alucinaciones (parametros, contexto, rendimiento y licencia) que permitan una comparacion rigurosa. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Es un modelo especializado en verificacion de fidelidad, no un modelo generalista de generacion; su uso previsto es como juez, no como generador principal.
- Las metricas (98,97% F1, 1,13% FPR) son declaradas por el autor y no se han verificado de forma independiente.
- No se documentan sesgos conocidos, pero al derivar de Gemma-4 puede heredar sesgos del modelo base.
- Riesgo de alucinacion en la propia tarea de juicio: no se han publicado tasas de error fuera de los conjuntos evaluados por el autor.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion para contextos RAG largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Gemma-4 del que deriva.
- El repositorio contiene solo cuantizaciones GGUF (Q4_K_M, Q5_K_M); para otras precisiones hay que acudir al modelo base.
- Popularidad muy baja (31 descargas, 0 likes) en el momento de la consulta; ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
