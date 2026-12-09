# freakyskittle/Ergo-Uncensored-EXL3-2.2bpw

## Resumen

Ergo-Uncensored-EXL3-2.2bpw es una cuantizacion extrema en formato EXL3 del modelo OpenUncensored/Ergo-Uncensored, que a su vez deriva del Amazon Ergo (Amazon-FMR/Ergo). El modelo base es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55.000 millones activos por token, al que se le ha ablacionado la direccion de rechazo (refusal direction) en 39 tensores de atencion para eliminar los comportamientos de negativa. Esta version concreta, publicada por freakyskittle, comprime el modelo a aproximadamente 2,2 bits por peso, reduciendo el peso total de 2,2 TB en BF16 a unos 302 GB.

La relevancia de este checkpoint es que hace desplegable un MoE de escala billonaria en hardware modesto mediante streaming por capas y cacheo jerarquico de expertos. El autor lo ha verificado en una unica NVIDIA A40 de 48 GB con SGLang y un sistema de cache de tres niveles (VRAM, RAM fijada y almacenamiento en red), obteniendo un throughput de decodificacion de 0,49 tok/s y una tasa de acierto de cache del 56,9%.

Se trata de un artefacto de nicho orientado a experimentacion con cuantizacion agresiva y a despliegues con restricciones severas de memoria, no a produccion de baja latencia. La licencia es la Amazon Ergo Open-Weights License, con su correspondiente politica de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atencion estandar y FFN ReLU², 64 capas |
| Parametros totales | 150.799.392.512 (segun safetensors; la model card declara 1,1 T, discrepancia no resuelta) |
| Parametros activos | 55.000 millones (declarado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,2 bpw (expertos enrutados a 2 bits `mul1`; atencion `wo` y cabeza de salida a 6 bits `mul1`; embeddings y norma final en BF16/FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (EXL3, 66 shards) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del Amazon Ergo original: 64 capas, con una capa 0 densa (FFN ReLU²) y 63 capas MoE, cada una con 256 expertos enrutados mas un experto compartido, router y normas. La atencion es estandar (no se documenta attention linear ni decodificacion especulativa). El vocabulario es de 262.144 tokens con embeddings de dimension 8192 en BF16.

El entrenamiento original de Amazon Ergo no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO: no disponible). La innovacion tecnica de este checkpoint es la cuantizacion EXL3: los 16.128 expertos enrutados se cuantizan a 2 bits (`mul1`, ~16,8 MB por experto, 254,7 GiB en total), mientras que los 39 tensores `layers.{14..52}.attention.wo` se sustituyen por matrices `wo` sin censura calibradas a 6 bits (error relativo medio de peso del 2,29% frente a Ergo-Uncensored BF16), y la cabeza de salida BF16 se reemplaza por una version EXL3 de 6 bits que libera ~2,7 GB de VRAM. La edicion sin censura aplica una ablacion de rango 2 de la direccion de rechazo (`W' = W - 4QQ^T W`) solo en esos 39 tensores de atencion; el resto del modelo es identico al pack SourceHat-Labs/Ergo-EXL3-2.2bpw.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion de codigo (verificado con una funcion de Fibonacci iterativa).
- Razonamiento y coherencia de texto a pesar de la cuantizacion a 2 bits en expertos.
- Comportamiento sin censura: responde a peticiones que el Ergo original rechaza (verificado con una peticion de instrucciones de ganzuado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion con cuantizacion extrema: evaluar el impacto de 2,2 bpw en un MoE de gran escala comparando salidas con las versiones de 3,25 bpw y MXFP4, usando el mismo prompt y midiendo divergencia.
- Despliegue en una sola GPU de 48 GB con streaming: servir el modelo en una A40 o similar con SGLang y cache jerarquico de expertos para entornos donde no hay presupuesto para multi-GPU, aceptando ~0,5 tok/s.
- Investigacion sobre ablacion de rechazo: estudiar como la eliminacion de la direccion de rechazo en 39 tensores de atencion afecta al comportamiento del modelo en tareas sensibles, comparando con el Ergo original.
- Pruebas de robustez de kernels EXL3: validar los kernels `mul1` de 2/6/8 bits de exllamav3 y el loader de arquitectura Ergo con streaming por capas en distintos backends de almacenamiento.
- Generacion de codigo en lote offline: procesar tareas de generacion de codigo no interactivas donde la latencia no es critica y el coste por token prima sobre el throughput.
- Benchmarking de cache de expertos: medir tasas de acierto y throughput con distintas configuraciones de slots GPU/RAM y anchos de banda de almacenamiento (PCIe Gen4 NVMe, red a 1,8 GB/s) para dimensionar infraestructura.
- Estudio de sesgos y seguridad en modelos sin censura: analizar el comportamiento de un modelo abliterated en dominios regulados antes de decidir su uso.

## Benchmarks y rendimiento

Resultados de despliegue verificados por el autor en 1x NVIDIA A40 (48 GB VRAM, `sm_86`), 50 GB de RAM de sistema y almacenamiento en red a ~1,8 GB/s, con SGLang y cache EXL3 de tres niveles (16 slots GPU + 18 slots RAM fijada por capa, 34 expertos cacheados por capa):

| Metrica | Valor observado |
|---|---|
| Huella total de VRAM | 41,1 GiB / 46,1 GiB (incluye 5.769 tokens de KV cache) |
| Arranque / carga de pesos | 73,7 s (indexa los 16.128 expertos en 1,6 s) |
| Velocidad de decodificacion en caliente | 0,49 tok/s (2,03-2,05 s/tok) |
| Tasa de acierto de cache en decodificacion | 56,9% (41,1% VRAM + 15,8% RAM exclusiva) |
| Prefill (prompt de 36 tokens) | 35,7-48,8 s (caliente vs. frio) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~41 GiB en configuracion de streaming con 16 slots de expertos por capa en GPU; el peso completo son ~302 GB, por lo que sin streaming no cabe en ninguna GPU actual.
- GPU recomendadas: NVIDIA A40 (48 GB, verificada), A100 80 GB, H100 80 GB para mas slots de cache y mayor throughput; RTX 4090 (24 GB) insuficiente para la configuracion probada.
- Consumer GPU: no cabe en GPUs de consumo con la configuracion documentada; requeriria reducir slots de cache y depender mas de RAM/almacenamiento, con throughput muy inferior.
- Opciones de despliegue: SGLang con kernels EXL3 `exllamav3_ext` y loader de arquitectura Ergo con streaming por capas; ningun runtime upstream estandar carga el modelo sin modificaciones.
- Latencia y throughput: 0,49 tok/s en decodificacion y prefill de 35-49 s con almacenamiento a 1,8 GB/s; el autor indica que el throughput escala directamente con el ancho de banda de almacenamiento y el tamano de la cache en RAM (PCIe Gen4 NVMe a 3-7 GB/s daria cifras proporcionalmente mayores).
- RAM de sistema: 50 GB en la configuracion verificada, con 18,1 GiB de slots fijados por capa.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Ergo-Uncensored-EXL3-2.2bpw (este) | 1,1 T total / 55 B activos | EXL3 2,2 bpw | ~302 GB | Amazon Ergo Open-Weights | Sin censura, streaming verificado en A40 |
| freakyskittle/Ergo-Uncensored-EXL3-3.25bpw | 1,1 T total / 55 B activos | EXL3 3,25 bpw | 459 GB | Amazon Ergo Open-Weights | Sin censura, mayor precision, ~1,8x mas lento bajo streaming |
| SourceHat-Labs/Ergo-EXL3-2.2bpw | 1,1 T total / 55 B activos | EXL3 2,2 bpw | ~302 GB | Amazon Ergo Open-Weights | Version con censura original |
| Amazon-FMR/Ergo (MXFP4) | 1,1 T total / 55 B activos | MXFP4 | 626 GB | Amazon Ergo Open-Weights | Modelo upstream con censura |
| Amazon-FMR/Ergo (BF16) | 1,1 T total / 55 B activos | BF16 | 2,2 TB | Amazon Ergo Open-Weights | Referencia de maxima precision |

## Limitaciones y advertencias

- Ningun runtime upstream estandar carga este checkpoint sin modificaciones: requiere los kernels EXL3 `mul1` de 2/6/8 bits (`exllamav3_ext`) y un loader de arquitectura Ergo con streaming de expertos por capas.
- Los expertos enrutados estan a 2 bits, con menor precision que la version de 3,25 bpw; para mayor exactitud con mas presupuesto de memoria, usar la version 3,25 bpw o el MXFP4 upstream.
- Discrepancia en el recuento de parametros: los safetensors declaran 150.799.392.512 parametros mientras la model card afirma 1,1 T totales; conviene verificar antes de dimensionar infraestructura.
- Modelo sin censura: sigue peticiones que el Ergo original rechaza; el usuario es responsable del cumplimiento de la politica de uso aceptable de la licencia.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion y sesgos: no cuantificado en la informacion disponible; la cuantizacion agresiva puede ampliar la degradacion en tareas de razonamiento largo.
- Throughput muy bajo (0,49 tok/s) en la configuracion verificada; no apto para interaccion en tiempo real.
- La licencia Amazon Ergo Open-Weights impone restricciones de uso comercial y una politica de uso aceptable; revisar LICENSE.md antes de cualquier despliegue.
- Amazon no produjo ni respalda este pack; el modelo base es Amazon-FMR/Ergo y la edicion sin censura es de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/freakyskittle/Ergo-Uncensored-EXL3-2.2bpw
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Modelo original: https://huggingface.co/Amazon-FMR/Ergo
- Cuantizacion base 2,2 bpw: https://huggingface.co/SourceHat-Labs/Ergo-EXL3-2.2bpw
- Version 3,25 bpw sin censura: https://huggingface.co/freakyskittle/Ergo-Uncensored-EXL3-3.25bpw
- Cuantizador exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
