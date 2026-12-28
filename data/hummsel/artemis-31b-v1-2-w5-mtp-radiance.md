# hummsel/artemis-31b-v1.2-w5-mtp-radiance

## Resumen
Artemis-31B-v1.2-w5-mtp-radiance es un contenedor cuantizado en formato Radiance (`.rad`) del modelo Artemis-31B-v1.2 de TheDrummer, que a su vez es un finetune de google/gemma-4-31B-it (familia Gemma 4) de Google. Lo publica el usuario hummsel en Hugging Face y combina en un unico archivo portatil los pesos cuantizados a 5 bits (w5), la metadata de arquitectura, el tokenizer, la plantilla de chat, la receta de cuantizacion y un drafter MTP para decodificacion especulativa. El resultado es un contenedor autocontenido de 23,6 GiB (25.345.798.144 bytes) que no necesita el checkpoint original ni archivos auxiliares para ejecutarse.

La relevancia de esta publicacion esta en el empaquetado y la optimizacion de inferencia mas que en el modelo base: la cuantizacion asimetrica w5 reduce el peso a aproximadamente 5,19 bits por peso (clase Q5_K_S), mientras que el drafter MTP integrado permite activar decodificacion especulativa con una sola opcion de configuracion. Segun las mediciones del autor en 2 GPU AMD Radeon AI PRO R9700 con tensor parallelism, el modelo pasa de unos 30-35 tok/s sin MTP a unos 65-70 tok/s con MTP, lo que supone hasta unos 20 tok/s mas que llama.cpp ejecutando el mismo modelo y drafter.

El modelo declara arquitectura `gemma4` (`Gemma4ForConditionalGeneration`), 60 capas, dimension oculta 5376 y ventana de contexto de entrenamiento de 262.144 tokens. Su licencia declarada es Apache 2.0, aunque el finetune base no declara licencia explicita en Hugging Face, un punto relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (`Gemma4ForConditionalGeneration`), transformer con drafter MTP (`gemma4_assistant`) integrado |
| Parametros totales | 31B nominales segun el nombre del modelo base; el contenedor almacena 1093 tensores (23,60 GiB a w5) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (contexto de entrenamiento declarado en el contenedor) |
| Tipos de cuantizacion | w5: rejilla asimetrica unsigned-5 (`codes=u5 zero=u8, group=128, scale=f16`), ~5,19 bpw; cabeza de salida en int8; error relativo maximo ~5,4% |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con aviso: el finetune de TheDrummer no declara licencia explicita) |
| Formato de pesos | RAD2 (little-endian), contenedor `.rad` autocontenido (no GGUF ni safetensors) |

## Arquitectura y entrenamiento
El contenedor aloja el modelo Artemis-31B-v1.2, un finetune de TheDrummer sobre google/gemma-4-31B-it. La arquitectura declarada es `gemma4` (`Gemma4ForConditionalGeneration`) con 60 capas, dimension oculta de 5376 y un vocabulario de 262.144 tokens. El contenedor incluye 1093 tensores de pesos y un segundo componente, el drafter MTP (`gemma4_assistant`), almacenado bajo el prefijo `draft.`, que se fusiona mediante `rad-convert --draft-model` y proviene de TheDrummer/Artemis-31B-v1.2-MTP.

La cuantizacion es un esquema RTN asimetrico unsigned-5 con grupos de 128 y escalas en f16, que deja los linears del tronco en aproximadamente 5,19 bits por peso y la cabeza de salida en int8. La receta tiene 7 lineas, esta embebida en el contenedor y tambien se distribuye como archivo `.recipe`; puede reaplicarse desde el checkpoint fuente con el comando `rad-convert` documentado. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en el finetune. La innovacion destacable es de inferencia: decodificacion especulativa con MTP integrado que se activa automaticamente con `num-speculative-tokens: auto`.

## Capacidades

- Generacion de texto en un modelo de 31B finetuneado por TheDrummer sobre Gemma 4.
- Modo de razonamiento (thinking): la plantilla de chat de Gemma 4 define `enable_thinking` a `false` por defecto; la configuracion de ejemplo lo activa para que el canal de pensamiento se parsee en `reasoning_content`, y se puede desactivar por peticion con `"reasoning_effort": "none"`.
- Decodificacion especulativa automatica mediante el drafter MTP incorporado.
- Contexto largo de hasta 262.144 tokens declarado en el contenedor.
- Soporte de chat con plantilla y tokenizer incluidos dentro del contenedor `.rad`.
- Capacidades de tool calling, agentes, vision, audio o matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat con contexto largo: el modelo declara 262.144 tokens de contexto y un contenedor que incluye plantilla de chat y tokenizer, por lo que puede gestionar conversaciones multi-turno extensas y documentos largos sin infraestructura adicional.
- Inferencia de alto rendimiento con decodificacion especulativa: activar `num-speculative-tokens: auto` permite pasar de unos 30-35 tok/s a unos 65-70 tok/s segun las mediciones del autor, adecuado para despliegues interactivos con requisitos de latencia estrictos.
- Despliegue en una sola GPU de 32 GB: el contenedor ocupa 23,6 GiB de pesos y cabe en una tarjeta de 32 GB con contexto moderado; util para entornos de desarrollo o pruebas con una unica GPU.
- Razonamiento con traza de pensamiento: activando `enable_thinking` en la configuracion el modelo emite razonamiento en `reasoning_content`, util para tareas que requieren revisar el proceso intermedio y controlarlo por peticion con `reasoning_effort`.
- Escalado con tensor parallelism: con `tp: 2` sobre dos GPU se puede atender contexto largo o mayor throughput, segun la configuracion documentada por el autor.
- Distribucion reproducible de un modelo cuantizado: al incluir pesos, receta de cuantizacion, metadata y hash SHA256 en un solo archivo, el contenedor sirve para reproducir despliegues con verificacion de integridad y reconstruccion documentada con `rad-convert`.
- Ahorro de memoria con KV cache en int8: la configuracion soporta `kv-cache-dtype: i8` para reducir el consumo de VRAM cuando se necesita mas contexto en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

Rendimiento de inferencia medido por el autor en 2x AMD Radeon AI PRO R9700 con `tp: 2`:

| Motor | Sin MTP | Con MTP |
|---|---|---|
| llama.cpp | ~30-35 tok/s | ~50 tok/s |
| Radiance | ~30-35 tok/s | ~65-70 tok/s |

El autor indica que sin decodificacion especulativa ambos motores sirven el modelo a velocidad practicamente identica, y que la diferencia aparece al activar MTP, con hasta unos 20 tok/s de ventaja para Radiance. La velocidad exacta depende de la longitud del contexto.

## Requisitos de hardware

- VRAM estimada: unos 23,6 GiB solo para pesos, mas KV cache. Cabe en una unica GPU de 32 GB con contexto moderado; para contexto largo o mayor throughput se recomienda tensor parallelism (`tp: 2`).
- GPU recomendadas: el autor mide sobre 2x AMD Radeon AI PRO R9700 con `tp: 2`. No se dan recomendaciones para A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: cabe en tarjetas de 32 GB o mas; no hay datos sobre tarjetas de 24 GB o menos.
- Opciones de despliegue: Radiance 2.7.0 o superior (obligatorio, requiere arquitectura `gemma4` y kernels GEMM asimetricos int5/w5); tambien se menciona llama.cpp para servirlo sin MTP o con el drafter MTP.
- Ahorro de memoria: `kv-cache-dtype: i8` en el bloque del modelo.
- Latencia y throughput: ~30-35 tok/s sin MTP y ~65-70 tok/s con MTP en 2x Radeon AI PRO R9700; depende del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hummsel/artemis-31b-v1.2-w5-mtp-radiance | 31B nominales | 262.144 | `.rad` (RAD2), w5 asimetrico + int8 en cabeza, MTP integrado | ~30-35 tok/s sin MTP; ~65-70 tok/s con MTP (2x R9700) | apache-2.0 declarada; finetune base sin licencia explicita | Hugging Face, 98 descargas, 1 like |
| TheDrummer/Artemis-31B-v1.2 (finetune base) | 31B nominales | no disponible | checkpoint fuente; sin cuantizar | no disponible | no declara licencia explicita | Hugging Face (enlazado en el card) |
| google/gemma-4-31B-it (modelo base) | 31B nominales | no disponible | checkpoint oficial | no disponible | Apache 2.0 | Hugging Face (enlazado en el card) |
| llama.cpp sirviendo el mismo contenedor | 31B nominales | 262.144 | mismo w5, con drafter MTP | ~30-35 tok/s sin MTP; ~50 tok/s con MTP | segun contenedor | motor alternativo |

## Limitaciones y advertencias

- Licencia: el repositorio declara apache-2.0, pero la model card advierte de que el finetune TheDrummer/Artemis-31B-v1.2 no declara licencia explicita en Hugging Face; el contenedor no relicencia ese finetune y recomienda que los titulares de derechos abran un issue si prefieren otros terminos. Para uso comercial conviene revisar esa cadena de licencias.
- Dependencia de Radiance 2.7.0 o superior: el contenedor `.rad` no es portable a otros motores sin conversion, y requiere arquitectura `gemma4` y kernels GEMM asimetricos int5/w5.
- El formato no es GGUF ni safetensors: no hay integracion directa con vLLM, Ollama o TGI segun la informacion disponible.
- Para obtener la mejora de velocidad hay que dejar `num-speculative-tokens: auto`; si se pone a `0` o se elimina, el modelo funciona pero sin el speedup MTP, un error frecuente segun el autor.
- Idiomas soportados: no disponible; no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos generales de un finetune sobre Gemma 4.
- Capacidades: no se documentan en la informacion disponible tool calling, vision, audio ni rendimiento en codigo o matematicas.
- La cuantizacion w5 introduce un error relativo maximo del ~5,4% respecto al modelo sin cuantizar; la cabeza de salida queda en int8.
- Registro de integridad: el autor publica el SHA256 del `.rad`, recomendable verificarlo antes de usar.
- El modelo tiene una adopcion muy baja (98 descargas, 1 like) y no hay evaluaciones independientes публиadas.

## Enlaces

- Contenedor en Hugging Face: https://huggingface.co/hummsel/artemis-31b-v1.2-w5-mtp-radiance
- Finetune base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Archivos del repositorio: `artemis-31b-v1.2-w5-mtp.rad`, `example-config.yaml`, `artemis-31b-v1.2-w5-mtp.recipe`, `LICENSE-GEMMA4.txt`, `LICENSE-RADIANCE.txt`, `NOTICE`
- SHA256 del contenedor: `c6d984503185fb487351e67cceadcee2ec9252828073c016e42874410c8bb10c`
