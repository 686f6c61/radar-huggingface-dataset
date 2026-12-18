# loom-draft/Qwen-Qwen3-4B-loom

## Resumen

`loom-draft/Qwen-Qwen3-4B-loom` es un paquete de distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-4B-GGUF` (`Qwen3-4B-Q4_K_M.gguf`), publicado por el usuario `loom-draft` en Hugging Face. No es un modelo nuevo ni un fine-tune: es una reempaquetado del Qwen3-4B original de Qwen (Alibaba) para ejecutarse sobre el runtime Loom de AMD, orientado a aceleradores ROCm como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genera con la herramienta `loom-port` (commit `c78994a957`), contra `ROCm/hrx-system` (commit `4804a0259e`), sin intervencion de un LLM en el proceso de generacion. Su relevancia es acotada pero concreta: demuestra la portabilidad de un GGUF cuantizado Q4_K_M a un stack de inferencia alternativo a llama.cpp sobre GPUs AMD integradas, exponiendo una API compatible con OpenAI (`/v1/chat/completions`).

El estado del proyecto es claramente experimental: la model card lo etiqueta como "draft runtime", indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y que las mediciones de rendimiento y las puertas de correccion sobre Strix Halo estan pendientes de re-medir. El repo ocupa 0.0 GB y acumula 36 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; no se detalla en la model card) |
| Parametros totales | 4B (heredados del checkpoint base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`weights.loom`, `program/*.loom`, `model.json`, `tokenizer.json`, `llm_config.json`) derivado de GGUF Q4_K_M |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento ni ajuste alguno: hereda integramente la arquitectura, los pesos y el tokenizador de `Qwen/Qwen3-4B-GGUF` en su variante `Qwen3-4B-Q4_K_M.gguf`, fijada al commit `bc64014` del repositorio de Qwen. La capa anadida por `loom-port` es de compilacion y empaquetado: traduce el grafo del modelo a programas `.loom` y genera kernels especificos para el backend ROCm/hrx-system, junto con los metadatos de configuracion (`llm_config.json`, `model.json`, `model.json.lock` con hashes sha256 verificados por `loom-fetch`).

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento de Qwen3-4B, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias de este paquete mas alla de la generacion de kernels y del runtime Loom; la decodificacion especulativa figura como "no aplicable" en la tabla de caracteristicas, y el razonamiento con etiquetas think aparece como "no determinado". La unica optimizacion de ejecucion mencionada es el parametro `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida.
- Soporte de tool calling: marcado como "no determinado" en la model card; existe una puerta de correccion `agent` y `agent_think_off` para bucles multi-turno de llamadas a herramientas, pero sin resultados registrados.
- Razonamiento / thinking mode: "no determinado"; el campo de esfuerzo de razonamiento es "no aplicable".
- Muestreo (temperature, top_k, seed, penalizaciones): "no determinado", con puerta `sampling` pendiente de medir.
- Capacidades multimodales: imagen y audio marcadas como "no aplicable".
- Decodificacion especulativa: "no aplicable".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta compilado especificamente para gfx1151 y permite servir Qwen3-4B Q4_K_M sobre la GPU integrada mediante `loom-serve`, sin depender de llama.cpp.
- Integracion con Lemonade: la via de arranque documentada es `lemonade pull loom-draft/Qwen-Qwen3-4B-loom`, pensada para entornos de escritorio que ya usan Lemonade como servidor local de modelos.
- Sustitucion de backend en servicios compatibles con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede colocarse detras de clientes que ya hablan el protocolo OpenAI sin cambiar el codigo de aplicacion.
- Evaluacion comparativa de runtimes: las puertas `golden`, `compare` y `kl` estan disenadas para contrastar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, lo que lo convierte en una herramienta de validacion de kernels ROCm.
- Procesamiento de documentos largos de hasta 40.960 tokens: la puerta `golden` cubre explicitamente documentos de 1k a 32k tokens, lo que encaja con tareas de resumen o extraccion sobre textos extensos en una unica peticion.
- Desarrollo y depuracion de kernels: las puertas `kernel_tests`, `logits` y `decision` permiten verificar la correccion numerica de los kernels generados frente a implementaciones de referencia y a la matematica exacta del modelo en f32.
- Pruebas de reproducibilidad en produccion: la puerta `consistency` comprueba que peticiones concurrentes produzcan la misma salida que ejecutadas por separado, util para validar despliegues antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete sobre Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia del checkpoint base, Qwen3-4B en Q4_K_M ocupa del orden de 2,5 GB de pesos, pero la model card no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma con la que se ha probado el paquete segun la documentacion.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el backend es ROCm/hrx-system y no se menciona soporte CUDA.
- Opciones de despliegue:
  - `loom-serve` con `pipx install "hrx-loom[hf]==0.3.0"`, previa descarga con `loom-fetch huggingface:loom-draft/Qwen-Qwen3-4B-loom:chat --output=Qwen3-4B`.
  - Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-4B-loom`), aunque la model card advierte que la version publicada de Lemonade aun no puede servir estos programas.
  - Compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de rehacer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-4B-loom | 4B | 40.960 tokens | Loom (desde GGUF Q4_K_M) | MIT | Draft runtime, sin mediciones |
| Qwen/Qwen3-4B-GGUF | 4B | no disponible en la informacion | GGUF (Q4_K_M y otras) | MIT (heredada) | Checkpoint base de referencia |
| Qwen3-4B (original de Qwen) | 4B | no disponible en la informacion | safetensors / GGUF | MIT | Modelo fuente |

La comparativa se limita al propio linaje del modelo: este paquete es una reempaquetado del checkpoint GGUF de Qwen3-4B, por lo que parametros y licencia coinciden con el original y la unica diferencia sustantiva es el formato de ejecucion (Loom sobre ROCm frente a GGUF sobre llama.cpp). No se dispone de datos de rendimiento de ninguno de los tres en la informacion proporcionada que permitan comparar calidad o velocidad.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `c78994a957` con backports de runtime; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: ninguna de las doce puertas de correccion tiene ejecucion registrada sobre Strix Halo; la propia model card senala que "una puerta sin ejecucion registrada no muestra evidencia".
- Sin mediciones de rendimiento: no hay datos de throughput ni latencia frente a llama.cpp en esta plataforma.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no deben asumirse funcionales en produccion sin validacion previa.
- Sin soporte multimodal ni decodificacion especulativa (marcados como "no aplicable").
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue mas alla de la del checkpoint base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los inherentes al checkpoint Qwen3-4B original.
- Dependencia de hardware muy especifica (gfx1151 / ROCm); no se documenta portabilidad a otras GPU.
- El uso de `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU, lo que puede ser inadecuado en equipos compartidos.
- Licencia MIT declarada en la tarjeta, heredada del modelo base; conviene verificar los terminos del checkpoint Qwen3-4B original antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-4B-loom
- Checkpoint base GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video de Atlassian) y a la marca textil Loom France, sin relacion con este proyecto; se descartan como fuentes.
