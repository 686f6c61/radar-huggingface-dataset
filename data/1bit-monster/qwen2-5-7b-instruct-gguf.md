# 1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF

## Resumen

Qwen2.5-7B-Instruct-GGUF es un espejo (re-host) de los ficheros GGUF oficiales de Qwen para el modelo Qwen2.5-7B-Instruct, publicado por el usuario 1bit-MONSTER. No se trata de una cuantizacion propia: el autor declara explicitamente que redistribuye los bytes de Qwen sin modificarlos, en la revision `bb5d59e06d9551d752d08b292a50eb208b07ab1f`. El interes del repositorio no esta en el modelo en si, sino en las mediciones de rendimiento que acompanan a los ficheros sobre hardware AMD Strix Halo.

El modelo subyacente es un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones), ajustado con instrucciones por Qwen (Alibaba). Es un modelo conversacional de proposito general, con licencia Apache 2.0, pensado para generacion de texto, razonamiento y codigo. El repositorio ocupa 4,7 GB e incluye la cuantizacion Q4_K_M distribuida en dos shards.

La relevancia de este repositorio es doble: por un lado, ofrece una ruta de despliegue verificada en llama.cpp sobre GPU integrada Radeon 8060S (Ryzen AI Max+ 395); por otro, el propio autor advierte de que la calidad de Q4_K_M queda por debajo de su umbral interno (88,5 % de coincidencia top-1 frente a BF16, con KLD medio de 0,0658), y recomienda usar Q8_0 o superior cuando la calidad sea prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), segun el modelo base Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde al modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Q4_K_M (2 shards) en este repositorio; el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (dos ficheros: `qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base Qwen2.5-7B-Instruct: un transformer decoder-only denso de 7,6 mil millones de parametros, ajustado con instrucciones. Este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original; esos datos deben consultarse en la model card oficial de Qwen.

La unica innovacion tecnica documentada aqui es de infraestructura, no de modelado: el autor publica mediciones reproducibles con `llama-bench -p 512 -n 128 -r 3` sobre el motor 1bit (ruta llama.cpp, build `5776842df`, con `--device HRX0 -ngl 99`), ademas de una evaluacion de degradacion por cuantizacion (16 x 512 de wikitext-2, en CPU, con fecha 2026-11-29) que compara la salida top-1 y la divergencia KL frente al BF16 del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, en linea con el ajuste de instrucciones de Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones en formato chat (etiquetas de plantilla propias del modelo base).
- Generacion de codigo y tareas de matematicas, segun las capacidades declaradas del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Ejecucion en llama.cpp mediante el motor 1bit, con soporte de GPU via backend HRX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o modo thinking: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso

- Despliegue en hardware de consumo con GPU integrada: el repositorio esta medido sobre AMD Ryzen AI Max+ 395 (Radeon 8060S) y permite servir un modelo de 7,6 B en Q4_K_M con 47 tok/s de generacion, adecuado para asistentes locales.
- Prototipado rapido de chatbots: al ser un GGUF de dos shards compatible con llama.cpp, se puede levantar un endpoint conversacional en minutos apuntando al primer shard.
- Evaluacion comparativa de cuantizaciones: los datos de KLD y coincidencia top-1 publicados permiten decidir entre Q4_K_M y Q8_0 segun el presupuesto de memoria y la tolerancia a degradacion.
- Pruebas de integracion en pipelines de CI: el formato GGUF y la licencia Apache 2.0 facilitan incluir el modelo en tests automatizados de generacion sin coste de licencia.
- Fine-tuning o destilado posteriores: al ser un espejo fiel del modelo base, sirve como referencia de comportamiento para comparar variantes entrenadas.
- Analisis de rendimiento en hardware AMD: las cifras de pp512 (2.079 tok/s) y tg128 (47 tok/s) sirven de linea base para comparar configuraciones de llama.cpp y backends.
- Uso educativo: la model card documenta el metodo de medicion (comando, build, revision), lo que lo convierte en un ejemplo practico de evaluacion de cuantizaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 88,5 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0658 | misma evaluacion |
| pp512 (prefill) | 2.079 ± 7 tok/s | Strix Halo, HRX, llama.cpp build `5776842df`, `-ngl 99` |
| tg128 (generacion) | 47 ± 0,3 tok/s | mismas condiciones, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 1.306 tok/s | 2026-09 |
| tg128 (backend Vulkan, retirado) | 40,3 tok/s | 2026-09 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,7 GB en Q4_K_M; en la practica requiere ese orden de memoria (unos 4-5 GB) para cargar los dos shards.
- GPU validadas: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (medicion oficial del autor). No se documentan pruebas en NVIDIA.
- GPU de consumo: cabe en GPUs consumer con 8 GB o mas de VRAM; en configuraciones con menos memoria puede recurrirse a offload parcial de capas.
- Despliegue: llama.cpp (ruta usada por el motor 1bit, comando `1bit serve -m <shard-1> --device hrx`); al ser GGUF estandar, es compatible con el ecosistema llama.cpp en general.
- Throughput medido: 2.079 tok/s de prefill y 47 tok/s de generacion en Strix Halo; el autor no publica latencias en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (BF16) | 7,6 B | no disponible | safetensors | Apache 2.0 | Referencia de calidad; el espejo Q4_K_M se desvia un 11,5 % en top-1 |
| Qwen2.5-7B-Instruct-GGUF (Qwen oficial) | 7,6 B | no disponible | GGUF | Apache 2.0 | Origen de los bytes redistribuidos en este repositorio |
| Este repositorio (1bit-MONSTER) | 7,6 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Mismo contenido que el oficial, con mediciones en Strix Halo |

No se dispone de datos de benchmarks comparativos con otros modelos de 7 B en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: Q4_K_M alcanza 88,5 % de coincidencia top-1 frente a BF16, por debajo del 95 % que el autor exige a una cuantizacion anunciada; recomienda Q8_0 o superior para uso sensible a calidad.
- Es un espejo, no una cuantizacion propia: cualquier problema de los ficheros originales de Qwen se hereda sin cambios.
- Riesgo de alucinacion inherente a un modelo de 7,6 B ajustado con instrucciones; no se documentan mitigaciones especificas.
- Sesgos: no disponibles en la informacion proporcionada; deben evaluarse en la model card del modelo base.
- Idiomas soportados no documentados en este repositorio.
- Longitud de contexto no indicada; conviene verificarla en la ficha oficial de Qwen2.5-7B-Instruct antes de disenar aplicaciones con prompts largos.
- Rendimiento medido en una unica ventana sobre una maquina compartida, por lo que las cifras pueden variar segun carga y configuracion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda conservar la atribucion a Qwen y revisar los terminos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
