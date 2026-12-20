# loom-draft/master-is-six-Qwen4-35B-A3B-RP-Uncensored-loom

## Resumen

`loom-draft/master-is-six-Qwen4-35B-A3B-RP-Uncensored-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF cuantizado en Q4_K_M `master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF`, un fine-tune de rol (RP) sin censura derivado de la familia Qwen4-35B-A3B, en forma de programas `.loom` y una tarjeta `model.json` generados con la herramienta `loom-port`.

El interes del paquete es de infraestructura: permite servir ese GGUF sobre GPUs AMD (en concreto Strix Halo) mediante `loom-serve` o Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). El autor reporta mejoras de decodificacion de entre el 10 % y el 15 % frente a llama.cpp ROCm en el mismo hardware, a costa de un prefill mucho mas lento (en torno al 84-85 % inferior).

Se trata de una publicacion de borrador ("draft runtime"): requiere un build concreto de `loom-serve` desde el commit `85a695125d` de `loom-port`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. El modelo tiene 136 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base; el nombre sugiere un MoE de 35B con 3B activos, dato no confirmado en la informacion) |
| Parametros totales | no disponible (el identificador indica "35B-A3B") |
| Parametros activos | no disponible (el identificador indica "A3B") |
| Longitud de contexto | 40.960 tokens por peticion (limite de la preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. El identificador `Qwen4-35B-A3B-RP-Uncensored` apunta a un modelo de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos (patron MoE), afinado para rol y sin censura por el usuario `master-is-six`, pero ninguno de esos extremos esta confirmado en la model card del paquete Loom.

Lo que si esta documentado es el proceso de empaquetado: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF `Qwen4-35B-A3B-RP-Uncensored-Q4_K_M.gguf` sin intervencion de un LLM en el bucle, contra el runtime `ROCm/hrx-system` (commit `cffb8e5e85`). No se mencionan datos de entrenamiento, tokens, RLHF/DPO ni innovaciones tecnicas del modelo original.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Muestreo: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo original si la soporta, segun la card).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).

## Casos de uso

- Servir un GGUF de rol en hardware AMD Strix Halo: el paquete esta pensado para ejecutar el checkpoint Q4_K_M en iGPU AMD mediante `loom-serve` o Lemonade, evitando depender de CUDA.
- Despliegue local con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores.
- Evaluacion comparativa de runtimes: util para medir Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, con los datos de referencia publicados en la card.
- Generacion de texto creativo y roleplay: el checkpoint base esta afinado para RP y sin censura, y el paquete lo sirve con 40.960 tokens de contexto, suficiente para historiales largos de conversacion.
- Procesamiento de documentos de hasta 32k tokens: el autor mide prefill estable (170-173 tok/s) en documentos de 1k a 32k tokens, aunque con un rendimiento inferior al de llama.cpp en esa fase.
- Prototipado de pipelines de inferencia en ROCm: el paquete sirve como banco de pruebas para validar kernels generados y el backend `amdgpu://` de Loom antes de llevar cargas a produccion.

## Benchmarks y rendimiento

Datos medidos por el autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,7 | +11 % |
| Decode tok/s, contexto 2k | 59,1 | +10 % |
| Decode tok/s, contexto 32k | 57,4 | +15 % |
| Prefill tok/s, documento 1k | 173,4 | -84 % |
| Prefill tok/s, documento 2k | 172,4 | -84 % |
| Prefill tok/s, documento 8k | 171,8 | -85 % |
| Prefill tok/s, documento 16k | 170,8 | -85 % |
| Prefill tok/s, documento 32k | 170,5 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo etiquetado como 35B, lo que en la practica requiere del orden de 20 GB o mas de memoria, pero no hay cifra confirmada en la card.
- GPU objetivo: AMD Strix Halo (iGPU), medido en runners AMD DevLab Dispatch (X2-LA03-S03-D04) a 85 W.
- Compatibilidad con GPU consumer: no documentada; el backend es `amdgpu://`, orientado a ROCm, no a CUDA.
- Opciones de despliegue: `loom-serve` (build desde el commit `85a695125d` de `loom-port`) o Lemonade; llama.cpp ROCm/Vulkan se usa como referencia comparativa, no como runtime del paquete.
- Latencia y throughput: decode de 57,4 a 60,7 tok/s; prefill de 170,5 a 173,4 tok/s en documentos de 1k a 32k tokens.
- Nota de despliegue: `completion_spin_ns=4294967295` activa espera activa para completions de GPU y `--pool_backing=fixed` reserva el pool de memoria por adelantado; las mediciones usan esa configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-RP-Uncensored, Q4_K_M, Loom) | no disponible (identificador: 35B-A3B) | 40.960 tokens | decode 57-61 tok/s, prefill 170-173 tok/s en Strix Halo | MIT | Hugging Face, runtime draft |
| Mismo GGUF en llama.cpp ROCm b1412 | no disponible | 65.536 tokens (`-c 65536`) | decode ~10-15 % inferior, prefill ~6x superior | MIT (del modelo) | llama.cpp ROCm |
| Modelos Qwen de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la card; no hay validacion publicada frente a la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp (en torno al 84-85 % inferior), lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de entrada de imagen en Loom, aunque el modelo original la tenga.
- Tool calling, modo thinking y muestreo sin determinar.
- Modelo afinado "uncensored": puede producir contenido no filtrado; conviene evaluar riesgos antes de exponerlo a usuarios finales.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en la informacion disponible.
- Idiomas soportados no disponibles; no hay garantia documentada de calidad multilingue.
- Riesgo de alucinacion no evaluado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/master-is-six-Qwen4-35B-A3B-RP-Uncensored-loom
- Checkpoint base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50585579298
