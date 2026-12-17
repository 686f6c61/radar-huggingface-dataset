# loom-draft/mradermacher-translategemma-4b-it-loom

## Resumen

`loom-draft/mradermacher-translategemma-4b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/translategemma-4b-it-GGUF`, en su variante cuantizada `Q4_K_M`. El modelo subyacente es `translategemma-4b-it`, un modelo de traduccion de 4.000 millones de parametros derivado de la familia Gemma y orientado a tareas de traduccion automatica con soporte de entrada de imagen en el modelo original. El paquete Loom lo publica el autor `loom-draft` con licencia MIT y fecha de creacion en diciembre de 2026.

El valor de este repositorio no esta en el modelo en si, sino en el formato de empaquetado: Loom genera programas especificos para la GPU AMD Strix Halo (gfx1151) a partir del GGUF sin modificar, mediante la herramienta `loom-port`. Se trata de un runtime en estado de borrador (draft runtime) que no puede servirse aun con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade, y requiere compilar `loom-serve` desde un commit concreto del repositorio `loom-port`.

Es relevante para desarrolladores que trabajan con aceleracion ROCm/HIP en hardware AMD integrado de gama alta (Ryzen AI Max+ 395), ya que propone una alternativa a llama.cpp para ejecutar modelos GGUF sobre esa plataforma. No obstante, el propio autor indica que las mediciones de rendimiento y las pruebas de correccion aun no se han vuelto a medir, por lo que el paquete debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma, segun el modelo base; detalles no disponibles) |
| Parametros totales | 4.000 millones (4B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer de la familia Gemma con 4.000 millones de parametros, segun se deduce del identificador `translategemma-4b-it`. El paquete Loom no reentrena ni modifica los pesos: toma el checkpoint GGUF `translategemma-4b-it.Q4_K_M.gguf` del repositorio `mradermacher/translategemma-4b-it-GGUF` (commit `d37868f`) y genera, mediante `loom-port` (commit `c78994a957`), un conjunto de programas `.loom` y un fichero `weights.loom` que constituyen el artefacto ejecutable.

La generacion se realizo con `loom-port` como unica herramienta, sin ningun LLM en el bucle, y contra la revision `4804a0259e` de `ROCm/hrx-system` con backports propios del runtime. El modelo original soporta entrada de imagen, pero el runtime Loom no la implementa en esta version. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y traduccion automatica (proposito principal del modelo base `translategemma-4b-it`).
- API compatible con OpenAI (`/v1/chat/completions`) servida por `loom-serve`.
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos.
- Salida maxima de 4.096 tokens configurable mediante el preset `max_tokens`.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable segun la tarjeta.
- Modo de razonamiento o thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable segun la tarjeta.
- Entrada de imagen: no soportada en Loom, aunque el modelo original si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado sin determinar.

## Casos de uso

- Traduccion de documentos tecnicos en local: el modelo base esta orientado a traduccion y la ventana de 40.960 tokens permite procesar articulos o informes completos en una sola peticion, sin partir el texto y perder coherencia terminologica.
- Traduccion de conversaciones multi-turno: la API compatible con OpenAI permite integrar el modelo en un chat existente y traducir mensajes sucesivos manteniendo el contexto de la conversacion.
- Prototipado de pipelines de traduccion sobre hardware AMD Strix Halo: el paquete esta pensado para equipos con Ryzen AI Max+ 395 y GPU gfx1151, y sirve para evaluar el runtime Loom frente a llama.cpp en esa plataforma concreta.
- Evaluacion de runtimes alternativos a llama.cpp: investigadores que comparan backends ROCm pueden usar este paquete como caso de prueba de un modelo GGUF Q4_K_M con contexto largo, siempre que midan ellos mismos rendimiento y correccion.
- Despliegue en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/HIP en un SoC AMD, permite servir un modelo de traduccion de 4B en equipos que no disponen de CUDA.
- Generacion de subtitulos o textos localizados en lote: con una sola peticion concurrente y hasta 4.096 tokens de salida, encaja en trabajos por lotes donde la latencia no es critica y se prioriza no enviar datos a la nube.
- Integracion en Lemonade: el autor documenta `lemonade pull loom-draft/mradermacher-translategemma-4b-it-loom`, aunque advierte que la version publicada de Lemonade todavia no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como pendientes de medicion. No hay datos de MMLU, HumanEval, GSM8K ni de velocidad de generacion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un modelo de 4B en cuantizacion Q4_K_M ocupa del orden de 2,5 a 3 GB de pesos, pero el autor no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un SoC con GPU integrada y memoria unificada. No se documenta soporte para GPUs NVIDIA ni para otras GPU AMD.
- Compatibilidad con GPU de consumo: el hardware objetivo es un SoC AMD de gama alta con memoria unificada; no se indica compatibilidad con RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: `loom-serve` desde `hrx-loom` 0.3.0 (con limitaciones, ver advertencias), o compilando `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Tambien se documenta `lemonade pull`, aunque Lemonade no puede servir estos programas todavia.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles. El autor no ha publicado mediciones para este paquete.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de mediciones del runtime, por lo que no es posible comparar numericamente. A nivel de ficha tecnica:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-translategemma-4b-it-loom` | 4B | 40.960 tokens | MIT | Loom (`.loom`, `weights.loom`) | Runtime draft, solo AMD Strix Halo, sin benchmarks |
| `mradermacher/translategemma-4b-it-GGUF` | 4B | no disponible en la informacion | no disponible en la informacion | GGUF | Checkpoint fuente sin modificar, ejecutable en llama.cpp |
| `translategemma-4b-it` (modelo original) | 4B | no disponible en la informacion | no disponible en la informacion | no disponible | Soporta entrada de imagen, no implementada en Loom |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` commit `c78994a957` contra `ROCm/hrx-system` `4804a0259e` y backports propios. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin mediciones: todas las puertas de correccion y las cifras de rendimiento frente a llama.cpp figuran como no remedidas. No hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de imagen: el modelo original acepta imagenes, pero Loom no implementa esa capacidad en este paquete.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos.
- Salida limitada a 4.096 tokens por defecto, lo que puede truncar traducciones de documentos muy largos aunque el contexto de entrada sea de 40.960 tokens.
- Muestreo sin determinar: el comportamiento de temperature, top_k, seed y penalizaciones no esta verificado.
- Hardware muy especifico: solo se documenta para AMD Strix Halo (gfx1151); no hay soporte declarado para CUDA ni para otras GPU AMD.
- Sesgos y alucinacion: no se dispone de informacion sobre sesgos del modelo base ni sobre tasas de alucinacion en traduccion.
- Idiomas soportados: no disponibles en la informacion proporcionada; conviene verificar la cobertura linguistica del modelo base antes de usarlo en produccion.
- Uso comercial: la licencia del paquete es MIT, pero la licencia del modelo base `translategemma-4b-it` no se detalla en la informacion disponible y debe comprobarse por separado.
- Repositorio vacio en cuanto a tamano: el campo de tamano del repo indica 0.0 GB y las descargas y likes son 0, lo que sugiere un paquete recien publicado y sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-translategemma-4b-it-loom
- Checkpoint GGUF fuente: https://huggingface.co/mradermacher/translategemma-4b-it-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Herramienta `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
