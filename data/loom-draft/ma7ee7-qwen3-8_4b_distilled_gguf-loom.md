# loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom

## Resumen

`loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Ma7ee7/Qwen3.8_4B_Distilled_GGUF`, en concreto el fichero `qwen3-4b-thinking-2507.Q4_K_M.gguf`. El autor es `loom-draft` y el paquete se ha producido con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), apuntando al ecosistema Loom sobre ROCm/hrx-system.

El modelo subyacente es una destilacion de Qwen3 de 4B en cuantizacion Q4_K_M, orientada a razonamiento (la nomenclatura del fichero indica la variante thinking de 2507). El valor de este repositorio no es el modelo en si, sino empaquetarlo para ejecutarse en GPU AMD mediante Loom, con una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y 4.096 tokens maximos de salida.

Es relevante ahora porque permite servir un modelo de 4B en hardware AMD (objetivo declarado: Strix Halo, gfx1151) sin depender de llama.cpp, aunque el propio autor advierte de que se trata de un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y las mediciones de rendimiento y correccion no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles de la arquitectura base no disponibles) |
| Parametros totales | 4B (segun la denominacion del modelo base; no se detalla en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` generado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y programas `.loom` + `weights.loom` (formato Loom) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo base: solo indica que parte del checkpoint `Ma7ee7/Qwen3.8_4B_Distilled_GGUF` (commit `1b99506`), fichero `qwen3-4b-thinking-2507.Q4_K_M.gguf`. Por la nomenclatura cabe inferir que se trata de un modelo de la familia Qwen3 de 4B en variante "thinking" destilada, pero no hay en la informacion proporcionada datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica del paquete es el propio pipeline de Loom: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin modificar, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. No se aplica decodificacion especulativa (marcada como "not applicable") ni se soportan entradas de imagen o audio.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento: el checkpoint de origen es la variante thinking, pero la tarjeta marca "reasoning / thinking" como "not determined" en este paquete.
- Tool calling: marcado como "not determined" (sin evidencia registrada).
- Razonamiento multi-paso y agentes: existe una puerta de correccion `agent` y `agent_think_off` para bucles de tool calling multi-turno, pero sin medicion registrada.
- Multilingue: no disponible.
- Sampling: temperatura, top_k y semilla estan contemplados en la puerta `sampling`, pero el estado es "not determined".
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens (preset `max_tokens`).
- Sin soporte de imagen, audio ni decodificacion especulativa.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: el paquete expone una API compatible con OpenAI en `127.0.0.1:8080`, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse sin cambios de codigo, con 40.960 tokens de contexto por peticion.
- Razonamiento y resolucion de problemas en local: el checkpoint de origen es la variante thinking de Qwen3 de 4B, adecuada para tareas de razonamiento de un solo turno o conversaciones cortas donde no se quiera enviar datos a la nube.
- Prototipado de agentes y tool calling: las puertas `agent` y `agent_think_off` del benchmark de Loom estan disenadas para validar bucles multi-turno con llamadas a herramientas; util para equipos que quieran evaluar el runtime Loom frente a llama.cpp en ese escenario (sin evidencia de resultados todavia).
- Evaluacion comparativa de runtimes en GPU AMD: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) que comparan la salida de Loom contra llama.cpp sobre el mismo GGUF, lo que lo convierte en una herramienta para medir fidelidad numerica del runtime.
- Generacion de codigo asistida en entornos sin GPU NVIDIA: un modelo de 4B en Q4_K_M cabe en la memoria unificada de un Ryzen AI Max+ 395, permitiendo autocompletado y generacion de codigo en local con hasta 4.096 tokens de salida.
- Integracion en Lemonade: el paquete se puede traer con `lemonade pull loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom`, pensado para flujos de trabajo de IA local en escritorio con backend AMD.
- Analisis de documentos largos: con 40.960 tokens de contexto por peticion se pueden procesar documentos de decenas de miles de tokens en una sola llamada, aunque la concurrencia limitada a 1 peticion restringe el uso en servidores multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del modelo (4B en Q4_K_M, aproximadamente 2,5-3 GB de pesos) cabria en GPUs con 4 GB o mas de memoria, pero la informacion proporcionada no incluye mediciones.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: no confirmada; el runtime apunta a ROCm/hrx-system y a `amdgpu://`, sin datos sobre NVIDIA ni sobre GPUs AMD de escritorio discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y compilacion manual de `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, usa CPU mientras hay trabajo en la GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles (no se han vuelto a medir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom | 4B | 40.960 tokens | Loom (`.loom`) | MIT | Runtime en borrador para AMD; sin mediciones |
| Ma7ee7/Qwen3.8_4B_Distilled_GGUF | 4B | no disponible | GGUF (Q4_K_M) | no disponible | Checkpoint de origen, sin modificar |
| Qwen3-4B (familia base) | 4B | no disponible | safetensors / GGUF | no disponible | Modelo de referencia de la familia; datos no verificados en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: todas las puertas de correccion y rendimiento aparecen como "not yet re-measured"; no hay garantia publicada de que la salida coincida con llama.cpp en este hardware.
- Tool calling, razonamiento, sampling y pensamiento estan marcados como "not determined": no se ha verificado su funcionamiento en este paquete.
- Concurrencia limitada a 1 peticion concurrente, lo que impide uso en servidores multiusuario.
- Salida maxima de 4.096 tokens, inferior al contexto de 40.960 tokens; las respuestas largas requieren multiples turnos.
- Sin soporte de vision, audio ni decodificacion especulativa.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se trata de un modelo de 4B, con las limitaciones tipicas de ese tamano.
- Sesgos conocidos: no documentados.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El repositorio tiene 0.0 GB de tamano declarado y 54 descargas, sin likes: senal de que es un paquete muy reciente y poco validado por la comunidad.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en la GPU; en entornos compartidos puede degradar el rendimiento del sistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Ma7ee7-Qwen3.8_4B_Distilled_GGUF-loom
- Checkpoint base: https://huggingface.co/Ma7ee7/Qwen3.8_4B_Distilled_GGUF
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
