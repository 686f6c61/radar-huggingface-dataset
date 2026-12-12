# loom-fun-staging/lmstudio-community-Ornith-1.0-35B-loom

## Resumen

Ornith-1.0-35B es un modelo multimodal de tipo image-text-to-text (vision y lenguaje) distribuido originalmente como checkpoint GGUF por el colectivo LM Studio. Esta ficha concreta, publicada por el usuario `loom-fun-staging`, no contiene pesos nuevos: es un paquete de despliegue para el runtime Loom de AMD, que empaqueta el GGUF sin modificar (`Ornith-1.0-35B-Q4_K_M.gguf`) junto con un fichero `model.json` y programas `.loom` para ejecutarlo en las GPU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés del repositorio es, por tanto, de infraestructura más que de modelado: demuestra cómo servir un modelo de 35B en cuantización Q4_K_M sobre hardware AMD consumer y profesional mediante el stack `hrx-loom` 0.3.0, con un backend propio que supera a llama.cpp en las mediciones publicadas (hasta +105 % en prefill de documentos de 8k tokens y +8 % en decodificación de contexto corto en Strix Halo).

La información disponible sobre el modelo base Ornith-1.0-35B es muy limitada: la model card solo describe el empaquetado Loom, no la arquitectura, los datos de entrenamiento ni los benchmarks del modelo en sí. Todo lo que sigue distingue explícitamente entre datos verificados del paquete y datos no disponibles del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles no publicados en la informacion disponible) |
| Parametros totales | 35B (por el nombre del checkpoint; desglose no disponible) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | hasta 65.536 tokens en la configuracion de referencia de llama.cpp ROCm (`-c 65536`); contexto nativo del modelo no disponible |
| Tipos de cuantizacion | Q4_K_M (unico incluido en este paquete); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Ornith-1.0-35B: la model card del paquete Loom no describe si se trata de un transformer denso, un MoE o un modelo hibrido, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. La unica informacion estructural fiable es que el pipeline declarado es `image-text-to-text`, lo que implica un codificador de vision acoplado a un decodificador de lenguaje, y que el checkpoint se distribuye en un unico fichero GGUF de tipo Q4_K_M.

La innovacion tecnica documentada pertenece al runtime, no al modelo. Loom ejecuta el GGUF sin modificarlo sobre ROCm para AMD, con dos optimizaciones destacadas en la linea de comandos: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de usar respaldo elastico. Segun la model card, no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible en ninguna de las dos engines comparadas.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`), segun los tags del repositorio.
- Modo de razonamiento opcional, controlable por peticion con `chat_template_kwargs: {"enable_thinking": false}`; por defecto el ejemplo de la model card lo desactiva.
- Servicio concurrente: la configuracion de referencia soporta 4 streams en paralelo con decodificacion agregada.
- Contexto largo: la configuracion de llama.cpp de referencia usa 65.536 tokens, y las mediciones incluyen decodificacion tras 32k tokens de contexto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue local de un modelo multimodal de 35B en estaciones de trabajo con Ryzen AI Max+ 395: el paquete incluye los comandos exactos (`loom-fetch` y `loom-serve`) para levantar un servidor compatible con OpenAI en `127.0.0.1:8080` sin salir del ecosistema AMD ROCm.
- Procesamiento de documentos largos con imagen: gracias a la ventana de 65.536 tokens y a un prefill de 2.138 tok/s en prompts de 32k tokens en Strix Halo, resulta adecuado para analizar informes escaneados o capturas con texto asociado en una sola pasada.
- Asistente conversacional con entrada visual: el pipeline image-text-to-text permite enviar imagenes junto al historial de mensajes, util para soporte tecnico que requiera interpretar capturas de pantalla del usuario.
- Servicio multi-usuario en una Radeon AI PRO R9700 de 32 GB: la configuracion de 4 streams con 171,7 tok/s agregados en Strix Halo permite atender varias sesiones concurrentes en una unica GPU profesional.
- Evaluacion comparativa de runtimes en hardware AMD: el repositorio documenta la metodologia completa (medianas de 3 sesiones, mismos prompts, mismas runners de DevLab) y sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm y Vulkan.
- Prototipado de aplicaciones de vision-lenguaje en entornos con licencia permisiva: al ser MIT, el paquete puede integrarse en productos comerciales sin obligaciones de atribucion mas alla de las habituales.
- Pruebas de regresion de infraestructura: al fijar `--pool_backing=fixed` y la espera activa, el consumo de memoria y el comportamiento de latencia son deterministas, lo que facilita comparar versiones del runtime.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento del runtime Loom frente a llama.cpp con el mismo GGUF, medidos en AMD DevLab Dispatch con runners Strix Halo. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

| Metrica (Strix Halo, gfx1151) | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Techo roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 65,7 | 75,0 | +8 % | 109,3 | 69 % | 69,4 |
| Decode tok/s, contexto 2k | 64,3 | 72,0 | +7 % | 107,1 | 67 % | 67,2 |
| Decode tok/s, contexto 32k | 53,7 | 55,1 | +2 % | 82,1 | 67 % | 54,0 |
| Prefill tok/s, documento 1k | 1268,2 | 2319,6 | +83 % | 11902,0 | 19 % | 962,2 |
| Prefill tok/s, documento 2k | 1354,2 | 2580,9 | +91 % | 11708,5 | 22 % | 1071,0 |
| Prefill tok/s, documento 8k | 1360,3 | 2785,5 | +105 % | 10668,0 | 26 % | 1107,9 |
| Prefill tok/s, documento 16k | 1247,8 | 2472,4 | +98 % | 9537,8 | 26 % | 1008,2 |
| Prefill tok/s, documento 32k | 1058,2 | 2138,4 | +102 % | 7870,2 | 27 % | 866,6 |
| 4 streams, decode agregado tok/s | 139,4 | 171,7 | +23 % | 426,7 | 40 % | 132,3 |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a | n/a |

Metodologia resumida: llama.cpp ROCm `llamacpp-rocm/b1374` y Vulkan `llamacpp-vulkan/b12211` frente a Loom con espera activa; mismos prompts y mismo tipo de runner; medianas de 3 sesiones (2 en el caso de 4 streams); llama.cpp medido el 2026-11-13 y Loom el 2026-12-01, en jobs distintos. Un margen dentro de ±3 % se considera empate. No se midio decodificacion especulativa porque el GGUF no incluye cabeza MTP ni existe drafter publicado para este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 35B, y la configuracion de referencia de llama.cpp usa `-ngl 99` (todas las capas en GPU) con contexto de 65.536 tokens, lo que encaja en los 32 GB de la Radeon AI PRO R9700.
- GPU soportadas segun la model card: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para RTX 4090 ni otras GPU NVIDIA en este paquete; el runtime es especifico de ROCm/AMD.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve`; expone una API compatible con OpenAI en el puerto 8080. Alternativas con el mismo GGUF: llama.cpp ROCm o Vulkan (medidas en la tabla anterior).
- Throughput medido en Strix Halo: 75,0 tok/s de decodificacion en contexto corto, 55,1 tok/s a 32k de contexto, 2.785,5 tok/s de prefill en documentos de 8k y 171,7 tok/s agregados con 4 streams.
- Latencia: no se publican valores de tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (multimodales de ~35B) en la documentacion proporcionada, por lo que la comparativa de calidad queda como no disponible. La unica comparacion documentada es de runtime con el mismo checkpoint:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1374 | llama.cpp Vulkan b12211 |
|---|---|---|---|
| Modelo | Ornith-1.0-35B Q4_K_M | mismo GGUF | mismo GGUF |
| Hardware medido | Strix Halo gfx1151 | Strix Halo gfx1151 | Strix Halo gfx1151 |
| Decode, prompt corto (tok/s) | 75,0 | 65,7 | 69,4 |
| Prefill 8k (tok/s) | 2785,5 | 1360,3 | 1107,9 |
| 4 streams agregado (tok/s) | 171,7 | 139,4 | 132,3 |
| Decodificacion especulativa | no disponible | no disponible | no disponible |
| Licencia del paquete | MIT | MIT (llama.cpp) | MIT (llama.cpp) |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar alojados en el propio repositorio o que el paquete es un manifiesto de descarga; conviene verificar antes de depender de el.
- Es un paquete de despliegue, no un modelo nuevo: cualquier limitacion del modelo base Ornith-1.0-35B se hereda sin que esta ficha pueda documentarla, al no publicarse arquitectura, datos de entrenamiento ni evaluaciones de calidad.
- El soporte esta restringido a dos GPU AMD concretas (gfx1151 y gfx1201); no hay evidencia de funcionamiento en NVIDIA ni en otras generaciones de AMD.
- La configuracion `completion_spin_ns=4294967295` mantiene la CPU ocupada en espera activa durante el trabajo de GPU, lo que incrementa el consumo energetico y compite por CPU con otros procesos del servidor.
- Las mediciones comparan jobs ejecutados en fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y con runners distintos entre sesiones, segun admite la propia model card; los margenes deben tomarse como orientativos.
- No hay cabeza MTP ni drafter publicado, por lo que no se puede usar decodificacion especulativa para reducir latencia.
- El modo de razonamiento esta desactivado en el ejemplo de la model card; si se activa, el consumo de tokens y la latencia aumentan sin datos publicados sobre la mejora de calidad.
- Riesgo de alucinacion y sesgos: no disponible, al no publicarse evaluaciones del modelo base.
- Licencia MIT permite uso comercial, pero la model card no aclara las obligaciones derivadas del modelo base ni de los datos de entrenamiento originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/lmstudio-community-Ornith-1.0-35B-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Ornith-1.0-35B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia de Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46567055398
- Ejecucion de referencia de llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300519
