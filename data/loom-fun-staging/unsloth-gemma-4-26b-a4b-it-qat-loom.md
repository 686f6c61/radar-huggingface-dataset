# loom-fun-staging/unsloth-gemma-4-26B-A4B-it-qat-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato `.loom` (programas Loom y una tarjeta `model.json`) generado por el flujo de trabajo loom-skills a partir del checkpoint GGUF sin modificar `unsloth/gemma-4-26B-A4B-it-qat-GGUF`, en su variante `gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf`. El modelo subyacente es Gemma 4 26B A4B en version instruction-tuned con cuantizacion consciente del entrenamiento (QAT) y posterior cuantizacion dinamica de Unsloth (UD) a 4 bits. El autor del paquete es la organizacion loom-fun-staging y el modelo base procede de Unsloth sobre la familia Gemma de Google.

El objetivo del paquete es servir el modelo sobre GPUs AMD concretas: la APU AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB), empleando el runtime Loom (paquete `hrx-loom[hf]==0.3.0`). Incluye decodificacion especulativa mediante un modelo asistente (`mtp-gemma-4-26B-A4B-it.gguf`) y presets de memoria fija, con el objetivo declarado de superar a llama.cpp en decodificacion y prefill sobre el mismo GGUF.

Su relevancia es acotada pero practica: demuestra una via de despliegue optimizada para hardware AMD de consumo y estaciones de trabajo, con mediciones publicadas frente a llama.cpp ROCm y Vulkan. No aporta pesos nuevos ni fine-tuning; la licencia declarada del paquete es MIT, mientras que los terminos del modelo Gemma subyacente dependen de su propia licencia, que no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el paquete no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre del modelo base indica 26B) |
| Parametros activos | no disponible (el nombre del modelo base indica A4B, es decir, aproximadamente 4B activos) |
| Longitud de contexto | 65536 tokens en la configuracion de llama.cpp ROCm documentada; 36864 en la de Vulkan; el preset Loom no especifica valor |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, 4 bits, cuantizacion dinamica de Unsloth sobre checkpoint QAT) |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun la model card del paquete); la licencia del modelo Gemma subyacente no se detalla |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-qat-UD-Q4_K_XL.gguf`), empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base mas alla de su denominacion: Gemma 4 26B A4B, lo que sugiere una configuracion de mezcla de expertos con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones activos por token. Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras). El checkpoint empleado es la variante instruction-tuned con QAT (quantization-aware training), cuantizada despues por Unsloth con su esquema dinamico UD-Q4_K_XL.

La innovacion tecnica documentada en este repositorio no esta en el modelo sino en el runtime: Loom ejecuta el GGUF sobre AMD con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pools de memoria de reserva fija (`--pool_backing=fixed`), y anade decodificacion especulativa con un modelo borrador MTP (`mtp-gemma-4-26B-A4B-it.gguf`) con profundidad de borrador 1. En las mediciones publicadas, el 85 % de los tokens borradorados fueron aceptados.

## Capacidades

- Generacion de texto conversacional en formato chat mediante endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlado por `chat_template_kwargs.enable_thinking`; en los ejemplos de la model card se desactiva explicitamente.
- Decodificacion especulativa integrada en el runtime, con modelo asistente MTP y aceptacion del 85 % de tokens borradorados.
- Servicio multi-stream: la model card reporta pruebas con 4 peticiones concurrentes y decodificacion agregada.
- Contexto largo en prefill: mediciones con documentos de hasta 32k tokens.
- Capacidades adicionales del modelo base (codigo, matematicas, tool calling, vision, multilingue) no documentadas en la informacion disponible.

## Casos de uso

- Asistente conversacional local sobre estacion de trabajo AMD: el paquete se sirve con `loom-serve` en una Radeon AI PRO R9700 de 32 GB y expone una API compatible con OpenAI, adecuada para prototipos y uso interno sin depender de la nube.
- Procesamiento de documentos largos en local: con prefill medido de 1669 tok/s en prompts de 32k tokens sobre Strix Halo, resulta viable resumir o extraer informacion de contratos, informes o documentacion tecnica de decenas de miles de tokens.
- Evaluacion de hardware AMD para inferencia: el paquete incluye presets separados para gfx1151 y gfx1201, lo que permite comparar rendimiento entre una APU Strix Halo y una GPU R9700 con el mismo checkpoint y las mismas peticiones.
- Servicio multiusuario ligero: con 4 streams agregados de 183,3 tok/s en Strix Halo, puede atender un pequeno equipo interno con peticiones concurrentes de baja latencia.
- Banco de pruebas de decodificacion especulativa: al integrar un modelo borrador MTP y documentar la tasa de aceptacion, sirve para validar estrategias de aceleracion en pipelines propios.
- Chat con razonamiento conmutable: la opcion `enable_thinking` permite usar el modelo en modo directo para respuestas rapidas o activar razonamiento cuando la tarea lo requiera, sin cambiar de despliegue.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp sobre el mismo GGUF, en AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), mediana de 6 sesiones:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 87,6 | 101,1 | +15 % | 136,6 | 74 % | 82,3 |
| Decode tok/s, contexto 2k | 73,3 | 89,8 | +22 % | 122,5 | 73 % | 64,4 |
| Decode tok/s, contexto 32k | 50,1 | 68,7 | +37 % | 101,7 | 68 % | 50,1 |
| Prefill tok/s, documento 1k | 1294,3 | 2318,4 | +79 % | 6786,5 | 34 % | 1089,5 |
| Prefill tok/s, documento 2k | 1373,8 | 2335,6 | +70 % | 6497,8 | 36 % | 1185,9 |
| Prefill tok/s, documento 8k | 1330,2 | 2185,5 | +64 % | 6048,0 | 36 % | 1199,0 |
| Prefill tok/s, documento 16k | 1183,0 | 1992,7 | +68 % | 5546,1 | 36 % | 1073,2 |
| Prefill tok/s, documento 32k | 949,6 | 1669,1 | +76 % | 4756,7 | 35 % | 876,9 |
| 4 streams, decode agregado tok/s | 152,0 | 183,3 | +21 % | 380,5 | 48 % | no medido |
| Decodificacion especulativa, tokens aceptados | no medido | 85 % | no aplica | no aplica | no aplica | no aplica |

No se han publicado en la informacion disponible resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros); las cifras anteriores miden exclusivamente rendimiento del runtime.

## Requisitos de hardware

- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible con precision; el checkpoint es una cuantizacion de 4 bits de un modelo de 26B, por lo que el peso de los tensores ronda los 13-15 GB, a lo que hay que sumar cache KV para contextos de hasta 64k tokens en la configuracion ROCm documentada.
- GPU de consumo: no se documenta soporte para GPUs de consumo; los presets incluidos estan orientados a las dos plataformas AMD citadas.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`); llama.cpp ROCm y Vulkan se usan como referencia comparativa con los argumentos detallados en la model card.
- Latencia y throughput: decode de 101,1 tok/s con prompt corto y 68,7 tok/s a 32k de contexto en Strix Halo; prefill de 2318,4 tok/s con documentos de 1k y 1669,1 tok/s con 32k; 183,3 tok/s agregados con 4 streams.

## Comparativa con modelos similares

No se dispone de datos de calidad ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion documentada es de runtime, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm | llama.cpp Vulkan |
|---|---|---|---|
| Modelo servido | Gemma 4 26B A4B QAT UD-Q4_K_XL | mismo GGUF | mismo GGUF |
| Decode, prompt corto (tok/s) | 101,1 | 87,6 | 82,3 |
| Decode, 32k contexto (tok/s) | 68,7 | 50,1 | 50,1 |
| Prefill 32k (tok/s) | 1669,1 | 949,6 | 876,9 |
| Decodificacion especulativa | Si, borrador MTP, 85 % de aceptacion | Si (`--spec-type draft-mtp`, profundidad 4) | Si (misma configuracion) |
| Contexto configurado en la prueba | no especificado | 65536 | 36864 |

## Limitaciones y advertencias

- El repositorio no contiene pesos nuevos ni un modelo entrenado: es un paquete de despliegue para GPUs AMD concretas. Fuera de esas plataformas no aporta nada sobre el GGUF original de Unsloth.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB en el momento de la consulta; conviene verificar la integridad de los artefactos antes de usarlo en produccion.
- La licencia MIT declarada corresponde al paquete; los terminos de uso comercial del modelo Gemma subyacente no se detallan en la informacion disponible y deben consultarse en la ficha de Unsloth o de Google.
- Las mediciones comparativas no se ejecutaron en el mismo trabajo: llama.cpp se midio el 2026-11-18 y Loom el 2026-12-01, con el mismo tipo de runner pero trabajos distintos, y llama.cpp no se re-midio para este paquete.
- El margen de ruido declarado es de +-3 %, por lo que diferencias menores deben considerarse empate.
- La cuantizacion a 4 bits (UD-Q4_K_XL) puede degradar la calidad respecto al checkpoint original en tareas sensibles; no se publican evaluaciones de calidad que lo cuantifiquen.
- No se documentan sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la informacion disponible; deben asumirse los del modelo Gemma 4 original.
- El modo de razonamiento esta desactivado por defecto en los ejemplos; activarlo cambia la latencia y el consumo de tokens.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en entornos con CPU limitada puede ser contraproducente.
- Los resultados de busqueda web disponibles corresponden a productos no relacionados (Loom de videomensajeria y la marca de ropa Loom) y no aportan informacion sobre este modelo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun-staging/unsloth-gemma-4-26B-A4B-it-qat-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia llama.cpp (2026-11-18): https://github.com/loom-fun/loom-skills/actions/runs/44214639897/job/134501352137
- Ejecucion de referencia llama.cpp (2026-11-18, segunda): https://github.com/loom-fun/loom-skills/actions/runs/44339373078/job/134924882483
- Medicion Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46573703607
