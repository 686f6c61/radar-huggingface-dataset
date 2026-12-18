# loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF cuantizado Q4_0 de Gemma 4 31B instruct, tomado de `lmstudio-community/gemma-4-31B-it-QAT-GGUF`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino una conversion de formato generada con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el GGUF original sobre el runtime `hrx-loom`/`hrx-system` de ROCm, orientado a GPUs AMD (en concreto Strix Halo).

El interes practico es la ejecucion de un modelo de 31B en cuantizacion Q4_0 sobre aceleradores AMD mediante una pila propia (Loom + Lemonade), con una API compatible con OpenAI (`/v1/chat/completions`) y un preset de 40.960 tokens de contexto por peticion. Es un paquete en estado de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

El rendimiento medido en runners Strix Halo a 85 W queda entre un 8 % y un 25 % por debajo del mejor backend de llama.cpp ROCm/Vulkan segun la metrica, con 10,0 tok/s de decodificacion en prompt corto y 8,3 tok/s tras 32k de contexto. El repo ocupa unos 0,1 GB, lo que indica que solo contiene los artefactos de Loom y no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Gemma 4 31B instruct; arquitectura interna no detallada) |
| Parametros totales | 31B (segun el nombre del checkpoint base) |
| Parametros activos | No disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el GGUF base admite contextos de hasta 32k medidos en benchmark |
| Tipos de cuantizacion | Q4_0 (GGUF QAT) |
| Idiomas soportados | No disponible |
| Licencia | MIT (segun metadatos del repo y model card) |
| Formato de pesos | GGUF Q4_0 empaquetado como programa Loom (`.loom` + `model.json`); repo de 0,1 GB |
| Modelo base | `lmstudio-community/gemma-4-31B-it-QAT-GGUF` |
| Runtime | hrx-loom / hrx-system (ROCm), API OpenAI-compatible |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas) ni sobre el proceso de entrenamiento o ajuste. Lo unico documentado es que el paquete envuelve el checkpoint `gemma-4-31B-it-QAT-GGUF` en cuantizacion Q4_0 y que la conversion se genero con `loom-port` en el commit `c78994a957`, compilado contra `ROCm/hrx-system` `4804a0259e` con backports del runtime. El autor indica que no se ha usado ningun LLM en el proceso de generacion del paquete.

La innovacion tecnica del paquete es de infraestructura, no de modelado: kernels generados para AMD (Strix Halo), espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria del preset por adelantado. El modelo base es un checkpoint QAT (quantization-aware training) de Gemma 4 31B instruct; no se detalla en la informacion disponible si hubo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion en el preset de Loom.
- Salida de hasta 4.096 tokens por respuesta.
- Tool calling / function calling: estado "not determined" en la model card; no confirmado.
- Razonamiento / modo thinking: estado "not determined"; no confirmado.
- Razonamiento esfuerzo (reasoning effort): no aplicable en este paquete.
- Decodificacion especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con GPU AMD Strix Halo: el paquete expone una API OpenAI-compatible, de modo que se puede conectar un cliente tipo chat sin adaptar el codigo, siempre que se construya `loom-serve` desde el commit indicado o se espere a una release de hrx-loom que incluya esa revision.
- Procesado de documentos largos de hasta 32k tokens: los benchmarks miden prefill de 159,0 tok/s con 32k de contexto y decodificacion de 8,3 tok/s tras ese contexto, suficiente para resumen o extraccion de informacion en documentos extensos con una sola peticion.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia y datos frente a llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF, util para equipos que quieran decidir entre Loom y llama.cpp en hardware AMD.
- Prototipado de inferencia QAT en Q4_0: al partir de un checkpoint QAT, sirve para validar calidad de cuantizacion Q4_0 en tareas de generacion antes de desplegar en produccion.
- Integracion en pipelines de desarrollo con Lemonade: el flujo `lemonade pull` y `loom-fetch` permite incorporar el modelo a un entorno de desarrollo local, aunque con la caveat de que la version publicada de Lemonade aun no lo sirve.
- Banco de pruebas de kernels personalizados: el repo documenta compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) que permiten a quien desarrolle sobre hrx-system verificar los kernels generados frente a la referencia de llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismos prompts y mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 10,0 | -14 % | — |
| Decode tok/s, contexto 2k | 9,5 | -10 % | — |
| Decode tok/s, contexto 32k | 8,3 | -8 % | — |
| Prefill tok/s, documento 1k | 255,7 | -13 % | — |
| Prefill tok/s, documento 2k | 255,8 | -19 % | — |
| Prefill tok/s, documento 8k | 229,3 | -24 % | — |
| Prefill tok/s, documento 16k | 199,5 | -25 % | — |
| Prefill tok/s, documento 32k | 159,0 | -25 % | — |
| 4 streams, decode agregado tok/s | No medido | — | — |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable | No aplicable |

Notas de metodologia: Loom se sirve con espera activa; llama.cpp usa sus valores por defecto de compilacion mas los argumentos de servidor indicados; sin barrido de ajuste en ninguno de los dos motores. El roofline no se calculo. Medicion del 2026-12-17 en runner X2-LA03-S03-D08, Linux, `hrx-loom loom-serve` del commit `c78994a957` (hrx-system `4804a02`), ejecucion DevLab Dispatch 50154700492.

Compuertas de correccion declaradas en la model card:

| Compuerta | Descripcion | Resultado |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados frente a referencia | Sin evidencia |
| `golden` | Referencia llama.cpp en el mismo GGUF (tokens greedy y top-5 log-probs) | Sin evidencia |
| `compare` | Salida greedy frente a referencia llama.cpp token a token | Sin evidencia |
| `kl` | Cercania de la distribucion del siguiente token | Sin evidencia |

## Requisitos de hardware

- Hardware de referencia: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W de limite de potencia.
- VRAM estimada: no disponible de forma explicita; el checkpoint es de 31B en Q4_0, lo que en la practica exige del orden de 18-20 GB de memoria para pesos mas margen para KV cache de hasta 40k tokens. El repo de 0,1 GB no contiene los pesos.
- GPU recomendadas: AMD Strix Halo (unico hardware con mediciones publicadas en la model card). No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no hay datos publicados; el runtime es ROCm/hrx-system, orientado a AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade. Para este paquete es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo.
- Latencia y throughput: 10,0 tok/s de decode en prompt corto, 8,3 tok/s tras 32k de contexto, prefill de 255,7 tok/s en 1k y 159,0 tok/s en 32k, todo en Strix Halo a 85 W.
- Configuracion de servidor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`; concurrencia de 1 peticion.

## Comparativa con modelos similares

| Aspecto | Loom gemma-4-31B-it-QAT (este paquete) | llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF | Checkpoint original `lmstudio-community/gemma-4-31B-it-QAT-GGUF` |
|---|---|---|---|
| Parametros | 31B | 31B | 31B |
| Contexto | 40.960 tokens por peticion (preset) | Configurable; benchmark con `-c 65536` | Segun runtime |
| Decode tok/s (prompt corto, Strix Halo 85 W) | 10,0 | Hasta ~14 % superior | Depende del runtime |
| Prefill tok/s (32k, Strix Halo 85 W) | 159,0 | Hasta ~25 % superior | Depende del runtime |
| Licencia | MIT (metadatos del repo) | MIT (llama.cpp) | A confirmar en el repo base |
| Formato | Programa Loom (`.loom` + `model.json`) | GGUF | GGUF |
| Estado | Borrador; requiere build especifico de `loom-serve` | Estable | Publicado |
| Vision / audio | No soportado por Loom | Depende del runtime | Soportado por el modelo upstream |

No se dispone de comparativas con otros modelos de 31B en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: las cuatro compuertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp en todas las filas medidas, con margenes de entre -8 % y -25 %.
- Sin soporte de imagen ni audio en Loom, pese a que el modelo upstream si los tiene.
- Tool calling y modo de razonamiento sin determinar; no se pueden asumir en produccion.
- Concurrencia limitada a 1 peticion simultanea en el preset.
- Limite de salida de 4.096 tokens por respuesta en el preset.
- Sin datos de sesgos, alucinacion ni idiomas en la informacion proporcionada.
- Licencia MIT declarada en los metadatos del repo, pero conviene verificar los terminos del checkpoint base `lmstudio-community/gemma-4-31B-it-QAT-GGUF` antes de uso comercial.
- El repo ocupa 0,1 GB: no contiene los pesos completos, solo los artefactos de Loom.
- La medicion se hizo en un unico modelo de hardware (Strix Halo a 85 W); no hay datos extrapolables a otras GPU.

## Enlaces

- Repo Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom
- Modelo base: https://huggingface.co/lmstudio-community/gemma-4-31B-it-QAT-GGUF
- Runtime hrx-system (ROCm/Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch 50154700492: https://github.com/loom-fun/loom-port/actions/runs/50154700492
- Fichero `info.json` del repo (throughput y fuentes de medicion): https://huggingface.co/loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom/blob/main/info.json
