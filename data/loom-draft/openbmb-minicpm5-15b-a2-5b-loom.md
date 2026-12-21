# loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom

## Resumen

`loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom` es un paquete de despliegue para el runtime AMD Loom del checkpoint GGUF `openbmb/MiniCPM5-15B-A2.5B-GGUF` (variante Q4_K_M), generado con la herramienta `loom-port` (commit `85a695125d`, sin LLM en el bucle) contra ROCm/hrx-system `cffb8e5e85`. No es un modelo nuevo ni un fine-tune: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` que permiten servirlo vía API compatible con OpenAI (`/v1/chat/completions`) en GPUs AMD, en concreto la Strix Halo (gfx1151).

El interés radica en que ofrece una vía de ejecución nativa en Loom para un modelo MoE de la familia MiniCPM5 (15B totales, 2,5B activos, según el nombre del checkpoint), con contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida. Es un paquete en estado de borrador: el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavía no puede servirlo y las mediciones de rendimiento y correctitud en Strix Halo no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre del checkpoint; no detallada en la informacion disponible) |
| Parametros totales | 15B (segun nombre del checkpoint) |
| Parametros activos | 2,5B (segun nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`MiniCPM5-15B-A2.5B-Q4_K_M.gguf`) y programas `.loom` + `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime objetivo | AMD Loom / hrx-loom (Strix Halo, gfx1151) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de lo que sugiere su nombre: un transformer MoE con 15.000 millones de parametros totales y 2.500 millones activos por token. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. No hay innovaciones tecnicas documentadas en la model card del paquete.

Lo que si documenta la tarjeta es la capa de despliegue: `loom-port` genera programas `.loom` a partir del GGUF sin modificarlo, junto con `tokenizer.json`, `llm_config.json` e `info.json`. El paquete fija el checkpoint origen al commit `b88a799` y verifica los sha256 con `loom-fetch`. La tarjeta indica explicitamente que decodificacion especulativa, entrada de imagen y audio no son aplicables en este paquete, y que tool calling, razonamiento/thinking y muestreo quedan como "no determinado".

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida de hasta 4.096 tokens por respuesta.
- Tool calling / function calling: estado "no determinado" en la tarjeta.
- Razonamiento / thinking: estado "no determinado" en la tarjeta.
- Capacidades multimodales: no aplicables en este paquete (sin entrada de imagen ni audio).
- Decodificacion especulativa: no aplicable.
- Multilingue: no disponible (idiomas del modelo no declarados).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve via `loom-serve` en `amdgpu://` y expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptar el codigo.
- Analisis de documentos largos: con 40.960 tokens de contexto por peticion se pueden procesar informes, contratos o expedientes completos en una sola pasada, siempre que la salida no supere 4.096 tokens.
- Prototipado de aplicaciones sobre Loom: util para desarrolladores que quieran validar el runtime hrx-loom y la generacion de programas `.loom` con un modelo MoE de 15B en cuantizacion Q4_K_M.
- Investigacion sobre eficiencia MoE en GPUs AMD: al ser un MoE con 2,5B activos, permite estudiar el balance entre memoria ocupada (15B en Q4_K_M) y computo por token en gfx1151.
- Evaluacion de correctitud del runtime: las puertas `golden`, `compare`, `kl`, `sampling` y `agent` de loom-benchmark estan disenadas para comparar la salida de Loom contra llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas.
- Integracion en Lemonade: la tarjeta documenta `lemonade pull loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom` como via de instalacion, pensada para entornos de escritorio con GPU AMD.
- Servicio de un solo usuario en estacion de trabajo: la concurrencia de 1 peticion encaja en escenarios de uso personal o interno con baja simultaneidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, un checkpoint de 15B en Q4_K_M ocupa aproximadamente 9-10 GB de pesos, mas el pool de memoria del runtime y la cache KV para 40.960 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete esta generado para el backend `amdgpu://` de Loom y no se documenta soporte para NVIDIA ni para otras AMD.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade. Requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque la version publicada de hrx-loom 0.3.0 no sirve estos programas.
- Opciones de configuracion: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom` | 15B totales / 2,5B activos | 40.960 tokens | MIT | `.loom` + GGUF Q4_K_M, runtime Loom | Borrador, sin mediciones |
| `openbmb/MiniCPM5-15B-A2.5B-GGUF` | 15B totales / 2,5B activos | no disponible en la informacion proporcionada | MIT | GGUF, llama.cpp | Checkpoint de origen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de terceros comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: ninguna de las puertas de loom-benchmark tiene medicion registrada en Strix Halo; la tarjeta advierte que "una puerta sin ejecucion registrada no muestra evidencia".
- Sin datos de rendimiento: no hay mediciones de latencia ni throughput frente a llama.cpp en esta plataforma.
- Tool calling y razonamiento/thinking sin determinar: no se puede asumir que funcionen en produccion.
- Concurrencia limitada a 1 peticion: no apto para servicios multiusuario sin escalado externo.
- Salida maxima de 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas.
- Idiomas no declarados: no se puede garantizar un comportamiento multilingue concreto.
- Sesgos y alucinacion: no hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion del modelo base.
- Licencia MIT: permite uso comercial, pero el aviso de copyright y permiso debe incluirse; conviene verificar las condiciones del checkpoint origen `openbmb/MiniCPM5-15B-A2.5B-GGUF`, tambien MIT segun la tarjeta.
- Dependencia de hardware: solo se documenta la plataforma AMD Strix Halo (gfx1151); no hay garantia de funcionamiento en otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/openbmb-MiniCPM5-15B-A2.5B-loom
- Checkpoint base GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Checkpoint fijado: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF/tree/b88a799
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
