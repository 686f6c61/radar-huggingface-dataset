# loom-draft/unsloth-Qwen3-1.7B-loom

## Resumen

`loom-draft/unsloth-Qwen3-1.7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-1.7B-GGUF`, en concreto la cuantizacion `Qwen3-1.7B-UD-Q4_K_XL.gguf`. No es un modelo nuevo ni un fine-tuning: es una reempaquetadura del Qwen3-1.7B de Alibaba para el runtime Loom de AMD (ROCm/hrx-system), orientada a GPUs Strix Halo (gfx1151).

El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle. Su relevancia es acotada y experimental: permite servir Qwen3-1.7B mediante una API compatible con OpenAI (`/v1/chat/completions`) sobre el stack Loom, pero el propio autor advierte de que se trata de un runtime en borrador que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servir.

Al tratarse de una reempaquetadura, las capacidades reales del modelo son las de Qwen3-1.7B (arquitectura transformer densa, 1.7B parametros, ventana de contexto de 40.960 tokens en este paquete), con licencia MIT heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B); empaquetado como programas Loom generados por loom-port |
| Parametros totales | 1.7B (heredados del checkpoint base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF Q4_K_XL de Unsloth); no se documentan otras variantes en este paquete |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` (`program/*.loom`, `weights.loom`) generados desde GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` |
| Modelo base | `unsloth/Qwen3-1.7B-GGUF` @ `d7f544e`, fichero `Qwen3-1.7B-UD-Q4_K_XL.gguf` |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Esquema de tarjeta | `loom-card/3` (generador `7742274`) |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3 desarrollado por Alibaba. Este repositorio no aporta entrenamiento propio: toma el GGUF cuantizado en UD-Q4_K_XL publicado por Unsloth y lo traduce, mediante `loom-port`, a un conjunto de programas `.loom` y pesos `weights.loom` que el runtime Loom (ROCm/hrx-system) puede ejecutar sobre GPUs AMD.

La generacion se hizo con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports del propio runtime. El paquete incluye `llm_config.json` con la configuracion desde la que se generaron los programas, `tokenizer.json`, `info.json` con medidas y evidencia de gates, y `REPORT.md` con el detalle de como se midio cada valor. No hay datos de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible, ya que corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado" en la tarjeta del paquete.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible (no se documentan idiomas en la tarjeta).

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete expone `/v1/chat/completions` con `loom-serve`, lo que permite integrar Qwen3-1.7B en aplicaciones locales que ya hablan el protocolo OpenAI sin cambiar el cliente.
- Pruebas de integracion del runtime Loom: util para desarrolladores que evaluan `hrx-loom` o `loom-serve` frente a llama.cpp, ya que el paquete incluye gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, etc.) y un `REPORT.md` con el procedimiento de medida.
- Procesamiento de documentos de hasta 40.960 tokens: la ventana de contexto del paquete permite resumir, extraer informacion o responder preguntas sobre documentos largos en una sola peticion, con la salvedad de que la salida maxima es de 4.096 tokens.
- Asistente de codigo en local para equipos con GPU AMD: Qwen3-1.7B es adecuado para autocompletado y explicaciones de codigo en entornos sin GPU NVIDIA, siempre que se acepte el estado experimental del runtime.
- Evaluacion comparativa de backends: al estar generado desde el mismo GGUF que la referencia de llama.cpp, sirve para comparar fidelidad de logits y tokens generados entre Loom y llama.cpp (gate `kl` y `compare`).
- Prototipado de agentes conversacionales: aunque el soporte de tool calling figura como "no determinado", la API compatible con OpenAI permite conectar el modelo a frameworks de agentes para experimentar, con la cautela de que no hay evidencia registrada del gate `agent`.
- Despliegue en Lemonade: el paquete se puede traer con `lemonade pull loom-draft/unsloth-Qwen3-1.7B-loom`, aunque el autor advierte de que las versiones publicadas de Lemonade todavia no pueden servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica explicitamente que las medidas de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de correccion figuran como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta del paquete.
- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint base es un GGUF Q4_K_XL de 1.7B parametros, lo que en la practica suele requerir del orden de 1-2 GB de memoria, pero la tarjeta no publica una cifra.
- GPU recomendadas: Strix Halo (gfx1151) es la unica plataforma mencionada. No se documentan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el runtime Loom apunta a AMD (ROCm/hrx-system) y no hay evidencia de soporte en GPUs NVIDIA de consumo.
- Opciones de despliegue:
  - `loom-serve` desde `hrx-loom[hf]==0.3.0` (con la salvedad de que las versiones publicadas no sirven este paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel).
  - Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-1.7B-loom`), tambien limitado por la version del runtime.
  - `loom-fetch huggingface:loom-draft/unsloth-Qwen3-1.7B-loom:chat --output=Qwen3-1.7B` para descargar el paquete.
- Parametros de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las medidas en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-1.7B-loom` | 1.7B | 40.960 tokens | Loom (`.loom`) + GGUF base | MIT | Runtime en borrador; gates sin re-medir |
| `unsloth/Qwen3-1.7B-GGUF` | 1.7B | El del modelo base | GGUF (Q4_K_XL y otras) | MIT | Checkpoint de referencia, ejecutable en llama.cpp |
| Qwen3-1.7B (original) | 1.7B | El del modelo base | safetensors / GGUF | MIT | Modelo base de Alibaba |

La comparativa relevante es frente al propio checkpoint `unsloth/Qwen3-1.7B-GGUF`: mismo modelo y misma cuantizacion, pero el paquete Loom anade un runtime especifico para AMD con API OpenAI y gates de correccion, a cambio de un estado experimental y de no poder servirse aun con las versiones publicadas de `hrx-loom` o Lemonade. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: el autor advierte de que los programas se generaron con `loom-port` `c78994a957` y que `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion registrada: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Rendimiento no medido: no hay cifras de latencia ni throughput frente a llama.cpp para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined" en la tarjeta.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Salida maxima de 4.096 tokens por respuesta, inferior a la ventana de contexto de 40.960 tokens.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los propios de Qwen3-1.7B, un modelo pequeno.
- Idiomas soportados: no disponibles en la tarjeta.
- Licencia MIT: permisiva para uso comercial, pero el estado experimental del runtime y la ausencia de gates re-medidos desaconsejan su uso en produccion sin validacion propia.
- El repositorio tiene 47 descargas y 0 likes, y un tamano de 0.0 GB segun Hugging Face, lo que sugiere un paquete muy reciente y poco contrastado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-1.7B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla) y a Loom (la marca de ropa), no relacionados con este paquete; no se han incluido como enlaces relevantes.
