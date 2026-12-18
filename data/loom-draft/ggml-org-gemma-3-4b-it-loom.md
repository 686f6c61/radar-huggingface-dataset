# loom-draft/ggml-org-gemma-3-4b-it-loom

## Resumen

`loom-draft/ggml-org-gemma-3-4b-it-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/gemma-3-4b-it-GGUF`, en su variante `gemma-3-4b-it-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se enmarca en el ecosistema Loom (`ROCm/hrx-system`), una pila de ejecucion orientada a GPUs AMD, en concreto a los aceleradores Strix Halo. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que traduce un GGUF ya existente a un formato ejecutable por `loom-serve` o por Lemonade.

El modelo subyacente es Gemma 3 4B instruct, un transformer denso de 4 mil millones de parametros con ventana de contexto configurada en 40.960 tokens por peticion en este paquete. La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra que un GGUF de Gemma 3 puede servirse con un backend alternativo a llama.cpp sobre hardware AMD, con cifras de decodificacion comparables y un prefill entre un 14 % y un 25 % por debajo del mejor llama.cpp ROCm/Vulkan medido.

El paquete se publica bajo licencia MIT y se marca explicitamente como runtime en borrador: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 4B instruct, checkpoint GGUF de ggml-org) |
| Parametros totales | 4B (modelo base Gemma 3 4B); no se detalla el desglose en la informacion disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repo | 0,0 GB reportado por Hugging Face |

## Arquitectura y entrenamiento

El paquete no define arquitectura ni entrenamiento propios: reutiliza integramente el checkpoint `gemma-3-4b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-4b-it-GGUF`, que corresponde a Gemma 3 4B en su variante instruct y cuantizado en Q4_K_M. La capa anadida por `loom-port` es un conjunto de kernels y programas `.loom` generados automaticamente (el autor indica "the generator alone, no LLM in the loop") contra `ROCm/hrx-system` en la revision `4804a0259e`, con backports de runtime del propio `loom-port`.

No se documentan en la informacion disponible datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se describen innovaciones de decodificacion especulativa: la tabla de features marca la decodificacion especulativa como "not applicable", argumentando que el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. El paquete si expone dos ajustes de runtime relevantes para el rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto largo: hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Capacidad multimodal de imagen: el modelo base Gemma 3 la soporta, pero el paquete Loom la marca explicitamente como no soportada ("not supported by Loom").
- Tool calling / function calling: no aplicable segun la tabla de features del paquete.
- Razonamiento explicito o modo thinking: no aplicable.
- Razonamiento por esfuerzo (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada y salida de audio: no determinado.
- Muestreo (sampling): no determinado en la documentacion del paquete.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y expone un endpoint compatible con OpenAI, lo que permite sustituir llama.cpp por un backend Loom en un equipo con GPU integrada AMD sin cambiar el codigo cliente.
- Procesamiento de documentos largos de hasta 40k tokens: la ventana de contexto de 40.960 tokens admite resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes completos en una sola peticion, con un prefill medido de 1.518 a 1.713 tokens/s en documentos de 8k a 32k.
- Evaluacion comparativa de backends de inferencia: el paquete incluye metodologia y cifras frente a llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF y el mismo runner, por lo que sirve como banco de pruebas reproducible para medir el estado de Loom en hardware AMD.
- Asistente de desarrollo en local sin GPU NVIDIA: con 70,7 tokens/s de decodificacion en prompt corto y 56,1 tokens/s con 32k de contexto, es viable para autocompletado, explicacion de codigo y refactorizacion interactiva en una estacion de trabajo Strix Halo.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar un cliente existente al servidor local y validar flujos de chat antes de migrar a un modelo mayor o a un proveedor en la nube.
- Despliegue en entornos con requisitos de licencia permisiva: el paquete se distribuye bajo MIT, lo que simplifica su inclusion en productos internos o en distribuciones de software, siempre que se respeten las condiciones del modelo base.
- Banco de pruebas de precision numerica: el paquete define gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) que permiten verificar que los kernels generados reproducen la salida de llama.cpp y la matematica exacta del modelo en f32.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D06), limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts. Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 6 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 70,7 | -3 % |
| Decode, contexto ~2k | 67,0 | +3 % |
| Decode, contexto ~32k | 56,1 | +2 % |
| Prefill, documento de 1k | 1.631,4 | -14 % |
| Prefill, documento de 2k | 1.713,2 | -16 % |
| Prefill, documento de 8k | 1.682,8 | -21 % |
| Prefill, documento de 16k | 1.635,7 | -23 % |
| Prefill, documento de 32k | 1.518,4 | -25 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplicable | No aplicable |

Notas de metodologia relevantes: un margen dentro de +-3 % se considera empate (ruido del mismo runner); Loom se cronometra desde el cliente y llama.cpp desde su servidor; no se hizo barrido de ajuste en ninguno de los dos motores; el techo roofline no se calculo. Medicion del 2026-12-17, Linux, `hrx-loom` con `loom-serve` del commit `c78994a957` de `loom-port` sobre `hrx-system` `4804a02`.

Estado de los gates de correccion: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la informacion disponible, es decir, sin evidencia publicada de que los kernels generados reproduzcan la salida de referencia.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra explicita. El checkpoint es Q4_K_M de un modelo de 4B, por lo que el peso en memoria es de aproximadamente 2,5 a 3 GB, mas las estructuras de contexto; el paquete usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners AMD DevLab Dispatch con limite de potencia de 85 W.
- Compatibilidad con GPU consumer: no hay datos de ejecucion en NVIDIA ni en GPUs AMD discretas; el backend es `amdgpu://` sobre ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque el paquete requiere compilar desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/ggml-org-gemma-3-4b-it-loom`). No se documenta soporte en vLLM, TGI, Ollama ni llama.cpp para este paquete concreto.
- Latencia y throughput: ver tabla de benchmarks; 70,7 tokens/s de decode en prompt corto y 1.518 a 1.713 tokens/s de prefill segun longitud del documento.
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom Gemma 3 4B (este paquete) | 4B denso | 40.960 tokens | 70,7 tok/s decode corto; 1.631 tok/s prefill 1k (Strix Halo, 85 W) | MIT | Paquete `.loom` en HF, runtime en borrador |
| ggml-org/gemma-3-4b-it-GGUF (llama.cpp ROCm b1411) | 4B denso | 65.536 tokens configurados en el benchmark | Referencia contra la que se mide; Loom queda entre -3 % y +3 % en decode y -14 % a -25 % en prefill | Segun el modelo base | GGUF publico, ampliamente soportado |
| Gemma 3 4B it (pesos originales) | 4B denso | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Pesos originales del modelo base |
| Otros modelos de 4B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al mismo checkpoint servido por dos motores distintos, que es el unico eje documentado en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` en el commit `c78994a957` contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia y es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay garantia publicada de que la salida coincida token a token con llama.cpp ni con la matematica exacta del modelo.
- Prefill mas lento que llama.cpp: entre un 14 % y un 25 % por debajo del mejor llama.cpp ROCm/Vulkan en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Sin tool calling, sin modo thinking, sin decodificacion especulativa y sin entrada de imagen, pese a que el modelo base Gemma 3 si soporta vision.
- Comportamiento de muestreo y de audio no determinado en la documentacion.
- Hardware restringido: solo se ha validado en AMD Strix Halo con ROCm; no hay datos de rendimiento en otras GPU.
- Alucinacion y sesgos: no se publican evaluaciones de sesgo ni de tasa de alucinacion para este paquete; deben asumirse los del modelo base Gemma 3 4B.
- Idiomas: no se documenta la lista de idiomas soportados en la informacion disponible.
- Licencia: el paquete es MIT, pero el uso comercial del modelo base queda sujeto a los terminos de Gemma 3, que no se detallan en la informacion proporcionada.
- El repositorio reporta un tamano de 0,0 GB y 65 descargas, con lo que la adopcion y el mantenimiento son muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Pila `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor compatible): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50080673919
