# nchapman/Qwen4-35B-A3B-W4A16-HGPTQ

## Resumen

Qwen4-35B-A3B-W4A16-HGPTQ es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Qwen, un Mixture-of-Experts (MoE) de 57.331.823.251 parametros totales con 3B de parametros activos por token. La cuantizacion la firma nchapman (no el equipo original de Qwen) y emplea GPTQ con transformada de Hadamard en formato W4A16, empaquetada con `compressed-tensors` y orientada al runtime propietario warp34. El checkpoint reduce el peso de 105,84 GiB en BF16 a 30,24 GiB en safetensors, un factor de 3,5x.

El modelo base combina 40 capas hibridas GatedDeltaNet + QSA-Indexed-Attention, 256 expertos enrutados, hyper-conexiones de 4 flujos, una tabla PLE (N-gram de Layer-1) de 20,5B parametros, torre de vision y un borrador especulativo Multi-Token Prediction (MTP) integrado. Esta cuantizacion preserva todas esas piezas, incluida la tabla PLE comprimida a 4 bits (Custom-LUT4 g32) que se sirve por `mmap` en streaming.

Su relevancia practica es que permite ejecutar un MoE multimodal de 57B en una sola GPU de 24 GB (o dos para mayor holgura), algo inviable en BF16. El coste es la dependencia de un stack no estandar: vLLM aun no soporta este checkpoint y el autor recomienda warp34 o `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas GatedDeltaNet + QSA-Indexed-Attention, 256 expertos enrutados, hyper-conexiones de 4 flujos, torre de vision, drafter MTP |
| Parametros totales | 57.331.823.251 (incluye tabla PLE N-gram de 20,5B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 GPTQ con Hadamard; tabla PLE en Custom-LUT4 g32; head en W8_g64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 30,24 GiB totales |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con atencion hibrida: 40 capas que alternan GatedDeltaNet (mecanismo de estado lineal) y QSA-Indexed-Attention, con 256 expertos enrutados por capa y hyper-conexiones de 4 flujos. Incorpora una tabla PLE (N-gram de Layer-1) de 20,5B parametros que actua como memoria de n-gramas, una torre de vision para entrada image-text-to-text y un borrador especulativo MTP nativo que acelera la decodificacion.

Sobre el entrenamiento del modelo original no hay datos en la informacion disponible (numero de tokens, composicion del dataset, RLHF/DPO). La informacion disponible se centra en el proceso de cuantizacion: calibracion de 4 bits sobre el modelo completo (todos los expertos enrutados, expertos compartidos, capas de atencion/GDN, torre de vision, drafter MTP y la tabla PLE de 41 GB comprimida a 10,73 GiB). La fidelidad reportada frente a BF16 es alta: en `probe-v4` (591k tokens de salida del asistente) la perplejidad pasa de 2,6251 a 2,6385 (+0,51%), con KL medio de 0,0600 y 93,50% de acuerdo top-1; en vision, 95,36% (aislado) y 94,70% (extremo a extremo) de acuerdo top-1; y 92,55% de acuerdo top-1 aislado para el MTP.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada image-text-to-text).
- Procesamiento de imagenes mediante torre de vision dedicada.
- Codigo y matematicas: capacidades heredadas del modelo base (sin benchmarks publicados en la informacion disponible).
- Decodificacion especulativa nativa mediante el drafter MTP incluido en el checkpoint.
- Memoria de n-gramas via tabla PLE para mejorar la prediccion de tokens frecuentes.
- Chat y tool calling: el checkpoint preserva el codificador nativo de chat/herramientas de Qwen4 (`encoding_qwen4.py`, `processing_qwen4.py`, `tokenization_qwen4.py`).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Despliegue en una sola GPU de 24 GB: el checkpoint cabe en una RTX 4090 o similar gracias a los 19,51 GiB del modelo activo mas la tabla PLE servida por `mmap`, lo que permite servir un MoE de 57B en hardware de consumo.
- Asistente multimodal en produccion: la torre de vision cuantizada mantiene un 94,70% de acuerdo top-1 extremo a extremo frente a BF16, suficiente para tareas de descripcion de imagenes, extraccion de datos de capturas o soporte visual en chat.
- Chat con herramientas: al conservar el codificador nativo de chat y tool calling, puede integrarse en agentes que invocan APIs externas y mantienen conversaciones multi-turno.
- Inferencia de baja latencia con decodificacion especulativa: el drafter MTP integrado permite acelerar la generacion en warp34, util para aplicaciones interactivas donde el tiempo hasta el primer token y el throughput importan.
- Prototipado e investigacion en entornos con VRAM limitada: permite experimentar con un MoE multimodal de 57B sin acceso a A100/H100, usando `transformers` o warp34.
- Servicio de generacion de codigo asistida: el modelo base esta orientado a tareas de codigo; la cuantizacion mantiene el 93,50% de acuerdo top-1 en tokens de asistente, adecuado para autocompletado y revision en pipelines de CI/CD.
- Evaluacion comparativa de cuantizaciones: util como referencia para estudiar el impacto de W4A16 + Hadamard en MoE multimodales frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | BF16 | W4A16 | Diferencia |
|---|---|---|---|
| Perplejidad (`probe-v4`, 591k tokens) | 2,6251 | 2,6385 | +0,51% |
| KL medio | - | 0,0600 | - |
| Acuerdo top-1 (asistente) | - | 93,50% | - |
| Acuerdo top-1 vision aislado | - | 95,36% | - |
| Acuerdo top-1 vision extremo a extremo | - | 94,70% | - |
| Acuerdo top-1 MTP aislado | - | 92,55% | - |

## Requisitos de hardware

- VRAM estimada: 19,51 GiB de modelo activo (17,39 GiB tronco MoE de 40 capas + 1,44 GiB embed/head W8_g64 + 0,46 GiB MTP + 0,22 GiB vision) mas 10,73 GiB de tabla PLE servida por `mmap` (no requiere estar residente en VRAM).
- Configuracion objetivo: 1x GPU de 24 GB con cache de expertos por niveles y PLE por `mmap`, o 2x GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) como minimo; A100/H100 no son necesarias para esta cuantizacion, aunque ofrecen mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4090 y tarjetas de 24 GB o mas.
- Opciones de despliegue: warp34 (recomendado, con `warp34 serve`), Hugging Face `transformers`. vLLM no esta soportado aun para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada. El checkpoint incluye rankings de cache de expertos calientes (`static_hot_cache_rankings.json`) para optimizar warp34.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-HGPTQ (este) | 57,3B / 3B | no disponible | Apache 2.0 | safetensors W4A16 | warp34, transformers |
| Qwen/Qwen4-35B-A3B (BF16) | 57,3B / 3B | no disponible | Apache 2.0 | safetensors BF16 (105,84 GiB) | transformers, vLLM (segun base) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de warp34: vLLM no soporta este checkpoint; el despliegue en produccion queda ligado a un runtime no estandar o a `transformers`.
- Perdida de fidelidad por cuantizacion: aunque baja (+0,51% de perplejidad, 93,50% de acuerdo top-1), existe divergencia frente a BF16 que puede acumularse en tareas de razonamiento largo o generacion de codigo.
- La tabla PLE se sirve por `mmap`: el rendimiento depende del subsistema de almacenamiento; discos lentos pueden degradar la latencia.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones de veracidad en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin verificarla en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y del runtime warp34 por separado.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria; conviene reproducir las metricas de fidelidad antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen4-35B-A3B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Informe tecnico: TECHNICAL.md (referenciado en la model card, ruta relativa al repo)
