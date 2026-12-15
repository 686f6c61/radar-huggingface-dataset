# loom-draft/bartowski-gemma-4-12B-it-loom

## Resumen

`loom-draft/bartowski-gemma-4-12B-it-loom` es un paquete de despliegue para AMD Loom (formato `.loom` junto con una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/gemma-4-12B-it-GGUF`, en su variante `gemma-4-12B-it-Q4_K_M.gguf`. No es un modelo entrenado por el autor: es un artefacto de portabilidad que traduce los pesos y la configuracion de un GGUF de Gemma 4 12B instruct a programas ejecutables por el runtime `loom-serve` sobre GPUs AMD (en concreto, el APU Ryzen AI Max+ 395 "Strix Halo", gfx1151).

El paquete lo publica la organizacion `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), compilada contra una revision concreta de `ROCm/hrx-system`. Su relevancia es acotada pero concreta: permite ejecutar un modelo de 12B en cuantizacion Q4_K_M sobre hardware AMD integrado mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Se trata de un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion sobre Strix Halo aun no se han vuelto a medir. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Gemma 4 12B instruct en GGUF; el paquete no detalla la arquitectura interna) |
| Parametros totales | 12B (segun el nombre del checkpoint base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |
| Version de esquema | `loom-card/3` |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: hereda el checkpoint `gemma-4-12B-it-Q4_K_M.gguf` de `bartowski/gemma-4-12B-it-GGUF` (revision `2ae7d41`) y lo transforma en programas Loom mediante `loom-port` (commit `40c6eb6cf9`), construido contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. El paquete contiene `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas del modelo subyacente en la informacion proporcionada. A nivel de runtime, el paquete expone dos parametros relevantes: `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva por adelantado el pool de memoria del preset en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo `reasoning effort` figura como "no aplicable".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo upstream si las tiene).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, por lo que puede atender chat multi-turno en una maquina AMD integrada sin GPU dedicada, usando `loom-serve` o Lemonade como cliente.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer informacion de informes, contratos o transcripciones sin trocear en exceso, siempre que la respuesta quepa en los 4.096 tokens de salida.
- Evaluacion de runtimes alternativos frente a llama.cpp: el paquete incluye un conjunto de puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `agent`, `consistency`, `spec`, `vision`, `decision`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de pipelines de inferencia en AMD ROCm: al estar generado contra una revision concreta de `hrx-system`, sirve como banco de pruebas para validar kernels generados y backends de memoria (`--pool_backing=fixed`) antes de adoptar una version estable.
- Integracion en aplicaciones con cliente OpenAI: cualquier SDK que hable con `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` y consumir el modelo sin cambios de codigo, con la limitacion de una sola peticion concurrente.
- Despliegue en entornos sin conectividad: al ser un paquete descargable con pesos y tokenizer incluidos (`loom-fetch`), permite inferencia completamente local en equipos con APU AMD, util para entornos con requisitos de privacidad de datos.
- Banco de pruebas de cuantizacion Q4_K_M: permite medir la degradacion de calidad de la cuantizacion Q4_K_M frente a la matematica exacta en f32 (puerta `kl`) en documentos de 1-2k tokens y prompts cortos de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay evidencia registrada para ninguna de ellas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un checkpoint de 12B en Q4_K_M ocupa del orden de 7-8 GB de pesos, pero el paquete no publica la cifra de memoria del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el runtime se invoca con `--device=amdgpu://`.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que apunta a `amdgpu` y al backend `hrx-system`.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA; en Strix Halo el rendimiento no se ha vuelto a medir.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/bartowski-gemma-4-12B-it-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; la model card indica que las mediciones no se han vuelto a realizar.
- Parametros de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Aspecto | `loom-draft/bartowski-gemma-4-12B-it-loom` | `bartowski/gemma-4-12B-it-GGUF` (origen) | Runtime llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete `.loom` + `model.json` | Checkpoint GGUF | Inferencia directa del GGUF |
| Parametros | 12B | 12B | 12B |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Cuantizacion | Q4_K_M | Q4_K_M y otras variantes de bartowski | Q4_K_M |
| Hardware | AMD gfx1151 (Strix Halo) | Multiplataforma | Multiplataforma |
| API | OpenAI-style `/v1/chat/completions` | No aplica | Servidor propio de llama.cpp |
| Licencia | MIT | MIT (heredada) | MIT |
| Estado | Borrador de runtime, sin mediciones | Publicado | Estable |
| Vision y audio | No soportados por Loom | Soportados por el modelo upstream | Soportados segun build |

No se dispone de datos de rendimiento comparativo porque las puertas y mediciones sobre Strix Halo no se han vuelto a medir.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) no tienen evidencia registrada; no hay garantia documentada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se conocen latencia ni throughput.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios.
- Salida maxima de 4.096 tokens, insuficiente para generaciones muy largas aunque el contexto de entrada sea de 40.960.
- Sin soporte de imagen ni de audio en Loom, aunque el modelo upstream si los tenga.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en produccion.
- El paquete esta atado a hardware AMD gfx1151 y a revisiones concretas de `hrx-system` y `loom-port`; no es portable a NVIDIA ni a otras GPUs sin regenerar el paquete.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base de Gemma antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son los inherentes al modelo base Gemma 4 12B instruct.
- El repositorio no registra descargas ni likes y ocupa 0,0 GB, lo que sugiere un artefacto en fase temprana de publicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-gemma-4-12B-it-loom
- Checkpoint base: https://huggingface.co/bartowski/gemma-4-12B-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com), Loom (loom.fr) y Atlassian Loom, que no guardan relacion con el runtime AMD Loom descrito en esta ficha.
