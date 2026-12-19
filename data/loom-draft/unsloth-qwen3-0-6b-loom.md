# loom-draft/unsloth-Qwen3-0.6B-loom

## Resumen

`loom-draft/unsloth-Qwen3-0.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-0.6B-GGUF`, en su variante `Qwen3-0.6B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre el runtime Loom de ROCm (`hrx-system`) en dos tipos de hardware AMD: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPU Radeon gfx1201 de 16 GB (RX 9070 XT y RX 9070). No es un modelo nuevo ni un fine-tuning: los pesos son los de Qwen3-0.6B original, empaquetados para un motor de inferencia distinto.

El interes practico esta en el motor, no en el modelo. La model card publica mediciones de rendimiento frente a llama.cpp ROCm en Strix Halo, con velocidades de decodificacion de hasta 268,2 tok/s en prompt corto y 211,6 tok/s con contexto de 2k, y prefill de hasta 10.006,5 tok/s con un documento de 2k. El paquete se encuentra en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros con soporte de modo de razonamiento (etiquetas think) y ventana de contexto larga, cuantizado en Q4_K_XL. El repositorio ocupa 0,0 GB, tiene 53 descargas y 0 likes, y se publico con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), empaquetado como programa Loom sobre GGUF |
| Parametros totales | 0,6 mil millones (Qwen3-0.6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks evaluan hasta 32k tokens) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de la familia Qwen3. El checkpoint utilizado es la cuantizacion `Qwen3-0.6B-UD-Q4_K_XL.gguf` de Unsloth, una cuantizacion dinamica Q4_K_XL que mantiene capas seleccionadas en mayor precision. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la documentacion de Qwen3, no a este repositorio.

La innovacion de este paquete es el formato de despliegue: los pesos GGUF se traducen a programas `.loom` mediante `loom-port` (generador sin LLM en el bucle), que se ejecutan sobre el runtime Loom de ROCm (`hrx-system`). El paquete incluye dos presets: `chat` para Strix Halo (gfx1151) y `chat-16gb` para Radeon gfx1201 de 16 GB, con parametros de slab de memoria (`--state_slab_bytes`, `--weight_slab_bytes`) y presupuesto de memoria (`--memory_bytes=15000000000`). El servidor expone una API compatible con OpenAI en `/v1/chat/completions`. No se usa decodificacion especulativa: la model card indica que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto en un modelo denso de 0,6B parametros, orientado a tareas ligeras y de baja latencia.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think), heredado del checkpoint original.
- Capacidad multilingue del modelo base Qwen3: no disponible en la informacion proporcionada para este paquete.
- Servidor HTTP con API compatible con OpenAI (`/v1/chat/completions`), lo que permite integrarlo como backend de chat.
- Ejecucion en GPU AMD via ROCm con el runtime Loom, con espera activa de completions en GPU (`completion_spin_ns=4294967295`).
- Soporte de multiples streams: la model card menciona una fila de 4 streams en el benchmark, aunque su valor no se registro.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada (depende del modelo base Qwen3-0.6B, no documentado aqui).
- Vision y audio: no disponible; el modelo es solo de texto.

## Casos de uso

- Inferencia local en Strix Halo: desplegar un asistente de chat ligero en un Ryzen AI Max+ 395 usando `loom-serve` con el preset `chat`, aprovechando los 268,2 tok/s de decodificacion en prompt corto para respuestas interactivas.
- Procesamiento de documentos largos en GPU integrada: con 10.006,5 tok/s de prefill en documentos de 2k y 3.254,7 tok/s en 32k, el paquete es adecuado para resumir o extraer informacion de documentos extensos en hardware de consumo.
- Backend compatible con OpenAI para herramientas existentes: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente que hable el protocolo OpenAI sin cambiar codigo de aplicacion.
- Evaluacion comparativa de motores de inferencia: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, tal como documenta la model card.
- Pruebas de cuantizacion Q4_K_XL en Radeon gfx1201: con el preset `chat-16gb` y un presupuesto de memoria de 15 GB, se puede validar el comportamiento de la cuantizacion dinamica en RX 9070 XT y RX 9070.
- Prototipado de aplicaciones de chat de baja latencia: un modelo de 0,6B con decodificacion superior a 200 tok/s en contexto de 2k permite iterar rapidamente en prototipos de agentes conversacionales o clasificadores de texto.
- Servicio multi-stream: la configuracion admite 4 solicitudes en paralelo, util para servir a varios usuarios ligeros en un mismo equipo.

## Benchmarks y rendimiento

La model card publica mediciones en Strix Halo (gfx1151) a 85 W frente a llama.cpp ROCm `llamacpp-rocm/b1411`, con el mismo GGUF, runner y prompts. Valores medianos de 6 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 268,2 | -2 % |
| Decode tok/s, contexto 2k | 211,6 | +3 % |
| Decode tok/s, contexto 32k | 44,5 | -11 % |
| Prefill tok/s, documento 1k | 9.775,4 | -21 % |
| Prefill tok/s, documento 2k | 10.006,5 | -15 % |
| Prefill tok/s, documento 8k | 6.419,5 | -16 % |
| Prefill tok/s, documento 16k | 4.691,4 | +1 % |
| Prefill tok/s, documento 32k | 3.254,7 | +15 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | n/a | n/a |

Para Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070), la model card indica que el paquete funciona pero que el rendimiento no se ha medido. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La metodologia indica que los margenes dentro de +-3 % se consideran empate, que Loom se cronometra desde el cliente y llama.cpp desde su servidor, y que las mediciones se realizaron el 2026-12-18 en runners de AMD DevLab Dispatch.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el preset para gfx1201 fija `--memory_bytes=15000000000` (15 GB) como presupuesto de servicio, y el preset de Strix Halo usa `--pool_backing=fixed` con memoria compartida del APU.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU NVIDIA: no soportada en la informacion disponible; el runtime es ROCm (`hrx-system`).
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con Bazel) o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-0.6B-loom`), aunque la model card advierte que Lemonade y hrx-loom 0.3.0 publicados todavia no pueden servir estos programas.
- Throughput estimado: 268,2 tok/s de decode en prompt corto y 211,6 tok/s en contexto 2k en Strix Halo a 85 W; prefill de 9.775 a 10.006 tok/s en documentos de 1k-2k.
- Latencia: no disponible de forma explicita; se deriva del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-0.6B-loom | 0,6B | no disponible (evaluado hasta 32k) | 268,2 tok/s decode en Strix Halo | MIT | Paquete Loom, runtime en borrador |
| unsloth/Qwen3-0.6B-GGUF (modelo base) | 0,6B | no disponible | Depende del motor (llama.cpp) | MIT | GGUF estandar, ampliamente soportado |
| Qwen3-0.6B (original) | 0,6B | no disponible | No disponible en la informacion | MIT (segun el paquete) | Pesos originales en Hugging Face |

La comparativa se limita al mismo checkpoint en distintos formatos: el paquete Loom no cambia los pesos, solo el motor de ejecucion. No hay datos de benchmarks academicos para comparar con otros modelos de 0,6B.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port c78994a957` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Hardware restringido: solo soporta GPU AMD (Strix Halo gfx1151 y Radeon gfx1201 de 16 GB); no hay soporte documentado para NVIDIA ni para otras GPU AMD.
- Rendimiento no medido en gfx1201: la model card confirma que el paquete sirve en RX 9070 XT y RX 9070, pero no publica cifras de rendimiento para esas GPU.
- Modelo de 0,6B: la capacidad de razonamiento, codigo y matematicas es limitada por el tamano; no hay benchmarks academicos publicados en la informacion disponible.
- Riesgo de alucinacion: inherente a un modelo de 0,6B; no hay datos especificos de evaluacion de fidelidad.
- Idiomas: no disponible; no se documenta que idiomas soporta el paquete.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3 y de la cuantizacion de Unsloth.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Repositorio con 53 descargas y 0 likes: ecosistema muy incipiente, sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50319923736
