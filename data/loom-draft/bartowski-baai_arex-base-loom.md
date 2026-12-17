# loom-draft/bartowski-BAAI_AREX-Base-loom

## Resumen

`loom-draft/bartowski-BAAI_AREX-Base-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bartowski/BAAI_AREX-Base-GGUF`, en su cuantizacion IQ2_S. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: es un artefacto de portabilidad que traduce el grafo de inferencia de un GGUF existente a programas Loom ejecutables sobre GPUs AMD mediante el stack ROCm/hrx-system.

El modelo subyacente es BAAI AREX-Base, un modelo multimodal de la familia AREX de BAAI, distribuido aqui en cuantizacion IQ2_S (aproximadamente 2 bits por peso) y empaquetado con `loom-port`, la herramienta de generacion de paquetes Loom. El interes practico del paquete es que permite ejecutar el checkpoint sin modificar sobre hardware AMD (el autor lo orienta a Strix Halo, gfx1151) con una API compatible con OpenAI.

El repositorio tiene un tamano de 0,0 GB, 0 descargas y 0 likes, y la propia model card lo marca como "draft runtime": los programas se generaron contra una revision concreta de ROCm/hrx-system que todavia no esta incluida en la release publicada de hrx-loom 0.3.0 ni en Lemonade. Es, por tanto, un artefacto experimental de validacion, no un paquete listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base BAAI AREX-Base; el paquete Loom solo aporta los programas de inferencia generados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | IQ2_S (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`weights.loom`, `program/*.loom`, `model.json`); derivado de GGUF (`BAAI_AREX-Base-IQ2_S.gguf`) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo BAAI AREX-Base, el numero de parametros, el volumen de tokens de entrenamiento ni el proceso de alineacion (RLHF, DPO u otros). El paquete Loom no modifica el checkpoint: segun la propia tarjeta, se genero con `loom-port` (commit `c78994a957`) a partir del GGUF `BAAI_AREX-Base-IQ2_S.gguf` del repositorio `bartowski/BAAI_AREX-Base-GGUF` (revision `c43211f`), sin ningun LLM en el bucle de generacion.

La innovacion tecnica del paquete es de despliegue, no de modelado: `loom-port` compila el grafo de inferencia a programas Loom que se ejecutan sobre ROCm/hrx-system en GPUs AMD. La tarjeta documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) pensadas para comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, pero ninguna tiene medicion registrada todavia en Strix Halo: todas figuran como "not yet re-measured".

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y limite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque la model card indica que el modelo original si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Validacion de la cadena de compilacion Loom: el paquete sirve para comprobar que `loom-port` genera programas ejecutables a partir de un GGUF IQ2_S y que `loom-serve` los sirve por HTTP. Es su proposito declarado como "draft runtime".
- Pruebas de inferencia en GPUs AMD Strix Halo (gfx1151): permite medir latencia y throughput de un modelo cuantizado a ~2 bits sobre el iGPU Ryzen AI Max+ 395 antes de que exista una release estable de hrx-loom.
- Comparacion frente a llama.cpp: las puertas `golden`, `compare` y `kl` estan disenadas para verificar que la salida greedy y las probabilidades del siguiente token coinciden con la referencia de llama.cpp sobre el mismo GGUF, lo que lo hace util como banco de pruebas de fidelidad numerica.
- Integracion con Lemonade: la tarjeta documenta `lemonade pull loom-draft/bartowski-BAAI_AREX-Base-loom` como via de despliegue, aunque advierte que las versiones publicadas de Lemonade y hrx-loom 0.3.0 todavia no pueden servir estos programas.
- Experimentacion con modelos cuantizados a muy baja precision: IQ2_S reduce el peso en memoria a ~2 bits por parametro, lo que permite probar modelos grandes en equipos con VRAM limitada, aceptando la perdida de calidad asociada.
- Pruebas de contrato de API: el endpoint `/v1/chat/completions` permite validar clientes y pipelines que esperan una API estilo OpenAI antes de migrar a un backend estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del numero de parametros del modelo base, que no se indica en la informacion proporcionada. La cuantizacion IQ2_S implica aproximadamente 2 bits por peso, pero sin el recuento de parametros no puede calcularse una cifra fiable.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el backend ROCm/hrx-system.
- Compatibilidad con GPU consumer: el paquete esta orientado a AMD; no hay datos sobre NVIDIA ni sobre modelos concretos de RTX.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/bartowski-BAAI_AREX-Base-loom`). La tarjeta advierte de que las releases publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecucion documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de parametros del modelo base, por lo que no es posible establecer una comparacion cuantitativa con alternativas. Como referencia estructural, el paquete es directamente comparable con el propio GGUF de origen (`bartowski/BAAI_AREX-Base-GGUF`), del que solo se diferencia en el formato de despliegue (Loom frente a GGUF/llama.cpp).

## Limitaciones y advertencias

- Estado "draft runtime": los programas se generaron contra una revision de ROCm/hrx-system no incluida en las releases publicadas; hrx-loom 0.3.0 y Lemonade no pueden servirlos sin compilar desde el commit indicado.
- Cero evidencia de correccion: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) tiene medicion registrada en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Sin soporte de imagen: la model card indica que el modelo original tiene capacidad de vision, pero Loom no la soporta en este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta su uso como servidor multiusuario.
- Cuantizacion IQ2_S: la precision efectiva de ~2 bits por peso suele degradar la calidad respecto a cuantizaciones de 4 u 8 bits; no hay datos de evaluacion que cuantifiquen esa perdida en este checkpoint.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado evaluaciones.
- Licencia MIT, permisiva para uso comercial, pero el paquete no incluye informacion sobre los terminos del modelo base mas alla de la etiqueta de licencia del repositorio.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-17), sin pipeline declarado ni idiomas declarados.
- Tamano del repositorio de 0,0 GB, lo que sugiere que el contenido puede no estar completamente subido o que la metrica no refleja los ficheros reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-BAAI_AREX-Base-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/BAAI_AREX-Base-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port utilizado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Stack ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
