# loom-draft/unsloth-Qwen3.5-4B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-4B-MTP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-4B-MTP-GGUF`, en concreto la variante cuantizada `Qwen3.5-4B-UD-Q4_K_XL.gguf`. El modelo subyacente es Qwen3.5-4B-MTP, un transformer de 4.000 millones de parametros de la familia Qwen3.5, y este repositorio no contiene pesos nuevos sino una adaptacion del runtime para ejecutarlo en GPU AMD mediante el stack Loom/hrx-system.

El paquete esta orientado a AMD Strix Halo (APU con memoria unificada) y su interes practico es que ofrece una alternativa de inferencia al backend ROCm de llama.cpp con un rendimiento comparable o superior en prefill. El autor publica mediciones en Strix Halo a 85 W: 61,1 tok/s de decode en prompt corto y hasta 2.437 tok/s de prefill con documentos de 2k tokens, con un margen de +44 % frente al mejor llama.cpp en prefill de 1k y de -4 % en decode.

Es relevante ahora porque demuestra que el ecosistema Loom ya puede servir modelos GGUF de Qwen3.5 en hardware AMD consumer/APU, si bien se trata de un runtime en estado de borrador (draft) que requiere compilar `loom-serve` desde un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), variante MTP (multi-token prediction) segun el nombre del checkpoint base; detalles no disponibles |
| Parametros totales | 4B (segun el identificador del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base puede soportar mas, no disponible |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente; solo indica que se trata de un port del GGUF `Qwen3.5-4B-UD-Q4_K_XL.gguf` de Unsloth. Por el identificador se infiere que es un transformer de la familia Qwen3.5 con 4B de parametros y una cabeza o variante MTP (multi-token prediction), pero no hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas concretas.

La contribucion tecnica de este repositorio es el propio port: los programas `.loom` se generaron con `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system `cffb8e5e85` con backports del runtime. El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) y permite ajustar el comportamiento del runtime con opciones como `completion_spin_ns=4294967295` (espera activa de completions de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificacion especulativa activada: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto en chat multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable (sin drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de chat local en equipos con APU AMD Strix Halo: el modelo se sirve con `loom-serve` o Lemonade y responde por `/v1/chat/completions` con hasta 40.960 tokens de contexto, suficiente para conversaciones largas y documentos extensos en un solo equipo sin GPU dedicada.
- Procesamiento de documentos largos en local: el prefill de 1k a 8k tokens alcanza entre 2.246 y 2.437 tok/s en Strix Halo, por lo que resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens es viable en un flujo interactivo.
- Prototipado de aplicaciones con API OpenAI: al exponer un endpoint compatible, se puede apuntar cualquier SDK de OpenAI al servidor local para desarrollar y probar integraciones sin coste de API ni salida de datos.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye metodologia y mediciones reproducibles (run de DevLab Dispatch) que sirven para comparar rendimiento de prefill y decode en el mismo hardware y el mismo GGUF.
- Inferencia privada en el borde: al ejecutarse integramente en el dispositivo con un GGUF Q4_K_XL de 4B, encaja en escenarios donde los datos no pueden salir de la maquina (sanidad, legal, documentacion interna).
- Generacion de codigo asistida en local: un modelo de 4B con contexto de 40k puede usarse como autocompletado o asistente en editores con integracion via API, siempre que las capacidades de tool calling se validen antes (no determinadas en la model card).
- Banco de pruebas para desarrolladores de kernels: el repositorio documenta gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) que permiten a quien adapte el runtime verificar sus kernels contra la referencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica mediciones de rendimiento del runtime en AMD Strix Halo (DevLab Dispatch runners, limite de 85 W), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 61,1 | -4 % |
| Decode tok/s, contexto 2k | 59,1 | -4 % |
| Decode tok/s, contexto 32k | 45,4 | -4 % |
| Prefill tok/s, documento 1k | 2.396,6 | +44 % |
| Prefill tok/s, documento 2k | 2.437,0 | +37 % |
| Prefill tok/s, documento 8k | 2.246,7 | +25 % |
| Prefill tok/s, documento 16k | 1.818,8 | +9 % |
| Prefill tok/s, documento 32k | 1.288,1 | -11 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia resumida: mismos prompts, mismo runner y mismo GGUF en ambos motores; valores medianos de 3 sesiones; sin barrido de tuning en ninguno de los dos; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Medicion del 2026-12-20 en Strix Halo (runner X2-LA03-S01-D07), Linux, hrx-loom `loom-serve` del commit `85a695125d`. Un margen dentro de ±3 % se considera empate.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_XL de 4B ocupa del orden de 2,5-3 GB de pesos, pero el autor no publica cifra de memoria. En Strix Halo se usa memoria unificada con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners de AMD DevLab Dispatch a 85 W.
- GPU consumer: no hay datos para RTX 4090 ni otras GPU NVIDIA; el runtime Loom esta orientado a AMD (ROCm/hrx-system).
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-4B-MTP-loom`) y `loom-fetch` para descargar el paquete. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: decode de 61,1 tok/s con prompt corto, 59,1 tok/s a 2k de contexto y 45,4 tok/s a 32k; prefill de 2.396,6 tok/s a 1k, 2.437,0 tok/s a 2k, 2.246,7 tok/s a 8k, 1.818,8 tok/s a 16k y 1.288,1 tok/s a 32k, todo en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-4B-MTP-loom` | 4B | 40.960 tokens (preset Loom) | MIT | Paquete Loom para AMD Strix Halo; runtime en estado draft |
| `unsloth/Qwen3.5-4B-MTP-GGUF` | 4B | no disponible | MIT (heredada) | GGUF base sin modificar; ejecutable en llama.cpp y otros motores GGUF |
| Qwen3.5-4B (modelo original) | 4B | no disponible | MIT (heredada) | Pesos originales; soporta entrada de imagen, no disponible en Loom |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 4B | 65.536 tokens configurados (`-c 65536`) | MIT | Referencia de rendimiento usada por el autor: -4 % en decode, hasta +44 % peor en prefill de 1k |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y rendimiento del motor.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra ROCm/hrx-system `cffb8e5e85` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctitud no verificada: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado, por lo que no se aprovecha la variante MTP del checkpoint.
- Concurrencia limitada a 1 peticion simultanea en el preset; la fila de 4 streams no tiene medicion registrada.
- Capacidades sin determinar: tool calling, modo thinking y parametros de muestreo no estan confirmados; no deben asumirse en produccion sin validacion previa.
- Sin soporte de imagen en Loom aunque el modelo upstream si la soporta.
- Idiomas soportados no disponibles; no hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue.
- Licencia MIT: permite uso comercial, pero al derivar de un modelo Qwen conviene revisar las condiciones del checkpoint base.
- Rendimiento medido unicamente en AMD Strix Halo a 85 W; no hay datos para GPU dedicadas NVIDIA o AMD de escritorio.
- La cuantizacion Q4_K_XL introduce perdida de precision respecto al modelo en f32; no se publican evaluaciones de calidad tras cuantizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-4B-MTP-loom
- GGUF base: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de medicion en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50677143836
