# Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom

## Resumen

Paquete de despliegue para GPU AMD Radeon RX 9070 XT (16 GB de VRAM) que permite ejecutar el modelo Gemma 4 12B-it de Google en cuantización Q4_K_M con decodificación especulativa mediante un MTP (Multi-Token Prediction) drafter. Lo publica el usuario Kawlyn bajo el formato `hrx-loom`, un runtime propio para GPUs AMD (`gfx1201`, RDNA4) que carga sin modificar el checkpoint GGUF de `unsloth/gemma-4-12b-it-GGUF` y su drafter `mtp-gemma-4-12b-it.gguf`.

El repositorio no contiene pesos: incluye programas `.loom` y un `model.json` con los orígenes, tamaños y hashes SHA-256 de los archivos descargados automáticamente desde el repositorio upstream fijado en un commit concreto. La ventaja principal es el emparejamiento de Gemma 4 12B con su drafter MTP para reducir la latencia de generación en hardware consumer AMD.

Según los datos del autor, la combinación de Loom con MTP de profundidad 3 reduce el TTFT un 78,6 % y aumenta el rendimiento de decodificación entre un 11,4 % y un 49,9 % frente a `llama.cpp` ROCm `b12973` sobre la misma RX 9070 XT, con salidas idénticas byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con cabeza de decodificacion especulativa MTP (multitoken prediction) en un drafter separado de 465 MB |
| Parametros totales | 12B (modelo base Gemma 4 12B-it; dato nominal, no desglosado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 12.288 tokens de capacidad configurada en el preset `chat-16gb` |
| Tipos de cuantizacion | Q4_K_M para los pesos principales; Q8_0 para el drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT para los archivos `.loom` del paquete; los pesos se rigen por los terminos upstream de Gemma |
| Formato de pesos | GGUF (`gemma-4-12b-it-Q4_K_M.gguf` de 7.121.861.440 B; drafter `mtp-gemma-4-12b-it.gguf` de 465.109.248 B); tokenizer en `tokenizer.json` (15.142.596 B) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B-it, un transformer autoregresivo de 12B parametros de Google, aqui cargado en cuantizacion Q4_K_M (7,12 GB de pesos) junto a un drafter MTP independiente de 465 MB en Q8_0. La innovacion del paquete es el emparejamiento con `llm_as_propose`, que usa el drafter para proponer multiples tokens por paso y verificar la hipotesis, obteniendo la aceleracion de decodificacion.

La compilacion de `hrx-loom 0.3.0` introduce la opcion `SPEC_PROPOSE_SPANS=4`, que libera mas de 3,5 GB de VRAM scratch en `llm_as_propose`, permitiendo configurar `ctx=12288` con `rows=4` dentro de un presupuesto de 15 GB. Los datos de entrenamiento, dataset, tecnicas de alineacion (RLHF/DPO) del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en conversaciones multi-turno con plantilla de chat.
- Modo de razonamiento interno (thinking) activable mediante `chat_template_kwargs.enable_thinking`; el preset lo desactiva por defecto.
- Tool calling / function calling: se valida una llamada `get_weather` en la prueba end-to-end.
- Decodificacion especulativa con MTP de profundidad hasta 3, reduciendo latencia en generacion larga.
- Capacidad de admision de contexto completo: prueba HTTP 200 con prompt de 12.109 tokens y HTTP 400 por encima del limite.
- Streaming mediante Server-Sent Events (SSE).
- Capacidades de vision, audio o multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 12.288 tokens de ventana, sustituyendo sesiones cortas por historiales extensos sin degradacion excesiva.
- Generacion de codigo asistida en local: con tool calling y decodificacion a 178,3 tok/s (codigo) segun el benchmark del autor, es adecuado para asistentes de IDE o agentes en estaciones de trabajo con RX 9070 XT.
- Procesamiento de documentos largos: los ~12k tokens de contexto permiten resumir informes, articulos tecnicos o transcripciones extensas en una sola pasada, con prefill a 3.527 tok/s a 8k.
- Asistentes de razonamiento con thinking controlable: activando o desactivando el modo thinking segun necesite coherencia (tareas complejas) o latencia (consultas simples).
- Pipelines de agentes con function calling: el preset valida tool calling y deteccion de limites de contexto, lo que permite construir agentes de un solo salto y multi-turno en local.
- Despliegue de inferencia privada en AMD: para equipos que requieren confidencialidad y no pueden usar APIs en la nube, el paquete ofrece un stack completamente local sobre GPU RDNA4.
- Evaluacion de decodificacion especulativa: el repositorio sirve como banco de pruebas reproducible para comparar MTP frente a `llama.cpp` ROCm con la misma maquina.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre RX 9070 XT (`gfx1201`, 16 GB), comparando `hrx-loom 0.3.0` con `llama.cpp` ROCm `b12973`:

| Metrica | Loom MTP (depth=3) | Loom (depth=0) | llama.cpp ROCm (n_max=4) |
|---|---:|---:|---:|
| TTFT corto | 29,9 ms | 29,5 ms | 139,7 ms |
| Decodificacion (ensayo, tok/s) | 122,3 | 66,8 | 81,6 |
| Decodificacion (codigo, tok/s) | 178,3 | 66,8 | 134,9 |
| Decodificacion a 2k ctx (tok/s) | 108,2 | 62,3 | 81,4 |
| Decodificacion a 8k ctx (tok/s) | 69,2 | 61,2 | 62,1 |
| Prefill 1k (tok/s) | 3.721,2 | 3.721,5 | 1.518,8 |
| Prefill 2k (tok/s) | 3.831,2 | 3.828,1 | 1.602,6 |
| Prefill 8k (tok/s) | 3.527,5 | 3.519,0 | 1.950,9 |

No se han publicado resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion disponible. Validaciones adicionales: 116/116 tests de kernel pasados en `gfx1201`; equivalencia especulativa exacta byte a byte entre profundidades 2, 3, 4 y 0; comparacion de codigo con `llama.cpp` ROCm idéntica en 933/933 caracteres; Stream-SSE E2E con TTFT de 48,6 ms y 118,8 tok/s.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M suman 7,12 GB y el drafter 465 MB; el preset `chat-16gb` asume un presupuesto de 15.000.000.000 bytes (`--memory_bytes=15000000000`), con slabs de 4 MiB de estado y 64 MiB de pesos.
- GPU recomendada: AMD Radeon RX 9070 XT (gfx1201, RDNA4, 16 GB); la compilacion esta orientada a esa arquitectura.
- Otras GPU AMD de la misma familia: no disponibles en la informacion.
- GPU NVIDIA (A100, H100, RTX 4090, etc.): no soportadas por `hrx-loom`, que usa `amdgpu://` como backend.
- Despliegue: Lemonade Server (`lemonade pull`), `loom-fetch` + `loom-serve` (puerto 8080, workers=8), o `hrx-loom` en modo standalone. Los GGUF son compatibles con `llama.cpp` como alternativa, pero sin las optimizaciones de kernel descritas.
- Latencia y throughput estimados: hasta 178,3 tok/s de decodificacion y 3.831 tok/s de prefill en esta GPU; TTFT de 29,9 ms en corto y 48,6 ms en SSE con Lemonade.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RX 9070 XT, codigo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom MTP (depth=3) | 12B + 465 MB drafter | 12.288 | 178,3 tok/s | MIT (paquete); pesos Gemma | Hugging Face (Kawlyn) |
| Loom (depth=0) | 12B | 12.288 | 66,8 tok/s | igual al anterior | Hugging Face (Kawlyn) |
| llama.cpp ROCm b12973 | 12B | segun config | 134,9 tok/s | misma base | no disponible en esta ficha (referencia del autor) |

Otras alternativas del mismo tamano o tarea no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Solo AMD RDNA4/gfx1201: el paquete `.loom` esta compilado para la RX 9070 XT y el stack `hrx-loom` 0.3.0; no es portable a NVIDIA ni a configuraciones de VRAM inferior a ~15 GB sin reajustar preset.
- Cargador experimental: `hrx-loom 0.3.0` es un runtime joven del autor, con 54 descargas y sin likes; el soporte y la comunidad son reducidos.
- Licencia dual: el codigo del paquete es MIT, pero los pesos de Gemma se rigen por los terminos upstream; conviene revisar las condiciones comerciales de Gemma antes de uso en produccion.
- Contexto maximo de 12.288 tokens en el preset `chat-16gb`; por encima devuelve HTTP 400. No es un modelo de 128k sin recorta.
- Temperatura 0 y `enable_thinking: false` en los benchmarks; con thinking activado la latencia sera mayor y las cifras publicadas no aplican.
- Riesgo de alucinacion: el autor no publica evaluaciones de seguridad, sesgos o fidelidad.
- Idiomas soportados y capacidades multilingues no documentados.
- En sistemas con iGPU y dGPU AMD hay que fijar `HAL_AMD_GPU_ASSIGNMENT` al nodo de render correcto; si se omite sin la dGPU instalada, los drivers pueden elegir otra tarjeta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/gemma-4-12b-it-mtp-q4_k_m-loom
- Modelo base GGUF (upstream): https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Commit fijado: `fc034cfff751157913579611efad8462ac1be606`
- Repositorio con scripts y metodologia: https://github.com/kawlyn/rx9070xt-loom-models
- Informe interactivo de benchmarks: https://lemoncream.paniclab.org/
