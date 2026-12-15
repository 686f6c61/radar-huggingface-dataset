# loom-draft/MaziyarPanahi-Qwen3-4B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-4B-loom` es un paquete de despliegue del modelo Qwen3-4B en cuantizacion Q4_K_M, empaquetado en el formato Loom (`.loom` y `model.json`) para su ejecucion en GPUs AMD mediante el runtime `loom-serve` del ecosistema ROCm/hrx-system. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad generado con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-4B-GGUF` (`Qwen3-4B.Q4_K_M.gguf`, revision `b507d8f`).

El objetivo del paquete es ofrecer una via de inferencia nativa para hardware AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con una API compatible con OpenAI (`/v1/chat/completions`) y un preset de 40.960 tokens de contexto por peticion. Su relevancia es experimental: se trata de un runtime en estado de borrador (draft) que no puede servirse con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin compilar `loom-serve` desde un commit concreto de `loom-port`.

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parametros de la familia Qwen3 de Alibaba, aqui en cuantizacion de 4 bits (Q4_K_M). La ficha refleja el estado del paquete en el momento de su publicacion: el repositorio ocupa 0,0 GB, no tiene descargas ni valoraciones, y las mediciones de rendimiento y correctitud en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); empaquetado en formato Loom para `loom-serve` |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-4B.Q4_K_M.gguf`) empaquetado en programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio. El modelo subyacente es Qwen3-4B, un transformer denso de la familia Qwen3, y el artefacto publicado es un port generado automaticamente con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. La generacion se hizo "sin LLM en el bucle", es decir, el generador produce los programas `.loom` a partir del GGUF y de `llm_config.json` sin intervencion de un modelo de lenguaje.

El paquete contiene `model.json` y `model.json.lock` (con hashes SHA-256 verificados por `loom-fetch`), los programas generados en `program/*.loom` y `weights.loom`, el `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion. El checkpoint de origen es `MaziyarPanahi/Qwen3-4B-GGUF` en la revision `b507d8f`, archivo `Qwen3-4B.Q4_K_M.gguf`. No se dispone de datos sobre el dataset de entrenamiento de Qwen3-4B, el numero de tokens, ni sobre si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones extensas.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "no determinado" en la model card; existe una puerta de correctitud (`agent`) para el bucle multi-turno de llamadas a herramientas, pero aun no se ha vuelto a medir.
- Razonamiento / modo thinking: estado "no determinado"; el paquete declara "reasoning effort" como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; hay una puerta de correctitud (`sampling`) pendiente de re-medicion.
- Concurrencia: 1 peticion concurrente; existe una puerta de consistencia (`consistency`) pendiente de re-medicion.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, aprovechando el preset de 40.960 tokens de contexto para cargar documentos largos en memoria sin fragmentar la ventana.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y orquestadores que ya hablan el protocolo de OpenAI sin adaptar el codigo de la aplicacion.
- Prototipado de pipelines de agentes: las puertas `agent` y `agent_think_off` del benchmark estan disenadas para validar bucles multi-turno de tool calling, por lo que el paquete sirve para probar agentes en hardware AMD antes de llevarlos a produccion.
- Evaluacion de portabilidad de GGUF a Loom: util para equipos que quieran comparar la salida de `loom-serve` frente a `llama.cpp` con el mismo GGUF, usando las puertas `golden`, `compare` y `kl` del benchmark.
- Analisis de documentos extensos: con 40.960 tokens de contexto y salida de hasta 4.096 tokens, es adecuado para resumir o extraer informacion de documentos de decenas de miles de tokens en una sola peticion.
- Integracion con Lemonade: el flujo documentado (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-4B-loom`) permite incorporar el paquete a un entorno Lemonade existente, aunque con la advertencia de que las versiones publicadas aun no pueden servirlo.
- Banco de pruebas de correctitud numerica: las puertas `kernel_tests`, `logits` y `decision` permiten verificar que los kernels generados coinciden con las implementaciones de referencia y con `llama.cpp` en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "aun no se han vuelto a medir", y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base es Qwen3-4B en Q4_K_M, pero la tarjeta no publica cifras de memoria.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el unico hardware objetivo declarado. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el paquete esta orientado a un APU AMD con memoria unificada; no se confirma compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (runtime hrx-loom), Lemonade (`lemonade pull`), y compilacion manual de `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Qwen3-4B-loom` | 4B (Qwen3-4B) | 40.960 tokens por peticion | Loom (`.loom`, `model.json`) | MIT | AMD Strix Halo (gfx1151) |
| `MaziyarPanahi/Qwen3-4B-GGUF` | 4B | No disponible | GGUF (Q4_K_M) | MIT (heredada del base) | Generico con llama.cpp |
| Qwen3-4B (modelo base) | 4B | No disponible en la informacion proporcionada | Safetensors (original) | No disponible en la informacion proporcionada | Generico |

La comparativa se limita a estos tres artefactos porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria. La diferencia clave entre ellos es el formato y el runtime: el paquete Loom es un port especifico para AMD Strix Halo, mientras que el GGUF de origen es portable a cualquier runtime compatible con GGUF.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit concreto.
- Sin mediciones de rendimiento ni de correctitud: todas las puertas de correctitud y las cifras de rendimiento en Strix Halo estan pendientes de re-medicion; no hay evidencia registrada de que el port coincida con `llama.cpp`.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined" en la model card.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con carga concurrente.
- Salida maxima de 4.096 tokens por respuesta, inferior a la ventana de contexto de 40.960 tokens.
- Sin soporte de vision, audio ni decodificacion especulativa en este paquete.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingue del paquete.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo base Qwen3-4B no se detalla en la informacion proporcionada; conviene verificar las condiciones del checkpoint de origen antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; son riesgos inherentes a un modelo de 4B en Q4_K_M.
- Repositorio sin adopcion: 0 descargas y 0 valoraciones en el momento de la consulta, y tamano de repo de 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que la tarjeta es preliminar.
- Dependencia de hardware concreto: el paquete esta orientado a gfx1151; no se documenta compatibilidad con otras GPUs AMD ni con NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-4B-loom
- Checkpoint GGUF de origen: https://huggingface.co/MaziyarPanahi/Qwen3-4B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
