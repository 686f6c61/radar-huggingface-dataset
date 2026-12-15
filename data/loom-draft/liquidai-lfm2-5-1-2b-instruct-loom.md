# loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom

## Resumen

LiquidAI-LFM2.5-1.2B-Instruct-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF oficial `LiquidAI/LFM2.5-1.2B-Instruct-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y no modifica los pesos: traduce el GGUF original a un formato ejecutable por el runtime `loom-serve` sobre GPUs AMD, con especial atencion a Strix Halo (gfx1151). El modelo subyacente es un LFM2.5 de 1.2B parametros de LiquidAI, orientado a instrucciones y con una ventana de contexto efectiva de 40.960 tokens por peticion segun la propia tarjeta.

Su relevancia es de infraestructura mas que de modelado: demuestra que un GGUF de 1.2B puede servirse con una API compatible con OpenAI (`/v1/chat/completions`) en el stack ROCm/hrx-system sin pasar por llama.cpp. Ahora bien, el propio autor lo etiqueta como "draft runtime": los programas se generaron con un commit concreto de `loom-port` (`40c6eb6cf9`) y requieren una version de `loom-serve` construida desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5; la tarjeta no detalla la arquitectura interna) |
| Parametros totales | 1.200 millones (1.2B, segun el nombre del checkpoint) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`LFM2.5-1.2B-Instruct-Q4_K_M.gguf`) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | OpenAI-style `/v1/chat/completions` |
| Version de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: se limita a empaquetar el checkpoint `LiquidAI/LFM2.5-1.2B-Instruct-GGUF` (revision `8ed2880`) sin modificarlo. El trabajo tecnico del paquete consiste en la generacion de kernels y programas Loom con `loom-port` (commit `40c6eb6cf9`), construidos contra ROCm/hrx-system `4804a0259e` con backports de runtime, y en la definicion de un preset de ejecucion con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria reservado por adelantado en lugar de crecimiento elastico).

Tampoco hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). La tarjeta marca como "not applicable" la decodificacion especulativa, el modo de razonamiento y el ajuste de esfuerzo de razonamiento, y como "not determined" el soporte de tool calling y de muestreo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: no determinado en la tarjeta.
- Razonamiento o modo thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes existentes sin cambiar el codigo de integracion.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, permite resumir o consultar contratos, informes o transcripciones sin trocear en exceso, siempre que la salida quepa en 4.096 tokens.
- Chat multi-turno de un solo usuario: el limite de 1 peticion concurrente lo hace apto para uso personal o estaciones de trabajo individuales, no para servicios con trafico paralelo.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `agent`, `logits`, entre otras) pensadas para comparar token a token contra la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de agentes con tool calling: aunque el soporte esta "not determined", la puerta `agent` existe para validar bucles multi-turno de llamadas a herramientas cuando se mida; conviene tratarlo como experimental.
- Inferencia de bajo consumo en hardware de escritorio: un modelo de 1.2B en Q4_K_M ocupa muy poca memoria y puede ejecutarse integramente en la GPU integrada de un APU, lo que resulta util para demos y pruebas sin GPU dedicada.
- Integracion via Lemonade: la tarjeta documenta `lemonade pull loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom` como via rapida de descarga, aunque advierte de que la version publicada de Lemonade todavia no puede servir los programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) indica explicitamente que los resultados de este paquete aun no se han vuelto a medir, y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 1.2B en Q4_K_M ronda el orden de 1 GB de pesos, pero la tarjeta no publica cifras de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1.2B cuantizado a 4 bits; la tarjeta solo documenta el caso Strix Halo.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, y Lemonade como cliente. Requiere compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque hrx-loom 0.3.0 publicado no sirve estos programas.
- Parametros de ejecucion recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (mediciones pendientes de repetir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-1.2B-Instruct-loom | 1.2B | 40.960 tokens | MIT | `.loom` / `loom-serve` (AMD) | Paquete draft, sin mediciones publicadas |
| LiquidAI/LFM2.5-1.2B-Instruct-GGUF | 1.2B | no disponible en la informacion | MIT (heredada) | GGUF / llama.cpp | Checkpoint de origen, sin modificar |
| Otros modelos de 1.2B en GGUF | no disponible | no disponible | no disponible | GGUF | No se aportan datos comparativos en la busqueda |

La busqueda web no devolvio informacion sobre modelos comparables: los resultados corresponden a Loom (la aplicacion de grabacion de pantalla) y a la marca textil Loom, sin relacion con el runtime de IA. Por tanto, la comparativa se limita al propio checkpoint base.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de calidad y comparacion con llama.cpp estan pendientes de medir, por lo que no hay garantia publicada de que la salida coincida con la referencia.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta su uso como servidor multiusuario.
- Salida maxima de 4.096 tokens, insuficiente para tareas que requieran respuestas muy largas aunque el contexto de entrada sea de 40.960 tokens.
- Tool calling, muestreo y otras capacidades figuran como "not determined": no deben asumirse en produccion.
- Idiomas soportados no disponibles; no hay garantia documentada de calidad en castellano.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la tarjeta; son riesgos generales de los modelos de 1.2B.
- Licencia MIT en el paquete, pero conviene verificar las condiciones del checkpoint base de LiquidAI antes de un uso comercial.
- Dependencia de hardware AMD y del stack ROCm/hrx-system; no se documenta soporte para NVIDIA ni CPU.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom
- Checkpoint base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
