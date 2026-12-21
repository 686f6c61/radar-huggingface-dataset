# loom-draft/Nanbeige-Nanbeige4.3-3B-loom

## Resumen

Nanbeige-Nanbeige4.3-3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el proyecto loom-draft a partir del checkpoint GGUF sin modificar Nanbeige/Nanbeige4.3-3B-GGUF, en su cuantizacion Q4_K_M. No es un modelo nuevo: es una reempaquetado del modelo base Nanbeige4.3-3B de 3B parametros para ejecutarse sobre el runtime Loom de ROCm (hrx-system), orientado a GPUs AMD y, en particular, al chip Strix Halo (gfx1151).

El paquete se genero con la herramienta loom-port (solo el generador, sin LLM en el bucle) y expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia actual es limitada y experimental: la propia model card lo marca como "draft runtime", generado contra una revision concreta de ROCm/hrx-system, y advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, por lo que requiere compilar `loom-serve` desde el mismo commit de loom-port.

Los datos tecnicos del modelo base (arquitectura, entrenamiento, benchmarks) no aparecen en la informacion proporcionada; esta ficha se centra en lo que documenta la model card del paquete Loom y marca explicitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; el paquete contiene programas `.loom` generados para el runtime Loom) |
| Parametros totales | 3B (segun el nombre del modelo base; no se detalla en la card) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 56 descargas, 0 likes |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Nanbeige4.3-3B ni sus datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion (RLHF/DPO). Tampoco indica si es un transformer denso, MoE o hibrido. Toda esa informacion debe consultarse en la ficha del modelo base Nanbeige/Nanbeige4.3-3B-GGUF, que no forma parte de la informacion disponible.

Lo que si documenta el paquete es su capa de ejecucion: los programas `.loom` se generaron con loom-port (`85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime de loom-port. El paquete incluye `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion. El esquema de tarjeta es `loom-card/3`.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Tool calling: estado "no determinado" en la card (no hay evidencia registrada).
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable: no aplica.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, etc.): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens por preset.

## Casos de uso

- Despliegue local en GPUs AMD Strix Halo (gfx1151): el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://`, lo que permite servir un modelo de 3B cuantizado en Q4_K_M en hardware AMD Ryzen AI Max+ 395 sin depender de CUDA.
- Asistentes conversacionales con contexto largo: con 40.960 tokens por peticion, el modelo puede mantener conversaciones multi-turno o procesar documentos extensos en una sola ventana, siempre que se acepte la limitacion de una unica peticion concurrente.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar en clientes existentes (SDKs de OpenAI, frameworks de agentes) cambiando solo la URL base, lo que facilita pruebas de concepto sin reescribir el codigo.
- Evaluacion de la cadena de herramientas Loom: el paquete sirve como caso de prueba para validar `loom-fetch`, `loom-serve` y las puertas de correccion (`gates.sh`) frente a la referencia de llama.cpp, aunque las mediciones de esta card aun no se han repetido.
- Generacion de texto offline en entornos con GPU AMD: al ser un paquete autocontenido con tokenizer, configuracion y pesos, puede usarse en maquinas sin acceso a internet una vez descargado con `loom-fetch`.
- Banco de pruebas para comparativas de runtime: permite comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF Q4_K_M (aunque las cifras de esta card estan pendientes de re-medicion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 3B en Q4_K_M ocupa del orden de 2 GB de pesos, pero la card no publica cifras de memoria del runtime Loom.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395; el paquete se sirve sobre `amdgpu://`.
- Compatibilidad con GPU consumer: orientado a APUs AMD Strix Halo; no se menciona soporte para NVIDIA ni para otras GPU consumer.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade (`lemonade pull loom-draft/Nanbeige-Nanbeige4.3-3B-loom`), aunque la card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la card) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp estan pendientes.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa cuantitativa. A nivel estructural, la comparacion relevante es con el propio checkpoint de origen y con el runtime alternativo:

| Aspecto | Nanbeige-Nanbeige4.3-3B-loom | Nanbeige/Nanbeige4.3-3B-GGUF | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF (Q4_K_M) | GGUF (Q4_K_M) |
| Runtime | Loom / hrx-system (ROCm) | Cualquiera compatible con GGUF | llama.cpp |
| API | `/v1/chat/completions` estilo OpenAI | No aplica (checkpoint) | Servidor propio de llama.cpp |
| Contexto | 40.960 tokens por peticion | No disponible en esta info | No disponible en esta info |
| Licencia | MIT | MIT (segun el paquete) | MIT (segun el paquete) |
| Estado | Draft runtime, gates sin re-medir | Publicado | Referencia de correccion |

## Limitaciones y advertencias

- Runtime en borrador: el paquete se genero contra una revision concreta de ROCm/hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; requiere compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento sin medir en Strix Halo: no hay cifras de latencia ni throughput frente a llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con trafico paralelo.
- Salida maxima de 4.096 tokens por preset, insuficiente para tareas que requieran respuestas muy largas.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al tratarse de un modelo de 3B, conviene validar las salidas en produccion.
- Licencia MIT: permite uso comercial, pero el estado experimental del runtime y la ausencia de gates re-medidos desaconsejan su uso en produccion sin validacion propia.
- El tamano del repo aparece como 0,0 GB en los metadatos de Hugging Face, lo que no refleja el tamano real de los pesos; conviene verificar los archivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Nanbeige-Nanbeige4.3-3B-loom
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), no relacionados con este modelo.
