# loom-draft/bartowski-Ling-3.2-air-loom

## Resumen

`loom-draft/bartowski-Ling-3.2-air-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Ling-3.2-air-IQ2_S.gguf` publicado por bartowski, que a su vez deriva del modelo base `inclusionAI/Ling-3.2-air`. No es un modelo nuevo ni un fine-tune: es una portabilidad del mismo peso cuantizado a un runtime alternativo orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El objetivo del paquete es permitir la ejecucion del modelo Ling-3.2-air cuantizado a IQ2_S sobre el stack ROCm/hrx-system mediante `loom-serve`, exponiendo una API compatible con `/v1/chat/completions` de OpenAI. Es relevante ahora porque demuestra la viabilidad de servir modelos grandes en GPUs integradas de AMD con memoria unificada, aunque el propio autor lo etiqueta como runtime en estado de borrador.

La informacion disponible es muy limitada: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, y la model card no aporta datos sobre arquitectura, parametros, entrenamiento ni benchmarks del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | IQ2_S (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) y programas `.loom` / `weights.loom` (formato del runtime Loom) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo Ling-3.2-air en la documentacion proporcionada: no se indica si es un transformer denso, un MoE o un modelo hibrido, ni el numero de parametros, ni los datos de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de portabilidad: el paquete se genero con `loom-port` (commit `c78994a957`) a partir del GGUF `Ling-3.2-air-IQ2_S.gguf` de bartowski, compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. El autor indica explicitamente que la generacion se hizo "solo con el generador, sin LLM en el bucle". El paquete incluye `model.json`, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".

## Casos de uso

- Despliegue local en GPUs AMD Strix Halo (Ryzen AI Max+ 395): el paquete esta disenado especificamente para gfx1151 y permite servir el modelo con `loom-serve` sobre memoria unificada, sin necesidad de GPU discreta.
- Integracion con Lemonade: el flujo documentado (`lemonade pull loom-draft/bartowski-Ling-3.2-air-loom`) facilita probar el modelo desde un cliente compatible con la API de OpenAI en un entorno de escritorio.
- Evaluacion de runtimes alternativos a llama.cpp: util para investigadores que quieran comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens permiten mantener conversaciones multi-turno extensas o procesar documentos de decenas de miles de tokens en una sola peticion.
- Pruebas de portabilidad de modelos cuantizados: sirve como caso de estudio de como `loom-port` traduce un GGUF IQ2_S a programas ejecutables en el runtime Loom.
- Entornos de desarrollo con restricciones de memoria: la cuantizacion IQ2_S reduce el peso del modelo, lo que facilita su ejecucion en equipos con memoria unificada limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo "aun no se han vuelto a medir", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0.0 GB y no se indica el tamano del GGUF IQ2_S).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: disenado para GPU integrada AMD con memoria unificada; no se documenta soporte en NVIDIA ni en GPU discretas AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port) y Lemonade. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.
- Nota de runtime: la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Ling-3.2-air-loom | no disponible | 40.960 tokens | MIT | Loom (`.loom`, GGUF origen) | Publicado, runtime en borrador |
| bartowski/Ling-3.2-air-GGUF | no disponible | no disponible | MIT (heredada) | GGUF | Publicado en Hugging Face |
| inclusionAI/Ling-3.2-air | no disponible | no disponible | MIT (heredada) | no disponible | Modelo base original |

No se dispone de datos suficientes para comparar rendimiento, parametros ni contexto con alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: todas las puertas de calidad aparecen como "not yet re-measured", por lo que no hay garantia documentada de que la salida coincida con la de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento, muestreo y decodificacion especulativa no estan confirmados.
- Sin soporte de vision: el modelo original admite entrada de imagen, pero Loom no la soporta.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con carga concurrente.
- Salida maxima de 4.096 tokens, insuficiente para tareas que requieran respuestas muy largas.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero se hereda del modelo base y del GGUF de bartowski; conviene verificar las condiciones del modelo original `inclusionAI/Ling-3.2-air`.
- Idiomas soportados: no disponibles, lo que impide confirmar cobertura multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Ling-3.2-air-loom
- GGUF base: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
