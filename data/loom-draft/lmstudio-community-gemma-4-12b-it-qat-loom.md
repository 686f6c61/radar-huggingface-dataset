# loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para ejecutar el checkpoint GGUF cuantizado `gemma-4-12B-it-QAT-Q4_0.gguf` de `lmstudio-community/gemma-4-12B-it-QAT-GGUF` sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`. Lo publica el usuario `loom-draft` dentro del ecosistema Loom, una alternativa a llama.cpp orientada especificamente a aceleradores AMD (en este caso Strix Halo). El modelo subyacente es Gemma 4 12B instruction-tuned con cuantizacion consciente de cuantizacion (QAT) en Q4_0.

El interes de este repositorio no esta en el modelo en si (que procede de Google y de la conversion GGUF de LM Studio), sino en la ruta de ejecucion: demuestra un servidor compatible con la API OpenAI (`/v1/chat/completions`) que sirve el GGUF sin modificar sobre hardware AMD, con mediciones publicas de throughput frente a llama.cpp ROCm. Es relevante ahora porque el ecosistema de inferencia en AMD esta fragmentado y Loom propone una via de despliegue con benchmarks reproducibles por commit.

El paquete esta marcado por el propio autor como **draft runtime**: los programas se generaron con `loom-port` commit `c78994a957` contra `ROCm/hrx-system` `4804a0259e`, y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlos sin recompilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base; Gemma 4 12B, transformer decoder-only segun el modelo subyacente) |
| Parametros totales | 12B (segun el nombre del modelo: `gemma-4-12B-it-QAT`) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); llama.cpp configurado con `-c 65536` en el benchmark |
| Tipos de cuantizacion | Q4_0 (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT (etiqueta del repo y de la model card) |
| Formato de pesos | GGUF (`gemma-4-12B-it-QAT-Q4_0.gguf`), empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (el peso se descarga via `loom-fetch`, no se almacena en el repo) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base ni su proceso de entrenamiento; solo indica que el punto de partida es el GGUF `gemma-4-12B-it-QAT-Q4_0.gguf` publicado por `lmstudio-community`, sin modificaciones ("unmodified GGUF checkpoint"). El sufijo QAT indica que el checkpoint se ha entrenado con cuantizacion consciente de cuantizacion, de modo que la version Q4_0 conserva mejor la calidad que una cuantizacion post-entrenamiento equivalente; no se aportan detalles sobre el dataset, el numero de tokens ni si hubo RLHF o DPO.

La innovacion tecnica del paquete es el propio runtime: `loom-port` (commit `c78994a957`) genera kernels y programas `.loom` a partir del GGUF sin bucle de LLM, compilados contra `ROCm/hrx-system` `4804a0259e`. El servidor `loom-serve` expone la API y ofrece dos opciones relevantes para el rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de usar backing elastico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica en las mediciones.

## Capacidades

- Generacion de texto conversacional con plantilla de chat instruction-tuned (`gemma-4-12B-it`).
- Servidor compatible con la API OpenAI: endpoint `/v1/chat/completions` en `http://127.0.0.1:8080`.
- Ventana de contexto de 40.960 tokens por peticion en el preset de Loom (el benchmark de llama.cpp usa 65.536).
- Limite de salida de 4.096 tokens por peticion.
- Concurrencia de 1 peticion simultanea (no apto para servir multi-cliente sin escalado horizontal).
- Tool calling / function calling: estado "not determined" en la tabla de features del autor.
- Modo razonamiento / thinking: estado "not determined" en la tabla de features del autor.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo: estado "not determined".
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter publicado para este modelo).

## Casos de uso

- **Asistente conversacional local en estaciones de trabajo AMD**: servir el modelo con `loom-serve` en una maquina con GPU AMD Strix Halo y consumir el endpoint `/v1/chat/completions` desde un cliente compatible con OpenAI, con 40.960 tokens de contexto por peticion y salida de hasta 4.096 tokens.
- **Procesamiento de documentos largos en local**: el prefill medido llega a 435,8 tok/s con prompts de 32k tokens, lo que permite resumir o extraer informacion de documentos de decenas de miles de tokens sin salir del equipo.
- **Evaluacion de runtimes de inferencia en AMD**: el paquete incluye metodologia y resultados frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) con el mismo GGUF, el mismo runner y los mismos prompts, por lo que sirve como banco de pruebas reproducible para comparar motores en Strix Halo.
- **Integracion en pipelines tipo Lemonade**: `lemonade pull loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom` permite distribuir el modelo como artefacto de un gestor de modelos local, util en despliegues internos donde no se quiere depender de servicios en la nube.
- **Prototipado de agentes de un solo hilo**: con 1 peticion concurrente y contexto de 40k, es adecuado para prototipos de agentes secuenciales (planificar, ejecutar, revisar) en los que el cuello de botella no es la concurrencia; conviene validar antes el soporte real de tool calling, que el autor marca como no determinado.
- **Desarrollo y depuracion de kernels Loom**: los programas `.loom` generados y el `model.json` permiten a desarrolladores del ecosistema Loom probar cambios en `hrx-system` sobre un modelo de 12B realista en Q4_0, con gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) documentados en la tarjeta.

## Benchmarks y rendimiento

Mediciones publicadas por el autor el 2026-12-17 en runners AMD DevLab Dispatch Strix Halo (identificador X2-LA03-S04-D08), limite de potencia de 85 W, Linux, `loom-serve` de `loom-port c78994a957` (hrx-system `4804a02`). Comparacion contra llama.cpp ROCm `llamacpp-rocm/b1411` con los mismos prompts y argumentos `-ngl 99 -cram 0 -c 65536 -np 1`. Valores mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 25,7 | -9 % | no disponible |
| Decode tok/s, contexto 2k | 24,5 | -4 % | no disponible |
| Decode tok/s, contexto 32k | 17,0 | -26 % | no disponible |
| Prefill tok/s, documento 1k | 721,3 | -1 % | no disponible |
| Prefill tok/s, documento 2k | 723,3 | -7 % | no disponible |
| Prefill tok/s, documento 8k | 643,3 | -16 % | no disponible |
| Prefill tok/s, documento 16k | 554,9 | -20 % | no disponible |
| Prefill tok/s, documento 32k | 435,8 | -23 % | no disponible |
| 4 streams, decode agregado tok/s | no medido | — | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no disponible |

Notas de metodologia: margen = (Loom / max(ROCm, Vulkan) - 1) × 100 %; un margen dentro de ±3 % se considera empate. Loom sirve el preset incluido en el paquete con espera activa; llama.cpp con sus valores por defecto de build mas los argumentos de servidor indicados. Sin barrido de tuning en ninguno de los dos motores. El roofline no se calculo. Los resultados de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la tarjeta.

## Requisitos de hardware

- **VRAM estimada**: no se publica cifra explicita. Con 12B parametros en Q4_0 (aproximadamente 4 bits por peso) el peso ronda los 6-7 GB, mas KV cache para 40.960 tokens de contexto; el preset de Loom reserva un pool de memoria fijo (`--pool_backing=fixed`) cuyo tamano no se detalla.
- **GPU objetivo**: AMD Strix Halo (APU con memoria unificada), validado en runners AMD DevLab Dispatch. El comando de ejemplo usa `--device=amdgpu://`.
- **GPU recomendadas**: no hay lista publicada; el unico hardware con mediciones es Strix Halo a 85 W. No se han publicado resultados para A100, H100 ni RTX 4090.
- **Consumer GPU**: no confirmado. El runtime es especifico de AMD via `hrx-loom`/ROCm; no se documenta soporte para GPUs NVIDIA.
- **Opciones de despliegue**: `loom-serve` (requiere compilar desde `loom-port c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` mientras no haya release de hrx-loom con esa revision) o Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom`). El GGUF original tambien puede servirse con llama.cpp, vLLM u Ollama, pero entonces no se usa el runtime Loom.
- **Latencia y throughput**: 25,7 tok/s de decode en prompt corto, 17,0 tok/s con 32k de contexto, prefill de 721,3 tok/s con 1k y 435,8 tok/s con 32k. Concurrencia limitada a 1 peticion; no hay medicion de 4 streams.
- **Requisito de CPU**: la configuracion medida usa espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en GPU; en equipos con pocos nucleos habria que reevaluar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom` | 12B | 40.960 (preset Loom) | `.loom` + GGUF Q4_0, runtime `loom-serve` | MIT | Draft runtime; solo AMD; 1 peticion concurrente; sin vision ni audio en Loom |
| `lmstudio-community/gemma-4-12B-it-QAT-GGUF` | 12B | no disponible en la informacion | GGUF Q4_0, servible con llama.cpp, Ollama, LM Studio | MIT (segun este repo) | Modelo base exacto del paquete Loom; conserva vision y audio si el runtime lo soporta |
| llama.cpp ROCm `b1411` con el mismo GGUF | 12B | 65.536 (`-c 65536`) | GGUF, servidor llama.cpp | MIT (del modelo) | Referencia de rendimiento del benchmark; supera a Loom entre un 1 % y un 26 % segun la metrica |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni de comparativas con otros modelos de 12B en la informacion proporcionada.

## Limitaciones y advertencias

- **Runtime en estado draft**: los programas se generaron contra una revision concreta de `hrx-system`; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos sin recompilar `loom-serve` desde el commit `c78994a957`. No es un artefacto listo para produccion sin ese paso.
- **Sin evidencia de correccion**: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- **Rendimiento inferior a llama.cpp**: Loom pierde entre un 4 % y un 26 % en decode y entre un 1 % y un 23 % en prefill frente al mejor backend de llama.cpp en el mismo hardware; la brecha crece con la longitud de contexto.
- **Concurrencia de 1 peticion**: no apto para servir a varios usuarios simultaneos sin desplegar varias instancias.
- **Capacidades multimodales deshabilitadas**: el modelo upstream admite imagen y audio, pero Loom no los soporta en este paquete.
- **Tool calling y modo razonamiento sin determinar**: el autor no ha verificado si funcionan; no deben asumirse en disenos de agentes.
- **Licencia**: el repo declara MIT, pero la licencia del modelo Gemma subyacente no se detalla en la informacion disponible; conviene verificar los terminos de Gemma antes de uso comercial.
- **Hardware restringido**: solo hay evidencia en AMD Strix Halo; no hay datos para NVIDIA ni para GPUs discretas AMD.
- **Sesgos y alucinaciones**: no se publica informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- **Idiomas**: no se especifican los idiomas soportados.
- **Resultados de busqueda web no relevantes**: las busquedas devolvieron resultados sobre Loom (la herramienta de grabacion de video) y la marca de ropa Loom, sin relacion con este runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-12B-it-QAT-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-12B-it-QAT-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50148920670
