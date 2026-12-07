# ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-Omnimerge-v6-MTP-GGUF es la publicacion en formato GGUF del modelo ManniX-ITA/Qwen3.8-27B-Omnimerge-v6, un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B. Lo desarrolla ManniX-ITA, un autor independiente, y su interes principal es que ofrece un modelo de 27.320 millones de parametros con vision, razonamiento y cabecera MTP (multi-token prediction) en 23 niveles de cuantizacion distintos, todos ellos redondeados con K-FAC (redondeo consciente de la matriz Hessiana) y con la matriz imatrix archivada en el repositorio para que las cuantizaciones sean reproducibles y auditables.

El modelo conserva la cabecera MTP (tensores `blk.64.*`, 866 tensores) y publica el proyector de vision en F16 junto a los pesos, lo que permite decodificacion especulativa nativa y entrada de imagen. La arquitectura declarada es Qwen3.5, con atencion completa y atencion lineal combinadas, y el pipeline es image-text-to-text. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Es relevante ahora porque el autor ha re-lanzado los niveles de cuantizacion con una receta "on-policy": los factores K-FAC y la imatrix se recogen sobre las generaciones del propio modelo v6 en lugar de sobre trazas de Gemma, lo que reduce la divergencia KL entre un 24 % y un 48 % segun el nivel respecto al redondeo plano con `llama-quantize` e imatrix. El nivel IQ2_XXS va mas alla y es un estudiante de destilacion consciente de cuantizacion (QAD), no un simple redondeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer hibrido con atencion completa y atencion lineal, cabecera MTP) |
| Parametros totales | 27.320.697.856 (27,32 B; la model card declara 27,78 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_XL, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `imatrix.dat` archivado y proyector de vision F16) |

## Arquitectura y entrenamiento

El modelo es un merge por aritmetica de tareas de tres fine-tunes de Qwen3.6 sobre la base Qwen3.8-27B, con la arquitectura Qwen3.5, que combina capas de atencion completa y de atencion lineal. Conserva la cabecera MTP (multi-token prediction) con 866 tensores bajo `blk.64.*`, lo que habilita decodificacion especulativa interna, y mantiene el proyector de vision en F16 para el pipeline image-text-to-text. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO sobre el merge.

La innovacion tecnica destacable esta en el proceso de cuantizacion. Cada uno de los 23 niveles se redondea con K-FAC, aplicando redondeo consciente de la Hessiana a las proyecciones del MLP y a todas las proyecciones de atencion (completa y lineal) en cada nivel. La receta on-policy recoge los factores K-FAC y la imatrix sobre las propias generaciones del modelo v6, y la evaluacion se hace sobre 211.855 posiciones de trafico retenido del propio modelo. El nivel IQ2_XXS se genera como estudiante QAD: el redondeo K-FAC de atencion y MLP sirve de semilla y despues cada tensor cuantizado se entrena contra el modelo BF16 durante una pasada sobre las generaciones propias de v6 (6.537 ventanas de 16k tokens, 107 M tokens). Ademas, ciertos niveles de 3 y 2 bits aplican una plantilla de atencion que mantiene mas anchos los tensores mas sensibles al error (qkv/gate de atencion lineal en IQ3_XXS, q/k/v de atencion completa en Q4_K, ssm_alpha/beta en Q8_0).

## Capacidades

- Generacion de texto conversacional y razonamiento, con soporte declarado de modo razonamiento en las etiquetas del modelo.
- Vision e image-text-to-text: el proyector de vision se publica en F16 junto a los pesos.
- Decodificacion especulativa mediante la cabecera MTP conservada, que acelera la generacion.
- Capacidades de codigo y matematicas heredadas de la familia Qwen3, si bien no se detallan evaluaciones especificas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas: el unico idioma declarado es el ingles.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Despliegue en tarjetas de 24 GB: el nivel Q4_K_M (17,01 GB, el `:latest` de Ollama) permite ejecutar un modelo de 27 B con vision y MTP en una RTX 4090 o similar, con KL de 0,00420 frente al BF16.
- Despliegue en tarjetas de 12 GB: el nivel IQ2_XS (9,75 GB) esta marcado como el mas pequeno recomendado para tarjetas de 12 GB, con KL de 0,05049 en la tabla de receta anterior.
- Inferencia de alta fidelidad en servidor: Q8_0 (29,05 GB, KL 0,00041) o Q6_K (22,43 GB, KL 0,00098) sirven como referencia casi sin perdida para evaluaciones y comparativas internas.
- Procesamiento de documentos con imagen: al ser image-text-to-text con proyector de vision en F16, puede usarse para extraccion y descripcion de contenido visual en pipelines de documentacion.
- Generacion asistida con decodificacion especulativa: la cabecera MTP permite acelerar la generacion en entornos con llama.cpp, util en servicios de chat de baja latencia.
- Reproducibilidad y auditoria de cuantizaciones: al archivar `imatrix.dat` y documentar los factores K-FAC, el repositorio sirve para reproducir y comparar recetas de cuantizacion en investigacion.
- Prototipado local con Ollama: el nivel Q4_K_M esta publicado como `:latest`, lo que facilita pruebas rapidas en estaciones de trabajo con GPU de consumo.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si se publica es la divergencia KL de cada nivel de cuantizacion frente al modelo BF16, que se reproduce a continuacion para los niveles con receta on-policy y para los de la receta anterior.

| Nivel | Tamano | KL, `llama-quantize` + imatrix | KL, K-FAC (MLP + atencion) | Delta KL |
|---|---|---|---|---|
| Q6_K | 22,43 GB | 0,00129 | 0,00098 | -24,6 % |
| Q5_K_L | 20,42 GB | 0,00210 | 0,00154 | -26,4 % |
| Q5_K_M | 19,64 GB | 0,00218 | 0,00162 | -25,5 % |
| Q5_K_S | 18,97 GB | 0,00234 | 0,00177 | -24,5 % |
| Q4_K_L | 17,95 GB | 0,00605 | 0,00409 | -32,4 % |
| Q4_K_M | 17,01 GB | 0,00611 | 0,00420 | -31,3 % |
| Q4_K_S | 15,84 GB | 0,00705 | 0,00491 | -30,4 % |
| IQ4_XS | 15,54 GB | 0,00755 | 0,00505 | -33,1 % |
| IQ4_NL | 16,23 GB | 0,00734 | 0,00497 | -32,3 % |
| Q3_K_XL | 14,82 GB | 0,02649 | 0,01388 | -47,6 % |
| Q3_K_L | 14,95 GB | 0,02393 | 0,01239 | -48,2 % |
| Q8_0 | 29,05 GB | 0,00044 | 0,00041 | -6,7 % |
| Q6_K_L | 23,05 GB | 0,00074 | 0,00060 | -18,9 % |
| Q3_K_M | 14,07 GB | 0,01614 | 0,00834 | -48,3 % |
| IQ3_M | 13,33 GB | 0,01692 | 0,01154 | -31,8 % |
| IQ3_XS | 12,82 GB | 0,01946 | 0,01358 | -30,2 % |
| Q3_K_S | 12,44 GB | 0,03003 | 0,01409 | -53,1 % |
| IQ3_XXS | 11,52 GB | 0,02690 | 0,01827 | -32,1 % |
| Q2_K | 11,21 GB | 0,04667 | 0,03107 | -33,4 % |
| IQ2_M | 10,53 GB | 0,05280 | 0,03301 | -37,5 % |
| IQ2_S | 10,02 GB | 0,07416 | 0,04727 | -36,3 % |
| IQ2_XS | 9,75 GB | 0,08137 | 0,05049 | -37,9 % |
| IQ2_XXS | 9,22 GB | 0,11417 | 0,06880 | -39,7 % |

El autor advierte que las dos tablas del repositorio usan conjuntos de evaluacion distintos (trafico propio de v6 frente a trazas de Gemma) y que solo deben compararse dentro de una misma tabla. Para el nivel IQ2_XXS (QAD) se reporta KL 0,06465 y 0,9190 sobre el trafico retenido propio de v6, frente a 0,11779 del fichero que reemplaza (-45,1 %) y 0,07528 del IQ2_XS.

## Requisitos de hardware

- VRAM estimada segun nivel: IQ2_XXS 9,22 GB; IQ2_XS 9,75 GB; Q2_K 11,21 GB; IQ3_XXS 11,52 GB; Q3_K_S 12,44 GB; IQ3_XS 12,82 GB; IQ3_M 13,33 GB; Q3_K_M 14,07 GB; Q3_K_XL 14,82 GB; Q3_K_L 14,95 GB; IQ4_XS 15,54 GB; Q4_K_S 15,84 GB; IQ4_NL 16,23 GB; Q4_K_M 17,01 GB; Q4_K_L 17,95 GB; Q5_K_S 18,97 GB; Q5_K_M 19,64 GB; Q5_K_L 20,42 GB; Q6_K 22,43 GB; Q6_K_L 23,05 GB; Q8_0 29,05 GB; F16 no disponible en la tabla.
- GPU de consumo: el nivel Q4_K_M (17,01 GB) esta pensado para tarjetas de 24 GB como la RTX 4090; IQ2_XS (9,75 GB) es el minimo recomendado para tarjetas de 12 GB.
- GPU de servidor: A100 y H100 permiten ejecutar Q8_0 e incluso F16 con holgura; no se publican cifras de latencia ni throughput.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (el nivel Q4_K_M es `:latest`), y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | 27,32 B | no disponible | si | apache-2.0 | GGUF | 23 niveles de cuantizacion, MTP, receta K-FAC on-policy |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 | no disponible | no disponible | no disponible | apache-2.0 | safetensors (presumiblemente) | Modelo base del que deriva esta cuantizacion |
| Alternativas de la familia Qwen3 de ~27 B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas que permitan una comparacion de rendimiento con alternativas; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- No se publican resultados de benchmarks de tareas, por lo que el rendimiento real en razonamiento, codigo o matematicas no esta verificado de forma independiente.
- Es un merge de fine-tunes de terceros sobre una base Qwen; pueden persistir sesgos y comportamientos de alucinacion heredados de los modelos originales, no documentados en la informacion disponible.
- Los niveles de 2 y 3 bits presentan divergencia KL elevada (hasta 0,06880 en IQ2_XXS con K-FAC); el autor desaconseja expresamente Q3_K_XL y Q3_K_L por relacion calidad/tamano.
- El nivel IQ2_XXS es un estudiante QAD entrenado con una pasada sobre 107 M tokens; su comportamiento fuera del dominio de evaluacion no esta caracterizado.
- El repositorio ocupa 1.855,2 GB, lo que implica un coste de almacenamiento considerable si se descargan varios niveles.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de modelos Qwen conviene verificar las condiciones de la licencia de la base original.
- El modelo declara 27,78 B de parametros en la model card frente a los 27,32 B reales en safetensors; usar la cifra de safetensors para calculos de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Documentacion de la receta de redondeo K-FAC: https://github.com/mann1x/omk-model-optimizer/blob/omk-main/omk/docs/kfac-rounding.md
