# loom-draft/agentionai-Qwen3.8-27B-AP-loom

## Resumen

`loom-draft/agentionai-Qwen3.8-27B-AP-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `agentionai/Qwen3.8-27B-AP-GGUF`, en concreto el fichero `Qwen3.8-27B-AP-Q4_K_XL.gguf`. No es un modelo nuevo ni un fine-tuning: es una conversion del GGUF a programas `.loom` y una tarjeta `model.json` generadas con la herramienta `loom-port` (sin LLM en el bucle), orientadas a ejecutar inferencia sobre GPU AMD Strix Halo (APU con memoria unificada).

El interes practico es que permite servir un modelo de 27.000 millones de parametros en cuantizacion Q4_K_XL sobre hardware Strix Halo mediante una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion y 1 peticion concurrente. El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo runner (AMD DevLab Dispatch, limite de 85 W), con margenes de entre +1 % y +17 % en prefill y entre -5 % y +2 % en decode.

La ficha describe el paquete tal como se publica: es un runtime en estado de borrador (draft), con pruebas de correctitud sin evidencia registrada, y con capacidades como tool calling o modo razonamiento marcadas como no determinadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.8-27B-AP; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (GGUF de origen); no se listan otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.8-27B-AP-Q4_K_XL.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `agentionai/Qwen3.8-27B-AP-GGUF` |
| Runtime | Loom / hrx-loom 0.3.0 (con backports de `loom-port` commit `c78994a957`) |
| API | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Decodificacion especulativa | no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo) |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la soporta) |
| Entrada/salida de audio | no aplicable |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `agentionai/Qwen3.8-27B-AP`: no se indica si es un transformer denso, un MoE, un hibrido o un SSM, ni el numero de capas, cabezas de atencion, dimension de embedding o tipo de atencion. Tampoco se documentan datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas del modelo upstream.

Lo que si documenta la model card es la capa de despliegue: `loom-port` (commit `c78994a957`) genera programas `.loom` y un `model.json` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime. El paquete se sirve con `loom-serve` y expone una API compatible con OpenAI. Las mediciones se realizaron con `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con prefill medido hasta documentos de 32.000 tokens.
- Salida de hasta 4.096 tokens por peticion (limite del preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no determinado en la informacion proporcionada.
- Razonamiento / modo thinking: no determinado; el estado de `reasoning` y `reasoning effort` figura como "not determined".
- Muestreo: no determinado.
- Vision: no soportada por Loom, aunque el modelo upstream si tiene capacidad de entrada de imagen.
- Audio: no aplicable.
- Multilingue: no disponible (no se listan idiomas soportados).

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete permite servir un modelo de 27B en Q4_K_XL en una APU AMD con memoria unificada, con 40.960 tokens de contexto por peticion, mediante un endpoint compatible con OpenAI al que se puede apuntar cualquier cliente existente.
- Procesamiento de documentos largos: con prefill medido de 312,4 tok/s en documentos de 32.000 tokens y 357,9 tok/s en 16.000 tokens, es adecuado para tareas de resumen, extraccion o preguntas sobre documentos extensos en un unico turno.
- Prototipado de aplicaciones de chat: la API `/v1/chat/completions` permite integrar el modelo con clientes y frameworks que hablan el protocolo de OpenAI sin adaptadores especificos, usando `lemonade pull` o `loom-fetch` para la descarga.
- Evaluacion comparativa de motores de inferencia: el paquete incluye datos de rendimiento frente a llama.cpp ROCm en el mismo runner y los mismos prompts, util para decidir entre Loom y llama.cpp en hardware Strix Halo.
- Despliegue en entornos con restriccion de memoria: la cuantizacion Q4_K_XL reduce la huella del modelo de 27B y el preset usa `--pool_backing=fixed` para reservar memoria de forma determinista, lo que ayuda a evitar picos de asignacion en produccion.
- Pruebas de integracion de runtimes en desarrollo: al ser un paquete draft con `loom-serve` construido desde un commit concreto, sirve para validar pipelines de portado de GGUF a Loom antes de que las versiones estables de hrx-loom incluyan esa revision.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D06), Linux, limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF, mismo runner, mismos prompts y argumentos `-ngl 99 -cram 0 -c 65536 -np 1`. Valores: mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 12,8 | +2 % |
| Decode, contexto de 2k | 12,6 | +1 % |
| Decode, contexto de 32k | 10,6 | -5 % |
| Prefill, documento de 1k | 385,2 | +16 % |
| Prefill, documento de 2k | 403,1 | +17 % |
| Prefill, documento de 8k | 394,0 | +14 % |
| Prefill, documento de 16k | 357,9 | +7 % |
| Prefill, documento de 32k | 312,4 | +1 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate por ruido del mismo runner. Loom se cronometra desde el cliente y llama.cpp desde su servidor. Sin drafting en ambos motores. Medido el 2026-12-17 con `loom-serve` de `loom-port c78994a957` (hrx-system `4804a02`). Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 27B parametros en Q4_K_XL y se ejecuta sobre AMD Strix Halo con memoria unificada, con `--pool_backing=fixed` para reservar el pool de memoria de antemano.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners AMD DevLab Dispatch con limite de 85 W.
- Compatibilidad con GPU consumer: no disponible; no se documenta soporte para RTX 4090, A100, H100 ni otras GPU fuera del ecosistema ROCm/Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/agentionai-Qwen3.8-27B-AP-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 12,8 tok/s en prompt corto, 12,6 tok/s a 2k de contexto y 10,6 tok/s a 32k; prefill de 385,2 a 403,1 tok/s en documentos de 1k-2k y 312,4 tok/s en 32k (Strix Halo a 85 W).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/agentionai-Qwen3.8-27B-AP-loom` (este paquete) | 27B (Q4_K_XL) | 40.960 tokens por peticion | 12,8 tok/s decode corto; 385-403 tok/s prefill 1k-2k (Strix Halo, 85 W) | MIT | Hugging Face, runtime Loom draft |
| `agentionai/Qwen3.8-27B-AP-GGUF` (modelo base) | 27B (GGUF) | no disponible | no disponible | MIT (heredada) | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF | 27B (Q4_K_XL) | 65.536 tokens (`-c 65536`) | Referencia de la comparativa: Loom queda entre -5 % y +2 % en decode y entre +1 % y +17 % en prefill | MIT (del modelo) | Repositorio llama.cpp |

No se dispone de datos de comparativas frente a otros modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port c78994a957` y requieren un `loom-serve` compilado desde ese commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Capacidades no determinadas: tool calling, modo razonamiento, esfuerzo de razonamiento y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Sin vision: Loom no soporta entrada de imagen, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por peticion.
- Decodificacion especulativa no disponible (sin cabeza MTP en el GGUF ni drafter publicado), lo que limita el throughput en decode.
- Rendimiento dependiente del hardware: las cifras son de Strix Halo a 85 W; el margen frente a llama.cpp cae a -5 % en decode con contexto de 32k.
- Riesgo de alucinacion y sesgos: no disponible; no se documentan evaluaciones de sesgo ni de fidelidad del modelo base en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del modelo base `agentionai/Qwen3.8-27B-AP-GGUF`, cuya licencia tambien es MIT segun los metadatos.
- Tamano del repo reportado como 0,0 GB en Hugging Face, lo que no refleja el peso real del GGUF empaquetado; conviene verificar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/agentionai-Qwen3.8-27B-AP-loom
- Modelo base: https://huggingface.co/agentionai/Qwen3.8-27B-AP-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/49978919265
