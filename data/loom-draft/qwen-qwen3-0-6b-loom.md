# loom-draft/Qwen-Qwen3-0.6B-loom

## Resumen

`loom-draft/Qwen-Qwen3-0.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-0.6B-GGUF` en cuantizacion Q8_0. No es un modelo nuevo ni un fine-tune de pesos: es una portabilidad del modelo base de Qwen (0,6 mil millones de parametros, arquitectura transformer densa con modo de razonamiento) al runtime Loom, orientado a GPUs AMD mediante ROCm/hrx-system, con foco declarado en el silicio Strix Halo.

El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso. Su relevancia es de infraestructura mas que de modelado: demuestra la ejecucion del GGUF original sobre un runtime alternativo a llama.cpp con una API compatible con OpenAI (`/v1/chat/completions`), y publica mediciones comparativas de decode y prefill frente a llama.cpp ROCm en Strix Halo a 85 W.

Se trata de un borrador de runtime: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas, y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repo ocupa 0,0 GB y registra 41 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B; no se detalla en la informacion disponible) |
| Parametros totales | 0,6 mil millones (segun el identificador del modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base soporta contexto mayor, no cuantificado aqui |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF Q8_0 empaquetado como programas `.loom` + `model.json` |
| Modelo base | Qwen/Qwen3-0.6B-GGUF (`Qwen3-0.6B-Q8_0.gguf`) |
| Runtime | Loom sobre ROCm/hrx-system (loom-port `c78994a957`, hrx-system `4804a0259e`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Decodificacion especulativa | no aplica (sin cabeza MTP en el GGUF ni drafter publicado) |
| Entrada de imagen / audio | no aplica |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: reproduce el checkpoint `Qwen3-0.6B-Q8_0.gguf` de Qwen, un transformer denso de 0,6 B de parametros con modo de razonamiento (etiquetas think en la familia Qwen3). La contribucion tecnica esta en la capa de ejecucion: `loom-port` traduce el grafo del GGUF a programas `.loom` y kernels generados, que se ejecutan sobre el runtime `hrx-system` con backend ROCm para GPUs AMD. No hay datos en la informacion proporcionada sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de atencion del modelo base; corresponden a la model card de Qwen3-0.6B, no a este repo.

En el plano del runtime, el preset expone dos opciones relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo y es la configuracion usada en las mediciones), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. El paquete no incluye cabezas MTP ni drafter, por lo que la decodificacion especulativa queda fuera de alcance.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento en modo thinking, heredado de la familia Qwen3 (la model card lo marca como "not determined" en el runtime Loom).
- Tool calling / function calling: marcado como "not determined" en la tabla de features del paquete.
- Contexto de hasta 40.960 tokens por peticion, con una sola peticion concurrente.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Capacidades multilingues: no disponibles en la informacion del repo (dependen del modelo base Qwen3-0.6B).
- Sin soporte de vision, audio ni decodificacion especulativa (marcados como "not applicable").
- Muestreo: marcado como "not determined".

## Casos de uso

- Evaluacion de runtimes alternativos en AMD: comparar el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF Q8_0 en Strix Halo, usando las metricas de decode y prefill ya publicadas como linea base.
- Pruebas de integracion con Lemonade: validar el flujo `lemonade pull loom-draft/Qwen-Qwen3-0.6B-loom` una vez que una release de `hrx-loom` incluya el commit requerido, para comprobar compatibilidad de API y formato de paquete.
- Desarrollo de kernels y compiladores: usar los programas `.loom` generados como caso de prueba reproducible para validar `kernel_tests`, `golden`, `compare` y `kl`, las cuatro puertas de correccion que la model card declara sin evidencia todavia.
- Asistente conversacional ligero en local: con 0,6 B de parametros y Q8_0, el modelo cabe holgadamente en una iGPU o GPU de gama media y puede servir respuestas cortas (hasta 4.096 tokens) en un unico flujo.
- Procesado de documentos de hasta 40k tokens: el preset admite ventana de 40.960 tokens, util para resumen o extraccion sobre textos largos en un entorno de un solo usuario.
- Banco de pruebas de inferencia en CI: el servidor `loom-serve` expone HTTP en `127.0.0.1:8080`, lo que permite automatizar peticiones `curl` en pipelines de integracion continua para detectar regresiones de rendimiento o de salida.
- Referencia para portar otros GGUF: el flujo `loom-port` sin LLM en el bucle sirve como plantilla para empaquetar otros checkpoints de la familia Qwen3 en formato Loom.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts. Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 6 sesiones (3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto). Margen dentro de +-3 % se considera empate.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| decode tok/s, prompt corto | 225,9 | +5 % | no calculado |
| decode tok/s, contexto 2k | 189,1 | +10 % | no calculado |
| decode tok/s, contexto 32k | 42,9 | -11 % | no calculado |
| prefill tok/s, documento 1k | 10.201,2 | -17 % | no calculado |
| prefill tok/s, documento 2k | 10.614,2 | -8 % | no calculado |
| prefill tok/s, documento 8k | 6.683,6 | -13 % | no calculado |
| prefill tok/s, documento 16k | 4.929,2 | +6 % | no calculado |
| prefill tok/s, documento 32k | 3.369,6 | +19 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

El roofline no se calculo. La medicion se realizo el 2026-12-18 en un runner X2-LA03-S02-D04 con hrx-loom `loom-serve` del commit `c78994a957` (hrx-system `4804a02`). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 0,6 B de parametros en Q8_0, los pesos rondan los 0,6-0,7 GB, mas el pool de memoria del preset Loom y la cache KV para 40.960 tokens, que no se cuantifica en la informacion.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unico dispositivo con mediciones publicadas; el backend es ROCm via `amdgpu://`.
- GPU recomendadas: no se listan A100, H100 ni RTX 4090 en la documentacion; el paquete esta orientado a AMD con ROCm.
- Cabe en GPU de consumo: si, por tamano de pesos, aunque el runtime Loom solo se ha validado en Strix Halo en la informacion disponible.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el preset, y Lemonade (`lemonade pull`) cuando la release lo soporte. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 225,9 tok/s de decode en prompt corto y 189,1 tok/s con 2k de contexto; prefill entre 3.369,6 y 10.614,2 tok/s segun longitud del documento, en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Rendimiento | Licencia |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-0.6B-loom | 0,6 B (Q8_0) | 40.960 tokens (preset) | `.loom` + `model.json`, Loom/ROCm | decode 225,9 tok/s (corto), prefill 10.201 tok/s (1k) en Strix Halo | MIT |
| Qwen/Qwen3-0.6B-GGUF | 0,6 B | no disponible en la informacion | GGUF, llama.cpp | linea base de la comparativa anterior (margenes de -17 % a +19 % frente a Loom) | no disponible en la informacion |
| llama.cpp ROCm b1411 sobre el mismo GGUF | 0,6 B | 65.536 configurado (`-c 65536`) | GGUF, llama.cpp ROCm | referencia; Loom gana en decode corto/2k y prefill 16k/32k, pierde en prefill 1k-8k y decode 32k | no disponible en la informacion |

No hay datos en la informacion disponible para comparar con otros modelos de 0,6 B (por ejemplo, alternativas de la misma categoria de tamano) en calidad, contexto o licencia.

## Limitaciones y advertencias

- Borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con los backports de runtime.
- Correccion sin evidencia: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por defecto.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Rendimiento dependiente del hardware: todas las cifras son de Strix Halo a 85 W; no hay mediciones en otras GPUs AMD ni en NVIDIA.
- El paquete no modifica pesos, por lo que hereda los sesgos, el riesgo de alucinacion y las limitaciones idiomaticas del modelo base Qwen3-0.6B, no documentadas en este repo.
- Licencia MIT declarada en el repo; conviene verificar la licencia del checkpoint base Qwen3-0.6B antes de uso comercial, ya que no se detalla en la informacion disponible.
- El repo ocupa 0,0 GB y tiene 41 descargas y 0 likes: es un artefacto de borrador con validacion comunitaria practicamente nula.
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a una marca de ropa homonima, no al runtime Loom de ROCm; no aportan informacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-0.6B-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50231586077
- Fichero de metricas crudas: https://huggingface.co/loom-draft/Qwen-Qwen3-0.6B-loom/blob/main/info.json
