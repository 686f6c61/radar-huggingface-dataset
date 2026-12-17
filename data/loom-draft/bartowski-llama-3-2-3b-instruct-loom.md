# loom-draft/bartowski-Llama-3.2-3B-Instruct-loom

## Resumen

`loom-draft/bartowski-Llama-3.2-3B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `ROCm/hrx-system`) que empaqueta el checkpoint GGUF `Llama-3.2-3B-Instruct-Q4_K_M.gguf` de bartowski, derivado a su vez de Llama 3.2 3B Instruct de Meta. No es un modelo nuevo ni un fine-tuning: es una traduccion del GGUF original a programas `.loom` y una tarjeta `model.json`, generada automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el bucle).

El interes practico esta en que permite servir Llama 3.2 3B Instruct cuantizado en Q4_K_M sobre GPU AMD via el stack Loom, con una API compatible con OpenAI (`/v1/chat/completions`). La tarjeta declara 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida.

Se trata de un paquete en estado de borrador ("draft runtime"): las medidas de rendimiento y las puertas de correccion sobre Strix Halo (gfx1151) aun no se han vuelto a medir, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, segun el modelo base; no detallado en la tarjeta) |
| Parametros totales | 3B (heredado del modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible en la tarjeta del paquete |
| Licencia | MIT (declarada en el paquete; el modelo base Llama 3.2 tiene su propia licencia comunitaria) |
| Formato de pesos | Programas `.loom` (`program/*.loom`, `weights.loom`), generados desde GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Llama-3.2-3B-Instruct-Q4_K_M.gguf` de `bartowski/Llama-3.2-3B-Instruct-GGUF` (revision `5ab33fa`) y lo compila a programas Loom mediante `loom-port` (commit `c78994a957`), construido contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime. La generacion es puramente mecanica: "the generator alone, no LLM in the loop".

El modelo subyacente es Llama 3.2 3B Instruct, un transformer decoder-only de 3.000 millones de parametros afinado para instrucciones. La tarjeta del paquete no aporta datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas propias del runtime mas alla del propio empaquetado. El runtime Loom expone opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generacion de texto conversacional en formato chat, con API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: no aplica en este paquete.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; la puerta `sampling` no tiene ejecucion registrada.
- Capacidades multilingues: no documentadas en la tarjeta del paquete.

## Casos de uso

- Prototipado de inferencia en GPU AMD con el stack Loom: sirve para validar el runtime `hrx-loom` y `loom-serve` en un modelo pequeno y conocido antes de portar checkpoints mayores, usando la API compatible con OpenAI.
- Asistentes conversacionales ligeros en local: el modelo de 3B en Q4_K_M y 40.960 tokens de contexto permite mantener dialogos multi-turno con historial extenso en un unico equipo con GPU AMD.
- Procesamiento de documentos largos en una sola pasada: con 40.960 tokens de contexto se pueden resumir o extraer informacion de documentos de decenas de miles de tokens sin troceado agresivo.
- Evaluacion comparativa de runtimes: las puertas de correccion de `loom-benchmark` (golden, compare, kl, sampling, logits) estan disenadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace util como banco de pruebas de fidelidad numerica.
- Integracion en Lemonade: el paquete se instala con `lemonade pull` y se expone como endpoint local, adecuado para aplicaciones de escritorio o entornos de desarrollo que consuman un endpoint OpenAI-compatible.
- Servicio de chat interno de baja concurrencia: con 1 peticion concurrente y 4.096 tokens de salida encaja en escenarios de un solo usuario o demos, no en produccion multiusuario.
- Base para portar otros GGUF: el flujo `loom-port` + `loom-fetch` documentado en la tarjeta sirve de plantilla reproducible para empaquetar otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia del checkpoint Q4_K_M de 3B, el peso ronda los 2 GB, pero el paquete no publica cifras de memoria del runtime Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo `amdgpu://`.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado al stack ROCm/hrx-system y no documenta soporte en otras GPU.
- Opciones de despliegue:
  - Lemonade: `lemonade pull loom-draft/bartowski-Llama-3.2-3B-Instruct-loom` (la tarjeta advierte de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 aun no pueden servirlo).
  - `loom-serve` desde `hrx-loom[hf]==0.3.0` con `loom-fetch huggingface:loom-draft/bartowski-Llama-3.2-3B-Instruct-loom:chat --output=Llama-3.2-3B-Instruct`.
  - `loom-serve` compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no hay mediciones registradas para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Llama-3.2-3B-Instruct-loom` | 3B | 40.960 tokens (tarjeta) | `.loom` sobre hrx-loom (AMD) | MIT (paquete) | Borrador, sin mediciones |
| `bartowski/Llama-3.2-3B-Instruct-GGUF` | 3B | segun Llama 3.2 (no indicado en la informacion) | GGUF sobre llama.cpp | licencia del modelo base | Publicado, es la fuente del paquete |
| Llama-3.2-3B-Instruct (Meta) | 3B | no disponible en la informacion | safetensors / transformers | licencia comunitaria Llama 3.2 | Publicado |

No hay datos de rendimiento comparativo en la informacion proporcionada; la unica comparacion prevista en la tarjeta es frente a llama.cpp sobre el mismo GGUF, aun sin medir.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` con backports de runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Sin evidencia de correccion: ninguna puerta de `loom-benchmark` tiene ejecucion registrada; no hay prueba publicada de fidelidad frente a llama.cpp ni de consistencia concurrente.
- Tool calling y muestreo sin determinar: la tarjeta marca ambas funciones como "not determined".
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Licencia: el paquete declara MIT, pero el modelo base Llama 3.2 de Meta tiene su propia licencia comunitaria; conviene verificar las condiciones aplicables al uso comercial del modelo subyacente.
- Riesgo de alucinacion: propio de un modelo de 3B; no hay evaluaciones publicadas en este paquete.
- Idiomas soportados no documentados en la tarjeta del paquete.
- Dependencia de hardware AMD: el flujo documentado usa `--device=amdgpu://` y el stack ROCm/hrx-system.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Llama-3.2-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
