# groxaxo/Inkling-2-Mini-GPTQ-PRO-Selective-INT4

## Resumen

Inkling-2-Mini-GPTQ-PRO-Selective-INT4 es una cuantizacion selectiva en INT4 del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario groxaxo bajo licencia Apache 2.0. El checkpoint resultante ocupa 19,9 GB e incluye pesos, tokenizador, procesador de imagenes y el drafter DSpark original para decodificacion especulativa. La cuantizacion se aplica con GPTQ-Pro, un proyecto de cuantizacion selectiva del propio autor, que cuantiza a INT4 solo 48 proyecciones de atencion (value y output en las 24 capas fisicas) y deja el resto de tensores con los bytes originales del checkpoint.

El modelo esta pensado para inferencia en GPUs Ampere, concretamente en una unica RTX 3090, donde el autor reporta 129,03 tokens/s de decodificacion con cache KV en FP8 y runtime Marlin empaquetado. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de texto e imagen. El checkpoint se distribuye en formato safetensors y esta etiquetado con las tags gptq-pro, gptq, ampere, inkling2_loop y speculative-decoding.

Su relevancia actual radica en demostrar que las GPUs Ampere de consumo siguen siendo viables para modelos multimodales cuantizados con decodificacion especulativa, alcanzando velocidades de decodificacion superiores a 100 tokens/s en un solo acelerador. El autor tambien reporta una prueba separada de capacidad de contexto que sirvio una peticion de 227.328 tokens en la misma RTX 3090 con una cache mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con drafter DSpark para decodificacion especulativa; 24 capas fisicas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; se reporta una prueba de capacidad con una peticion de 227.328 tokens |
| Tipos de cuantizacion | INT4 simetrico con group size 64 en 48 proyecciones de atencion (value y output en 24 capas); resto de tensores en precision original; cache KV en FP8 en el benchmark |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,9 GB) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text con 24 capas fisicas. Sobre ese checkpoint, groxaxo aplica una cuantizacion selectiva con GPTQ-Pro: se cuantizan a INT4 simetrico con group size 64 unicamente 48 proyecciones de atencion, correspondientes a las proyecciones value y output de las 24 capas fisicas. El shard base omite las 48 matrices originales reemplazadas por las proyecciones empaquetadas, y todos los demas tensores conservan los bytes originales del checkpoint. La revision fuente original es b85c3cfa615fc413cc9af3379f491b963f3b586a.

El checkpoint incluye el drafter DSpark original en `base/mtp.safetensors`, lo que permite decodificacion especulativa. El autor advierte que la decodificacion especulativa y la no especulativa produjeron secuencias greedy distintas en las pruebas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo multimodal de tipo image-text-to-text.
- Procesamiento de imagenes: el checkpoint incluye el image processor y supero pruebas de humo con prompt de imagen (respondio "Red" a un prompt de imagen y "Paris" a un prompt de texto).
- Decodificacion especulativa mediante el drafter DSpark incluido.
- Soporte de contexto largo: se sirvio una peticion de 227.328 tokens en una RTX 3090 con cache ampliada.
- Inferencia optimizada para Ampere con runtime Marlin empaquetado y cache KV en FP8.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Inferencia multimodal en hardware de consumo: el checkpoint permite ejecutar un modelo image-text-to-text en una unica RTX 3090 con 129,03 tokens/s de decodificacion, adecuado para prototipado y despliegue local sin GPUs de datacenter.
- Procesamiento de documentos con imagenes: al aceptar texto e imagen, puede usarse para extraer informacion de capturas, formularios o diagramas en pipelines locales.
- Generacion de texto de alta velocidad en produccion: la decodificacion especulativa con DSpark y el runtime Marlin empaquetado permiten servir respuestas con baja latencia en una sola GPU Ampere.
- Analisis de contexto muy largo: la capacidad demostrada de 227.328 tokens en una RTX 3090 lo hace apto para tareas de resumen o consulta sobre documentos extensos.
- Evaluacion y benchmarking de cuantizacion: el checkpoint incluye scripts de despliegue, runtime.json y reportes que permiten reproducir y comparar configuraciones de cuantizacion selectiva.
- Despliegue en entornos con restricciones de VRAM: la cuantizacion selectiva reduce el tamano del repo a 19,9 GB manteniendo los tensores no criticos en precision original, util para equipos con una sola GPU de 24 GB.
- Investigacion sobre decodificacion especulativa: el drafter DSpark incluido y las notas sobre diferencias entre decodificacion especulativa y no especulativa sirven para estudiar el impacto en la calidad de salida.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| Decodificacion (tokens/s) | 129,03 | RTX 3090 unica, 330 W, cache KV FP8, runtime Marlin empaquetado, CPU 12700 |
| Capacidad de contexto | 227.328 tokens | RTX 3090 unica con cache ampliada (prueba separada) |
| Prueba de humo texto | "Paris" | Loader de referencia offline con cache HF vacia |
| Prueba de humo imagen | "Red" | Loader de referencia offline con cache HF vacia |

El autor referencia una comparativa completa en `benchmarks/COMPARISON.md` que cubre el Mini original, GPTQ-Pro empaquetado y legacy, y NVFP4 GGUF con DSpark activado y desactivado, incluyendo una ejecucion a 300 W con Q8 frente a FP8, prefill de 8K y 32K, VRAM pico, respuestas cortas y puntuaciones de HumanEval. Los valores concretos de esa comparativa no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 19,9 GB en safetensors; con cache KV en FP8 y overhead de runtime cabe en una RTX 3090 de 24 GB segun el benchmark reportado.
- GPU recomendadas: NVIDIA RTX 3090 (Ampere) es la plataforma validada; el runtime Marlin empaquetado esta orientado a Ampere.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB; no se documenta compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: script de despliegue `benchmarks/rtx3090-fp8-2026-11-22/deploy-gptqpro-fp8.sh`, runtime vLLM portado para Ampere (fork de Hiutaky), y loader de referencia offline incluido.
- Latencia y throughput: 129,03 tokens/s de decodificacion en RTX 3090 a 330 W con cache KV FP8 y Marlin empaquetado; no se reporta latencia de prefill en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GPTQ-PRO-Selective-INT4 | no disponible | no disponible (prueba de 227.328 tokens) | 129,03 tokens/s en RTX 3090 | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | incluido en COMPARISON.md del autor | no disponible | Hugging Face |
| GPTQ-Pro empaquetado / legacy | no disponible | no disponible | incluido en COMPARISON.md del autor | no disponible | repo del autor |
| NVFP4 GGUF con DSpark | no disponible | no disponible | incluido en COMPARISON.md del autor | no disponible | no disponible |

Los datos concretos de la comparativa estan en `benchmarks/COMPARISON.md`, no incluido en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion selectiva INT4 en 48 proyecciones de atencion puede introducir degradacion de calidad frente al modelo base; no se reportan metricas de calidad en la informacion disponible.
- La decodificacion especulativa y la no especulativa produjeron secuencias greedy distintas en las pruebas del autor, lo que implica variabilidad en las salidas segun la configuracion.
- El benchmark de 129,03 tokens/s corresponde a una configuracion concreta (RTX 3090, 330 W, FP8 KV, Marlin empaquetado, CPU 12700); otros entornos pueden rendir distinto.
- La prueba de 227.328 tokens es una prueba de capacidad separada y no implica que el contexto nominal del modelo sea ese valor.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter DSpark pueden tener condiciones adicionales no documentadas en la informacion disponible.
- El checkpoint requiere Linux, CUDA y un runtime especifico (vLLM portado para Ampere y Marlin empaquetado); no se documenta soporte para llama.cpp, Ollama ni TGI.
- El numero de descargas es 0 y el modelo tiene 2 likes, lo que indica un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/groxaxo/Inkling-2-Mini-GPTQ-Pro-Selective-INT4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto GPTQ-Pro: https://github.com/groxaxo/GPTQ-Pro
- Port de vLLM para Ampere: https://github.com/Hiutaky/vllm/tree/6e9d1cce3eadb9844d491de9b65dba24b9fec566
- Script de despliegue: benchmarks/rtx3090-fp8-2026-11-22/deploy-gptqpro-fp8.sh (en el repo)
- Runtime exacto: benchmarks/rtx3090-fp8-2026-11-22/runtime.json (en el repo)
- Reporte de benchmark: benchmarks/rtx3090-fp8-2026-11-22/REPORT.md (en el repo)
- Comparativa: benchmarks/COMPARISON.md (en el repo)
- Validacion de cuantizacion: verification.json (en el repo)
- Procedencia standalone: standalone-verification.json (en el repo)
- Instrucciones de runtime: RUNTIME.md (en el repo)
