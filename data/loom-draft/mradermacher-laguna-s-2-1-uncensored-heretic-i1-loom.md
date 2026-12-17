# loom-draft/mradermacher-Laguna-S-2.1-Uncensored-Heretic-i1-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un paquete de despliegue en formato Loom (`.loom` programs y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Laguna-S-2.1-Uncensored-Heretic.i1-IQ2_S.gguf` de `mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF`. El objetivo es ejecutar ese GGUF cuantizado en IQ2_S sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, con soporte para el acelerador integrado AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El paquete lo publica el usuario `loom-draft` bajo licencia MIT y se distribuye con la etiqueta de "draft runtime": los programas se generaron con el commit `c78994a957` de `loom-port`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e`, y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlos sin recompilar `loom-serve`. El repositorio ocupa 0.0 GB y no incluye los pesos del modelo: `loom-fetch` los descarga del repositorio base en tiempo de ejecución.

La relevancia es acotada y experimental: sirve para probar la pila Loom sobre hardware AMD Strix Halo con un modelo cuantizado a 2 bits, pero no aporta información sobre el modelo subyacente (arquitectura, parámetros, dataset) ni sobre su rendimiento, ya que las mediciones del propio paquete están marcadas como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | IQ2_S (checkpoint GGUF de origen); el paquete no incluye pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` y `model.json` |

Otros datos del paquete: salida maxima de 4.096 tokens (preset `max_tokens`), concurrencia de 1 peticion simultanea, API compatible con OpenAI en `/v1/chat/completions`, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`, `loom-skills` y `hrx-loom` desconocidos.

## Arquitectura y entrenamiento

No disponible. El repositorio no describe la arquitectura del modelo subyacente (`llmfan46/Laguna-S-2.1-Uncensored-Heretic`), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF, DPO u otro ajuste. El sufijo "Uncensored-Heretic" del nombre sugiere un fine-tune sin censura, pero no hay documentacion en la informacion proporcionada que lo confirme ni que detalle el proceso.

Lo que si se documenta es la capa de despliegue: `loom-port` traduce el GGUF a programas `.loom` y un `weights.loom`, con un `tokenizer.json` y un `llm_config.json` como entradas de configuracion. El runtime `loom-serve` expone una API estilo OpenAI y permite opciones como `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). La tarjeta indica que la decodificacion especulativa, el razonamiento con esfuerzo configurable, la entrada de imagen y la entrada/salida de audio no son aplicables a este paquete.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta.
- Razonamiento / modo thinking: estado "not determined"; esfuerzo de razonamiento no aplicable.
- Sampling (temperatura, top_k, semilla): estado "not determined".
- Vision, audio y decodificacion especulativa: no aplicables.
- Capacidades multilingues: no disponible.

## Casos de uso

- Pruebas de la pila Loom en hardware AMD Strix Halo: el paquete permite validar `loom-serve` y el backend `hrx-loom` sobre gfx1151 con un GGUF IQ2_S, util para equipos que evaluan el runtime antes de adoptarlo.
- Sustitucion de llama.cpp en entornos ROCm: al exponer una API compatible con OpenAI, se puede apuntar un cliente existente a `http://127.0.0.1:8080/v1/chat/completions` y comparar salidas frente a la referencia de llama.cpp (aunque las puertas de correctitud aun no se han re-medido).
- Despliegue local en un Ryzen AI Max+ 395: la cuantizacion IQ2_S reduce la huella de memoria lo suficiente para ejecutar el modelo en un equipo con GPU integrada, aunque el rendimiento no esta medido.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/mradermacher-Laguna-S-2.1-Uncensored-Heretic-i1-loom` esta pensado para gestores de modelos locales, si bien la tarjeta advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Experimentacion con modelos sin censura: el checkpoint de origen es un fine-tune "Uncensored-Heretic", adecuado para investigacion sobre comportamiento de modelos sin filtros, siempre que se cumpla la licencia MIT.
- Banco de pruebas de cuantizacion a 2 bits: util para estudiar la degradacion de calidad de IQ2_S frente a cuantizaciones mayores en tareas de chat corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La seccion "Performance vs llama.cpp" de la tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es IQ2_S, lo que sugiere una huella baja, pero no se publica el numero de parametros ni el tamano en disco.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la etiqueta `strix-halo` y la seccion de rendimiento.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta construido contra ROCm/hrx-system y usa `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar, y Lemonade (no operativo con la version publicada de `hrx-loom 0.3.0`).
- Latencia y throughput: no disponible; no se han re-medido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni especificaciones del modelo base que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con un commit concreto de `loom-port` y no funcionan con `hrx-loom 0.3.0` ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: todas las puertas de la tarjeta estan sin re-medir, por lo que no hay garantia de que las salidas coincidan con la referencia de llama.cpp.
- Rendimiento desconocido: no hay mediciones de latencia ni throughput en Strix Halo.
- Tool calling, razonamiento y sampling sin determinar: la tarjeta marca estos apartados como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con multiples usuarios.
- Contexto de 40.960 tokens y salida maxima de 4.096 tokens, ambos fijados por el preset.
- El checkpoint de origen es un fine-tune "Uncensored-Heretic": puede producir contenido sin filtros; la licencia MIT no exime de responsabilidad sobre el uso.
- El repositorio no incluye pesos (0.0 GB): sin conexion a Hugging Face, `loom-fetch` no puede completar la descarga.
- Sesgos conocidos, idiomas soportados y riesgo de alucinacion: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Laguna-S-2.1-Uncensored-Heretic-i1-loom
- Checkpoint base (GGUF): https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF
- Modelo de origen citado en la peticion de ejemplo: https://huggingface.co/llmfan46/Laguna-S-2.1-Uncensored-Heretic
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
