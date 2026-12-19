# loom-draft/ggml-org-Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/ggml-org-Qwen3.6-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Qwen3.6-35B-A3B-GGUF`, concretamente la cuantizacion `Qwen3.6-35B-A3B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y el paquete se ha generado con la herramienta `loom-port`, sin ningun LLM en el bucle de generacion.

El modelo base es un Qwen3.6 de 35B de parametros totales con 3B activos (nomenclatura A3B, indicativa de arquitectura MoE), orientado a inferencia local en hardware AMD mediante el runtime Loom/hrx-system sobre ROCm. La relevancia de este repositorio no esta en el modelo en si, sino en que ofrece una via de ejecucion alternativa a llama.cpp en GPUs AMD Strix Halo, con mediciones publicadas de decode y prefill frente a llama.cpp ROCm.

Se trata de un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de `loom-port` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. El repositorio tiene 0.0 GB declarados, 87 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.6-35B-A3B; nomenclatura A3B sugiere MoE, no confirmado en la informacion) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Pipeline | image-text-to-text (declarado en Hugging Face; la entrada de imagen no esta soportada por Loom) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo unico deducible del nombre es que se trata de un modelo Qwen3.6 de 35B parametros totales con 3B activos, lo que apunta a un transformer con mezcla de expertos (MoE) de activacion dispersa; no hay confirmacion explicita en la model card.

La innovacion tecnica de este repositorio es el propio runtime: `loom-port` genera programas `.loom` a partir del GGUF sin modificarlo, y `loom-serve` los ejecuta sobre ROCm/hrx-system en GPUs AMD. El paquete usa un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU. No se usa decodificacion especulativa en este paquete (el drafter dflash clasificado no esta integrado).

## Capacidades

- Generacion de texto y conversacion via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con 4.096 tokens maximos de salida.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutar el modelo Q4_K_M en hardware AMD con ROCm, sustituyendo a llama.cpp en entornos donde se quiera probar el runtime Loom con el mismo GGUF y las mismas peticiones.
- Evaluacion comparativa de runtimes: sirve para reproducir el benchmark publicado (decode y prefill frente a llama.cpp ROCm b1411) en un runner propio, con prompts cortos y documentos de 1k a 32k tokens.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 1.195,8 tok/s a 32k, es adecuado para resumir o consultar documentos extensos en una unica peticion.
- Chat asistente en estacion de trabajo: la API OpenAI-style permite conectar clientes existentes (curl, SDK de OpenAI) apuntando a `127.0.0.1:8080`, con respuestas de hasta 4.096 tokens.
- Prototipado de integraciones con Lemonade: el paquete se puede descargar con `lemonade pull`, aunque la model card advierte de que las versiones publicadas de Lemonade todavia no pueden servirlo.
- Banco de pruebas de kernels y precision: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para validar los kernels generados frente a llama.cpp y frente a una ejecucion f32 del mismo GGUF.

## Benchmarks y rendimiento

Mediciones publicadas en la model card. Entorno: AMD DevLab Dispatch Strix Halo, limite de potencia de 85 W, Linux, `loom-serve` de `loom-port c78994a957` (hrx-system `4804a02`), comparado con llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts. Valores: mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 58,0 | +1 % | no calculado |
| Decode, contexto 2k | 56,0 | -1 % | no calculado |
| Decode, contexto 32k | 43,8 | -10 % | no calculado |
| Prefill, documento 1k | 1.479,3 | +7 % | no calculado |
| Prefill, documento 2k | 1.706,9 | +20 % | no calculado |
| Prefill, documento 8k | 1.735,6 | +17 % | no calculado |
| Prefill, documento 16k | 1.484,6 | +10 % | no calculado |
| Prefill, documento 32k | 1.195,8 | +2 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate (ruido medido en el mismo runner). llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ningun motor. Los datos brutos y las fuentes de medicion estan en `info.json` del repositorio.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El peso Q4_K_M de un modelo de 35B ronda los 20 GB, pero la model card no publica el consumo medido.
- GPU objetivo: AMD Strix Halo (mediciones en runners AMD DevLab Dispatch, modelo de runner X2-LA03-S01-D04).
- Entorno de ejecucion: ROCm con hrx-system; no se mencionan GPU NVIDIA ni consumer GPU de otra marca.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de `loom-port`), descarga con `loom-fetch` o `lemonade pull`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 58,0 tok/s de decode en prompt corto, 43,8 tok/s a 32k de contexto, y 1.195,8 a 1.735,6 tok/s de prefill segun longitud del documento (Strix Halo a 85 W).
- Memoria: opcion de pool fijo (`--pool_backing=fixed`) que reserva la memoria del preset por adelantado.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3.6-35B-A3B-loom` | 35B totales / 3B activos (segun nombre) | 40.960 tokens | Decode 58,0 tok/s; prefill 1.479,3-1.735,6 tok/s (Strix Halo 85 W) | MIT | Hugging Face, runtime draft |
| `ggml-org/Qwen3.6-35B-A3B-GGUF` | 35B totales / 3B activos (segun nombre) | no disponible | No aplica (checkpoint GGUF) | MIT (heredada) | Hugging Face |
| llama.cpp ROCm `b1411` con el mismo GGUF | 35B totales / 3B activos (segun nombre) | 65.536 tokens configurados (`-c 65536`) | Referencia del benchmark: margenes de -10 % a +1 % frente a Loom en decode y de -20 % a -2 % en prefill | MIT (heredada) | Repositorio llama.cpp |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port c78994a957` y hrx-loom 0.3.0 ni Lemonade pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la soporta y el pipeline declarado en Hugging Face es image-text-to-text.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens maximos de salida, lo que restringe escenarios de servidor con multiples usuarios.
- Rendimiento inferior a llama.cpp en decode con contexto largo (-10 % a 32k), aunque superior en prefill (+2 % a +20 %).
- Tool calling, modo thinking y muestreo no determinados: no se puede asumir su funcionamiento en produccion.
- Licencia MIT del paquete; las condiciones del modelo base deben verificarse en su repositorio de origen.
- Riesgo de alucinacion y sesgos: no disponible; la model card no documenta evaluaciones de calidad del modelo.
- Repositorio con 0.0 GB declarados y 0 likes: el tamano real de los artefactos no es verificable desde la informacion disponible.
- Los resultados de busqueda web devueltos corresponden a productos no relacionados (Loom de grabacion de video, Loom de ropa), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.6-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50090652971
