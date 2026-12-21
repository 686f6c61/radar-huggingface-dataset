# loom-draft/AtomicChat-Qwen3.8-27B-loom

## Resumen

AtomicChat-Qwen3.8-27B-loom es un paquete de ejecucion para AMD Loom (formato `.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `AtomicChat/Qwen3.8-27B-GGUF`, en su variante cuantizada `Qwen3.8-27B-AD-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y esta orientado a la plataforma AMD Strix Halo (APU con memoria unificada), donde Loom compite directamente con llama.cpp ROCm y Vulkan como motor de inferencia.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parametros en formato GGUF Q4_K_M, empaquetado para el runtime `hrx-loom`/`loom-serve` del ecosistema Loom (ROCm/hrx-system). El paquete se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso, y expone una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es practica mas que algoritmica: demuestra que un GGUF de 27B en Q4_K_M puede servirse en una APU Strix Halo con un margen de prefill de hasta +37 % frente a llama.cpp ROCm en documentos de 2k tokens, a costa de una ligera perdida en decodificacion con contexto muy largo (32k). Es, sin embargo, un runtime en estado de borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF `Qwen3.8-27B-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo que si se detalla es la capa de ejecucion: el paquete contiene programas `.loom` generados automaticamente por `loom-port` a partir del GGUF original, sin modificar los pesos, y un `model.json` que define el preset de servicio (contexto de 40.960 tokens, `max_tokens` de 4.096, una peticion concurrente). El generador se ejecuto sin un LLM en el bucle, es decir, la traduccion del grafo GGUF a kernels Loom es determinista y no depende de un modelo auxiliar.

Como innovacion tecnica destacable, el paquete permite activar espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y reserva fija del pool de memoria (`--pool_backing=fixed`), ajustes que segun el autor mejoran el rendimiento medido. No se menciona decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa figura como no aplicable. Tampoco se documenta el uso de RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Concurrencia de una unica peticion simultanea.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado (no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 460-485 tok/s en documentos de 1k-2k y de 403 tok/s a 16k, el modelo es adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes en una APU Strix Halo sin GPU dedicada.
- Asistente conversacional de un solo usuario en escritorio o portatil: el limite de una peticion concurrente y la decodificacion de ~13 tok/s encajan con un uso interactivo individual, no con un servicio multiusuario.
- Analisis de codigo en repositorios medianos: el contexto de 40k permite cargar varios ficheros o un modulo completo; la cuantizacion Q4_K_M mantiene el modelo en memoria unificada y el prefill rapido reduce el tiempo hasta la primera respuesta.
- Prototipado de agentes y pipelines con API OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible (SDK de OpenAI, frameworks de orquestacion) puede apuntar a `127.0.0.1:8080` sin cambios de codigo, siempre que no se requiera tool calling, cuyo soporte no esta confirmado.
- Evaluacion comparativa de motores de inferencia en AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm `b1412` sobre los mismos runners DevLab, lo que lo convierte en una referencia util para equipos que evaluan Loom frente a llama.cpp en Strix Halo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos internos o comerciales, con la advertencia de que el estado de borrador del runtime obliga a compilar `loom-serve` desde un commit concreto.
- Generacion de texto offline en entornos sin conectividad: al ejecutarse sobre memoria unificada y sin dependencias de nube, encaja en escenarios de privacidad estricta donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

El autor publica comparativas de rendimiento frente a llama.cpp ROCm `b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 13,2 | +2 % | no calculado |
| Decode tok/s, contexto 2k | 13,0 | +2 % | no calculado |
| Decode tok/s, contexto 32k | 10,8 | -4 % | no calculado |
| Prefill tok/s, documento 1k | 460,6 | +34 % | no calculado |
| Prefill tok/s, documento 2k | 485,4 | +37 % | no calculado |
| Prefill tok/s, documento 8k | 472,8 | +32 % | no calculado |
| Prefill tok/s, documento 16k | 403,0 | +17 % | no calculado |
| Prefill tok/s, documento 32k | 289,3 | -9 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no calculado |

Metodologia: mismo GGUF, mismo runner y mismas prompts en ambos motores; Loom servido con espera activa y llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; valores como mediana de 3 sesiones; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; una diferencia dentro de ±3 % se considera empate. Medicion del 19-12-2026 en un runner X2-LA03-S04-D03.

Las puertas de correccion del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran todas como "sin evidencia", lo que significa que la equivalencia numerica frente a llama.cpp no esta acreditada en la model card.

## Requisitos de hardware

- VRAM/memoria: el checkpoint Q4_K_M de 27B ocupa aproximadamente 15-16 GB en pesos (estimacion a partir de 27B × ~4,5 bits efectivos; no confirmada en la model card); el preset reserva ademas el pool de memoria de forma fija con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma medida por el autor. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay mediciones publicadas en GPUs de consumo; el modelo esta pensado para memoria unificada de APU, no para VRAM dedicada.
- Opciones de despliegue: `loom-serve` de `hrx-loom` 0.3.0 (con la salvedad de que la version publicada no sirve estos programas y hay que compilar desde el commit `85a695125d` de `loom-port`) o Lemonade (`lemonade pull loom-draft/AtomicChat-Qwen3.8-27B-loom`), tambien pendiente de una release de hrx-loom que incluya esa revision. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 13,2 tok/s de decodificacion en prompt corto, 10,8 tok/s con contexto de 32k y 289-485 tok/s de prefill segun longitud, a 85 W en Strix Halo. La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU.
- Concurrencia: una peticion simultanea; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-Qwen3.8-27B-loom | 27B (Q4_K_M) | 40.960 tokens | 13,2 tok/s decode, hasta 485 tok/s prefill en Strix Halo | MIT | Paquete `.loom` en HF; runtime en borrador |
| AtomicChat/Qwen3.8-27B-GGUF (modelo base) | 27B (Q4_K_M) | no disponible | Referencia frente a la que se mide Loom | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 27B (Q4_K_M) | 65.536 tokens configurados (`-c 65536`) | Hasta 37 % menos prefill que Loom; +4 % decode a 32k | MIT (llama.cpp) | Ampliamente disponible |

La comparativa se limita al mismo checkpoint y al motor alternativo medido por el autor; no hay datos de otros modelos de 27B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra ROCm/hrx-system `cffb8e5e85` con backports de `loom-port`; ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavia y es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion numerica: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como no acreditadas, por lo que no hay garantia publicada de que la salida coincida con llama.cpp o con la matematica exacta del modelo.
- Capacidades sin determinar: tool calling, razonamiento/modo thinking, control de esfuerzo de razonamiento y muestreo no estan confirmados; no deben asumirse en produccion.
- Sin vision: aunque el modelo original admite entrada de imagen, Loom no la soporta.
- Concurrencia de una sola peticion y salida maxima de 4.096 tokens: insuficiente para servicios multiusuario o generaciones muy largas.
- Decodificacion especulativa no disponible (sin cabeza MTP en el GGUF ni drafter publicado).
- Rendimiento medido unicamente en Strix Halo a 85 W; no hay datos extrapolables a otras GPU.
- Repositorio de 0,0 GB y 140 descargas: el paquete es reciente (creado el 17-12-2026) y tiene validacion comunitaria practicamente nula (0 likes).
- Sesgos, riesgo de alucinacion e idiomas soportados: no documentados en la informacion disponible; al tratarse de un modelo de 27B cuantizado a Q4_K_M, cabe esperar la degradacion habitual de la cuantizacion, aunque no hay mediciones que la cuantifiquen.
- Licencia MIT del paquete: permisiva para uso comercial, pero no se detallan las condiciones del modelo base en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen3.8-27B-loom
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de medicion DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50529177330
