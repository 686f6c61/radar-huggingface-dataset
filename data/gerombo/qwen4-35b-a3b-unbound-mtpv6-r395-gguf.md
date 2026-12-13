# Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF

## Resumen

Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF es una cuantizacion GGUF hibrida del modelo nokeepai/Qwen4-35B-A3B-Unbound, un derivado sin censura de Qwen/Qwen4-35B-A3B. La desarrolla el usuario Gerombo y esta optimizada de forma especifica para el AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151, RDNA 3.5, 128 GiB de memoria unificada LPDDR5X) ejecutando el motor Project Maya con backend HIP, aunque tambien es compatible con llama.cpp y el fork EngramHalo.cpp.

El modelo combina una arquitectura MoE (qwen4exp) de 56.376.690.560 parametros totales, con unos 35B en el tronco MoE y 3B activos por token, mas una tabla PLE de n-gramas de 20,5B en Q8_0 y un drafter MTP v6 de 0,9B embebido como blk.40. Incluye ademas proyectores de vision Qwen3-VL, lo que lo convierte en un modelo multimodal image-text-to-text.

Su relevancia actual radica en que demuestra una receta de cuantizacion hibrida (tronco denso a 8 bits, expertos enrutados a 5,39 bpw calibrados con imatrix) pensada para minimizar el trafico de memoria por token en un bus de 256 GB/s, con decodificacion especulativa MTP integrada y ventana de contexto nativa de 256K ampliable a 512K y hasta 1M. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp) con capas recurrentes GatedDeltaNet, tabla PLE de n-gramas y drafter MTP embebido |
| Parametros totales | 56.376.690.560 (35B MoE + 20,5B tabla PLE Q8_0 + 0,9B MTP v6) |
| Parametros activos | 3B por token (tronco MoE) |
| Longitud de contexto | 256K nativo (~8,2 GB KV en F16); 512K (~16,5 GB KV en F16); hasta 1M con margen en 128 GiB UMA |
| Tipos de cuantizacion | Tronco denso Q8_0 / BF16 / F32; expertos enrutados Q4_K / Q5_K / Q6_K a 5,39 bpw con imatrix; PLE y MTP en Q8_0; vision mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ruso, ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 51,1 GB), con sidecar MTP y proyectores mmproj de vision |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo qwen4exp con 35B de parametros en el tronco y 3B activos por token, complementado por 30 capas recurrentes GatedDeltaNet segun la model card. Sobre esa base, esta cuantizacion anade dos componentes: una tabla PLE de n-gramas de 20,5B en Q8_0 (21,76 GB) mapeada en memoria unificada, y un drafter MTP v6 con K=4, afinado on-policy, con 80,0% de aceptacion en posicion 1 y vocabulario completo de 248.320 tokens, embebido como blk.40 en Q8_0 y tambien distribuido como sidecar externo de 2,01 GB.

La receta de cuantizacion mantiene el tronco denso al 100% en 8 bits o superior (Q8_0/BF16/F32) y aplica 5,39 bpw calibrados con imatrix a los expertos enrutados, buscando reducir el trafico de memoria por token en el bus LPDDR5X de 256 GB/s. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esa informacion no esta disponible. La innovacion destacable es la decodificacion especulativa MTP integrada y el diseno de kernels HIP especificos para tipos GGUF en Project Maya.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (256K nativo).
- Razonamiento y generacion de codigo, segun los tags del repositorio.
- Capacidades multimodales de vision (image-text-to-text) mediante proyectores Qwen3-VL.
- Decodificacion especulativa mediante drafter MTP v6 con K=4 para acelerar inferencia.
- Soporte multilingue en ruso, ingles y chino.
- Comportamiento sin censura: sigue instrucciones que el Qwen4-35B-A3B original rechaza, sin capas de rechazo ni advertencias anadidas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware Strix Halo: desplegar el modelo en un Ryzen AI Max+ 395 con 128 GiB UMA usando Project Maya con backend HIP, aprovechando que todo el modelo cabe en memoria unificada sin offloading a disco.
- Asistente de codigo en estacion de trabajo: el modelo puede generar y revisar codigo con contexto largo de 256K, util para analizar repositorios completos o archivos extensos en una sola pasada.
- Procesamiento de documentos largos: con contexto de 256K a 512K se pueden resumir o extraer informacion de contratos, informes o transcripciones extensas sin truncar.
- Analisis de imagenes y texto combinados: gracias a los proyectores Qwen3-VL se pueden construir flujos de descripcion de imagenes, extraccion de datos de capturas o respuesta a preguntas sobre documentos escaneados.
- Investigacion sobre decodificacion especulativa: el drafter MTP v6 embebido permite estudiar el impacto de la aceptacion especulativa (80% en posicion 1) en el throughput de un MoE en hardware AMD.
- Prototipado sin restricciones de contenido: en entornos controlados de investigacion donde se requiere que el modelo no rechace instrucciones, con la moderacion adecuada a cargo del desarrollador.
- Despliegue en Apple Silicon o DGX Spark: la model card indica compatibilidad con plataformas de 64-128 GB, lo que permite usar el GGUF en equipos con memoria unificada distinta de Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta el dato de aceptacion del drafter MTP v6 (80,0% en posicion 1) y afirmaciones cualitativas de rendimiento (1,6x-2,1x mas tok/s en un solo stream frente a vLLM en plataformas LPDDR5X), sin cifras absolutas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria: el repo GGUF ocupa 51,1 GB; el modelo completo con PLE y MTP requiere aproximadamente esa huella mas el KV cache (8,2 GB en F16 para 256K, 16,5 GB para 512K).
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo gfx1151, 128 GB UMA); tambien Apple Silicon de 64-128 GB, DGX Spark y configuraciones multi-GPU ROCm/CUDA.
- Variante para consumidor: existe una version FITQ de 4,0 bpw para una RTX 3090 de 24 GB con 64-96 GB de RAM del mismo autor.
- Master BF16: la version BF16 completa ocupa 107,4 GiB y requiere vLLM v0.35+ o SGLang con 96 GB+ de VRAM.
- Opciones de despliegue: Project Maya (maya-qwen4moe --backend hip), llama.cpp c1ba741d+ y el fork Aristo94/EngramHalo.cpp con compilacion HIP para gfx1151.
- Latencia y throughput: no se proporcionan cifras absolutas de tok/s; solo la comparacion relativa de 1,6x-2,1x frente a vLLM en un solo stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF | 56,4B totales, 3B activos | 256K-512K | Apache-2.0 | GGUF para Strix Halo |
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw | No disponible | No disponible | Apache-2.0 | FITQ para RTX 3090 |
| Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16 | 56,4B totales | No disponible | Apache-2.0 | BF16 para vLLM/SGLang |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B MoE | No disponible | Apache-2.0 | BF16 base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones que el modelo original rechaza; no debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: no se documenta en la model card; aplican los riesgos habituales de los modelos generativos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas: cobertura declarada limitada a ruso, ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo derivado mantiene las obligaciones de atribucion del modelo base.
- Hardware muy especifico: la receta esta afinada para gfx1151 y Project Maya; en otras plataformas el rendimiento puede diferir y la compatibilidad con llama.cpp depende de versiones concretas (c1ba741d+).
- El contexto de 1M requiere margen de memoria considerable (70+ GiB libres en el caso de 128 GiB UMA).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-R395-GGUF
- Modelo base sin censura: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FITQ 4.0 bpw: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-FITQ-4.0bpw
- Variante BF16: https://huggingface.co/Gerombo/Qwen4-35B-A3B-Unbound-MTPv6-BF16
- Motor Project Maya: https://github.com/mw00/project-maya
- Fork EngramHalo.cpp: https://github.com/Aristo94/EngramHalo.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
