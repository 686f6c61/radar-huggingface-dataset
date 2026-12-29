# aangarita/GEMMA4-26b-mxfp4-IT-AB-QD.gguf

## Resumen

Esta ficha describe `aangarita/GEMMA4-26b-mxfp4-IT-AB-QD.gguf`, una cuantización GGUF en formato MXFP4 del modelo MoE `google/gemma-4-26B-A4B-it`, publicada por el usuario `aangarita`. Se trata de una variante "abliterated" y "text-only": se han eliminado los proyectores multimodales de visión y audio y se han neutralizado las direcciones de rechazo del modelo base para reducir negativas innecesarias. El autor de la model card aparece como "eloperadorcosmico".

El modelo conserva la arquitectura Mixture-of-Experts del Gemma 4 26B-A4B: 25,2 mil millones de parámetros totales en el tronco de texto con aproximadamente 3,8-4 mil millones de parámetros activos por token. El repositorio incluye dos variantes: esta (`QD`, ~14,7 GB, 4,66 BPW, todos los expertos en MXFP4) y una variante `QE` (`gemma4-26b-IT-AB-IMX-QE.gguf`, 11,78 GB, 3,73 BPW) con cuantización extrema mixta guiada por imatrix, pensada para caber en 12 GB de VRAM o para ejecutarse con rotación de expertos desde 6-12 GB de VRAM más RAM del sistema.

Es relevante ahora porque demuestra cómo un MoE de 26B puede desplegarse en GPUs de consumo mediante cuantización selectiva por tipo de tensor (routers y normas en F32, atención en Q8_0, expertos en MXFP4 o Q2_K) y offloading selectivo de expertos a CPU con `llama.cpp`. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 26B-A4B; variante GGUF solo texto (proyectores de visión y audio eliminados) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~3,8B-4B por token (A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de llama.cpp usan -c 8192, 16384 y 32768) |
| Tipos de cuantizacion | MXFP4 (variante QD) y MXFP4/Q2_K mixta con imatrix (variante QE); routers y RMSNorm en F32; atencion critica en Q8_0; MLP compartido en Q6_K/Q8_0 |
| Idiomas soportados | es, en (segun tags y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / kernels CUDA y CPU) |

Detalles adicionales de los ficheros:

| Archivo | Tamano | BPW | Descripcion |
|---|---|---|---|
| `gemma4-26b-mxfp4-IT-AB-QD.gguf` | ~14,7 GB (repo 26,5 GB) | 4,66 | Todos los expertos `ffn_*_exps` en MXFP4 |
| `gemma4-26b-IT-AB-IMX-QE.gguf` | 11,78 GB (10,971 GiB) | 3,73 | 30/30 `ffn_down_exps` y 7/30 anclas `ffn_gate_up_exps` en MXFP4; 23/30 `ffn_gate_up_exps` en Q2_K guiado por imatrix |

## Arquitectura y entrenamiento

Arquitectura MoE derivada de `google/gemma-4-26B-A4B-it`: 25,2B parámetros totales y aproximadamente 3,8-4B activos por token, con 30 bloques de expertos (`ffn_*_exps`) y MLP compartido. En esta compilación se han eliminado los tensores multimodales (visión y audio, `mmproj`) para dedicar todo el presupuesto de VRAM al procesamiento de texto y a la rotación dinámica de expertos.

La cuantización es selectiva por tensor. Los routers, escalas y RMSNorm se mantienen en `F32` para no degradar las decisiones de enrutamiento; la atención crítica (bloques `{0,5,11,17,23,29}`) se conserva en `Q8_0`, y el MLP compartido en `Q6_K`/`Q8_0`. En la variante `QD` todos los expertos `ffn_*_exps` están en MXFP4. En la variante `QE`, 30/30 `ffn_down_exps` y 7/30 anclas `ffn_gate_up_exps` permanecen en MXFP4 y los 23/30 bloques restantes `ffn_gate_up_exps` se comprimen a `Q2_K` con ajuste fino mediante `imatrix` estratificado. La model card reporta para `QE` un 30/30 (100 %) en un test de coherencia extendido, con `Rep3 1,73 %` y 0 colapsos.

La model card no detalla datos de entrenamiento de esta variante (tokens, dataset, RLHF/DPO): esos datos corresponderían al modelo base de Google, no a esta cuantización. La "abliteration" se describe como neutralización de direcciones ortogonales de rechazo mediante proyección de activaciones. El repositorio soporta Flash Attention (`-fa`), descarga selectiva de tensores por expresión regular (`-ot`) y ejecución híbrida CPU/GPU.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (la model card afirma que la abliteration no degrada el razonamiento multi-paso).
- Generacion y analisis de codigo, segun los casos de uso descritos (razonamiento textual, codigo y analisis complejo).
- Contexto configurable con `llama-server`/`llama-cli`: los ejemplos de la model card usan -c 8192, 16384 y 32768 (no se especifica la longitud de contexto maxima del modelo).
- Soporte de ejecucion en llama.cpp con Flash Attention, cuantizacion de KV cache (`-ctk q8_0 -ctv q8_0`) y carga hibrida CPU/GPU.
- Capacidades bilingues es/en segun los tags del repositorio.
- Modelo solo texto: sin vision ni audio (proyectores multimodales eliminados).
- Comportamiento "abliterated": menos rechazos falsos; no se documentan garantias adicionales.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, function calling o modo agente.

## Casos de uso

- Analisis y redaccion de documentos extensos en castellano e ingles: con -c 8192 a 32768 configurado en llama.cpp, el modelo puede procesar informes tecnicos y generar resumenes manteniendo el contexto, siempre que la VRAM/RAM disponible lo permita.
- Despliegue local en estacion de trabajo con GPU de 12 GB: la variante QE (11,78 GB) cabe entera en 12 GB de VRAM segun el autor, permitiendo un servicio `llama-server` local sin depender de la nube para tareas de generacion de texto.
- Generacion de codigo asistida en local: el tronco de atencion se conserva en Q8_0 y el MLP compartido en Q6_K/Q8_0, lo que mantiene la calidad de la capa compartida mientras se comprimen los expertos; util para autocompletado y explicacion de codigo en IDE conectado a un endpoint compatible.
- Inferencia hibrida en GPU de 6-12 GB con RAM del sistema: con `-ot "\.ffn_.*_exps\.=CPU"` se mantienen en GPU atencion, embeddings y router y se rotan los bloques FFN de expertos desde CPU, permitiendo ejecutar un MoE 26B en hardware de consumo.
- Generacion de texto sin censura excesiva (casos de investigacion en seguridad, red teaming o evaluacion de sesgos): la variante abliterated reduce rechazos; debe usarse con las precauciones de la seccion de limitaciones.
- Chat multi-turno integrado en herramientas que consumen un endpoint compatible (la API `llama-server` en el puerto 8080): adecuado para asistentes internos donde no se quiere enviar datos fuera, especialmente si el caso de uso es solo texto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece QD y QE para medir el efecto de MXFP4 y Q2_K con imatrix bajo el mismo modelo base, util en investigacion sobre cuantizacion de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el test de coherencia interno de la variante QE (30/30, Rep3 1,73 %, 0 colapsos), que no es un benchmark estandar y no permite comparar contra otros modelos.

## Requisitos de hardware

- VRAM para la variante QE (11,78 GB): cabe completa en GPU de 12 GB con `-ngl 99`; el autor indica margen para 12-16 GB.
- VRAM para la variante QD (14,7 GB): requiere aproximadamente 16 GB o mas para carga completa; el autor indica 16-24 GB o mas.
- Modo rotacion de expertos: desde 6-12 GB de VRAM mas RAM del sistema, con `-ngl 99 -ot "\.ffn_.*_exps\.=CPU"`, manteniendo en GPU atencion, embeddings y router.
- El repositorio completo ocupa 26,5 GB en disco.
- GPU sugeridas: no se detallan modelos concretos; por tamanos son plausibles tarjetas de consumo tipo RTX 4090 (24 GB) para QD, o RTX 3080/4070 Ti/3060 12 GB para QE, y A100/H100 para despliegues con carga completa y contexto largo. El autor solo cita rangos de VRAM, no modelos de GPU.
- Opciones de despliegue documentadas: `llama-server` y `llama-cli` (llama.cpp) con kernels CUDA o CPU; disponibilidad de endpoints con `endpoints_compatible`.
- Parametros de ejecucion recomendados en la model card: Flash Attention activa (`-fa on`), `-ngl 99`, KV cache cuantizada (`-ctk q8_0 -ctv q8_0`) y `-t 8` en el ejemplo de CLI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Formato |
|---|---|---|---|---|---|
| Este repositorio (GGUF MXFP4 de Gemma 4 26B-A4B, abliterated, text-only) | 25,2B totales / ~4B activos | No disponible | No disponible | apache-2.0 | GGUF |
| google/gemma-4-26B-A4B-it (modelo base) | 25,2B totales / ~4B activos | No disponible en la informacion | No disponible | No especificada en los datos; el repo derivado declara apache-2.0 | Safetensors (no disponible en los datos) |
| Variante QE del mismo repositorio (imatrix + Q2_K) | 25,2B totales / ~4B activos | No disponible | Coherencia interna 30/30 | apache-2.0 | GGUF |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, MoE de tamano similar de otros laboratorios) en la informacion proporcionada; la comparativa se limita a las variantes derivadas del mismo modelo base.

## Limitaciones y advertencias

- La abliteracion elimina direcciones de rechazo: aumenta el riesgo de responder a peticiones daninas o sensibles y puede reducir las salvaguardas de seguridad del modelo base. No se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad o facturacion; cualquier uso en dominios sensibles requiere verificacion humana.
- La variante QE comprime 23 de 30 bloques `ffn_gate_up_exps` a Q2_K; a pesar del test de coherencia del autor, puede degradar tareas de razonamiento fino, matematicas o codigo en comparacion con QD.
- Solo texto: los proyectores de vision y audio del modelo base estan eliminados; no puede procesar imagenes ni audio.
- Idiomas soportados: solo es y en segun los tags; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto maxima: no disponible en la informacion; los ejemplos usan hasta 32768 tokens con KV cache cuantizada, lo que puede consumir VRAM adicional.
- Licencia: el repo declara apache-2.0, pero el modelo base pertenece a Google; conviene verificar las condiciones del modelo base antes de usos comerciales. El modelo card no incluye texto de licencia adicional.
- El modelo es una cuantizacion publicada por terceros (aangarita/eloperadorcosmico), no una version oficial de Google: sin auditoria ni garantias de reproduce de entrenamiento.
- La model card esta parcialmente truncada en la informacion disponible; el resto de advertencias del autor, si existen, no puede citarse.
- No hay resultados de benchmarks estandar publicados: no existe evidencia reproducible de rendimiento frente al modelo base sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/aangarita/GEMMA4-26b-mxfp4-IT-AB-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
