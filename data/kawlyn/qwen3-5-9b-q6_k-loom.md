# Kawlyn/qwen3.5-9b-q6_k-loom

## Resumen

Qwen3.5 9B (Q6_K) Loom Package es un paquete de inferencia de solo texto construido sobre el modelo Qwen3.5 9B y empaquetado para el runtime AMD Loom (`hrx-loom v0.3.0`), orientado especificamente a la Radeon RX 9070 XT (`gfx1201`, arquitectura RDNA4, 16 GB de VRAM). Lo publica el usuario Kawlyn en Hugging Face y no aporta pesos nuevos: reutiliza el GGUF cuantizado `Qwen3.5-9B-Q6_K.gguf` (7,46 GB) de `unsloth/Qwen3.5-9B-GGUF` en la revision `3885219b6810b007914f3a7950a8d1b469d598a5`.

El modelo base es un hibrido que combina Gated DeltaNet con atencion, lo que le permite trabajar con una ventana de contexto completa de 64K tokens (`ctx=65536, rows=4, prefill=1024`) dentro de los 16 GB de la tarjeta. El paquete esta pensado para servir de forma local con `loom-serve` o con Lemonade Server, y su interes principal es que documenta y publica cifras de rendimiento frente a `llama.cpp` con ROCm (`b12973`) en la misma GPU.

Es relevante ahora porque cubre un hueco practico: despliegue de un modelo de 9B en cuantizacion Q6_K con contexto largo sobre GPUs AMD de consumo, con tiempos de carga y tasas de decodificacion medidos. El paquete esta bajo licencia Apache 2.0 y registra 0 descargas y 0 likes en el momento de la consulta, por lo que es un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (segun etiquetas y model card) |
| Parametros totales | 9B (según la denominacion del modelo base Qwen3.5 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens (preset `chat-16gb`, `rows=4`, `prefill=1024`) |
| Tipos de cuantizacion | Q6_K (GGUF); el paquete distribuye el preset `chat-16gb` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q6_K.gguf`, 7,46 GB), empaquetado con manifiesto `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: es un artefacto de despliegue para el runtime `hrx-loom v0.3.0` que apunta al GGUF de `unsloth/Qwen3.5-9B-GGUF` en la revision fijada `3885219b6810b007914f3a7950a8d1b469d598a5`, con SHA-256 `91898433cf5ce0a8f45516a4cc3e9343b6e01d052d01f684309098c66a326c59`. El modelo base corresponde a la familia Qwen3.5 en la variante de 9B y, segun las etiquetas del repositorio, emplea una arquitectura hibrida con Gated DeltaNet, un mecanismo recurrente de delta rule con compuerta que combina con capas de atencion.

No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni de innovaciones de entrenamiento. Tampoco se detalla la configuracion de capas del hibrido. La innovacion destacable del paquete es de sistema, no de modelo: el preset `chat-16gb` fija 64K de contexto con `rows=4` y prefill de 1024 en 16 GB de VRAM, y el binario `loom-serve` se lanza con un limite de `--memory_bytes=15000000000`, slabs de estado de 4 MiB y de pesos de 64 MiB, `--workers=8` y `completion_spin_ns=4294967295` sobre `amdgpu://`.

## Capacidades

- Generacion de texto de solo texto (el paquete se declara explicitamente text-only, sin vision ni audio).
- Conversacion multi-turno con ventana de 64K tokens, adecuada para hilos largos y documentos extensos.
- Generacion de codigo y prefill masivo, con tasas de preprocesado documentadas en los casos `code`, `1k_pp` y `8k_pp`.
- Razonamiento y generacion de texto extenso, con casos de prueba denominados `essay` y `2k_dec` en el informe de rendimiento.
- Prestaciones multilingues: no disponibles; el repositorio no lista idiomas.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Ejecucion local en GPU AMD RDNA4 mediante `loom-serve` o Lemonade Server.

## Casos de uso

- Asistente de chat local en estacion de trabajo: levantar `loom-serve --preset=chat-16gb` sobre una RX 9070 XT para atender conversaciones multi-turno de hasta 64K tokens, con un TTFT medido de 33,8 ms en el caso `short` y 73,6 tok/s de decodificacion.
- Programacion asistida en IDE: el modelo base es de la familia Qwen3.5 y el caso `code` del informe alcanza 73,7 tok/s de decodificacion y 1513,6 tok/s de preprocesado, suficiente para autocompletado y refactorizacion de funciones.
- Analisis de documentos largos: con 64K de contexto se puede cargar un informe extenso y hacer preguntas sobre el; para volcados de 8K el informe mide 1238,2 ms de TTFT y 70,5 tok/s de decodificacion.
- Servicio HTTP local para otras aplicaciones: `loom-serve` escucha en `127.0.0.1:8080` con 8 workers, de modo que una app interna puede consumir un endpoint compatible sin salida a internet.
- Reproduccion de cargas y benchmark de GPU AMD: el paquete incluye cifras frente a `llama.cpp` ROCm `b12973` en la misma tarjeta y scripts en el repositorio `kawlyn/rx9070xt-loom-models`, util para equipos que evaluan stacks de inferencia AMD.
- Sumarizacion y redaccion de texto largo: el caso `essay` registra 74,2 tok/s de decodificacion, adecuado para tareas de reescritura y resumen con contexto amplio.
- Prototipado offline en entornos con restricciones de datos: al ser un GGUF de 7,46 GB bajo Apache 2.0, se puede desplegar sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

El unico informe de rendimiento disponible es la comparativa de Loom frente a `llama.cpp` ROCm `b12973` en una RX 9070 XT con el preset `chat-16gb` (`ctx=65536, rows=4, prefill=1024`). Tiempo de carga: 2,54 s frente a 5,02 s (2,0 veces mas rapido).

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 33,8 | 185,4 | 73,6 | 52,4 | 710,8 | 129,4 |
| `essay` | 34,3 | 148,7 | 74,2 | 66,6 | 904,4 | 208,4 |
| `code` | 24,4 | 130,8 | 73,7 | 68,1 | 1513,6 | 282,9 |
| `1k_pp` | 174,0 | 539,7 | 73,2 | 67,3 | 5884,5 | 1897,3 |
| `2k_dec` | 341,2 | 956,0 | 72,7 | 67,2 | 5966,7 | 2129,8 |
| `8k_pp` | 1406,4 | 3067,3 | 70,6 | 65,4 | 5705,3 | 2616,0 |
| `8k_dec` | 1238,2 | 3170,0 | 70,5 | 65,6 | 6491,5 | 2535,6 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset esta disenado para 16 GB; `loom-serve` se lanza con `--memory_bytes=15000000000` (15 GB), `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`. Los pesos Q6_K ocupan 7,46 GB, y el resto se destina a estado y cache para 64K de contexto con `rows=4`.
- GPU objetivo: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB). El repositorio esta etiquetado con `rx-9070-xt`, `gfx1201` y `rdna4`.
- GPUs NVIDIA (A100, H100, RTX 4090): no hay datos ni configuracion documentada para ellas; el paquete fija el backend `amdgpu://`.
- Cabe en GPU de consumo: si, en la RX 9070 XT de 16 GB, que es el objetivo declarado. Otras consumer GPUs con 16 GB o mas no estan validadas en la informacion disponible.
- Despliegue: `lemonade pull Kawlyn/qwen3.5-9b-q6_k-loom` y, en modo autonomo, `hf download unsloth/Qwen3.5-9B-GGUF` seguido de `loom-serve --model=./model.json --preset=chat-16gb --device='amdgpu://?completion_spin_ns=4294967295' --listen=127.0.0.1:8080 --workers=8`. El propio informe compara contra `llama.cpp` ROCm `b12973`, por lo que esa es la alternativa de despliegue conocida; vLLM, Ollama y TGI no aparecen.
- Latencia y throughput medidos: TTFT de 24,4 a 34,3 ms en prompts cortos y de 1238,2 a 1406,4 ms en los casos de 8K; decodificacion entre 70,5 y 74,2 tok/s en todos los casos; preprocesado de 710,8 a 6491,5 tok/s segun el caso.

## Comparativa con modelos similares

La informacion disponible solo permite comparar el stack de ejecucion, no otros modelos. La comparativa de referencia en la model card es Loom frente a `llama.cpp` ROCm `b12973` sirviendo el mismo GGUF Q6_K en la misma RX 9070 XT:

| Aspecto | Loom (`hrx-loom v0.3.0`) | llama.cpp ROCm `b12973` |
|---|---|---|
| Carga del modelo | 2,54 s | 5,02 s |
| TTFT (`short`) | 33,8 ms | 185,4 ms |
| Decodificacion (`short`) | 73,6 tok/s | 52,4 tok/s |
| Decodificacion (`essay`) | 74,2 tok/s | 66,6 tok/s |
| Decodificacion (`code`) | 73,7 tok/s | 68,1 tok/s |
| Preprocesado (`code`) | 1513,6 tok/s | 282,9 tok/s |
| Preprocesado (`8k_dec`) | 6491,5 tok/s | 2535,6 tok/s |
| Contexto configurado | 65536 (`rows=4`) | no disponible en la informacion |
| Licencia | Apache 2.0 | no disponible en la informacion |

Comparativa con otros modelos de 9B (por ejemplo, alternativas de la familia Qwen o de otros fabricantes en cuantizacion GGUF): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo base ni evaluaciones de seguridad en la model card.
- Riesgo de alucinacion: no se documenta ningun dato de evaluacion de fidelidad o de tasas de alucinacion; al ser un modelo de 9B en cuantizacion Q6_K de 4 bits-ish, el comportamiento en tareas de hechos precisa verificacion propia.
- Idioma: no se listan idiomas soportados; el paquete no confirma soporte de castellano ni de otros idiomas.
- Licencia: Apache 2.0 en el paquete y el GGUF, pero conviene revisar los terminos del modelo base Qwen3.5 y el aviso de la organizacion Unsloth para uso comercial.
- Hardware: la configuracion esta fijada a `amdgpu://` y a una RX 9070 XT con 16 GB; el preset `chat-16gb` con 64K de contexto y `rows=4` puede no caber en GPUs con menos VRAM, y no hay instrucciones para NVIDIA ni para CPU.
- Dependencia de proveedor: el paquete solo funciona con `hrx-loom v0.3.0`; no se documenta compatibilidad con otras versiones del runtime.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo dia (24 de diciembre de 2026); las cifras de rendimiento provienen unicamente del autor y no hay replicacion independiente.
- Alcance: es un paquete de solo texto; no ofrece vision, audio ni capacidades multimodales. Tampoco se documenta tool calling ni modo de razonamiento.
- Reproducibilidad: los resultados dependen de la revision fijada del GGUF (`3885219b6810b007914f3a7950a8d1b469d598a5`) y de su SHA-256; cambiar de revision invalida las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-q6_k-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Revision del GGUF: `3885219b6810b007914f3a7950a8d1b469d598a5`
- Repositorio con scripts e informes: https://github.com/kawlyn/rx9070xt-loom-models
- Paper, blog o demo: no disponible en la informacion proporcionada.
