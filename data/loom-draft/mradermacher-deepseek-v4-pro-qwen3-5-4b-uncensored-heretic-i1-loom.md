# loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-loom

## Resumen

`loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-loom` es un paquete de despliegue en formato Loom (`.loom` programs mas una tarjeta `model.json`) que empaqueta el checkpoint GGUF cuantizado Q4_K_M `DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.i1-Q4_K_M.gguf`, procedente del repositorio `mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso de generacion.

El interes de esta ficha no esta en el modelo base (un fine-tune de 4B de la familia Qwen3.5, con la etiqueta "UNCENSORED" y "heretic" indicando que se ha reducido o eliminado el ajuste de rechazo), sino en el formato de distribucion: Loom es un runtime de inferencia orientado a GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y este paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. El paquete es un borrador de runtime: requiere compilar `loom-serve` desde el mismo commit de `loom-port` porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

El repositorio ocupa 0,0 GB, no registra descargas ni likes, y no incluye resultados de rendimiento re-medidos para Strix Halo. La informacion disponible sobre el modelo subyacente es escasa: no hay model card detallada ni datos de arquitectura, contexto o entrenamiento mas alla de lo que se deduce del nombre y de los ficheros del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5, transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | aproximadamente 4B (segun el nombre del checkpoint; cifra no confirmada en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Decodificacion especulativa | no aplicable |
| Muestreo (temperature, top_k, seed) | no determinado |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente. Por el nombre del checkpoint (`DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1`) se trata de un fine-tune de aproximadamente 4.000 millones de parametros sobre una base de la familia Qwen3.5, con modificaciones de "uncensoring" (reduccion del comportamiento de rechazo) y cuantizado a Q4_K_M en formato GGUF. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas.

Lo que si esta documentado es el proceso de empaquetado: `loom-port` genera los programas `.loom` y `weights.loom` a partir del GGUF sin modificar el checkpoint (`generator alone, no LLM in the loop`), usando el commit `c78994a957` de `loom-port` construido contra `ROCm/hrx-system` en el commit `4804a0259e`. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 verificados por `loom-fetch`, `info.json` con las mediciones y `REPORT.md` con la metodologia. La card declara esquema `loom-card/3` y versiones de `loom-skills` y `hrx-loom` desconocidas.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Capacidad multimodal de imagen: el modelo upstream la soporta, pero Loom no la implementa en este paquete (marcado como no soportado).
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento y modo thinking: no determinado.
- Razonamiento multi-paso y agentes: no determinado (existe una puerta de correctitud `agent` definida, pero sin medicion registrada).
- Multilingue: no disponible (idiomas no declarados).
- Muestreo configurable (temperature, top_k, seed, penalizaciones): no determinado.
- Decodificacion especulativa: no aplicable en este paquete.
- Audio: no aplicable.

## Casos de uso

- Servidor local de chat en Strix Halo: desplegar `loom-serve` sobre el APU Ryzen AI Max+ 395 (gfx1151) y exponer `/v1/chat/completions` en `127.0.0.1:8080` para clientes compatibles con OpenAI. Adecuado porque el paquete esta generado especificamente para el backend AMD `amdgpu://` de Loom.
- Integracion con Lemonade: `lemonade pull loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-loom` para gestionar el modelo desde el gestor de servidores de Lemonade, aunque la card advierte de que la version publicada de Lemonade todavia no puede servirlo.
- Evaluacion de formatos de despliegue alternativos a llama.cpp: el paquete incluye puertas de correctitud (`golden`, `compare`, `kl`, `logits`, `sampling`) disenadas para comparar token a token contra una referencia de llama.cpp sobre el mismo GGUF, lo que lo hace util en trabajos de validacion de runtimes.
- Prototipado de asistentes conversacionales con contexto medio (hasta 40k tokens): util para resumir documentos de 1k-32k tokens y mantener conversaciones multi-turno, siempre que se acepte concurrencia de 1 peticion.
- Fine-tuning o destilacion posterior sobre un modelo de 4B sin rechazo: al estar bajo licencia MIT y en GGUF Q4_K_M, sirve como base para experimentos de ajuste con datasets propios en entornos de investigacion.
- Pruebas de inferencia en hardware AMD consumer: el objetivo declarado del formato Loom es ejecutar modelos en GPUs integradas AMD; este paquete permite medir latencia y throughput en gfx1151 frente a llama.cpp.
- No recomendado para produccion con requisitos de tool calling, agentes o vision, dado que esas capacidades estan sin determinar o no soportadas en este paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Un checkpoint Q4_K_M de ~4B suele ocupar del orden de 2,5-3 GB de pesos, pero la card no publica cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun el tag `strix-halo` y el backend `amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que esta generado para el backend AMD de Loom.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade como gestor. La card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hasta que haya una release con el commit requerido, hay que compilar `loom-serve` desde `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados en la card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han re-medido para este paquete.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo base ni de los paquetes comparables en la informacion disponible, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | ~4B (segun nombre) | 40.960 tokens | Loom (`.loom`), backend AMD | MIT | Borrador, requiere `loom-serve` compilado desde `loom-port` |
| `mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF` | ~4B | no disponible | GGUF, llama.cpp | MIT (segun este repo) | Publicado en Hugging Face |
| Modelos Qwen3.5 de ~4B (base sin fine-tune) | ~4B | no disponible | safetensors / GGUF | no disponible | Publicados por el autor original |
| DeepSeek-V4-Pro (modelo de referencia del nombre) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (modelos de ~4B cuantizados para ejecucion local) no puede hacerse con datos numericos porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- El paquete es un borrador de runtime ("Draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Todas las puertas de correctitud estan sin re-medir para Strix Halo; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente, lo que impide servir varios usuarios simultaneos.
- Salida maxima de 4.096 tokens por peticion, insuficiente para tareas de generacion larga.
- Tool calling, razonamiento/thinking y muestreo configurable estan marcados como "not determined"; no deben asumirse en produccion.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream la tenga.
- El modelo lleva las etiquetas "UNCENSORED" y "heretic": se ha modificado para reducir el rechazo, por lo que puede producir contenido inapropiado o no alineado con politicas de seguridad; requiere filtros y supervision en cualquier despliegue publico.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue.
- Licencia MIT en este repositorio, pero la licencia del modelo base no se detalla en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes: no hay senales de uso ni mantenimiento.
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime de IA; no aportan informacion tecnica relevante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (gestor de servidores): https://lemonade-server.ai/docs/guide/install/
