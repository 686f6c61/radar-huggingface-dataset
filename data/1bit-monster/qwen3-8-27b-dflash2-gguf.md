# 1bit-MONSTER/Qwen3.8-27B-DFlash2-GGUF

## Resumen

Qwen3.8-27B-DFlash2-GGUF es un conjunto de conversiones a GGUF del modelo borrador (draft model) DFlash 2 para el modelo objetivo Qwen/Qwen3.8-27B, publicado por el usuario 1bit-MONSTER. No es un modelo de lenguaje independiente: genera bloques de tokens que un Qwen3.8-27B verifica en un servidor de decodificacion especulativa, por lo que solo tiene sentido ejecutarlo junto a un GGUF del modelo objetivo. Los pesos proceden del borrador original de z-lab (espejo de incoai/Qwen3.8-27B-DFlash2) y no han sido reentrenados, solo convertidos y cuantizados.

El repositorio ofrece dos cuantizaciones: Q8_0 (2,06 GB), la recomendada por el README del borrador frente a BF16, y Q4_K (1,21 GB) como alternativa mas pequena. Ambas conservan los metadatos del borrador, con un tamano de bloque de 8 tokens (siete tokens redactados por cada paso de verificacion) y un selector top-k de 16. El interes practico reside en acelerar la decodificacion de Qwen3.8-27B mediante especulacion: segun la model card, la ruta DFlash2 mide 45,7 tokens por segundo sobre codigo con un objetivo Qwen3.8-27B-Q4_0-H32.

El modelo se publica bajo licencia Apache-2.0, igual que el borrador original y que Qwen3.8-27B. Es relevante para desarrolladores que ya sirven Qwen3.8-27B en local o en produccion y buscan mejorar el throughput en tareas de codigo y salida estructurada sin cambiar de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft model) para decodificacion especulativa DFlash 2; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.924.404.480 (pesos completos segun metadatos del Hub); tamano de repo 3,3 GB |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (depende del modelo objetivo Qwen3.8-27B) |
| Tipos de cuantizacion | Q8_0 (2,06 GB) y Q4_K (1,21 GB) |
| Idiomas soportados | No disponibles (no indicados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: q8_0 y q4k) |

Metadatos adicionales del borrador incluidos en ambos GGUF: `dflash.block_size = 8` (siete tokens redactados por paso de verificacion) y `dflash.selector_top_k = 16`.

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de DFlash 2 mas alla de su funcion como borrador de bloques de tokens para decodificacion especulativa. El mecanismo es el estandar de especulacion con verificacion: el borrador propone bloques de hasta ocho tokens (siete redactados y uno de ancla) que el modelo objetivo Qwen3.8-27B acepta o rechaza token a token; solo se conservan los tokens aceptados por el objetivo, por lo que la salida final es la del propio Qwen3.8-27B. El selector top-k de 16 controla el muestreo de candidatos del borrador.

No hubo entrenamiento ni ajuste por parte del publicador: los pesos son los de z-lab/Qwen3.8-27B-DFlash2 (revision `50307d4c4cde`), convertidos con `convert_hf_to_gguf.py` a BF16 y cuantizados con `llama-quantize` usando el fork 1bit-MONSTER/llama.cpp (rama `1bit/hrx-vulkan-patched`), que incluye el port upstream de soporte DFlash2 (ggml-org/llama.cpp#27816) mas cambios de runtime HRX. El sha256 del safetensors de origen es `67fc76d68dc5a9415511a4f394ef744d67510cd20e93b37cc2cc7d28e4bab65c` (3.848.817.896 bytes); el GGUF intermedio BF16 fue borrado tras la conversion y su hash no quedo registrado.

## Capacidades

- Redaccion de bloques de tokens para decodificacion especulativa junto a un objetivo Qwen3.8-27B.
- No es un modelo de proposito general: no genera respuestas por si solo ni sustituye al modelo objetivo.
- Pensado para acelerar tareas donde la especulacion rinde mas: codigo y salida estructurada, segun la model card.
- Compatibilidad con el motor 1bit (`1bit serve --dflash`) y con llama.cpp mediante el fork 1bit-MONSTER con `--spec-type draft-dflash`.
- Exclusivo con la cabeza MTP del modelo objetivo: `--mtp` y `--dflash` no pueden usarse a la vez.
- Capacidades multilingues, tool calling o agentes: no disponibles como capacidades propias; heredadas del modelo objetivo.

## Casos de uso

- Aceleracion de servidores de codigo con Qwen3.8-27B: en despliegues que ya sirven el objetivo en GGUF, anadir el borrador Q8_0 permite decodificar mas tokens por segundo en generacion de codigo, donde la model card reporta 45,7 tok/s en la ruta DFlash2 con un objetivo Q4_0-H32; los bloques mas largos del borrador amortizan mejor la verificacion en salidas estructuradas.
- Generacion de JSON y salida estructurada: las respuestas con formato predecible favorecen la aceptacion de bloques redactados, por lo que el borrador reduce la latencia en pipelines que emiten esquemas fijos.
- Inferencia local en GPU de consumo o APU: con 2,06 GB en Q8_0 o 1,21 GB en Q4_K, el borrador cabe junto a un Qwen3.8-27B cuantizado en equipos con memoria limitada, como AMD Strix Halo con el motor 1bit en ruta HRX/Vulkan.
- Servicio de chat de baja latencia en produccion: combinado con llama-server del fork y `--spec-type draft-dflash`, se integra en el mismo proceso que el objetivo sin infraestructura adicional.
- Evaluacion comparativa de estrategias de especulacion: permite medir aceptacion por clase de prompt frente a la cabeza MTP del objetivo y decidir que configuracion usar en cada carga (codigo frente a chat corto).
- Prototipado de pipelines agenticos con contexto largo: aunque la ganancia es menor en prosa y turnos cortos, en tareas de varios pasos con salidas largas y estructuradas el borrador puede mejorar el tiempo total de generacion del objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que un borrador no tiene filas propias de calidad (KLD o top-1) ni de velocidad de decodificacion: esas metricas pertenecen a la tarjeta del modelo objetivo. Como referencia indirecta, el README cita 45,7 tok/s en la ruta DFlash2 con un objetivo Qwen3.8-27B-Q4_0-H32 en codigo, y la tasa de aceptacion se registra por tarjeta de objetivo y clase de prompt, no en este repositorio.

## Requisitos de hardware

- VRAM para el borrador: aproximadamente 2,1 GB con Q8_0 y 1,3 GB con Q4_K, en funcion del backend y del overhead de contexto.
- VRAM total: debe sumarse la del modelo objetivo Qwen3.8-27B; la model card menciona como ejemplo el bundle Qwen3.8-27B-UD-Q4_K_XL, cuyo peso completo no se detalla en la informacion disponible.
- GPU recomendadas: la model card indica ejecucion en HRX GPU con el motor 1bit; el runtime se documenta para AMD Strix Halo (Ryzen AI MAX+ 395, Radeon 8060S y NPU XDNA 2) en Linux. GPU discretas: no disponibles en la informacion proporcionada.
- GPU de consumo: por tamano del borrador cabe en GPUs de consumo, pero el requisito real lo marca el objetivo Qwen3.8-27B, no disponible en este documento.
- Opciones de despliegue: motor 1bit (`1bit serve -m <objetivo>.gguf --device hrx --dflash Qwen3.8-27B-DFlash2-q8_0.gguf`) o fork 1bit-MONSTER de llama.cpp con `llama-server --spec-type draft-dflash -md Qwen3.8-27B-DFlash2-q8_0.gguf`. No consta soporte en vLLM ni Ollama.
- Ajuste de especulacion: el motor 1bit mantiene los bloques completos de 8 tokens con `--spec-draft-p-min 0`; subir el umbral descarta bloques y ralentiza la prosa.
- Latencia y throughput: no disponibles para el borrador de forma aislada; la referencia de 45,7 tok/s corresponde al objetivo con especulacion activada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-GGUF (este repo) | Borrador GGUF Q8_0 / Q4_K | 1.924.404.480 | No disponible (el del objetivo) | No medido de forma aislada | Apache-2.0 | 1bit-MONSTER en HF |
| z-lab/Qwen3.8-27B-DFlash2 | Borrador original (safetensors) | No disponible | No disponible | No disponible | Apache-2.0 | z-lab en HF (espejo de incoai) |
| Cabeza MTP integrada de Qwen3.8-27B (bundle UD-Q4_K_XL-MTP) | Alternativa de especulacion en el objetivo | Parte del objetivo | El del objetivo | Mejor en chat corto segun la model card | Apache-2.0 | 1bit-MONSTER en HF |
| Otros borradores GGUF para Qwen3.8-27B | Borradores para especulacion | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: no produce respuestas validas sin un Qwen3.8-27B que verifique; no debe cargarse como modelo de chat.
- Sin datos propios de calidad ni de velocidad: la evaluacion del borrador depende por completo de la tarjeta del objetivo y de la tasa de aceptacion por clase de prompt.
- Compatibilidad restringida: requiere el fork 1bit-MONSTER de llama.cpp o el motor 1bit; el soporte en herramientas estandar no esta garantizado.
- Exclusividad con MTP: `--mtp` y `--dflash` no pueden activarse a la vez, lo que obliga a elegir una estrategia de especulacion por despliegue.
- Rendimiento desigual: rinde mas en codigo y salida estructurada; en turnos cortos de chat la cabeza MTP se describe como mejor opcion por defecto.
- Trazabilidad incompleta: el hash del GGUF BF16 intermedio no se registro; solo el sha256 del safetensors de origen esta documentado.
- Idiomas: no se especifican idiomas soportados por el borrador; la cobertura linguistica depende del objetivo.
- Licencia: Apache-2.0 permite uso comercial con atribucion, pero debe respetarse tambien la licencia del objetivo Qwen3.8-27B (Apache-2.0 segun la model card).
- Sesgos y alucinacion: no documentados para el borrador; al aceptarse solo tokens avalados por el objetivo, la salida hereda los del modelo objetivo.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-DFlash2-GGUF)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Borrador original z-lab/Qwen3.8-27B-DFlash2](https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2)
- [Coleccion Qwen3.8 variants - 1bit-MONSTER](https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1)
- [Fork 1bit-MONSTER/llama.cpp](https://github.com/1bit-MONSTER/llama.cpp)
- [Motor 1bit-MONSTER/engine](https://github.com/1bit-MONSTER/engine)
- [Port upstream DFlash2 en ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp/pull/27816)
- [Bundle de ejemplo Qwen3.8-27B-UD-Q4_K_XL-MTP](https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-UD-Q4_K_XL-MTP)
- [Guia de Strix Halo del motor 1bit](https://1bit.gg/strix-halo.html)
- [Modelos medidos](https://1bit.gg/models.html)
- [Metodologia de medicion](https://1bit.gg/bench.html)
- [Notas semanales en Hugging Face](https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones)
- [Familia 1bit-MONSTER](https://huggingface.co/1bit-MONSTER#families)
