# loom-draft/ibm-granite-granite-4.2-8b-loom

## Resumen

`loom-draft/ibm-granite-granite-4.2-8b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ibm-granite/granite-4.2-8b-GGUF`, en su variante `granite-4.2-8b-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que traduce el GGUF original a un formato ejecutable por el runtime Loom, orientado a GPU AMD (en concreto Strix Halo) sobre ROCm.

El paquete lo publica la organizacion `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso de generacion. Su relevancia es experimental: permite ejecutar el modelo base de IBM Granite 4.2 de 8B mediante el stack `hrx-loom` y `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`), y ofrece medidas comparativas frente a llama.cpp ROCm en el mismo hardware.

Se trata de un artefacto en estado de borrador ("draft runtime"): segun la propia model card, las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde el commit indicado de `loom-port`. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base IBM Granite 4.2 8B; la model card del paquete Loom no la detalla) |
| Parametros totales | 8B (segun el identificador del modelo base `granite-4.2-8b`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`granite-4.2-8b-Q4_K_M.gguf`), empaquetado como programas `.loom` + `model.json` |
| Tamano del paquete | no disponible |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `http://127.0.0.1:8080` |
| Hardware objetivo | AMD Strix Halo (ROCm / hrx-system) |
| Runtime | `hrx-loom` 0.3.0 o `loom-serve` compilado desde `loom-port` `85a695125d` |
| Descargas / likes | 53 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-20 |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: es un port del checkpoint GGUF `granite-4.2-8b-Q4_K_M.gguf` de IBM Granite 4.2 (8B parametros) a programas `.loom`. La model card no documenta la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO) ni innovaciones tecnicas del modelo; toda esa informacion corresponde a la ficha del modelo original de IBM, no a este repositorio.

Lo que si documenta el paquete es la capa de ejecucion: `loom-port` (generador, sin LLM en el bucle) compila el GGUF a programas `.loom` y una tarjeta `model.json`, ejecutables con `loom-serve` sobre `hrx-system` (ROCm). El preset fija contexto de 40.960 tokens, `max_tokens` de 4.096 y una sola peticion concurrente. En las pruebas se usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con pruebas de prefill documentadas hasta 32k tokens.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: no determinado en la model card del paquete.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Muestreo (parametros de sampling): no determinado.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter para este modelo).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion del paquete (dependen del modelo base).

## Casos de uso

- Evaluacion de rendimiento de runtimes alternativos en AMD: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones en runners Strix Halo, midiendo decode y prefill a distintos tamanos de contexto.
- Servicio local de chat con API OpenAI-compatible: se levanta `loom-serve` en `127.0.0.1:8080` y se consume con `curl` o cualquier cliente compatible con `/v1/chat/completions`, util para integrar un asistente local en herramientas que ya hablan ese protocolo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede recibir documentos de hasta ~32k tokens (prefill medido a 87,4 tok/s en 32k) para resumen o preguntas sobre el texto, siempre que la latencia de prefill sea aceptable.
- Validacion de la cadena de herramientas `loom-port` / `hrx-loom`: util para desarrolladores que quieren probar el generador de paquetes Loom sobre un GGUF conocido y verificar la correccion de kernels y salidas frente a la referencia de llama.cpp.
- Despliegue en equipos con GPU AMD Strix Halo: el paquete incluye un preset ajustado a ese hardware (pool fijo, espera activa), lo que simplifica la puesta en marcha frente a configurar llama.cpp manualmente.
- Integracion via Lemonade: la model card documenta `lemonade pull loom-draft/ibm-granite-granite-4.2-8b-loom`, pensado para flujos de gestion de modelos locales, aunque con la advertencia de que las versiones publicadas de Lemonade todavia no sirven este borrador.

## Benchmarks y rendimiento

Medidas publicadas en la model card del paquete, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts, en AMD DevLab Dispatch Strix Halo a 85 W. Margen = (Loom / mejor llama.cpp - 1) x 100; valores medianos de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 38,4 | -1 % |
| Decode, contexto 2k | 35,8 | -1 % |
| Decode, contexto 32k | 18,1 | -8 % |
| Prefill, documento 1k | 1002,0 | -14 % |
| Prefill, documento 2k | 815,2 | -30 % |
| Prefill, documento 8k | 341,7 | -67 % |
| Prefill, documento 16k | 183,1 | -79 % |
| Prefill, documento 32k | 87,4 | -87 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | n/a | n/a |

Metodologia: llama.cpp ROCm con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; sin barrido de ajuste en ninguno de los dos motores; sin drafting (no hay cabecera MTP ni drafter para este modelo). Roofline no calculado. Medicion del 2026-12-20 en runner `X2-LA03-S01-D01`.

Estado de correccion (gates): `kernel_tests` (tests unitarios de kernels generados frente a referencia) sin evidencia; `golden` (referencia llama.cpp con tokens greedy y top-5 log-probs en prompts cortos y documentos de 1k-32k) sin evidencia; `compare` (salida greedy frente a referencia token a token) sin evidencia; `kl` (proximidad de probabilidades de siguiente palabra frente a una ejecucion f32 del mismo GGUF) descrito pero con resultado truncado en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo documentado: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible en la informacion proporcionada; al ser un GGUF Q4_K_M de 8B, el peso ronda los ~5 GB en disco, pero el paquete no publica el consumo de memoria del preset.
- GPU recomendadas: AMD Strix Halo con ROCm. No se documentan otras GPU.
- Cabe en GPU de consumo: no disponible (el unico hardware medido es Strix Halo).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde `loom-port` `85a695125d`), Lemonade (`lemonade pull loom-draft/ibm-granite-granite-4.2-8b-loom`), o descarga con `loom-fetch huggingface:loom-draft/ibm-granite-granite-4.2-8b-loom:chat --output=granite-4.2-8b`. No aplica vLLM, llama.cpp ni Ollama para este paquete `.loom` (llama.cpp solo se usa como referencia de comparacion con el GGUF original).
- Latencia y throughput: decode 38,4 tok/s en prompt corto, 35,8 tok/s a 2k, 18,1 tok/s a 32k; prefill 1002 tok/s en 1k, 815,2 tok/s en 2k, 341,7 tok/s en 8k, 183,1 tok/s en 16k, 87,4 tok/s en 32k (Strix Halo, 85 W).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Aspecto | `loom-draft/ibm-granite-granite-4.2-8b-loom` | `ibm-granite/granite-4.2-8b-GGUF` | llama.cpp ROCm `b1412` sobre el mismo GGUF |
|---|---|---|---|
| Tipo de artefacto | Paquete Loom (`.loom` + `model.json`) | GGUF original Q4_K_M | Runtime de referencia |
| Parametros | 8B (heredados) | 8B | 8B |
| Contexto | 40.960 tokens (preset) | 40.960 tokens (preset Loom; el GGUF depende del runtime) | 65.536 (`-c 65536`) |
| Decode corto (Strix Halo) | 38,4 tok/s | no disponible | ~38,8 tok/s (Loom -1 %) |
| Prefill 32k | 87,4 tok/s | no disponible | ~672 tok/s (Loom -87 %) |
| Licencia | MIT | MIT (segun este paquete) | no aplica |
| Disponibilidad | Borrador, requiere `loom-serve` compilado | Publico en Hugging Face | Publico |
| Concurrencia | 1 | depende del runtime | `-np 1` en la comparacion |

No se dispone de datos de otros modelos de 8B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte que `hrx-loom` 0.3.0 publicado y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correccion sin verificar: los gates `kernel_tests`, `golden` y `compare` figuran sin evidencia, y el resultado del gate `kl` aparece truncado; no hay garantia publicada de equivalencia numerica con la referencia llama.cpp.
- Prefill mucho mas lento que llama.cpp en contextos largos: -67 % a 8k, -79 % a 16k y -87 % a 32k, lo que penaliza cargas con documentos largos.
- Sin decodificacion especulativa: el GGUF no tiene cabecera MTP ni hay drafter publicado para este modelo.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens por peticion en el preset.
- Sin soporte de imagen ni audio (no aplicable).
- Tool calling, razonamiento y parametros de muestreo sin determinar en la model card.
- Hardware: solo validado en AMD Strix Halo con ROCm; no hay datos para NVIDIA ni para GPU de consumo.
- Sesgos y riesgo de alucinacion: no documentados en este paquete; dependen del modelo base Granite 4.2 8B y de su cuantizacion Q4_K_M.
- Idiomas: no disponibles en la informacion del paquete.
- Licencia MIT declarada en el paquete; conviene verificar los terminos del modelo base IBM Granite 4.2 antes de uso comercial.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (Loom de grabacion de video y Loom de moda) y no aportan informacion tecnica sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ibm-granite-granite-4.2-8b-loom
- Modelo base GGUF: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- `loom-port` (generador): https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50569120244
- `info.json` con medidas en bruto: https://huggingface.co/loom-draft/ibm-granite-granite-4.2-8b-loom/blob/main/info.json
