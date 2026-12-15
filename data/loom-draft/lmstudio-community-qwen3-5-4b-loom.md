# loom-draft/lmstudio-community-Qwen3.5-4B-loom

## Resumen

`loom-draft/lmstudio-community-Qwen3.5-4B-loom` es un paquete de despliegue para AMD Loom (`.loom` programs y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen3.5-4B-Q4_K_M.gguf` de `lmstudio-community/Qwen3.5-4B-GGUF`. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del Qwen3.5-4B en cuantizacion Q4_K_M para el runtime Loom de ROCm/hrx-system, orientado a hardware AMD (tag `strix-halo`, gfx1151). El autor es `loom-draft` y la generacion se hizo con la herramienta `loom-port` (commit `40c6eb6cf9`) sin LLM en el bucle.

El interes del paquete es de infraestructura, no de modelado: permite servir un Qwen3.5-4B cuantizado en Q4_K_M sobre GPUs AMD mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es un draft runtime: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

El repositorio tiene 0 descargas, 0 likes, tamano 0.0 GB y fue creado el 2026-12-15. Los datos de rendimiento y las puertas de correccion aparecen como "not yet re-measured" en la model card, por lo que no hay evidencia publicada de calidad numerica para este paquete concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.5-4B; no se detalla en la model card) |
| Parametros totales | 4B (segun el nombre del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado en programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Max tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento de Qwen3.5-4B: no hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Todo lo relativo a arquitectura, datos y entrenamiento debe consultarse en la documentacion del modelo base `lmstudio-community/Qwen3.5-4B-GGUF` y del Qwen3.5-4B original, no en este paquete.

Lo que si documenta la model card es la capa de despliegue: el paquete contiene `program/*.loom` y `weights.loom` (programas Loom generados), `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencia de gates, y `REPORT.md` con el setup y los comandos de medida. La generacion se hizo con `loom-port` commit `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`, con backports del runtime. El checkpoint fuente es `Qwen3.5-4B-Q4_K_M.gguf` en el commit `f9f88ac` de `lmstudio-community/Qwen3.5-4B-GGUF`. No se aplico decodificacion especulativa (marcada como "not applicable") ni hay modo de razonamiento con esfuerzo configurable ("not applicable").

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible (no se listan idiomas en los metadatos).

## Casos de uso

- Despliegue local de un LLM de 4B en hardware AMD Strix Halo: el paquete esta pensado para servir Qwen3.5-4B en Q4_K_M sobre GPUs gfx1151 mediante `loom-serve` o Lemonade, evitando depender de CUDA y de llama.cpp en ese hardware.
- Asistente conversacional de contexto largo: con 40.960 tokens por peticion se pueden mantener conversaciones multi-turno extensas o procesar documentos largos (la model card menciona pruebas con documentos de 1k-32k tokens en las puertas de correccion).
- Integracion en aplicaciones que ya hablan la API de OpenAI: al exponer `/v1/chat/completions`, el modelo se puede enchufar en clientes y frameworks existentes sin cambiar el codigo de integracion, solo apuntando a `http://127.0.0.1:8080`.
- Evaluacion comparativa frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`, `consistency`, `agent`) disenadas para comparar token a token la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF; util para equipos que validan runtimes alternativos.
- Prototipado de pipelines de generacion de texto en entornos AMD: para desarrolladores que quieren probar un 4B cuantizado en Q4_K_M en un equipo con Ryzen AI Max+ 395 antes de decidir un despliegue en produccion.
- Base para fine-tuning o destilacion posterior: al ser un checkpoint Qwen3.5-4B con licencia MIT, el paquete sirve como referencia de despliegue del modelo base, aunque el fine-tuning se haria sobre el modelo original, no sobre los programas `.loom`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Para un modelo de 4B en Q4_K_M, la estimacion habitual ronda los 2,5-3 GB de pesos, mas overhead de contexto; con 40.960 tokens de contexto el consumo de KV cache puede ser considerable, pero no hay cifras publicadas para este paquete.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La model card no lista otras GPUs soportadas.
- Compatibilidad con GPU consumer: no disponible; el paquete esta etiquetado para Strix Halo y no se documenta soporte en RTX 4090, A100, H100 ni otras.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/lmstudio-community-Qwen3.5-4B-loom`), y `loom-fetch` para descargar el paquete. Importante: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, usa CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponible; no hay mediciones publicadas.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para este paquete, por lo que la comparativa se limita a caracteristicas de despliegue y licencia.

| Modelo / paquete | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-Qwen3.5-4B-loom` | 4B | 40.960 tokens | `.loom` (GGUF Q4_K_M empaquetado) | MIT | Hugging Face, draft runtime |
| `lmstudio-community/Qwen3.5-4B-GGUF` (modelo base) | 4B | no disponible en esta ficha | GGUF | MIT (heredada) | Hugging Face |
| Qwen3.5-4B original | 4B | no disponible en esta ficha | safetensors (presumible) | MIT (heredada) | Hugging Face / Qwen |

La diferencia principal frente al checkpoint GGUF de origen es el runtime: el paquete Loom esta orientado a GPUs AMD Strix Halo con `loom-serve`, mientras que el GGUF de `lmstudio-community` se sirve con llama.cpp, LM Studio u otros. No hay datos de benchmarks que permitan comparar calidad o velocidad entre ambos.

## Limitaciones y advertencias

- Draft runtime: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`. Esto limita su uso en produccion hoy.
- Sin evidencia de correccion: todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay garantia publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de throughput ni latencia en Strix Halo.
- Tool calling y razonamiento: estado "not determined"; no se puede asumir que funcionen en este paquete.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tenga.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico concurrente.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`), insuficiente para tareas que requieran respuestas muy largas.
- Idiomas soportados no documentados en los metadatos del paquete.
- Riesgo de alucinacion: no hay evaluaciones publicadas para este paquete; el riesgo es el inherente al modelo base Qwen3.5-4B, no medido aqui.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen3.5-4B y del checkpoint `lmstudio-community/Qwen3.5-4B-GGUF` antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes, creado el 2026-12-15: no hay senales de adopcion ni de mantenimiento continuado.
- El tamano del repo aparece como 0.0 GB en los metadatos, lo que puede indicar que los ficheros no estan subidos o que la medicion no es fiable; verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3.5-4B-loom
- Modelo base (GGUF): https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a Loom (marca de ropa francesa), no al runtime AMD Loom; no se han incluido como enlaces relevantes.
