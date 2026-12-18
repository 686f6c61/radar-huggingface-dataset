# loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom

## Resumen

`loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `ggml-org/Voxtral-Mini-3B-2507-GGUF`, en concreto la cuantizacion `Voxtral-Mini-3B-2507-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso de generacion.

El objetivo no es un modelo nuevo, sino un formato de despliegue alternativo para ejecutar Voxtral Mini 3B (modelo multimodal de Mistral AI, con entrada de audio y vision en su version original) sobre GPUs AMD mediante el stack ROCm/hrx-system, en particular en hardware Strix Halo. Es relevante porque demuestra una via de ejecucion nativa en AMD distinta de llama.cpp, con soporte de API compatible con OpenAI.

Se trata de una publicacion en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas. El repositorio tiene 27 descargas, 0 likes y un tamano declarado de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: Voxtral Mini 3B 2507, familia Mistral) |
| Parametros totales | 3B (segun el nombre del modelo base, Voxtral-Mini-3B-2507) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); el checkpoint GGUF subyacente es `Voxtral-Mini-3B-2507-Q4_K_M.gguf` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Voxtral Mini 3B 2507 ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se detalla es la arquitectura del paquete de despliegue: programas `.loom` generados automaticamente por `loom-port` a partir del GGUF original, acompanados de una tarjeta `model.json` y de un preset de ejecucion (pool de memoria fijo, espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295`).

El paquete se construyo contra ROCm/hrx-system `4804a0259e` con backports de runtime de `loom-port`. No hay innovaciones de entrenamiento documentadas; la innovacion es de infraestructura: un runtime de inferencia para AMD que expone una API compatible con OpenAI y que, segun la model card, alcanza un rendimiento de decodificacion cercano a llama.cpp ROCm en contextos de 2k y 32k tokens.

## Capacidades

- Generacion de texto en conversacion mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y limite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: no aplica.
- Decodificacion especulativa: no aplica (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no determinado en la model card (el modelo upstream Voxtral es de audio, pero el paquete no confirma su disponibilidad).
- Muestreo: no determinado.

## Casos de uso

- Inferencia de chat en GPUs AMD Strix Halo: el paquete esta pensado para servir Voxtral Mini 3B en hardware AMD con ROCm, usando `loom-serve` o Lemonade, como alternativa a llama.cpp ROCm en ese mismo hardware.
- Pruebas de rendimiento comparativo de runtimes: la model card incluye un benchmark reproducible frente a llama.cpp ROCm `b1411` con el mismo GGUF y las mismas prompts, util para evaluar el stack Loom en un runner concreto.
- Despliegue local con API compatible con OpenAI: permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo `/v1/chat/completions` sin cambiar el cliente.
- Evaluacion de contextos largos: con 40.960 tokens por peticion y mediciones de prefill hasta 32k, sirve para experimentar con documentos largos, aunque el prefill cae fuertemente a partir de 8k (386 tok/s a 8k, 114 tok/s a 32k).
- Prototipado de pipelines de audio o vision en el modelo upstream: aunque Loom no soporta imagen y el audio esta "no determinado", el checkpoint base es Voxtral Mini 3B, por lo que el paquete puede usarse como referencia al migrar a otros runtimes que si expongan esas modalidades.
- Integracion en CI para validacion de kernels y correctitud: el paquete incluye gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) pensados para verificar la fidelidad del runtime frente a llama.cpp, aunque en la informacion disponible figuran sin evidencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D04, limite de 85 W), Loom frente a llama.cpp ROCm `b1411` con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 61,4 | -21 % |
| Decode tok/s, contexto 2k | 69,9 | -1 % |
| Decode tok/s, contexto 32k | 31,7 | -2 % |
| Prefill tok/s, documento 2k | 938,6 | -59 % |
| Prefill tok/s, documento 8k | 386,1 | -80 % |
| Prefill tok/s, documento 16k | 215,6 | -86 % |
| Prefill tok/s, documento 32k | 114,4 | -90 % |
| Prefill tok/s, documento 1k | no medido | no medido |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia resumida: mediana de 6 sesiones, Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Roofline no calculado. Medicion del 2026-12-17.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 3B, lo que en la practica supone del orden de 2-3 GB de pesos mas el coste del contexto (hasta 40.960 tokens), no cuantificado en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los benchmarks y la etiqueta `strix-halo`.
- Compatibilidad con GPU consumer: el paquete esta orientado a AMD con ROCm; no se documenta soporte para NVIDIA ni para GPUs consumer concretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que hace falta compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom`).
- Latencia y throughput: decode de 61,4 a 69,9 tok/s en contextos cortos y 2k, 31,7 tok/s a 32k; prefill de 938,6 tok/s a 2k y 114,4 tok/s a 32k, medidos en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom` (este paquete) | 3B | 40.960 tokens | Decode 61,4-69,9 tok/s; prefill 938,6 tok/s a 2k (Strix Halo) | MIT | Hugging Face, runtime draft |
| `ggml-org/Voxtral-Mini-3B-2507-GGUF` (modelo base) | 3B | no disponible | Referencia en llama.cpp ROCm: hasta +21 % en decode corto y hasta +90 % en prefill 32k frente a Loom | MIT (segun este paquete) | Hugging Face |
| llama.cpp ROCm `b1411` sirviendo el mismo GGUF | 3B | 65.536 tokens configurados (`-c 65536`) | Mejor que Loom en todas las filas medidas | MIT | Disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `c78994a957` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la tiene; el soporte de audio figura como "no determinado".
- Tool calling, muestreo y otros parametros de generacion no estan determinados.
- Concurrencia de una sola peticion y limite de 4.096 tokens de salida en el preset.
- Rendimiento de prefill muy inferior a llama.cpp en documentos largos (hasta -90 % a 32k tokens).
- Sin datos de sesgos, alucinacion ni cobertura linguistica en la informacion disponible; el modelo base es de Mistral AI y no se documentan aqui sus limitaciones.
- El repositorio tiene 0.0 GB declarados y solo 27 descargas, lo que sugiere un paquete de nicho sin validacion comunitaria.
- La licencia MIT se declara en el paquete, pero no se detallan las condiciones del modelo base mas alla de esa etiqueta.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Voxtral-Mini-3B-2507-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50093483087): https://github.com/loom-fun/loom-port/actions/runs/50093483087
