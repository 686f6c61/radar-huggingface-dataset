# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF es una coleccion de cuantizaciones GGUF derivada del modelo MoE Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario FangZhangTNS. El autor aplica una poda de expertos mediante la tecnica REAP (Router-weighted Expert Activation Pruning) sobre el modelo base, reduciendo el numero de expertos enrutados de 512 a 256 o 192, y combina el resultado con el parche de 96 tensores no-expertos de la variante abliterated de huihui-ai. El objetivo declarado es hacer viable la inferencia local en equipos de consumo con 32-48 GB de RAM, evitando el degrade a 1-2 bits o el intercambio de expertos desde SSD.

El modelo conserva la estructura MoE del original (top-10 activos sin cambios) y esta calibrado exclusivamente sobre corpus en ingles con un sesgo claro hacia escritura creativa (35%) y roleplay (30%), por delante de conocimiento (20%) y logica (15%). Se distribuye en cuatro niveles de cuantizacion (IQ3_S e IQ4_XS para cada configuracion de 256 y 192 expertos) mas un proyector de vision opcional en BF16, con un tamano total de repositorio de 247,9 GB y pesos que van de 52,70 a 62,73 GiB por fichero.

La relevancia actual del modelo reside en su propuesta de compromiso: en lugar de comprimir agresivamente un MoE de 512 expertos, se eliminan expertos especializados en codigo e idiomas no ingleses para liberar presupuesto de memoria y mantener precision en el dominio objetivo. El autor reporta paridad estadistica con el ancla sin podar de 512 expertos en su evaluacion ciega de 140 preguntas, aunque con tamanos de muestra limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (componentes SSM y atencion), poda de expertos REAP |
| Parametros totales | 101.407.105.920 |
| Parametros activos | no disponible (top-10 expertos activos por token, sin cifra de parametros activos publicada) |
| Longitud de contexto | hasta 262K con MTP en el tier k192-IQ3_S; 128K/64K sin MTP en configuraciones de 32G+8G |
| Tipos de cuantizacion | IQ3_S, IQ4_XS (expertos), IQ4_NL (down/PLE), Q8_0 (attn, ssm_out, ffn_shexp, token_embd), Q6_K (output), BF16 (capas densas hc_*, ssm_alpha/beta, ple_key/value) |
| Idiomas soportados | en (ingles exclusivamente; expertos no ingleses podados) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (llama.cpp), con proyector de vision mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer MoE con 512 expertos enrutados y componentes hibridos que combinan atencion con capas de tipo SSM (denominadas ssm_alpha, ssm_beta, ssm_out en el layout de tensores). La intervencion del autor no entrena pesos: aplica poda REAP guiada por activacion del router para reducir el numero de expertos a 256 o 192, manteniendo el top-10 de activacion original. Sobre el modelo podado se superpone el parche de 96 tensores no-expertos de Huihui-Qwen3.8-Flash-Next-abliterated-v2, que elimina los rechazos del alineamiento original. Las capas densas y los tensores criticos se mantienen en BF16 o Q8_0 exactos (96 tensores exactos, 0 redondeados), y se preservan 35 "super expertos" en ingles mediante lista blanca.

La calibracion de la cuantizacion se realizo exclusivamente sobre corpus en ingles con pesos Writing 35%, RP 30%, Knowledge 20% y Logic 15%, lo que explica la poda intencionada de expertos de codigo y de idiomas distintos del ingles. El autor indica que la plantilla de chat esta incrustada en los metadatos GGUF con la etiqueta de generacion eliminada, de modo que no se requiere fichero de plantilla externo en llama.cpp, LM Studio, koboldcpp o Strata. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO en el original.

## Capacidades

- Generacion de texto en ingles orientada a escritura creativa y roleplay, con estilo calibrado para dialogos multi-turno.
- Razonamiento y conocimiento general en ingles, con rendimiento declarado de 88,0% en logica y 16,7% en conocimiento en la evaluacion del autor (tier k256-IQ4_XS).
- Capacidad multimodal opcional mediante el proyector de vision mmproj en BF16 (0,85 GiB), que habilita entrada de imagenes.
- Modelo "abliterated": rechazos reducidos, con 0,0% de sobre-rechazo reportado en el conjunto de 35 prompts de produccion.
- Soporte de contexto largo: hasta 262K tokens con MTP en el tier k192-IQ3_S, y 128K/64K sin MTP en configuraciones de 32G+8G.
- Compatibilidad con llama.cpp, LM Studio, koboldcpp y Strata, con plantilla de chat embebida.
- Capacidad de codigo: podada intencionadamente; el autor declara explicitamente que el modelo no esta pensado para programacion.
- Capacidades multilingues: limitadas al ingles por diseno, al eliminar los expertos de otros idiomas.

## Casos de uso

- Roleplay local en SillyTavern: el modelo esta calibrado con un 30% de peso en RP y ofrece contexto de hasta 262K tokens, lo que permite mantener personajes coherentes en conversaciones largas sin salir de un equipo de 32-48 GB de RAM.
- Escritura creativa asistida: con un 35% de calibracion en Writing, resulta adecuado para generar narrativa, dialogos y descripciones en ingles dentro de herramientas como LM Studio o koboldcpp, con la plantilla de chat ya integrada.
- Despliegue en portatiles de 32 GB: el tier k192-IQ3_S ocupa 52,70 GiB en disco pero el segmento de expertos de 20,47 GiB permite operar en configuracion 32G+8G sin lecturas de fichero de expertos, segun el autor.
- Estaciones de trabajo de 48 GB: el tier k256-IQ3_S (59,55 GiB, expertos 27,30 GiB) esta disenado para el perfil 48G+16G con decodificacion de 48,7-78,4 tok/s y prefill de 2.011-2.434 tok/s en 4K.
- Prototipado de agentes conversacionales sin censura: la variante abliterated reduce los rechazos, lo que puede interesar en investigacion sobre comportamiento de modelos y en pruebas de robustez de sistemas de moderacion.
- Evaluacion comparativa de tecnicas de poda: el modelo sirve como caso de estudio reproducible de REAP sobre un MoE de 512 expertos, con perfiles STRP incluidos para la herramienta Strata.
- Analisis de imagenes en local: con el proyector mmproj BF16 se puede anadir entrada visual a un pipeline de escritura o roleplay, siempre que el hardware lo permita.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion ciega del autor con 140 preguntas y juez deepseek-v4.1-flash, comparando contra el ancla sin podar de la misma linea (`base_huihui512_iq4xs = 1500`).

| Modelo / tier | Puntuacion global | IC 95% | Writing | EQ-Bench | RP | Sobre-rechazo |
|---|---|---|---|---|---|---|
| base_huihui512_iq4xs (ancla 512 expertos) | 1500 | no disponible | no disponible | no disponible | no disponible | no disponible |
| en-k256-IQ3_S | 1508 | [1446, 1566] | 1560 | 76,7 | 8,95 | 0,0% |
| en-k256-IQ4_XS | 1492 | [1440, 1541] | no disponible | no disponible | no disponible | no disponible |

Para el tier k256-IQ4_XS el autor reporta ademas Knowledge 16,7% y Logic 88,0%. Ambos tiers k256 presentan 0 respuestas vacias y 0 repeticiones en los 35 prompts de produccion de Writing+RP. El autor advierte que los tamanos de muestra (20 Writing, 15 RP) y las limitaciones del juez implican que los intervalos de confianza indican paridad estadistica, no superioridad sobre el modelo de 512 expertos.

Rendimiento de inferencia declarado (Windows 11 + Strata 0.1.63, perfil k8v4):

| Perfil de hardware | Decodificacion | Prefill 4K |
|---|---|---|
| 48G+16G | 48,7-78,4 tok/s | 2.011-2.434 tok/s |
| 32G+8G (sin MTP) | no disponible | no disponible |

## Requisitos de hardware

- VRAM/RAM: el autor define perfiles estrictos sin desbordamiento a disco: 32G+8G (128K/64K sin MTP), 32G+12G (262K+MTP), 32G+16G, 48G+16G y 64G+16G; en Mac, 64G o mas.
- GPU recomendadas: no se especifican modelos concretos de GPU en la informacion disponible; los perfiles se expresan en RAM del sistema mas VRAM.
- GPU de consumo: el modelo esta disenado explicitamente para PCs de consumo con 32-48 GB de RAM; no cabe en hosts de 24 GB, advertencia literal del autor.
- Despliegue: llama.cpp, LM Studio, koboldcpp y Strata, con plantilla de chat embebida en los metadatos GGUF; el autor menciona compatibilidad con endpoints.
- Tamano en disco por tier: 62,73 GiB (k256-IQ4_XS), 59,55 GiB (k256-IQ3_S), 55,08 GiB (k192-IQ4_XS) y 52,70 GiB (k192-IQ3_S), mas 0,85 GiB del proyector de vision.
- Throughput: 48,7-78,4 tok/s de decodificacion y 2.011-2.434 tok/s de prefill 4K en el perfil 48G+16G; no hay cifras publicadas para el resto de perfiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-REAP-V2-EN (este modelo) | 101,4 B totales, 192-256 expertos | hasta 262K | qwen-community-1.0 | GGUF en Hugging Face y ModelScope | Poda REAP, abliterated, solo ingles, escritura y RP |
| Qwen/Qwen3.8-Flash-Next (base) | 101,4 B totales, 512 expertos | no disponible | qwen-community-1.0 | Pesos completos | Requiere 64 GB+ de RAM para operar sin desbordamiento |
| Huihui-Qwen3.8-Flash-Next-abliterated-v2 | 101,4 B totales, 512 expertos | no disponible | no disponible | GGUF | Variante abliterated sin poda; el autor la usa como fuente del parche de 96 tensores |
| Qwen3.8-Flash-Next-REAP-V2-ZH (pista china) | no disponible | no disponible | qwen-community-1.0 | GGUF | Misma receta REAP orientada a escritura y RP en chino |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo solo en ingles: los expertos de otros idiomas se podaron intencionadamente, por lo que el rendimiento fuera del ingles no esta garantizado y probablemente sea deficiente.
- Codigo degradado por diseno: el autor declara que no esta pensado para programacion; no debe usarse en tareas de generacion o revision de codigo.
- Sesgos y alucinacion: al ser una variante abliterated, se reduce la tendencia al rechazo, lo que puede aumentar la generacion de contenido no deseado y requiere moderacion externa en produccion.
- Evaluacion limitada: los benchmarks provienen de una evaluacion ciega del propio autor con 140 preguntas y un juez automatico, con muestras de 20 y 15 preguntas para Writing y RP; no hay validacion independiente.
- Licencia: qwen-community-1.0 (etiquetada como "other"); es necesario revisar los terminos del fichero LICENSE antes de un uso comercial, ya que la informacion disponible no detalla las restricciones.
- Hardware: no cabe en equipos de 24 GB de RAM; en configuraciones por debajo de los perfiles recomendados se produce intercambio de expertos desde SSD con caidas de rendimiento a 2,5-10 tok/s.
- Contexto: la ventana maxima de 262K solo se alcanza con MTP en el tier k192-IQ3_S y perfil 32G+12G o superior; en 32G+8G queda limitada a 128K o 64K.
- Vision: el proyector multimodal es opcional y anade 0,85 GiB; no se documenta la calidad del rendimiento multimodal en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- GitHub (guia de despliegue en un prompt): https://github.com/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2
- ModelScope (espejo): https://modelscope.cn/models/FangZhangTNS/Qwen3.8-Flash-Next-EN-Writing-RP-V2-GGUF
- Pista china (ZH): https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- Coleccion completa de la serie: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo abliterated de origen: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
