# 1bit-MONSTER/minicpm-v-4-loom

## Resumen

`1bit-MONSTER/minicpm-v-4-loom` es un paquete de despliegue para el motor Loom (del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado Q4_K_M del modelo multimodal MiniCPM-V-4 de OpenBMB. No es un modelo nuevo ni un fine-tuning: es una distribucion precompilada de programas `.loom` y una tarjeta `model.json` que permite ejecutar el GGUF original en GPUs AMD, en concreto en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es practica: ofrece una alternativa a llama.cpp ROCm con mejoras medidas de rendimiento en el mismo hardware y con el mismo fichero de pesos, con una API compatible con OpenAI (`/v1/chat/completions`) y soporte de cuatro peticiones concurrentes. La contrapartida es que Loom no implementa la entrada de imagen del modelo original, por lo que en la practica se usa como un modelo de texto con ventana de 32.768 tokens.

El modelo subyacente, MiniCPM-V-4, es un modelo vision-language compacto de OpenBMB; esta ficha documenta lo que el paquete Loom expone y los datos disponibles sobre el checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-V-4; el paquete no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF `ggml-model-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, empaquetado como programas `.loom` mas `model.json` |

Datos adicionales del paquete: salida maxima de 4.096 tokens (preset `max_tokens`), concurrencia de 4 peticiones, API estilo OpenAI, motor `hrx-loom` version 0.3.0.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base MiniCPM-V-4 ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. El paquete Loom tampoco aporta detalles sobre el projector de vision ni sobre el cabezal de prediccion multi-token (MTP), aunque la metodologia de benchmarks menciona explicitamente que el GGUF no incluye cabezal MTP.

Lo que si se documenta es la capa de ejecucion: Loom genera kernels para la GPU AMD objetivo (gfx1151) y sirve el GGUF sin modificarlo. El paquete incluye un preset con pooling de memoria fijo (`--pool_backing=fixed`) y la opcion de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones de rendimiento. La decodificacion especulativa no esta disponible: no hay drafter para este modelo exacto y el GGUF carece de cabezal MTP.

## Capacidades

- Generacion de texto por API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia de 4 peticiones simultaneas.
- Entrada de imagen: no soportada por Loom, aunque el modelo base MiniCPM-V-4 si la tiene. El paquete se comporta, por tanto, como un modelo de solo texto.
- Tool calling / function calling: no aplicable segun la tabla de caracteristicas del paquete.
- Modo de razonamiento o thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: estado no determinado en la documentacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat de solo texto en hardware AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con un unico comando (`loom-serve`) y consumirlo con clientes estandar, sin recompilar ni convertir pesos.
- Procesamiento de documentos largos de hasta 32k tokens: la mejora de prefill medida frente a llama.cpp (entre +74 % y +122 % en documentos de 1k a 16k tokens) lo hace adecuado para resumir o extraer informacion de textos extensos en una maquina de escritorio con GPU integrada.
- Evaluacion comparativa de motores de inferencia: al servir el mismo GGUF que llama.cpp, resulta util para reproducir y contrastar cifras de decode y prefill en ROCm y Vulkan sobre el mismo equipo.
- Prototipado local de asistentes conversacionales: con 4 peticiones concurrentes y 4.096 tokens de salida maxima, cubre demos y entornos de desarrollo donde no se justifica un servidor con GPU dedicada.
- Pipelines de generacion de texto por lotes en local: el throughput agregado de 330,9 tok/s con 4 flujos permite procesar colas de prompts en una estacion de trabajo.
- Integracion en aplicaciones existentes mediante la API OpenAI: cualquier cliente que hable el protocolo de chat completions puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Casos que requieran vision: no son viables con este paquete; habria que recurrir al checkpoint original con otro motor que soporte el projector de imagen.

## Benchmarks y rendimiento

Las unicas cifras publicadas son de rendimiento de inferencia (no de calidad) medidas el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 87,4 | 93,5 | +7 % | 109,5 | 85 % |
| Decode tok/s, contexto 2k | 75,4 | 79,7 | +6 % | 106,1 | 75 % |
| Decode tok/s, contexto 32k | n/a | n/a | n/a | n/a | n/a |
| Prefill tok/s, documento 1k | 1765,5 | 3071,5 | +74 % | 6516,5 | 47 % |
| Prefill tok/s, documento 2k | 1229,5 | 2725,1 | +122 % | 6271,9 | 43 % |
| Prefill tok/s, documento 8k | 1123,8 | 1961,9 | +75 % | 5119,0 | 38 % |
| Prefill tok/s, documento 16k | 801,8 | 1583,6 | +98 % | 4111,3 | 39 % |
| Prefill tok/s, documento 32k | n/a | n/a | n/a | n/a | n/a |
| 4 flujos, decode agregado tok/s | 259,0 | 330,9 | +28 % | 431,7 | 77 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodologia relevantes: las filas de 32k no son aplicables porque el documento supera el contexto nativo de 32.768 tokens; los valores son la mediana de una sola sesion; Loom se midio desde el cliente y llama.cpp desde su servidor; no se hizo barrido de ajuste en ninguno de los dos motores; los argumentos del servidor llama.cpp ROCm no se registraron. Un margen dentro de +-3 % se considera empate segun el autor.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo del paquete: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), "Strix Halo". El paquete esta generado y medido para esa arquitectura.
- VRAM estimada: no disponible en la informacion proporcionada; depende del tamano del checkpoint MiniCPM-V-4 en Q4_K_M, que no se indica.
- GPU recomendadas: la unica documentada es la Radeon 8060S integrada en el Ryzen AI Max+ 395. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el caso documentado (GPU integrada Strix Halo). No hay confirmacion para otras GPU de consumo.
- Opciones de despliegue: `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`; el paquete se descarga desde Hugging Face con `loom-fetch huggingface:1bit-MONSTER/minicpm-v-4-loom:chat --materialize=copy`. Como alternativa, el GGUF original puede servirse con llama.cpp.
- Latencia y throughput: decode de 93,5 tok/s con prompt corto y 79,7 tok/s tras 2k de contexto; prefill de 3071,5 tok/s en 1k y 1583,6 tok/s en 16k; 330,9 tok/s agregados con 4 flujos. Todo en el hardware Strix Halo citado.

## Comparativa con modelos similares

| Aspecto | minicpm-v-4-loom (Loom) | MiniCPM-V-4 GGUF en llama.cpp | MiniCPM-V-4 original (OpenBMB) |
|---|---|---|---|
| Naturaleza | Paquete de ejecucion Loom sobre el GGUF Q4_K_M | Ejecucion del mismo GGUF con llama.cpp | Checkpoint y model card de referencia |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 32.768 tokens | 32.768 tokens (mismo modelo) | no disponible en esta ficha |
| Rendimiento | Decode 93,5 tok/s; prefill 3071,5 tok/s (1k) | Decode 87,4 tok/s; prefill 1765,5 tok/s (1k) | no disponible |
| Vision | No soportada por Loom | Depende del soporte del motor para el projector | Si, el modelo es vision-language |
| Tool calling / thinking | No aplicable | No aplicable | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Hugging Face, 75 descargas, 0 likes | Ampliamente disponible | Hugging Face (OpenBMB) |

## Limitaciones y advertencias

- La entrada de imagen no funciona en Loom aunque el modelo base sea multimodal; cualquier caso de uso con vision requiere otro motor.
- No hay evidencia de correccion publicada: las puertas `kernel_tests`, `golden`, `compare` y `consistency` figuran como "sin evidencia", y la de `vision` no es aplicable. No se ha verificado token a token que la salida coincida con la referencia de llama.cpp.
- Las cifras de rendimiento provienen de una unica sesion (mediana de 1) en una maquina concreta; no hay repeticiones ni intervalos de confianza.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que limita la reproducibilidad de la comparativa.
- Las filas de contexto 32k no se midieron porque el documento excede el contexto nativo; el rendimiento real cerca del limite de 32.768 tokens no esta caracterizado.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos compartidos puede ser indeseable.
- El muestreo figura como "no determinado"; no hay documentacion sobre parametros de generacion recomendados.
- No hay datos sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni comportamiento multilingue del modelo base en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse tambien la licencia y condiciones del checkpoint base OpenBMB/MiniCPM-V-4-gguf.
- El paquete es especifico de gfx1151 y del motor Loom; no es portable a otras GPU sin regenerar los kernels.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-v-4-loom
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-V-4-gguf
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
