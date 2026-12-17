# loom-draft/DavidAU-Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-loom

## Resumen

Este repositorio no contiene pesos de un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) generado por `loom-port` a partir de un checkpoint GGUF ya existente: `DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF`, en su cuantizacion Q4_K_M. El autor del paquete es `loom-draft`, y el modelo base es un fine-tune de la familia Qwen3.6 de 27B de parametros, publicado por DavidAU con modificaciones de "uncensoring" y fusiones propias.

El objetivo del paquete es ejecutar ese GGUF sobre GPUs AMD mediante el runtime Loom de ROCm/hrx-system, orientado especificamente a Strix Halo (gfx1151). Se trata, por tanto, de una ficha de portabilidad de runtime mas que de un modelo original: el interes practico esta en si el stack Loom es capaz de servir un GGUF de 27B en hardware AMD integrado con una API compatible con OpenAI.

Es relevante ahora porque el paquete se publica como borrador ("draft runtime") y declara explicitamente que ni la version publicada de hrx-loom 0.3.0 ni Lemonade pueden servirlo todavia; requiere compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, el repositorio tiene 0.0 GB de tamano y 0 descargas, lo que indica que no contiene artefactos de pesos y que no hay evidencia de uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3.6; arquitectura concreta no detallada) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; no se indica el contexto nativo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`.loom`) y `weights.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas ni si emplea mezcla de expertos). El nombre del checkpoint incluye las etiquetas "Fable-Fusion-711", "Uncensored", "Heretic", "NM", "DAU", "NEO" y "MAX", que corresponden a la nomenclatura de fusiones y fine-tunes del autor original (DavidAU), pero la informacion proporcionada no documenta que significa cada una ni que datos de entrenamiento, tecnicas de alineacion (RLHF, DPO) o numero de tokens se emplearon.

Respecto al componente Loom, si hay detalle tecnico: los programas `.loom` se generan automaticamente con `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (commit `4804a0259e`), sin intervencion de un LLM en el bucle. El paquete fija los archivos fuente con hashes sha256 verificados por `loom-fetch`. La inferencia se ejecuta con `loom-serve` sobre el dispositivo `amdgpu://`, con dos opciones relevantes de rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). El paquete expone una API estilo OpenAI en `/v1/chat/completions`, con 1 peticion concurrente y un maximo de 4.096 tokens de salida por preset.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (limites del preset Loom).
- Concurrencia: 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el paquete incluye una puerta de correccion `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin mediciones registradas.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat en hardware AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395, util para prototipar asistentes conversacionales sin GPU dedicada de NVIDIA. La idoneidad depende de que se compile `loom-serve` desde el commit indicado, ya que las versiones publicadas no lo sirven.
- Evaluacion comparativa de runtimes: al incluir puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`) contra una referencia de llama.cpp sobre el mismo GGUF, sirve para medir la fidelidad numerica de Loom frente a llama.cpp en un modelo de 27B.
- Integracion en Lemonade: el flujo documentado (`lemonade pull ...`) facilita desplegar el modelo como servidor local gestionado, siempre que la version de hrx-loom incluya la revision necesaria.
- Procesamiento de documentos largos de hasta 40.960 tokens: el limite de contexto por peticion permite resumir o extraer informacion de documentos extensos en una sola llamada, con la advertencia de que no hay mediciones de calidad registradas.
- Experimentacion con modelos sin censura: el checkpoint base esta orientado a reducir rechazos, lo que puede interesar en investigacion sobre comportamiento de modelos, con las cautelas legales y eticas correspondientes.
- Banco de pruebas de cuantizacion Q4_K_M en 27B: permite estudiar el compromiso entre calidad y huella de memoria de una cuantizacion de 4 bits en un modelo grande sobre memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" del paquete indica que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM: no disponible de forma explicita. Para un modelo de 27B en Q4_K_M, la estimacion habitual ronda los 15-17 GB de pesos, mas overhead de contexto y pool; el paquete usa `--pool_backing=fixed`, que reserva la memoria del preset por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No se mencionan otras GPU.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se genera contra ROCm/hrx-system y usa el dispositivo `amdgpu://`.
- Cabe en GPU consumer: si, en el sentido de que Strix Halo es un SoC de consumo con memoria unificada; no hay datos para GPUs consumer discretas.
- Despliegue: `loom-serve` (compilado con Bazel desde `loom-port` commit `c78994a957`), `loom-fetch` para descargar, y Lemonade como gestor (con la limitacion de version indicada). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 27B | 40.960 tokens (preset) | Sin mediciones registradas | MIT | Borrador; requiere build propio de `loom-serve` |
| GGUF original de DavidAU (mismo checkpoint) | 27B | no disponible | Referencia de llama.cpp usada por las puertas, sin valores publicados aqui | MIT (segun este repo) | Publicado en Hugging Face |
| Modelos Qwen3 de 27B-32B (familia base) | ~27-32B | no disponible en la informacion | no disponible | no disponible | no disponible |

No hay datos suficientes para una comparativa cuantitativa con alternativas; la unica comparacion documentada es metodologica (Loom frente a llama.cpp sobre el mismo GGUF), sin resultados numericos.

## Limitaciones y advertencias

- Runtime en borrador: el propio paquete advierte que hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas de calidad figuran como no re-medidas; no hay garantia publicada de que la salida coincida con llama.cpp.
- Repositorio vacio en la practica: 0.0 GB de tamano, 0 descargas y 0 likes; no contiene pesos y no hay senales de uso.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de servidor.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la tiene.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en produccion.
- Modelo base "uncensored": el fine-tune esta orientado a reducir rechazos, lo que aumenta el riesgo de contenido danino o inapropiado y exige filtros y politicas de uso propias.
- Riesgo de alucinacion no evaluado; no hay benchmarks de calidad.
- Idiomas soportados no documentados.
- Licencia MIT declarada en este repositorio, pero las condiciones del checkpoint base y de los datos de entrenamiento no se detallan; conviene verificar antes de uso comercial.
- Hardware muy especifico (AMD Strix Halo / ROCm); no es portable a stacks CUDA sin trabajo adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-loom
- Modelo base (GGUF): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit citado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
