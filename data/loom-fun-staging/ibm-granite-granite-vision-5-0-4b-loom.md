# loom-fun-staging/ibm-granite-granite-vision-5.0-4b-loom

## Resumen

El paquete `ibm-granite-granite-vision-5.0-4b-loom` es un artefacto de despliegue publicado por la organizacion `loom-fun-staging` para servir el checkpoint GGUF `granite-vision-5.0-4b-Q4_K_M.gguf` (modelo base `loom-fun/granite-vision-5.0-4b-GGUF`) sobre GPUs AMD mediante el runtime Loom (`hrx-loom`), parte del ecosistema ROCm. No se trata de un modelo entrenado desde cero ni de un fine-tune de pesos: el checkpoint GGUF se distribuye sin modificar y el paquete anade programas `.loom` y una tarjeta `model.json` que configuran el preset de inferencia. El pipeline declarado es `image-text-to-text`, por lo que el modelo subyacente es multimodal (vision y lenguaje).

El interes del artefacto es de ingenieria de despliegue: ofrece mediciones comparativas frente a llama.cpp (ROCm y Vulkan) sobre el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y el AMD Radeon AI PRO R9700 (gfx1201, 32 GB), con cifras concretas de decodificacion y prefill. La relevancia actual radica en que cubre el hueco de servir modelos de vision-lenguaje en GPUs AMD de consumo y workstation con un runtime alternativo, incluyendo soporte de multi-stream y un pool de memoria fijo.

La informacion disponible sobre el modelo subyacente es limitada: la model card se centra en el empaquetado Loom y en el rendimiento, y no documenta parametros, contexto, composicion del dataset ni resultados de benchmarks de calidad. Los datos de arquitectura y entrenamiento que aparecen a continuacion se marcan como "no disponible" cuando no constan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles del transformer no documentados en la informacion proporcionada) |
| Parametros totales | no disponible (el nombre comercial sugiere 4B, no confirmado en la model card) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible para el modelo; el preset de llama.cpp ROCm comparado usa `-c 65536` y el de Vulkan `-c 36864` |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`granite-vision-5.0-4b-Q4_K_M.gguf`), empaquetado como programa `.loom` + `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `hrx-loom[hf]==0.3.0` (`loom-fetch`, `loom-serve`) |
| API expuesta | endpoint compatible con `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

No se documenta en la model card la arquitectura interna del modelo subyacente (numero de capas, tipo de atencion, codificador visual, etc.), ni el volumen o composicion de los datos de entrenamiento, ni si hubo etapas de RLHF o DPO. Lo unico verificable es que se trata de un modelo de la familia Granite Vision de IBM, en su version 5.0, con capacidad de entrada imagen-texto y salida de texto, y que el checkpoint se distribuye sin modificar en cuantizacion Q4_K_M.

La innovacion tecnica del artefacto esta en el runtime Loom, no en los pesos. El preset emplea `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica. La model card indica explicitamente que el GGUF no incluye cabeza MTP ni tiene drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto a partir de entradas multimodales imagen-texto (pipeline `image-text-to-text`).
- Comprension de imagenes combinada con instrucciones en lenguaje natural.
- Conversacion multi-turno a traves de una API compatible con el esquema de chat completions de OpenAI.
- Servicio concurrente: el preset medido soporta 4 streams en paralelo con decodificacion agregada.
- Procesamiento de prompts largos: se miden prefill sobre documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de documentos escaneados en local: el modelo acepta imagen y texto, y el prefill medido a 8k tokens (3099,6 tok/s en Loom sobre Strix Halo) permite procesar paginas densas con latencia de pocos segundos en hardware AMD de sobremesa.
- Asistencia sobre capturas de pantalla en estaciones de trabajo: con 87,6 tok/s de decodificacion en contexto corto, es viable un asistente interactivo que describa o responda preguntas sobre imagenes de la pantalla.
- Procesamiento por lotes de imagenes con etiquetado o extraccion de informacion: el soporte de 4 streams agregados (306,7 tok/s) permite atender varias peticiones concurrentes en un solo nodo sin GPU de datacenter.
- Despliegue en equipos con Radeon AI PRO R9700: la variante gfx1201 con 32 GB de VRAM permite servir el Q4_K_M con contexto amplio en una workstation, evitando depender de CUDA.
- Evaluacion y prototipado de pipelines multimodales en ROCm: el paquete incluye comandos reproducibles (`loom-fetch`, `loom-serve`) y una API compatible con OpenAI, lo que simplifica integrarlo en herramientas existentes.
- Sustitucion de llama.cpp en flujos ya existentes sobre Strix Halo: la model card reporta mejoras de prefill de entre el 65 % y el 80 % frente a la mejor variante medida de llama.cpp, lo que reduce el tiempo de primera respuesta en cargas con prompts largos.
- Servicio de chat con contexto largo en memoria unificada: la decodificacion a 32k de contexto se mantiene en 36,4 tok/s en Loom, adecuada para conversaciones largas con imagenes intercaladas.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mismo GGUF, medianas de 3 sesiones (2 en el caso de 4 streams), 2026-12-01:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 80,5 | 87,6 | +7 % | 108,8 | 81 % | 82,1 |
| Decode tok/s, contexto 2k | 69,2 | 76,1 | -1 % | 100,9 | 75 % | 76,6 |
| Decode tok/s, contexto 32k | 23,6 | 36,4 | -4 % | 48,3 | 75 % | 37,8 |
| Prefill tok/s, documento 1k | 2183,1 | 3604,5 | +65 % | 6742,3 | 53 % | 2047,6 |
| Prefill tok/s, documento 2k | 2114,3 | 3577,3 | +69 % | 6536,3 | 55 % | 1888,3 |
| Prefill tok/s, documento 8k | 1750,9 | 3099,6 | +77 % | 5523,4 | 56 % | 1470,5 |
| Prefill tok/s, documento 16k | 1380,3 | 2394,6 | +73 % | 4577,6 | 52 % | 1080,8 |
| Prefill tok/s, documento 32k | 937,7 | 1692,1 | +80 % | 3409,9 | 50 % | 718,5 |
| 4 streams, decode agregado tok/s | 232,0 | 306,7 | +21 % | 420,0 | 73 % | 252,8 |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia relevantes: llama.cpp ROCm se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1` y llama.cpp Vulkan con `-ngl 99 -cram 0 -c 36864 -np 1`; no hubo barrido de ajuste en ninguno de los dos motores. Las cifras de llama.cpp se midieron en un job distinto al de Loom (mismo tipo de runner, no re-medido para este paquete). El roofline se calcula para 228 GB/s de ancho de banda y 44 TFLOP/s. Un margen dentro de +-3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M y la GPU de referencia R9700 dispone de 32 GB, mientras que Strix Halo emplea memoria unificada.
- GPUs validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPUs NVIDIA: no se documenta soporte en la informacion proporcionada.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un SoC de memoria unificada; no se confirma compatibilidad con GPUs discretas de gama de consumo.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve` con `--pool_backing=fixed`. No se documenta soporte de vLLM, TGI, Ollama ni llama.cpp dentro de este paquete, aunque el GGUF subyacente podria cargarse en otros motores.
- Throughput medido: 87,6 tok/s de decodificacion en contexto corto y hasta 3604,5 tok/s de prefill con documentos de 1k tokens en Strix Halo.
- Latencia: no se publican cifras de latencia extremo a extremo; el tiempo de primera respuesta depende del prefill del prompt.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (vision-lenguaje de ~4B). La comparativa disponible es de motores de inferencia sobre el mismo checkpoint:

| Motor | GPU | Decode corto (tok/s) | Decode 32k (tok/s) | Prefill 8k (tok/s) | 4 streams (tok/s) |
|---|---|---|---|---|---|
| Loom 0.3.0 | Strix Halo | 87,6 | 36,4 | 3099,6 | 306,7 |
| llama.cpp ROCm b1393 | Strix Halo | 80,5 | 23,6 | 1750,9 | 232,0 |
| llama.cpp Vulkan b12211 | Strix Halo | 82,1 | 37,8 | 1470,5 | 252,8 |

Comparativa con otros modelos de vision-lenguaje: no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad del modelo subyacente.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan tasas de error ni evaluaciones de fidelidad.
- No hay informacion sobre cobertura idiomatica; no se puede asumir un buen rendimiento en castellano sin validacion previa.
- La longitud de contexto del modelo no se declara; los valores 65536 y 36864 corresponden a la configuracion de los motores comparados, no a una especificacion confirmada.
- La decodificacion especulativa no esta disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- El paquete esta orientado exclusivamente a GPUs AMD con el runtime Loom; no se documenta soporte para CUDA ni para otros backends.
- El preset medido usa espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en GPU; en entornos con CPU limitada puede ser contraproducente.
- El modelo se publica bajo licencia MIT, lo que permite uso comercial, pero la licencia del checkpoint original de IBM debe verificarse de forma independiente.
- El repositorio es de staging (`loom-fun-staging`), con 0 descargas y 0 likes en el momento de la consulta; no debe tratarse como un artefacto estable de produccion sin validacion.
- Las mediciones comparativas se tomaron en jobs distintos y con distinto tipo de runner respecto a llama.cpp, por lo que los margenes deben interpretarse con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/ibm-granite-granite-vision-5.0-4b-loom
- Checkpoint base GGUF: https://huggingface.co/loom-fun/granite-vision-5.0-4b-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de medicion de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/46641923985/job/142623115769
- Ejecucion de medicion de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46649320879
- Medicion de llama.cpp Vulkan: https://github.com/loom-fun/loom-skills/actions/runs/46641923985/job/142623115846
