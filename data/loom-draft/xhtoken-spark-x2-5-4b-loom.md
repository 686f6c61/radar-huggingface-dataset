# loom-draft/XHToken-Spark-X2.5-4B-loom

## Resumen

XHToken-Spark-X2.5-4B-loom es un paquete de despliegue para el ecosistema Loom (runtime de ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar XHToken/Spark-X2.5-4B-GGUF (concretamente la cuantizacion Q4_K_M) en forma de programas `.loom` y una tarjeta `model.json`. Lo publica el usuario loom-draft y esta orientado a GPUs AMD de la clase Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). No es un modelo nuevo: es una portabilidad generada con la herramienta loom-port, sin intervencion de un LLM en el bucle.

El modelo subyacente es Spark-X2.5-4B, un modelo de 4.000 millones de parametros con una longitud de contexto nativa de 1.048.576 tokens (1 M), segun se indica en la propia model card. La relevancia de este paquete radica en que ofrece un runtime alternativo a llama.cpp ROCm con mejoras medidas de rendimiento en hardware AMD: hasta un +20 % en decodificacion y hasta un +77 % en prefill frente a la mejor configuracion de llama.cpp ROCm/Vulkan en el mismo equipo.

La publicacion es un borrador ("Draft runtime"): los programas se generaron con un commit concreto de loom-port y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa); hasta 75.776 tokens por peticion con `--memory_bytes=15000000000` en gfx1201 16 GB |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Spark-X2.5-4B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO o innovaciones como decodificacion especulativa). La model card del paquete Loom solo describe el proceso de portabilidad: los programas `.loom` se generaron con loom-port `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`, a partir del GGUF `Spark-X2.5-4B-Q4_K_M.gguf` sin modificar.

El unico detalle tecnico relevante sobre el runtime es que el paquete usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`) en Strix Halo y una configuracion de slabs (`--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`) en gfx1201. La model card indica que el GGUF no incluye cabeza MTP y que no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible (marcada como n/a en la tabla de rendimiento).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto nativa de 1.048.576 tokens, aunque limitada a 75.776 tokens por peticion en GPUs gfx1201 de 16 GB con el presupuesto de memoria indicado.
- Servicio concurrente: la evaluacion incluye una fila de 4 streams en paralelo (agregado de decodificacion), aunque el valor no se registro en la tabla.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.
- No dispone de decodificacion especulativa (sin cabeza MTP en el GGUF ni drafter publicado).

## Casos de uso

- Despliegue local en AMD Strix Halo (Ryzen AI Max+ 395): el paquete esta optimizado para este APU con 85 W de limite de potencia, ofreciendo 68 tok/s de decodificacion en prompt corto y 2.863 tok/s de prefill en documentos de 1k tokens, lo que lo hace adecuado para asistentes locales en portatiles o mini-PCs con esta plataforma.
- Servicio de chat en Radeon RX 9070 XT / RX 9070 de 16 GB: con `--memory_bytes=15000000000` el paquete sirve hasta 75.776 tokens por peticion, suficiente para conversaciones largas y analisis de documentos extensos en GPU de consumo.
- Procesamiento de documentos largos: el prefill de 3.065 tok/s en documentos de 8k y 2.230 tok/s en 32k permite ingerir contratos, informes o articulos extensos con latencia de segundos.
- Comparativa y evaluacion de runtimes: util para equipos que quieran medir Loom frente a llama.cpp ROCm en el mismo hardware y con los mismos prompts, ya que la model card documenta la metodologia (medianas de 3 sesiones, mismo runner DevLab).
- Integracion en pipelines con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir clientes existentes que hablen el protocolo OpenAI sin cambios de codigo, apuntando a `http://127.0.0.1:8080`.
- Experimentacion con runtimes emergentes en ROCm: para desarrolladores interesados en hrx-loom y loom-port como alternativa a llama.cpp en el stack AMD, este paquete sirve como caso de referencia con metricas publicadas y comandos reproducibles.
- Despliegue via Lemonade: `lemonade pull loom-draft/XHToken-Spark-X2.5-4B-loom` integra el paquete en el gestor de modelos de Lemonade, aunque la model card advierte que la version publicada de Lemonade todavia no puede servir estos programas.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1413` con los mismos prompts y runner (medianas de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 68,0 | +20 % |
| Decode tok/s, contexto 2k | 65,0 | +20 % |
| Decode tok/s, contexto 32k | 48,0 | +17 % |
| Prefill tok/s, documento 1k | 2.863,7 | +76 % |
| Prefill tok/s, documento 2k | 3.033,4 | +74 % |
| Prefill tok/s, documento 8k | 3.065,2 | +77 % |
| Prefill tok/s, documento 16k | 2.671,8 | +66 % |
| Prefill tok/s, documento 32k | 2.230,6 | +62 % |
| 4 streams, decode agregado | no registrado | no disponible |
| Decodificacion especulativa | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento para Radeon gfx1201 de 16 GB aparecen truncados en la model card proporcionada.

## Requisitos de hardware

- Strix Halo (Ryzen AI Max+ 395, gfx1151): configuracion recomendada con `--pool_backing=fixed` y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU).
- Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070): requiere `--memory_bytes=15000000000`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`; con ese presupuesto sirve hasta 75.776 tokens por peticion.
- VRAM estimada para inferencia: no disponible de forma explicita; el presupuesto de servicio en gfx1201 es de 15 GB.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`), aunque la model card advierte que la version publicada de Lemonade no sirve estos programas.
- Latencia y throughput: 68 tok/s de decode en prompt corto y hasta 3.065 tok/s de prefill en Strix Halo (ver tabla de benchmarks).
- Compatibilidad con llama.cpp, vLLM, Ollama o TGI: no disponible para este paquete `.loom`; el checkpoint GGUF subyacente podria usarse con otras herramientas, pero no se documenta en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento |
|---|---|---|---|---|---|
| XHToken-Spark-X2.5-4B-loom | 4B (base) | 1.048.576 nativo; 75.776 por peticion en 16 GB | MIT | `.loom` (hrx-loom) | 68 tok/s decode, 3.065 tok/s prefill en Strix Halo |
| Spark-X2.5-4B-GGUF (base, via llama.cpp ROCm) | 4B | no disponible | MIT (heredada) | GGUF | Referencia de la comparativa: hasta un 20 % inferior en decode y hasta un 77 % inferior en prefill |
| Otros modelos de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al propio modelo base servido con llama.cpp ROCm en el mismo hardware. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit concreto.
- Restriccion de contexto en produccion: aunque el contexto nativo es de 1.048.576 tokens, en gfx1201 de 16 GB el presupuesto de memoria limita el servicio a 75.776 tokens por peticion.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Arquitectura, datos de entrenamiento, idiomas soportados y capacidades (razonamiento, codigo, tool calling, vision) no estan documentados en la informacion disponible; no se deben asumir.
- Sin benchmarks de calidad publicados: solo hay metricas de rendimiento del runtime, no evaluaciones de exactitud.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base XHToken/Spark-X2.5-4B-GGUF.
- Hardware muy especifico: el paquete esta orientado exclusivamente a Strix Halo y Radeon gfx1201 de 16 GB; no se documenta compatibilidad con otras GPUs.
- Los resultados de rendimiento se midieron en runners de AMD DevLab Dispatch con diferencias entre sesiones y sin barrido de ajuste en ninguno de los dos motores.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.5-4B-loom
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50681657602
- `info.json` con datos brutos de rendimiento: https://huggingface.co/loom-draft/XHToken-Spark-X2.5-4B-loom/blob/main/info.json
