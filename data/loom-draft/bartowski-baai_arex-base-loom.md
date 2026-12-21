# loom-draft/bartowski-BAAI_AREX-Base-loom

## Resumen

`loom-draft/bartowski-BAAI_AREX-Base-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `BAAI_AREX-Base-IQ2_S.gguf`, publicado originalmente por bartowski a partir del modelo BAAI AREX-Base. No es un modelo nuevo ni un fine-tuning: es una conversión del GGUF a programas `.loom` y una tarjeta `model.json` generadas automáticamente por la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso.

El objetivo es ejecutar AREX-Base cuantizado en IQ2_S sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a través de una API compatible con OpenAI (`/v1/chat/completions`). Es relevante para desarrolladores que trabajan con hardware AMD y quieren servir modelos GGUF sin depender de llama.cpp, aunque el paquete se publica como runtime en borrador: ni hrx-loom 0.3.0 ni Lemonade pueden servirlo todavía sin compilar `loom-serve` desde el commit indicado.

El contexto por petición es de 40.960 tokens, con 1 petición concurrente y un máximo de 4.096 tokens de salida. El repositorio ocupa 0.0 GB y tiene 30 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base BAAI AREX-Base; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | IQ2_S (única variante incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`BAAI_AREX-Base-IQ2_S.gguf`) convertido a programas `.loom` y `weights.loom` |
| Modelo base | `bartowski/BAAI_AREX-Base-GGUF` (commit `c43211f`) |
| Runtime | Loom sobre ROCm/hrx-system (commit `cffb8e5e85`), `loom-port` `85a695125d` |
| Concurrencia | 1 petición concurrente |
| Máximo de salida | 4.096 tokens (preset `max_tokens`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento: no hay información sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO. Lo único documentado es el proceso de conversión: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF IQ2_S de bartowski, con los ficheros fuente fijados por sha256 y verificados por `loom-fetch`.

La innovación técnica relevante no está en el modelo sino en el runtime: Loom compila kernels específicos para la GPU destino y expone una API compatible con OpenAI. El paquete documenta un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para comparar la salida frente a llama.cpp con el mismo GGUF, pero en Strix Halo todas aparecen como "not yet re-measured", es decir, sin evidencia registrada. La decodificación especulativa figura como no aplicable.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición.
- Tool calling: no determinado ("not determined" en la tabla de features).
- Razonamiento / thinking: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalties): no determinado.
- Concurrencia: 1 petición simultánea.
- Decodificación especulativa: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat en Strix Halo: desplegar el modelo con `loom-serve` y consumirlo desde una aplicación mediante `curl` o cualquier cliente compatible con OpenAI, aprovechando el contexto de 40.960 tokens para conversaciones largas en una única GPU integrada.
- Evaluación de la pila Loom frente a llama.cpp: usar las puertas de corrección (`golden`, `compare`, `kl`, `sampling`) para medir divergencias token a token entre ambos runtimes sobre el mismo GGUF IQ2_S, una vez re-medidas en gfx1151.
- Prototipado de agentes con tool calling: el paquete incluye puertas `agent` y `agent_think_off` para validar bucles multi-turno de llamadas a herramientas, aunque el soporte de tool calling está marcado como no determinado y conviene verificarlo antes de producción.
- Integración en Lemonade: `lemonade pull loom-draft/bartowski-BAAI_AREX-Base-loom` permite incorporar el modelo a un servidor local gestionado, siempre que la versión de hrx-loom incluya el commit de runtime requerido.
- Benchmarking de cuantización IQ2_S en AMD: comparar calidad y velocidad de IQ2_S frente a otras cuantizaciones del mismo modelo base en hardware gfx1151.
- Pruebas de regresión de kernels: ejecutar `kernel_tests` para validar los kernels generados por `loom-port` contra implementaciones de referencia antes de adoptar una nueva versión del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección aparecen sin evidencia registrada. Tampoco hay comparativa de rendimiento frente a llama.cpp con valores numéricos.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del checkpoint IQ2_S no se indica en la información proporcionada; el repo ocupa 0.0 GB).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete está orientado a ROCm/hrx-system.
- Despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque se requiere compilar desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`).
- Opciones de runtime recomendadas en la card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/bartowski-BAAI_AREX-Base-loom` | no disponible | 40.960 tokens | MIT | `.loom` sobre Loom (ROCm) | Runtime en borrador, gates sin re-medir |
| `bartowski/BAAI_AREX-Base-GGUF` | no disponible | no disponible | MIT (heredada) | GGUF (IQ2_S y otras) | Checkpoint fuente, ejecutable con llama.cpp |
| BAAI AREX-Base (upstream) | no disponible | no disponible | no disponible | pesos originales | Modelo base con soporte de imagen |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system (`cffb8e5e85`) y no los sirven hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Tool calling y razonamiento marcados como "not determined": no asumir su funcionamiento en producción sin validación previa.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí lo tiene.
- Concurrencia limitada a 1 petición simultánea.
- Cuantización IQ2_S: es una cuantización de muy baja precisión (2 bits), con el riesgo de degradación de calidad asociado; no hay mediciones de perplejidad ni benchmarks en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base upstream, que no figura en la información proporcionada.
- El paquete solo se ha probado (y ni siquiera re-medido) en gfx1151; no hay datos para otras GPU AMD ni NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-BAAI_AREX-Base-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/BAAI_AREX-Base-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
