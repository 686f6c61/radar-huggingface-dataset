# loom-draft/XHToken-Spark-X2.5-1.7B-loom

## Resumen

XHToken-Spark-X2.5-1.7B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `XHToken/Spark-X2.5-1.7B-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre GPUs AMD con arquitectura gfx1151 (Strix Halo), mediante el runtime `hrx-loom` de ROCm.

El modelo subyacente, Spark-X2.5-1.7B, es un modelo de lenguaje de 1.700 millones de parametros del que esta ficha no dispone de datos de arquitectura, entrenamiento ni benchmarks: la informacion publicada se centra exclusivamente en el empaquetado Loom y en las pruebas de correccion del runtime, no en las capacidades del modelo.

Su relevancia es acotada: se trata de un paquete en estado de borrador (draft runtime), con cero likes y una descarga en el momento de la consulta, y con las mediciones de rendimiento y los gates de correccion aun sin re-medir en Strix Halo. Resulta util unicamente como referencia tecnica de como se empaqueta un GGUF para el ecosistema Loom sobre hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: XHToken/Spark-X2.5-1.7B-GGUF) |
| Parametros totales | 1,7B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Spark-X2.5-1.7B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, tecnicas de alineamiento como RLHF o DPO). La model card de este repositorio no describe el modelo en si, sino el proceso de empaquetado: los programas `.loom` se generaron con la herramienta `loom-port` (commit `40c6eb6cf9`) a partir del GGUF original `Spark-X2.5-1.7B-Q4_K_M.gguf` (revision `1f7fa33`), compilando contra `ROCm/hrx-system` (revision `4804a0259e`) con backports del runtime de loom-port.

El paquete incluye `model.json` con los ficheros fuente fijados por sha256, el tokenizador (`tokenizer.json`), la configuracion usada para generar los programas (`llm_config.json`), las mediciones y evidencias de gates (`info.json`) y un `REPORT.md` con la metodologia de medida. La generacion se hizo sin LLM en el bucle, es decir, de forma puramente mecanica a partir del checkpoint.

## Capacidades

- Generacion de texto conversacional mediante API `/v1/chat/completions` compatible con OpenAI.
- Contexto de 40.960 tokens por peticion y salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking mode: estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Sampling (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion de runtime sobre AMD Strix Halo: el paquete sirve para probar el stack `hrx-loom` / `loom-serve` en gfx1151 con un modelo de 1,7B en Q4_K_M, midiendo latencia y correccion frente a llama.cpp.
- Pruebas de integracion con Lemonade: permite validar el flujo `lemonade pull` y el servidor local en un entorno de desarrollo con GPU AMD.
- Desarrollo de kernels y programs Loom: los ficheros `program/*.loom` y `weights.loom` sirven como material de referencia para quien escriba o depure generadores de programas Loom.
- Prototipado de asistentes conversacionales ligeros en local: con 40.960 tokens de contexto y 1,7B de parametros, es adecuado para experimentar con chat de contexto largo en una unica GPU de escritorio.
- Validacion de pipelines de correccion: los gates de `loom-benchmark` (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision) permiten comprobar la fidelidad del runtime frente a llama.cpp antes de adoptar una version.
- Pruebas de regresion de API: el endpoint OpenAI-style permite integrar el servidor en tests automatizados de clientes que esperan ese contrato.
- Referencia para empaquetado de GGUF en Loom: util para replicar el flujo `loom-port` + `loom-fetch` con otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo "not yet re-measured", y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 1,7B en Q4_K_M ocupa del orden de 1 GB de pesos, aunque la model card no publica cifras de memoria del runtime.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con dispositivo `amdgpu://`.
- Otras GPU: no se documentan; el runtime `hrx-loom` apunta a ROCm/AMD.
- Cabe en GPU consumer: no confirmado para este paquete; el empaquetado esta orientado a Strix Halo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/XHToken-Spark-X2.5-1.7B-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `40c6eb6c` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecucion recomendadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de 1,7B o con otros paquetes Loom.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un runtime draft y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde un commit concreto.
- Sin evidencias de correccion: todos los gates de `loom-benchmark` aparecen como "not yet re-measured" en Strix Halo, por lo que no hay prueba registrada de fidelidad frente a llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para este paquete.
- Tool calling y thinking mode sin determinar; no debe asumirse su funcionamiento en produccion.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Salida maxima limitada a 4.096 tokens por defecto.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que deben revisarse por separado.
- Dependencia de hardware: el empaquetado esta orientado a AMD gfx1151; no se documenta soporte para otras GPU.
- El contenido de la busqueda web sobre "Loom" corresponde a productos no relacionados (grabador de pantalla y marca de ropa), por lo que no aporta informacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.5-1.7B-loom
- Modelo base GGUF: https://huggingface.co/XHToken/Spark-X2.5-1.7B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
