# loom-draft/lmstudio-community-gpt-oss-20b-loom

## Resumen

`loom-draft/lmstudio-community-gpt-oss-20b-loom` es un paquete de despliegue para AMD Loom (el runtime `hrx-loom` / `loom-serve` del ecosistema ROCm) que empaqueta el checkpoint GGUF `gpt-oss-20b-MXFP4.gguf` de `lmstudio-community/gpt-oss-20b-GGUF` sin modificar sus pesos. No es un modelo entrenado ni un fine-tune: es una conversión de formato generada con `loom-port` (commit `40c6eb6cf9`) que produce programas `.loom`, un `model.json` y el tokenizador, con el objetivo de ejecutar el modelo sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés es de infraestructura más que de modelado: permite servir un modelo de la familia gpt-oss de 20 000 millones de parámetros en cuantización MXFP4 a través de una API compatible con OpenAI (`/v1/chat/completions`), con 40 960 tokens de contexto por petición y un máximo de 4 096 tokens de salida. El paquete se publica como borrador ("draft runtime"): requiere compilar `loom-serve` desde el mismo commit de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

La arquitectura, el entrenamiento y los idiomas del modelo subyacente no se documentan en esta ficha; la model card solo describe el empaquetado y las pruebas de corrección del runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `gpt-oss-20b`) |
| Parámetros totales | no disponible (el nombre del checkpoint indica 20b) |
| Parámetros activos | no disponible |
| Longitud de contexto | 40 960 tokens por petición |
| Tipos de cuantización | MXFP4 (checkpoint `gpt-oss-20b-MXFP4.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado en programas `.loom` + `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` |
| Tokens máximos de salida | 4 096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Runtime | `hrx-loom` / `loom-serve` (ROCm), dispositivo `amdgpu://` |
| Modelo base | `lmstudio-community/gpt-oss-20b-GGUF` @ `21f8a86` |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura del modelo subyacente (tipo de transformer, atención, capas, cabezas, vocabulario) ni sobre su proceso de entrenamiento, número de tokens, composición del dataset o técnicas de alineación como RLHF o DPO. La model card se limita al empaquetado.

Lo que sí se detalla es la cadena de herramientas del paquete: `loom-port` (generador, sin LLM en el bucle) traduce el GGUF a programas `.loom` compilados contra `ROCm/hrx-system` en la revisión `4804a0259e`, con backports de runtime propios. El repositorio incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256 (verificados por `loom-fetch`), los programas generados, el tokenizador, la configuración `llm_config.json`, `info.json` con mediciones y evidencias de gates, y `REPORT.md` con el detalle de cómo se midió cada valor. El esquema de la tarjeta es `loom-card/3`.

## Capacidades

- Generación de texto mediante API compatible con OpenAI: `POST /v1/chat/completions`.
- Contexto de 40 960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4 096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: marcado como "no aplicable" en la tabla de características del paquete.
- Esfuerzo de razonamiento: "no determinado".
- Decodificación especulativa: "no aplicable".
- Entrada de imagen y de audio: "no aplicable".
- Muestreo (temperature, top_k, seed, penalizaciones): "no determinado".
- Capacidades multilingües: no disponible.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat en GPUs AMD: el paquete expone un endpoint `/v1/chat/completions` que se puede consumir con `curl` o cualquier cliente compatible con OpenAI, pensado para ejecutarse en un Ryzen AI Max+ 395 (gfx1151) con `loom-serve`.
- Asistentes sobre documentos largos: los 40 960 tokens de contexto permiten pasar informes, contratos o bases de código extensas en una sola petición sin trocear, siempre que la salida quepa en 4 096 tokens.
- Integración en Lemonade: `lemonade pull loom-draft/lmstudio-community-gpt-oss-20b-loom` permite incorporar el paquete al gestor de modelos de Lemonade una vez que la versión publicada de `hrx-loom` incluya la revisión necesaria.
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye gates de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) diseñados para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en una herramienta de validación de kernels.
- Prototipado de agentes con tool calling: aunque el soporte está "no determinado", el gate `agent` y `agent_think_off` están definidos para validar bucles multi-turno con llamadas a herramientas; sirve como banco de pruebas antes de llevar el flujo a producción.
- Despliegue en un único equipo sin GPU NVIDIA: al estar orientado a `amdgpu://` y a memoria unificada de Strix Halo, cubre el caso de estaciones de trabajo o mini-PC AMD donde no hay CUDA disponible.
- Reproducibilidad de pesos: `loom-fetch` verifica por sha256 los ficheros fuente fijados en `model.json.lock`, útil en entornos con requisitos de trazabilidad del artefacto desplegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Respecto a rendimiento del runtime, la model card indica que las mediciones para Strix Halo (gfx1151) "no se han vuelto a medir todavía", y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada. No hay cifras de latencia ni de throughput publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es de 20 000 millones de parámetros en MXFP4, pero la model card no publica huella de memoria; el despliegue está pensado para memoria unificada de APU (Strix Halo), no para VRAM discreta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU AMD ni NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; el único dispositivo referenciado es `amdgpu://` sobre Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque para este paquete hay que compilarlo desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade mediante `lemonade pull`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Ajustes de ejecución relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado; las mediciones de rendimiento de la tarjeta usan esa configuración.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | `lmstudio-community/gpt-oss-20b-GGUF` | Runtime llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Empaquetado `.loom` del GGUF, sin modificar pesos | Checkpoint GGUF de referencia | Motor de inferencia alternativo |
| Parámetros | 20b (según nombre del checkpoint) | 20b | 20b |
| Contexto | 40 960 tokens por petición | no disponible en la información | no disponible en la información |
| Cuantización | MXFP4 | MXFP4 (y otras variantes en el repo) | MXFP4 |
| Licencia | MIT | MIT (heredada) | según el proyecto |
| Plataforma | AMD ROCm / Strix Halo | Multiplataforma | Multiplataforma |
| Estado | Borrador; gates sin re-medir | Publicado | Referencia usada por los gates de Loom |

No hay datos de rendimiento comparativo publicados para este paquete, por lo que la comparación se limita a formato, plataforma y estado de validación.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de `ROCm/hrx-system` (`4804a0259e`) y no los sirven las versiones publicadas de `hrx-loom` 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Ausencia total de evidencia de corrección: los doce gates de la tabla aparecen como "not yet re-measured" en Strix Halo, de modo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento sin medir: no hay cifras de latencia ni throughput para este paquete.
- Concurrencia limitada a una petición simultánea, lo que descarta usos con carga concurrente real.
- Límite de 4 096 tokens de salida por respuesta, que puede truncar respuestas largas aunque el contexto de entrada sea de 40 960 tokens.
- Tool calling, esfuerzo de razonamiento y parámetros de muestreo figuran como "no determinados": no deben asumirse en producción sin validación previa.
- Razonamiento, decodificación especulativa, imagen y audio están marcados como "no aplicable" en este paquete.
- Sin información sobre sesgos, riesgo de alucinación o cobertura idiomática del modelo subyacente en la documentación disponible.
- Licencia MIT declarada en la tarjeta; conviene verificar las condiciones del checkpoint base antes de un uso comercial.
- El paquete pesa 0,0 GB en el repositorio de Hugging Face y registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación comunitaria.
- La búsqueda web realizada devolvió únicamente resultados sobre Loom (la herramienta de grabación de vídeo) y la marca de ropa homónima, sin relación con este runtime; no hay fuentes externas que respalden el paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gpt-oss-20b-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/gpt-oss-20b-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
