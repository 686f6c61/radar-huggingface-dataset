# loom-draft/unsloth-Qwen3-8B-loom

## Resumen

`loom-draft/unsloth-Qwen3-8B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-8B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-8B-GGUF` para su ejecucion sobre GPUs AMD: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` contra el runtime `ROCm/hrx-system`.

No es un modelo nuevo ni un fine-tuning: es una distribucion empaquetada del Qwen3-8B de 8.000 millones de parametros en cuantizacion UD-Q4_K_XL, con configuracion de memoria y comandos de servicio especificos para cada GPU. Su interes radica en que ofrece un camino de despliegue nativo en el ecosistema Loom/Lemonade para hardware AMD de consumo y semiprofesional, con mediciones publicadas frente a llama.cpp ROCm.

El paquete se marca explicitamente como runtime en borrador ("draft runtime"): las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B, heredada del modelo base) |
| Parametros totales | 8.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens nativos; hasta 36.864 tokens por peticion con presupuesto de memoria de 15 GB en gfx1201 |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Modelo base | unsloth/Qwen3-8B-GGUF |
| Hardware objetivo | AMD Strix Halo (gfx1151), Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: sirve el GGUF `Qwen3-8B-UD-Q4_K_XL.gguf` de Unsloth, que corresponde al Qwen3-8B en cuantizacion dinamica de 4 bits. La informacion disponible no detalla la arquitectura interna del modelo base (atencion, capas, dimensiones) ni los datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. Tampoco se documentan innovaciones tecnicas propias del modelo.

La aportacion tecnica del paquete es de runtime: `loom-port` genera programas `.loom` y una tarjeta `model.json` con presets de memoria (`--pool_backing=fixed`, `--memory_bytes`, `--state_slab_bytes`, `--weight_slab_bytes`) y parametros de espera activa de completions (`completion_spin_ns=4294967295`). El paquete incluye dos presets de chat (`chat` para Strix Halo y `chat-16gb` para gfx1201 16 GB). No usa todavia el drafter clasificado `dflash` para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento, codigo y matematicas: capacidades heredadas de Qwen3-8B; la informacion disponible no cuantifica su rendimiento.
- Contexto largo: hasta 40.960 tokens nativos, con hasta 36.864 tokens por peticion en gfx1201 bajo el presupuesto de 15 GB.
- Servicio concurrente: el benchmark mide 4 streams en paralelo (agregado de decodificacion), aunque los valores no se registraron en la tabla publicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, modo agente y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en equipos con Ryzen AI Max+ 395: el preset `chat` permite servir el modelo con `loom-serve` y consumirlo desde una API compatible con OpenAI, sin depender de la nube.
- Procesado de documentos largos en GPU de 16 GB: con 36.864 tokens por peticion en gfx1201 se pueden resumir o analizar contratos, informes o ficheros de codigo extensos en una sola pasada.
- Prototipado de aplicaciones con API OpenAI: el endpoint `/v1/chat/completions` permite sustituir llamadas a la nube por inferencia local en entornos de desarrollo con hardware AMD.
- Evaluacion de rendimiento en hardware AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm, util para decidir entre motores de inferencia en Strix Halo o RX 9070.
- Despliegue en estaciones de trabajo con RX 9070 XT / RX 9070: el preset `chat-16gb` fija un presupuesto de memoria de 15 GB y slabs de estado y pesos, lo que simplifica la configuracion en GPUs de 16 GB.
- Integracion con Lemonade: `lemonade pull loom-draft/unsloth-Qwen3-8B-loom` permite incorporar el modelo a un flujo de gestion de modelos local, una vez que la version publicada del runtime soporte el commit requerido.
- Experimentacion con el ecosistema Loom: util para desarrolladores que quieran probar el formato `.loom` y comparar su rendimiento con llama.cpp en el mismo GGUF y las mismas prompts.

## Benchmarks y rendimiento

Mediciones publicadas para Strix Halo (gfx1151), AMD DevLab Dispatch, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 42,6 | +0 % |
| Decodificacion tok/s, contexto 2k | 39,9 | +0 % |
| Decodificacion tok/s, contexto 32k | 21,6 | -4 % |
| Prefill tok/s, documento 1k | 560,1 | -55 % |
| Prefill tok/s, documento 2k | 366,8 | -70 % |
| Prefill tok/s, documento 8k | 117,2 | -89 % |
| Prefill tok/s, documento 16k | 57,6 | -94 % |
| Prefill tok/s, documento 32k | 28,3 | -96 % |
| 4 streams, decodificacion agregada | no registrado | no disponible |
| Decodificacion especulativa | n/a | n/a |

La tabla correspondiente a Radeon gfx1201 16 GB aparece en la model card sin valores en la informacion proporcionada. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el preset de gfx1201 fija un presupuesto de 15.000.000.000 bytes (aproximadamente 14 GB) para el pool de memoria; en Strix Halo se usa memoria unificada con `--pool_backing=fixed`.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en las dos familias AMD indicadas; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`) y, como alternativa, llama.cpp ROCm con el mismo GGUF. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven aun estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Throughput estimado en Strix Halo a 85 W: 42,6 tok/s en decodificacion con prompt corto, 39,9 tok/s a 2k de contexto y 21,6 tok/s a 32k; prefill de 560,1 tok/s para 1k y 28,3 tok/s para 32k.
- Latencia y throughput en gfx1201: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | unsloth-Qwen3-8B-loom | unsloth/Qwen3-8B-GGUF | llama.cpp ROCm (mismo GGUF) |
|---|---|---|---|
| Parametros | 8.000 millones | 8.000 millones | 8.000 millones |
| Contexto | 40.960 nativos; 36.864 por peticion en gfx1201 | 40.960 (segun modelo base) | Configurable (`-c 65536` en el benchmark) |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Licencia | MIT | MIT (heredada) | MIT |
| Motor | Loom (hrx-system) | Cualquiera compatible con GGUF | llama.cpp ROCm |
| Rendimiento en Strix Halo | 42,6 tok/s decodificacion corta; prefill inferior a llama.cpp | Depende del motor | Igual o superior en prefill (margenes de +55 % a +96 %) |
| Disponibilidad | Runtime en borrador, requiere compilar `loom-serve` | Publicado y estable | Publicado y estable |

## Limitaciones y advertencias

- Runtime en borrador: `hrx-loom 0.3.0` y Lemonade no pueden servir el paquete sin compilar `loom-serve` desde el commit `c78994a957` de `loom-port`; el flujo `lemonade pull` no funcionara hasta que se publique una version con esa revision.
- Rendimiento inferior en prefill: entre un 55 % y un 96 % por debajo de llama.cpp ROCm en documentos de 1k a 32k tokens en Strix Halo, lo que penaliza cargas con prompts largos.
- Solo hardware AMD: no hay soporte documentado para GPUs NVIDIA ni para GPUs AMD distintas de gfx1151 y gfx1201 de 16 GB.
- Sin decodificacion especulativa: el paquete no usa todavia el drafter `dflash`.
- Repo de 0.0 GB en metadatos: los pesos no parecen estar alojados en el repositorio de Hugging Face; el flujo `loom-fetch` los descarga desde otra fuente.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no documentados en la informacion disponible; son los inherentes al modelo base Qwen3-8B.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de Unsloth.
- Mediciones con ruido: los margenes dentro de +-3 % se consideran empate segun la metodologia del autor; los runners de DevLab varian entre sesiones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-8B-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-GGUF
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50325604135
