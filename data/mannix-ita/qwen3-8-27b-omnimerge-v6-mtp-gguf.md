# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-Omnimerge-v6-MTP-GGUF es una coleccion de cuantizaciones GGUF del modelo ManniX-ITA/Qwen3.8-27B-Omnimerge-v6, un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B. Lo publica el usuario ManniX-ITA y esta orientado a inferencia local y a decodificacion especulativa, ya que conserva la cabeza MTP (multi-token prediction) ademas del proyector de vision en F16.

El modelo base declara arquitectura Qwen3.5 con 27.780 millones de parametros (27.320.697.856 segun los metadatos del Hub), pipeline image-text-to-text y licencia Apache 2.0. El repo ofrece 23 niveles de cuantizacion, desde F16 hasta IQ2_XXS, todos redondeados con K-FAC (redondeo consciente de la Hessiana sobre las proyecciones MLP y de atencion, tanto full attention como linear attention), con el fichero imatrix.dat archivado para hacer las variantes imatrix reproducibles y auditables.

Su relevancia actual es practica: permite ejecutar un modelo multimodal de ~27,8 B en GPUs de consumo de 12 a 24 GB con perdidas KL medidas y documentadas, e incluye una variante IQ2_XXS obtenida por destilacion consciente de cuantizacion (QAD) en lugar de un simple redondeo, lo que reduce la degradacion en el extremo de baja precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer con atencion completa y atencion lineal, cabeza MTP) |
| Parametros totales | 27,78 B (27.320.697.856 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_XL, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyector de vision en F16) |

## Arquitectura y entrenamiento

La model card indica arquitectura Qwen3.5 y describe el modelo como un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B. La arquitectura combina atencion completa y atencion lineal, lo que se refleja en las notas de cuantizacion: los tensores de linear attention (qkv/gate, ssm_out, ssm_alpha/beta) reciben tipos mas anchos que los de un `llama-quantize` estandar porque son mas sensibles al error. Se conserva la cabeza MTP (`blk.64.*`, 866 tensores), lo que habilita decodificacion especulativa, y se publica el proyector de vision en F16 junto a los pesos cuantizados.

El proceso de cuantizacion es el elemento tecnico mas destacable. Las 23 variantes se redondearon con K-FAC, aplicando factores de la Hessiana tanto al MLP como a todas las proyecciones de atencion (full y linear). Las variantes imatrix se recalcularon con una receta on-policy: factores K-FAC e imatrix recogidos sobre generaciones del propio v6 en lugar de trazas de Gemma, evaluados sobre 211.855 posiciones retenidas del propio trafico del modelo. La variante IQ2_XXS no es un redondeo sino un estudiante QAD: parte del redondeo K-FAC como semilla y entrena cada tensor cuantizado contra el modelo BF16 durante una pasada sobre generaciones propias del v6 (6.537 ventanas de 16k tokens, 107 M tokens), evaluandose en ventanas retenidas del mismo trafico.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento (etiquetas think) segun las features declaradas.
- Vision e image-text-to-text: el repo incluye proyector de vision en F16 y el pipeline declarado es image-text-to-text.
- Decodificacion especulativa mediante cabeza MTP, con tags explicitos `mtp` y `speculative-decoding`.
- Cuantizacion con imatrix reproducible (imatrix.dat archivado en el repo).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: con Q4_K_M (17,01 GB, KL 0,00420) el modelo cabe en tarjetas de 24 GB y permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas sin depender de APIs externas.
- Despliegue en equipos de 12 GB: IQ2_XS (9,75 GB, KL 0,06112) es el nivel mas pequeno recomendado por el autor para tarjetas de 12 GB, y IQ2_XXS (9,22 GB, KL 0,06465, top-1 0,9190) es el nivel minimo para llama.cpp y ollama estandar, util para prototipado y pruebas de concepto en portatiles.
- Servicio conversacional autoalojado: el tag `conversational` y la compatibilidad con endpoints permiten montar un chat interno en ingles con llama.cpp u Ollama, eligiendo Q6_K (22,43 GB) como nivel de referencia de evaluacion si hay VRAM suficiente.
- Aceleracion por decodificacion especulativa: al conservar la cabeza MTP, el modelo puede usarse en pipelines de llama.cpp que explotan speculative decoding para reducir la latencia por token en generacion autoregresiva.
- Evaluacion y auditoria de cuantizaciones: al archivar imatrix.dat y documentar KL por nivel, el repo sirve como banco de pruebas para comparar recetas de cuantizacion (K-FAC frente a `llama-quantize` plano, QAD frente a redondeo) sobre trafico real del propio modelo.
- Razonamiento asistido por vision en entornos sin conexion: el modo de razonamiento junto con el proyector de vision permite tareas de analisis de documentos o imagenes tecnicas en instalaciones aisladas, siempre que el idioma de trabajo sea ingles.
- Fine-tuning o destilacion posterior: los pesos F16 y el modelo base sin cuantizar permiten partir de la version completa para ajustes especificos antes de volver a cuantizar con la receta K-FAC.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica, en cambio, perdidas KL por nivel de cuantizacion evaluadas sobre trafico retenido del propio v6 (211.855 posiciones):

| Nivel | Tamano | KL, `llama-quantize` + imatrix | KL, K-FAC (MLP + atencion) | Delta KL | Notas |
|---|---|---|---|---|---|
| Q8_0 | 29,05 GB | 0,00069 | 0,00063 | -9,3 % | casi sin perdida |
| Q6_K_L | 23,05 GB | 0,00120 | 0,00089 | -26,3 % | Q6_K con output/embed en Q8_0 |
| Q6_K | 22,43 GB | 0,00129 | 0,00098 | -24,6 % | nivel de referencia de evaluacion |
| Q5_K_L | 20,42 GB | 0,00210 | 0,00154 | -26,4 % | |
| Q5_K_M | 19,64 GB | 0,00218 | 0,00162 | -25,5 % | |
| Q5_K_S | 18,97 GB | 0,00234 | 0,00177 | -24,5 % | |
| Q4_K_L | 17,95 GB | 0,00605 | 0,00409 | -32,4 % | |
| Q4_K_M | 17,01 GB | 0,00611 | 0,00420 | -31,3 % | ollama `:latest`, tarjetas de 24 GB |
| Q4_K_S | 15,84 GB | 0,00705 | 0,00491 | -30,4 % | |
| IQ4_XS | 15,54 GB | 0,00755 | 0,00505 | -33,1 % | 4 bits mas pequeno |
| IQ4_NL | 16,23 GB | 0,00734 | 0,00497 | -32,3 % | |
| Q3_K_XL | 14,82 GB | 0,02649 | 0,01388 | -47,6 % | el autor lo desaconseja frente a Q3_K_L |
| Q3_K_L | 14,95 GB | 0,02393 | 0,01239 | -48,2 % | el autor lo desaconseja frente a IQ4_XS |
| Q3_K_M | 13,71 GB | 0,02658 | 0,01397 | -47,4 % | |
| Q3_K_S | 12,26 GB | 0,05202 | 0,02293 | -55,9 % | |
| IQ3_M | 12,97 GB | 0,02519 | 0,01700 | -32,5 % | |
| IQ3_XS | 12,41 GB | 0,02859 | 0,02006 | -29,8 % | |
| IQ3_XXS | 11,70 GB | 0,04096 | 0,02644 | -35,5 % | |
| Q2_K | 11,30 GB | 0,06470 | 0,04638 | -28,3 % | |
| IQ2_M | 10,61 GB | 0,07590 | 0,04791 | -36,9 % | |
| IQ2_S | 10,01 GB | 0,10578 | 0,06853 | -35,2 % | |
| IQ2_XS | 9,75 GB | 0,09447 | 0,06112 | -35,3 % | minimo recomendado, tarjetas de 12 GB |
| IQ2_XXS (QAD) | 9,22 GB | 0,11779 (receta anterior) | 0,06465 (QAD enviado) | -45,1 % | top-1 0,9190; minimo para llama.cpp/ollama estandar |

No se han publicado resultados de benchmarks de tareas (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9,22 GB (IQ2_XXS) y 29,05 GB (Q8_0) solo para pesos; hay que anadir overhead de contexto KV, proyector de vision y buffers de ejecucion.
- GPU recomendadas: A100/H100 para Q8_0 y F16 sin restricciones; RTX 4090 o similar de 24 GB para Q4_K_M (17,01 GB) y Q5_K_M (19,64 GB); tarjetas de 12 GB para IQ2_XS (9,75 GB) e IQ2_XXS (9,22 GB).
- Cabe en GPU de consumo: si, desde tarjetas de 12 GB con IQ2_XS/IQ2_XXS hasta 24 GB con Q4_K_M/Q5_K_M; Q6_K (22,43 GB) es ajustado en 24 GB.
- Opciones de despliegue: llama.cpp y Ollama (el autor menciona ollama `:latest` para Q4_K_M), con soporte de speculative decoding via la cabeza MTP; vLLM, TGI y otros motores no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | 27,78 B | no disponible | KL 0,00420 en Q4_K_M; top-1 0,9190 en IQ2_XXS | Apache 2.0 | GGUF en Hugging Face, 23 niveles |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 | 27,78 B | no disponible | no disponible | Apache 2.0 (heredada) | modelo base sin cuantizar |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | no disponible | no disponible | no disponible |
| Fine-tunes Qwen3.6 usados en el merge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- El campo `language` declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con ventanas largas sin verificacion previa.
- Los niveles por debajo de Q4 pierden calidad de forma medible: Q3_K_S alcanza KL 0,02293 y Q2_K 0,04638, frente a 0,00420 de Q4_K_M; el autor desaconseja explicitamente Q3_K_XL y Q3_K_L por relaciones tamano/KL peores que sus vecinos.
- IQ2_XXS es un estudiante QAD entrenado sobre trafico del propio modelo; su evaluacion es in-domain y podria no generalizar igual fuera de ese dominio.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es un merge de fine-tunes de terceros cuya procedencia y licencias individuales no se detallan en la informacion disponible.
- El repo ocupa 871,5 GB por acumular 23 niveles; conviene descargar solo el fichero necesario.
- La model card advierte de que los ficheros K-FAC descargados el 2026-11-28 deben volver a descargarse por una correccion posterior de nombres de tensores.
- El texto de la model card esta truncado en la informacion disponible, por lo que pueden faltar advertencias adicionales del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Documentacion de la receta K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
