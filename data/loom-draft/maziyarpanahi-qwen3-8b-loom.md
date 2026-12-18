# loom-draft/MaziyarPanahi-Qwen3-8B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-8B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) que empaqueta el checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-8B-GGUF`, en concreto el archivo `Qwen3-8B.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y esta pensado para ejecutar Qwen3-8B sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom` (proyecto ROCm/hrx-system), sirviendo una API compatible con OpenAI.

No es un modelo nuevo ni un fine-tuning: es una reempaquetado para un runtime concreto. Su relevancia radica en que demuestra la portabilidad de checkpoints GGUF a un motor alternativo a llama.cpp y publica mediciones comparativas de rendimiento frente a llama.cpp ROCm en el mismo hardware. El modelo subyacente, Qwen3-8B, es un transformer denso de 8.000 millones de parametros de la familia Qwen3 de Alibaba, con soporte multilingue y etiquetas think para razonamiento.

El paquete se encuentra en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B, modelo base) |
| Parametros totales | 8.000 millones (8B, segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: el checkpoint `Qwen3-8B.Q4_K_M.gguf` se toma tal cual de `MaziyarPanahi/Qwen3-8B-GGUF` y se transforma mediante `loom-port` (generador automatico, sin LLM en el bucle) en programas `.loom` mas una tarjeta `model.json`. La arquitectura subyacente corresponde a Qwen3-8B, un transformer denso de 8B parametros; la informacion disponible no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del paquete es el propio runtime Loom sobre ROCm/hrx-system: kernels generados especificamente para el checkpoint, servidor compatible con `/v1/chat/completions`, pool de memoria con opcion `--pool_backing=fixed` y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete se construyo contra ROCm/hrx-system `4804a0259e` con backports de runtime de loom-port `c78994a957`.

## Capacidades

- Generacion de texto y conversacion multi-turno via API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / etiquetas think: no determinado en la model card (el modelo base Qwen3 las soporta, pero el paquete no lo confirma).
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta disenado para ejecutar Qwen3-8B Q4_K_M sobre APUs Strix Halo con ROCm, sirviendo una API compatible con OpenAI mediante `loom-serve` o Lemonade.
- Evaluacion de motores alternativos a llama.cpp: util para ingenieros que quieran medir decodificacion y prefill de un mismo GGUF en Loom frente a llama.cpp ROCm/Vulkan sobre el mismo hardware.
- Chat asistente con contexto largo: con 40.960 tokens por peticion, admite conversaciones o documentos extensos en un unico turno, aunque con una sola peticion concurrente.
- Prototipado de pipelines compatibles con OpenAI: al exponer `/v1/chat/completions`, se puede integrar en clientes y frameworks que hablan ese protocolo sin reescribir el cliente.
- Experimentacion con runtimes emergentes: el paquete sirve como referencia para entender el formato `.loom`, `model.json` y el flujo `loom-fetch` / `loom-serve`.
- Reproduccion de benchmarks en hardware AMD: la model card documenta el metodo (mismos prompts, mismo runner DevLab, mediana de 3 sesiones) y el enlace a la ejecucion de CI, lo que facilita replicar las mediciones.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo (limite de 85 W), comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1411` usando el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 43,5 | +1 % |
| Decode tok/s, contexto 2k | 40,8 | +1 % |
| Decode tok/s, contexto 32k | 21,8 | -4 % |
| Prefill tok/s, documento 1k | 577,3 | -52 % |
| Prefill tok/s, documento 2k | 373,9 | -69 % |
| Prefill tok/s, documento 8k | 118,0 | -89 % |
| Prefill tok/s, documento 16k | 57,7 | -94 % |
| Prefill tok/s, documento 32k | 28,2 | -96 % |
| 4 streams, decode agregado tok/s | no medido | — |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: mediana de 3 sesiones (mediana de muestras por sesion: 4 para decode_2k, 1 para el resto); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margen dentro de +-3 % considerado empate. Medicion del 2026-12-18 en el runner X2-LA03-S03-D02, Linux, hrx-loom desde loom-port `c78994a957`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 8B, por lo que el peso de los pesos ronda los 4-5 GB, mas memoria para el pool de KV cache segun el contexto efectivo (hasta 40.960 tokens).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun las mediciones de la model card.
- GPU recomendadas: no disponible; el paquete esta orientado a ROCm/hrx-system y no documenta compatibilidad con NVIDIA ni con GPUs AMD discretas.
- Cabe en GPU de consumo: no confirmado; el hardware de referencia es Strix Halo, no una GPU de escritorio.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port `c78994a957`), Lemonade (aun no soporta este paquete), y `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: decode de 43,5 tok/s en prompt corto, 40,8 tok/s a 2k y 21,8 tok/s a 32k; prefill de 577,3 tok/s a 1k y 28,2 tok/s a 32k (Strix Halo a 85 W, espera activa en GPU).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/MaziyarPanahi-Qwen3-8B-loom | 8B | 40.960 tokens (preset) | Decode 43,5 tok/s; prefill 577,3 tok/s a 1k (Strix Halo) | MIT | Paquete `.loom` en HF, runtime en borrador |
| MaziyarPanahi/Qwen3-8B-GGUF | 8B | Segun runtime (llama.cpp) | Referencia de comparacion en la model card | MIT (heredada) | GGUF en HF, ampliamente soportado |
| Qwen3-8B (checkpoint original) | 8B | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | HF |

La comparativa se limita al mismo checkpoint empaquetado de dos formas: el GGUF original y el paquete Loom. No hay datos en la informacion proporcionada para comparar con otros modelos de 8B de otras familias.

## Limitaciones y advertencias

- Estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay validacion publicada de que los kernels generados reproduzcan la salida de llama.cpp.
- Prefill muy inferior a llama.cpp en contextos largos (-52 % a 1k hasta -96 % a 32k), lo que penaliza cargas con documentos extensos.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling, razonamiento y muestreo figuran como "no determinado"; no se debe asumir su funcionamiento en produccion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Hardware restringido: las mediciones son sobre Strix Halo con ROCm; no hay datos de compatibilidad con otras GPUs.
- Licencia MIT del paquete, pero conviene verificar las condiciones del checkpoint base Qwen3-8B antes de uso comercial.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion proporcionada.
- El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no estan alojados en el propio repo; el paquete se descarga mediante `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-8B-loom
- Checkpoint base GGUF: https://huggingface.co/MaziyarPanahi/Qwen3-8B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50171877252
