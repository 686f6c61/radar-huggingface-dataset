# chronarion/Inkling-2-Small-ink2

## Resumen

Inkling 2 Small es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines, publicado con licencia Apache 2.0. El repositorio `chronarion/Inkling-2-Small-ink2` no contiene el modelo base, sino un conjunto de pesos cuantizados y artefactos de despliegue para ejecutar el modelo en una única estación DGX Station GB300, combinando la memoria de la GPU Blackwell con la GPU RTX PRO 6000 integrada en la estación.

El problema que resuelve este repositorio es el de la huella de memoria: el checkpoint oficial ocupa unos 390 GB, mientras que una DGX Station GB300 dispone de 252 GB de memoria. La solución pasa por mantener en memoria de GPU los expertos más utilizados (según conteos de enrutamiento reales) y distribuir el resto entre la RTX PRO 6000 y la memoria del sistema, con copias de los expertos en 3 bits (formato EXL3 de ExLlamaV3) y recuantización GPTQ a NVFP4 de las capas 40-47.

Es relevante ahora porque demuestra una vía práctica de servir un MoE de gran tamaño en hardware de una sola estación, con decodificación especulativa (modelo draft DSpark) y caché KV de 8 bits, alcanzando unos 280 tokens por segundo por petición y una caché KV de 3,1 millones de tokens de contexto. Es un lanzamiento temprano y el propio autor advierte de que probablemente contenga errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE); 48 capas MoE segun los ficheros `layer{0-47}` |
| Parametros totales | no disponible (el checkpoint publicado ocupa unos 390 GB) |
| Parametros activos | no disponible (se sirven entre 5.988 y 6.564 expertos de los 7.108 cuantizados en el perfil `fast`) |
| Longitud de contexto | 3,1 millones de tokens en la cache KV del perfil `rtx-fast` (16 peticiones de 128K tokens) |
| Tipos de cuantizacion | NVFP4 oficial; MXFP8 (release de 8 bits); EXL3 3 bits (trellis); NVFP4 recuantizado con GPTQ para capas 40-47; cache KV de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos derivados de Inkling 2 Small); codigo de ink2 en GitHub bajo MIT |
| Formato de pesos | safetensors (tensores EXL3 para las copias de 3 bits; NVFP4 para las capas 40-47) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE). Segun los artefactos del repositorio, hay 48 capas MoE, cada una con hasta 384 expertos (las capas 40-47 contienen 384 expertos en NVFP4), y el conjunto cuantizado en 3 bits abarca 7.108 expertos. No se dispone de informacion sobre el numero total de parametros, los parametros activos por token ni la composicion del dataset de entrenamiento en la informacion proporcionada.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en la cuantizacion y el despliegue. Las copias de 3 bits se generan con la receta TR3v4 de brandonmusic sobre las primitivas trellis y LDLQ de ExLlamaV3, partiendo del release MXFP8: rotaciones Hadamard aleatorizadas compartidas y por experto, cinco ordenaciones de canales, escalas por cada 128 canales buscadas por experto, redondeo LDLQ contra las entradas capturadas de cada experto (4.096 tokens por capa reservados) y construccion causal bloque a bloque. Las capas 40-47 se recuantizan a la rejilla NVFP4 del checkpoint oficial con GPTQ, con orden de activacion en bloques de 16 columnas y escala elegida entre 9 candidatos (1,04 millones de tokens capturados por capa). El perfil `rtx-fast` usa ademas el modelo draft DSpark incluido en el checkpoint para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Inkling 2 Small; no se detallan capacidades especificas en la informacion disponible.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidad especial de despliegue: decodificacion especulativa con el modelo draft DSpark y cache KV de 8 bits.
- Servido de alta concurrencia: hasta 16 peticiones simultaneas de 128K tokens en el perfil `rtx-fast`.

## Casos de uso

- Servicio de inferencia en una sola estacion DGX: desplegar Inkling 2 Small con `./ink2.sh up` en una DGX Station GB300, manteniendo los expertos mas usados en GPU y el resto en la RTX PRO 6000 y la memoria del sistema, sin necesidad de un clúster multi-GPU.
- Procesamiento de documentos largos: con una cache KV de 3,1 millones de tokens, se pueden analizar contratos, informes o bases de codigo extensas en una sola sesion sin truncar el contexto.
- Atencion al cliente de alta concurrencia: el perfil `rtx-fast` sostiene 16 peticiones de 128K tokens a unos 930 tokens por segundo en total, adecuado para cargas multi-usuario con contexto largo.
- Generacion acelerada de texto: los 280 tokens por segundo por peticion (gracias a DSpark y a la cache KV de 8 bits) permiten respuestas interactivas en asistentes y chatbots.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye informes de calibracion por capa y divergencia KL frente al release MXFP8, util para investigadores que comparan EXL3, NVFP4 y GPTQ en modelos MoE.
- Prototipado en hardware de estacion: equipos con una GB300 y una RTX PRO 6000 pueden validar cargas de trabajo MoE de gran escala antes de migrar a infraestructura de produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput, 1 peticion (`rtx-fast`) | ~280 tokens/s |
| Throughput, 8 peticiones | ~930 tokens/s en total |
| Throughput, 16 peticiones | ~1.360 tokens/s en total |
| Throughput con 16 peticiones de 128K tokens | ~930 tokens/s en total |
| Divergencia KL media frente a MXFP8 (top-1) | 0,0216 (acuerdo top-1 del 95,91%) |
| Divergencia KL media frente a MXFP8 (NVFP4 oficial) | 0,0177 (acuerdo top-1 del 96,20%) |
| Error de salida de expertos en capas 40-47 (servido) | 16,5% frente a 19,9% con round-to-nearest |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa unos 390 GB; el perfil `fast` requiere 140 GB de ficheros de pesos y el perfil estandar coloca 167 GiB de expertos en memoria de GPU.
- Hardware objetivo: una DGX Station GB300 (252 GB de memoria) con su GPU RTX PRO 6000 integrada; los perfiles `gb300` y `rtx` ejecutan el checkpoint NVFP4 oficial sin necesidad de este repositorio.
- No cabe en GPU de consumo: el modelo completo no entra en una RTX 4090 ni en tarjetas de 24-48 GB; el repositorio esta disenado para hardware de estacion.
- Despliegue: servidor `ink2` (codigo MIT en GitHub) sobre vLLM, con soporte de ExLlamaV3 para los tensores trellis y cache KV de 8 bits.
- Latencia y throughput: ~280 tokens/s por peticion y hasta ~1.360 tokens/s agregados con 16 peticiones en el perfil `rtx-fast`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Small (base) | no disponible | no disponible | Apache 2.0 | Hugging Face (thinkingmachines) |
| Inkling 2 Small MXFP8 | no disponible (release de 8 bits) | no disponible | Apache 2.0 | Hugging Face (thinkingmachines) |
| Inkling-2-Small-ink2 (`rtx-fast`) | 7.108 expertos cuantizados; 5.988-6.564 servidos | 3,1M tokens en cache KV | Apache 2.0 (pesos) / MIT (codigo) | Hugging Face (chronarion) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Lanzamiento temprano: el autor advierte explicitamente de que es probable que contenga errores y pide reportarlos en GitHub.
- Perdida de calidad por cuantizacion: el perfil `rtx-fast` presenta una divergencia KL media de 0,0216 frente al release MXFP8 y un acuerdo top-1 del 95,91%, inferior al del NVFP4 oficial (0,0177 y 96,20%).
- Dependencia de hardware muy especifico: el diseno asume una DGX Station GB300 con RTX PRO 6000; no es portable a configuraciones genericas.
- Colocacion de expertos basada en conteos de enrutamiento de 267K tokens generados sobre un corpus general; cargas de dominio distinto pueden degradar el rendimiento por desajuste de colocacion.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- Licencia Apache 2.0 para los pesos derivados y MIT para el codigo; verificar las condiciones del modelo base antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chronarion/Inkling-2-Small-ink2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Release MXFP8: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Servidor ink2: https://github.com/chronarion/ink2
- Receta TR3v4: https://huggingface.co/brandonmusic/GLM-5.2-EXL3-TR3v4-3.5bpw-MTP78
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- QTIP: https://arxiv.org/abs/2406.11235
- QuIP#: https://arxiv.org/abs/2402.04396
- QuIP: https://arxiv.org/abs/2307.13304
- GPTQ: https://arxiv.org/abs/2210.17323
- NVFP4 (NVIDIA): https://arxiv.org/abs/2509.25149
- Fiddler: https://arxiv.org/abs/2402.07033
- MoE-Infinity: https://arxiv.org/abs/2401.14361
- Eliseev & Mazur: https://arxiv.org/abs/2312.17238
