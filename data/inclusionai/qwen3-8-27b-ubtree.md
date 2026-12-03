# inclusionAI/Qwen3.8-27B-UBTree

## Resumen

Qwen3.8-27B-UBTree-B16 es un modelo borrador (*draft model*) para decodificacion especulativa con arbol, desarrollado por inclusionAI como acelerador del modelo objetivo Qwen/Qwen3.8-27B. No es un modelo generativo autonomo: produce candidatos de tokens que el modelo objetivo verifica, de modo que acelera la inferencia sin alterar la distribucion de salida del modelo base. Su relevancia actual radica en que la decodificacion especulativa se ha consolidado como la tecnica estandar para reducir latencia en despliegues de LLM en produccion, y UBTree aporta una construccion de arbol entrenable en lugar de heuristicas fijas.

La innovacion central es la combinacion de un backbone borrador de cinco capas Transformer de atencion completa con un selector de bigramas entrenable. El borrador predice candidatos para varias posiciones futuras en una sola pasada paralela (unigramas) y el selector estima la compatibilidad entre candidatos vecinos (bigramas) para ensamblar un arbol de verificacion hasta un presupuesto de nodos configurable. El checkpoint almacena 1.841.887.774 parametros en BF16 y se sirve exclusivamente con SGLang mediante una build parcheada del proyecto UBTree.

El checkpoint se publica bajo licencia MIT, cubre chino e ingles y esta pensado para despliegues de alta concurrencia sobre GPU de datacenter. Los resultados reportados por el autor muestran una longitud media de aceptacion de 6,548 tokens y 845,18 tok/s de media en seis datasets, frente a 4,520 y 660,99 tok/s de DFlash2 en la misma configuracion de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3UBTreeModel` (borrador especulativo): 5 capas Transformer de atencion completa + selector de bigramas entrenable |
| Parametros totales | 1.841.887.774 (1,842B) en este checkpoint; excluye embeddings y cabeza de salida, que se cargan del modelo objetivo |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 16K en el perfil de servicio publicado (contexto del modelo objetivo: no disponible) |
| Tipos de cuantizacion | BF16 (pesos); estados SSM en FP32 durante el servicio. No se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT (pesos del borrador); el modelo objetivo Qwen3.8-27B se distribuye aparte bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Especificaciones adicionales del borrador:

| Parametro | Valor |
|---|---|
| Tamano oculto | 5.120 |
| Cabezas de atencion / cabezas KV | 24 / 4 |
| Capas auxiliares del objetivo (base 0) | 5, 19, 33, 47, 61 |
| Tamano de bloque del borrador (B16) | 16, incluido el ancla |
| Top-k de candidatos | 64 por posicion de borrador |
| Presupuesto de arbol por defecto del checkpoint | 64 nodos no raiz + 1 ancla |
| Presupuesto de arbol en el perfil de servicio | 32 nodos, incluida el ancla |
| Tamano del repositorio | 3,7 GB |

## Arquitectura y entrenamiento

UBTree es un esquema de decodificacion especulativa basado en arbol. El borrador es una red de cinco capas Transformer con atencion completa (24 cabezas de atencion, 4 cabezas KV, tamano oculto 5.120) que consume caracteristicas auxiliares de cinco capas del modelo objetivo (indices 5, 19, 33, 47 y 61, base cero). En una unica pasada paralela predice candidatos para varias posiciones futuras con top-k de 64 por posicion; un selector de bigramas entrenable puntua la compatibilidad entre candidatos vecinos y ensambla un arbol de candidatos hasta el presupuesto de nodos solicitado. El modelo objetivo verifica las continuaciones propuestas y los tokens aceptados se anexan a la salida.

El entrenamiento parte de un *warm start* con DFlash y continua con entrenamiento conjunto del backbone y del selector, usando supervision nativa de arbol descrita en el paper (arXiv:2609.39972). El checkpoint B16 fija el tamano de bloque del borrador en 16 tokens, incluida el ancla; el presupuesto de arbol en servicio es un parametro independiente que el perfil publicado rebaja de 65 a 32 nodos. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Aceleracion de inferencia de Qwen3.8-27B mediante decodificacion especulativa con verificacion exacta por parte del modelo objetivo.
- Borrador paralelo multi-posicion: propone candidatos para varios tokens futuros en una sola pasada.
- Seleccion de ramas mediante selector de bigramas entrenable, con construccion de arbol hasta un presupuesto de nodos configurable (32 nodos en el perfil de servicio, 65 por defecto en el checkpoint).
- Perfil de decodificacion `xhigh-thinking` del modelo objetivo, verificado en las pruebas publicadas.
- Generacion de texto en chino e ingles (heredada del modelo objetivo).
- No soporta tool calling, function calling, agentes ni vision por si mismo: estas capacidades dependen del modelo objetivo Qwen3.8-27B.
- No es un servicio de generacion de texto autonomo: requiere cargarse junto al modelo objetivo, que aporta tokenizer, embeddings y cabeza de lenguaje.

## Casos de uso

- Servicio de chat de baja latencia sobre Qwen3.8-27B: el borrador reduce el numero de pasos de decodificacion del modelo objetivo, lo que se traduce en menor tiempo hasta el primer token completado y mayor throughput por GPU en cargas interactivas.
- Razonamiento matematico en produccion: con una longitud media de aceptacion de 7,562 en GSM8K y 7,133 en MATH-500, es adecuado para endpoints que resuelven problemas paso a paso con modo thinking y necesitan contención de coste por consulta.
- Generacion de codigo en pipelines de CI/CD: los resultados en HumanEval (6,666), MBPP (6,175) y LiveCodeBench (5,523) lo hacen apto para tareas de autocompletado y sintesis de codigo donde la latencia de decodificacion domina el coste.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible frente a DFlash2 en el mismo hardware (TP8, concurrencia 1, BF16), con metricas de aceptacion y tok/s por dataset.
- Despliegue multi-GPU en datacenter: el perfil publicado usa TP8 con CUDA Graphs completos y FA3, pensado para nodos de 8 GPU en inferencia de un solo flujo o baja concurrencia.
- Investigacion sobre construccion de arboles de borrador: el selector de bigramas y la supervision nativa de arbol permiten experimentar con presupuestos de nodos y tamanos de bloque sin reentrenar el modelo objetivo.
- Reduccion de coste en inferencia por token: al aumentar la aceptacion media, disminuye el numero de pasadas del modelo de 27B por token emitido, lo que rebaja el coste energetico y de GPU por peticion.

## Benchmarks y rendimiento

Configuracion de medida: TP8, concurrencia 1, BF16, decodificacion greedy con `xhigh-thinking`, limite de salida de 8.192 tokens. UBTree con B16 / 32 nodos; DFlash2 con B8 / 8 nodos. Cada celda muestra longitud de aceptacion / TPS (tok/s); el TPS incluye prefill, thinking y generacion de respuesta.

| Dataset | UBTree (aceptacion / tok/s) | DFlash2 (aceptacion / tok/s) |
|---|---:|---:|
| GSM8K | 7,562 / 890,98 | 4,994 / 677,64 |
| MATH-500 | 7,133 / 926,78 | 4,599 / 676,14 |
| AIME 2025 | 6,230 / 830,40 | 4,318 / 650,52 |
| HumanEval | 6,666 / 882,16 | 4,580 / 683,21 |
| MBPP | 6,175 / 804,58 | 4,760 / 695,92 |
| LiveCodeBench | 5,523 / 736,15 | 3,866 / 582,52 |
| Media (6 datasets) | 6,548 / 845,18 | 4,520 / 660,99 |

La longitud de aceptacion se promedia sobre rondas de decodificacion e incluye el token raiz/bonus. Los resultados corresponden a una unica ejecucion medida por dataset. No se publican resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval como evaluacion de correccion, etc.) en la informacion disponible.

## Requisitos de hardware

- El borrador no funciona de forma aislada: requiere cargar simultaneamente Qwen3.8-27B, cuyo peso en BF16 no se detalla en la informacion disponible.
- El checkpoint del borrador ocupa 3,7 GB en BF16; a ello se suman embeddings y cabeza de salida cargados del modelo objetivo.
- Perfil de servicio publicado: 8 GPU (`CUDA_VISIBLE_DEVICES=0,...,7`) con tensor parallelism TP8, concurrencia 1, BF16, estados SSM en FP32, FlashAttention 3 y CUDA Graphs completos de decodificacion.
- GPU recomendadas: nodos de 8 GPU de datacenter (A100/H100 o equivalentes) para reproducir el perfil TP8. No se documenta compatibilidad con GPU de consumo.
- No cabe en una GPU de consumo individual en la configuracion publicada; no se documentan perfiles alternativos de menor paralelismo.
- Despliegue: exclusivamente mediante SGLang, usando la build parcheada del proyecto UBTree fijada al commit `329c30b65946a51c46c60bb197419cbf3c44ecf6` de la rama `xiaoqiu/ubtree_qwen38_recent`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Instalacion: `python scripts/install.py inference` en un entorno virtual dedicado con Python 3.12; requiere CUDA y herramientas de compilacion segun la guia de instalacion del repositorio.
- Servicio: el lanzador `scripts/serve.py qwen38-27b` escucha por defecto en `http://127.0.0.1:30000`, con contexto de 16K.
- Latencia y throughput: 736,15 a 926,78 tok/s segun dataset con concurrencia 1 (media de 845,18 tok/s). No se documentan latencias por peticion ni throughput con concurrencia superior a 1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto en servicio | Licencia | Rendimiento publicado |
|---|---|---:|---|---|---|
| Qwen3.8-27B-UBTree-B16 | Borrador especulativo con arbol (5 capas + selector de bigramas) | 1,842B | 16K | MIT (borrador) | Aceptacion media 6,548; 845,18 tok/s |
| DFlash2 (referencia del autor) | Borrador especulativo (B8 / 8 nodos) | no disponible | no disponible | no disponible | Aceptacion media 4,520; 660,99 tok/s |
| Qwen/Qwen3.8-27B | Modelo objetivo, sin aceleracion | no disponible en la informacion | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de otros borradores especulativos comparables (EAGLE, Medusa u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen3.8-27B no ofrece generacion de texto. Cargarlo solo produce un checkpoint inutilizable para inferencia.
- Dependencia estricta de una build parcheada de SGLang fijada a un commit concreto; actualizar SGLang o cambiar de framework puede romper la compatibilidad.
- El perfil de servicio publicado usa concurrencia 1 y TP8; no se documenta comportamiento con batching continuo ni con mayor concurrencia, por lo que el throughput agregado en produccion real es desconocido.
- Contexto limitado a 16K en el perfil de servicio, inferior al que muchos despliegues de Qwen3.8-27B podrian requerir.
- Idiomas: solo chino e ingles documentados; el rendimiento en castellano u otras lenguas no esta evaluado.
- Los benchmarks miden velocidad y aceptacion, no calidad de salida; no hay datos publicados de exactitud en MMLU, GSM8K u otras tareas para este checkpoint.
- Resultados medidos en una unica ejecucion por dataset y con greedy decoding; la varianza entre ejecuciones no se reporta.
- Riesgo de alucinacion: heredado del modelo objetivo, no mitigado ni evaluado por el borrador.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Licencia MIT para los pesos del borrador, pero el uso comercial queda tambien sujeto a la licencia Apache 2.0 del modelo objetivo Qwen3.8-27B, que debe verificarse por separado.
- El diagrama de arquitectura se reproduce bajo CC BY 4.0, con requisitos de atribucion si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Qwen3.8-27B-UBTree
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Web del proyecto: https://www.inclusion-ai.org/ubtree
- Paper (PDF): https://www.inclusion-ai.org/ubtree/UBTree.pdf
- Paper (arXiv): https://arxiv.org/abs/2609.39972
- Paper (HTML): https://arxiv.org/html/2609.39972v1
- Codigo: https://github.com/inclusionAI/ubtree
- Guia de instalacion: https://github.com/inclusionAI/ubtree/blob/main/docs/installation.md
- Build de SGLang parcheada: https://github.com/AsaHIXx/sglang/tree/xiaoqiu/ubtree_qwen38_recent
- Licencia CC BY 4.0 del diagrama: https://creativecommons.org/licenses/by/4.0/
