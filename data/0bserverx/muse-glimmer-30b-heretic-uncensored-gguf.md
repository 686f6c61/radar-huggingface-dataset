# 0bserverx/Muse-Glimmer-30B-Heretic-Uncensored-GGUF

## Resumen

RVN Glimmer es una reedicion independiente en formato GGUF de un modelo multimodal de 30B de parametros, derivado del modelo base `meta-models/Muse-Glimmer-30B` y modificado por el usuario darkc0de mediante Heretic v1.4.0, una tecnica de abliteration que elimina las capas de rechazo del modelo. El repositorio, publicado por 0bserverx, distribuye 27 archivos GGUF con cuantizaciones que van desde 6,53 GB (IQ1_S) hasta 55,73 GB (F16/BF16), cubriendo desde sistemas solo-CPU hasta aceleradores de 32 GB de VRAM.

El modelo combina un transformer causal denso con un codificador visual ViT-G/14 de aproximadamente 1,8B de parametros, lo que le permite procesar entradas de texto e imagen y generar texto. Su contexto alcanza los 131.072 tokens, con una atencion GQA de solo 2 cabezas KV que reduce drasticamente el tamano de la cache KV (52 KiB/token en FP16). La licencia es Apache 2.0 y el conocimiento declarado llega hasta enero de 2026.

Su relevancia practica radica en la combinacion de tres factores: cuantizaciones sub-4-bit calibradas con importance matrix para hardware modesto, una ventana de contexto muy amplia con cache KV compacta, y la eliminacion verificada de rechazos en contenido adulto/NSFW, lo que lo hace atractivo para despliegues sin filtros de moderacion, con las advertencias legales y eticas que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con Perception Encoder (ViT-G/14, ~1,8B) |
| Parametros totales | ~29,6B (incluye codificador visual) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | IQ1_S, IQ1_M, TQ1_0, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, TQ2_0, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16, BF16 |
| Idiomas soportados | Ingles y multilingue (sin listado detallado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (27 archivos; los originales en safetensors no se distribuyen en este repo) |

Datos arquitectonicos adicionales: hidden size 6656, 52 capas, atencion GQA con 32 cabezas Q y 2 cabezas KV (ratio 16:1), ventana deslizante de 2048 con patron local:global 3:1, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 en capas locales, vocabulario de 202.048 tokens (200K BPE + 2.048 especiales).

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con atencion de queries agrupadas (GQA) muy agresiva: solo 2 cabezas KV frente a 32 cabezas Q, lo que produce una cache KV de 52 KiB/token en FP16 (26 KiB/token en Q8_0 y 13 KiB/token en Q4_0). Esta caracteristica explica que el modelo pueda operar con contextos de 64K usando menos de 2 GB adicionales de memoria. El codificador visual es un ViT-G/14 de aproximadamente 1,8B de parametros, y la codificacion posicional usa RoPE con theta 500.000 aplicado solo en las capas locales de un esquema de atencion mixto con ventana deslizante de 2048 tokens y patron 3:1 entre capas locales y globales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La modificacion principal respecto al base es la abliteration con Heretic v1.4.0, que reporta una divergencia KL de 0,0743 frente al modelo original. Todas las cuantizaciones sub-4-bit se calibraron con importance matrix sobre 128 fragmentos de `wiki.raw`, y la conversion se realizo con llama.cpp master (commit `030ebb5`), ya que las versiones previas a b10344 no soportan esta arquitectura.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (multilingue, sin listado detallado).
- Comprension de imagenes: pipeline image-text-to-text con entrada de texto e imagen y salida de texto.
- Contexto largo de 131.072+ tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 30B, aunque la model card no las detalla ni aporta benchmarks.
- Sin rechazos en contenido adulto/NSFW (propiedad verificada empiricamente segun el autor).
- Compatible con endpoints (`endpoints_compatible` en los tags) y con el ecosistema llama.cpp.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 131.072 tokens permite procesar informes, contratos o manuales completos junto con diagramas y capturas, manteniendo coherencia entre secciones sin trocear el contenido.
- Procesamiento de imagenes medicas o tecnicas en entornos controlados: el codificador ViT-G/14 permite describir y extraer informacion de radiografias, esquemas o fotografias de producto en pipelines internos.
- Generacion creativa sin filtros de moderacion: el modelo esta disenado para produccion de ficcion adulta, guiones o contenido creativo donde otros modelos aplican rechazos, siempre que el despliegue cumpla la legalidad aplicable.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (7-12 GB) permiten ejecutar el modelo en GPU de 8-12 GB como RTX 3060 o 4060, y las IQ1 (6,5-7,2 GB) en sistemas solo-CPU con 8 GB de RAM.
- Asistente conversacional local multi-turno: la cache KV compacta (13 KiB/token en Q4_0) permite mantener conversaciones de 64K tokens con menos de 1 GB extra de memoria, util para asistentes personales en equipos modestos.
- Evaluacion de tecnicas de abliteration: el modelo sirve como referencia para investigar el impacto de Heretic v1.4.0 (KL de 0,0743) en la calidad y el comportamiento de rechazo de un modelo multimodal de 30B.
- Prototipado de aplicaciones vision-language en llama.cpp: al ser GGUF nativo, se integra en aplicaciones de escritorio o servidores sin GPU mediante llama.cpp o servidores compatibles con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la divergencia KL de 0,0743 de la abliteration respecto al base y menciona que la fidelidad de Q4_K_S frente a F16 se cuantifica mediante perplejidad a nivel de token, pero no incluye los valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + cache KV a 64K contexto, segun la guia del autor):

| Hardware objetivo | Cuantizacion recomendada | Tamano de pesos | Factibilidad a 64K |
|---|---|---|---|
| CPU / solo RAM | IQ1_S / IQ1_M / TQ1_0 | 6,5-7,2 GB | Si, en 8 GB de RAM |
| 8 GB VRAM (RTX 3060/4060) | IQ2_XXS / IQ2_XS | 8,0-8,7 GB | Si |
| 10 GB VRAM | IQ3_XXS / IQ3_XS | 7,3-12,0 GB | Si |
| 12 GB VRAM (RTX 3060 12G) | IQ3_S / Q3_K_S | 12,5 GB | Si |
| 16 GB VRAM (RTX 4080) | Q4_K_S / IQ4_XS | 16,1 GB | Si |
| 24 GB VRAM (RTX 4090) | Q5_K_M / Q6_K | 19,8-22,9 GB | Si |
| 32 GB VRAM | Q8_0 | 29,6 GB | Si |
| Referencia / benchmarking | F16 / BF16 | 55,7 GB | No aplica |

- GPU recomendadas: RTX 3060/4060 (8 GB) con IQ2, RTX 3060 12G con IQ3/Q3, RTX 4080 (16 GB) con Q4, RTX 4090 (24 GB) con Q5/Q6, y aceleradores de 32 GB o mas con Q8_0.
- Cache KV: 52 KiB/token en FP16, 26 KiB/token en Q8_0 y 13 KiB/token en Q4_0; a 64K tokens supone aproximadamente 1,7 GB (Q8_0) o 0,85 GB (Q4_0).
- Opciones de despliegue: llama.cpp (requiere build master posterior a b10344 para esta arquitectura), servidores compatibles con endpoints y el ecosistema de cuantizacion GGUF; no se documenta soporte en vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base `meta-models/Muse-Glimmer-30B` comparte arquitectura, contexto y licencia, diferenciandose unicamente por la abliteration de Heretic v1.4.0 y el empaquetado en 27 cuantizaciones GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RVN Glimmer (este) | ~29,6B | 131.072+ | Apache 2.0 | GGUF (27 cuants) | Abliterated, sin rechazos NSFW |
| Muse-Glimmer-30B (base) | ~29,6B | 131.072+ | Apache 2.0 | safetensors | Modelo original sin modificar |
| Alternativas de 30B multimodal | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido danino, ilegal o inapropiado; el despliegue en produccion exige moderacion externa y cumplimiento legal.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, agravado por la ausencia de benchmarks publicados que permitan estimar su fiabilidad.
- La cuantizacion IQ1_S (6,53 GB) y otras sub-2-bit implican perdidas de calidad significativas; el autor solo documenta la calibracion con imatrix, sin valores de perplejidad publicados.
- La model card no detalla los idiomas multilingues soportados ni su calidad relativa frente al ingles.
- No se documenta soporte de tool calling ni de modo de razonamiento, lo que limita su uso en pipelines de agentes sin capas adicionales.
- El modelo requiere una build master de llama.cpp posterior a b10344; las versiones estables anteriores no soportan la arquitectura.
- El repositorio ocupa 769,6 GB por alojar las 27 cuantizaciones; la descarga completa no es practica para la mayoria de usuarios.
- El conocimiento declarado llega hasta enero de 2026; no hay garantia de actualizacion posterior.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas sectoriales o legales segun la jurisdiccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0bserverx/Muse-Glimmer-30B-Heretic-Uncensored-GGUF
- Modelo base: `meta-models/Muse-Glimmer-30B` (referenciado en la model card; sin URL directa en la informacion disponible)
- Perfil del modificador: https://huggingface.co/darkc0de
- Proyecto Heretic: https://heretic-project.org/
- Repositorio llama.cpp (herramientas de conversion y cuantizacion): no disponible en la informacion proporcionada
