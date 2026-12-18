# loom-draft/ggml-org-gemma-4-31B-it-loom

## Resumen

`loom-draft/ggml-org-gemma-4-31B-it-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `gemma-4-31B-it-Q8_0.gguf` de `ggml-org/gemma-4-31B-it-GGUF`, generado con la herramienta `loom-port` (sin LLM en el bucle). No es un modelo nuevo ni un fine-tuning: es un artefacto de distribucion (programas `.loom` y una tarjeta `model.json`) que permite ejecutar el modelo Gemma 4 de 31B en cuantizacion Q8_0 sobre GPUs AMD Strix Halo a traves del runtime hrx-loom.

Su relevancia es de infraestructura: compara el rendimiento de Loom frente a llama.cpp ROCm/Vulkan sobre el mismo GGUF y el mismo hardware, reportando mejoras de hasta un 27 % en prefill de 1k tokens y paridad en decode (6.6 tok/s en prompt corto, 5.7 tok/s con 32k de contexto). Ademas, el paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion y 1 peticion concurrente.

Es un draft runtime: los programas se generaron contra una revision concreta de ROCm/hrx-system y no son servibles por hrx-loom 0.3.0 ni por Lemonade sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4; detalles internos no disponibles) |
| Parametros totales | 31B (segun nombre del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q8_0 (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el checkpoint `gemma-4-31B-it-Q8_0.gguf` generado por `ggml-org` en un formato de ejecucion propio de Loom. La arquitectura subyacente es la de Gemma 4 en variante instruct (31B), de la que no se proporcionan detalles de capas, atencion ni datos de entrenamiento en la informacion disponible. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

La innovacion tecnica del paquete es el propio runtime: `loom-port` genera kernels y programas `.loom` a partir del GGUF, y `loom-serve` los ejecuta sobre `amdgpu://` con dos opciones clave: `completion_spin_ns=4294967295` (espera activa de completions de GPU) y `--pool_backing=fixed` (pool de memoria preasignado). El paquete declara explicitamente que no hay decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto y conversacion multi-turno via API OpenAI-style `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion; salida maxima de 4.096 tokens segun el preset `max_tokens`.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / thinking mode: estado "not determined".
- Sampling: estado "not determined".
- Vision: no soportada por Loom (el modelo upstream la tiene).
- Audio: no soportado por Loom (el modelo upstream lo tiene).
- Concurrencia: 1 peticion concurrente.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutar un modelo de 31B en Q8_0 en hardware Strix Halo con el runtime Loom, ofreciendo paridad o mejora frente a llama.cpp ROCm en prefill.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y 192-341 tok/s de prefill segun el tamano del documento, es adecuado para resumir o extraer informacion de documentos de hasta ~32k tokens en una sola peticion.
- Evaluacion comparativa de runtimes: sirve como referencia reproducible para medir Loom frente a llama.cpp sobre el mismo GGUF y el mismo runner (DevLab Dispatch), con metodologia documentada.
- Prototipado de API compatible con OpenAI: `loom-serve` expone `/v1/chat/completions`, lo que permite integrar el modelo en clientes existentes que hablan ese protocolo sin adaptadores.
- Chat interactivo de baja concurrencia: con 1 peticion concurrente y ~6 tok/s de decode, es adecuado para uso individual interactivo, no para servicios multiusuario.
- Investigacion sobre backends alternativos: util para quien quiera validar kernels generados por `loom-port` frente a implementaciones de referencia, aunque las gates de correctitud no tienen evidencia registrada.

## Benchmarks y rendimiento

Benchmark sobre AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D01), limite de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 6,6 | +0 % |
| Decode, contexto 2k | 6,4 | +3 % |
| Decode, contexto 32k | 5,7 | +0 % |
| Prefill, documento 1k | 326,1 | +27 % |
| Prefill, documento 2k | 340,9 | +25 % |
| Prefill, documento 8k | 302,0 | +11 % |
| Prefill, documento 16k | 253,5 | +5 % |
| Prefill, documento 32k | 192,3 | -3 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguno de los dos motores; margen dentro de +-3 % considerado empate. Roofline no calculada. Gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`): sin evidencia registrada.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (probado en DevLab Dispatch runner X2-LA03-S03-D01, Linux).
- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,1 GB pero el checkpoint Q8_0 de 31B requiere del orden de decenas de GB de memoria unificada, no cuantificado en la informacion.
- GPU recomendadas: Strix Halo con limite de 85 W segun el benchmark; no se reportan resultados en A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el paquete esta orientado a `amdgpu://` via hrx-loom.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port), Lemonade (`lemonade pull`), `loom-fetch`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 6,6 tok/s decode en prompt corto, 5,7 tok/s con 32k de contexto, prefill entre 192 y 341 tok/s segun tamano de documento.

## Comparativa con modelos similares

| Aspecto | Este paquete (Gemma 4 31B, Loom) | Gemma 4 31B GGUF (llama.cpp) | Otros 31B en GGUF |
|---|---|---|---|
| Parametros | 31B | 31B | no disponible |
| Contexto | 40.960 tokens (preset) | 65.536 segun `-c 65536` del benchmark | no disponible |
| Rendimiento | Decode 6,6 tok/s; prefill hasta 341 tok/s | Decode ~6,6 tok/s; prefill hasta ~269 tok/s | no disponible |
| Licencia | MIT | MIT (heredada del base) | no disponible |
| Disponibilidad | Paquete draft, requiere build especifico | Amplia (llama.cpp ROCm/Vulkan) | no disponible |

## Limitaciones y advertencias

- Draft runtime: los programas se generaron contra una revision concreta (`c78994a957` de loom-port, `4804a0259e` de hrx-system) y no son servibles por hrx-loom 0.3.0 ni Lemonade sin compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Vision y audio no soportados por Loom, aunque el modelo upstream si los tiene.
- Concurrencia limitada a 1 peticion concurrente; no apto para servicios multiusuario.
- Tool calling, razonamiento y sampling sin determinar.
- Sin decodificacion especulativa (no hay cabeza MTP ni drafter para este modelo).
- Idiomas soportados no disponibles.
- Contexto de 40.960 tokens en el preset, inferior a los 65.536 usados en el benchmark de llama.cpp.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base Gemma 4 para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-4-31B-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-4-31B-it-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50084700265
