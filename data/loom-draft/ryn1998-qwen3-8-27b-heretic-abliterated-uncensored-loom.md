# loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom es un paquete de despliegue en formato `.loom` generado por `loom-port` a partir del checkpoint GGUF `Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M.gguf`). No es un modelo nuevo: es una reempaquetado del GGUF original en programas Loom y una tarjeta `model.json`, pensado para ejecutarse sobre el runtime `hrx-loom`/`hrx-system` de ROCm en GPUs AMD (Strix Halo, gfx1151).

El modelo subyacente es un Qwen3.8 de 27B en cuantizacion Q4_K_M, con ajuste fino "Heretic-Abliterated-Uncensored" (eliminacion de rechazos y sesgo de censura del modelo base). La relevancia de este paquete concreto es operativa: permite servir el modelo con API compatible OpenAI (`/v1/chat/completions`) en hardware AMD mediante Loom, con un contexto de 40.960 tokens por peticion y 4.096 tokens maximos de salida.

El paquete es un "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade aun no pueden servirlo. No hay mediciones de rendimiento ni evidencias de gates de correccion registradas para Strix Halo en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8, segun modelo base; detalles no disponibles) |
| Parametros totales | 27B (segun nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `weights.loom`) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base; se limita a referenciar el checkpoint GGUF `Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`. Por el nombre, se trata de un Qwen3.8 de 27.000 millones de parametros con un ajuste fino orientado a eliminar comportamientos de rechazo ("uncensored") y sesgos de censura ("abliterated", tecnica de ablacion de direcciones de rechazo en el espacio de activaciones). No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO.

La innovacion tecnica de este paquete concreto no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y kernels especificos para la GPU objetivo (Strix Halo, gfx1151) a partir de la configuracion del modelo (`llm_config.json`), y `loom-serve` expone una API compatible con OpenAI. El paquete incluye `tokenizer.json`, `model.json` con hashes sha256 de los ficheros fuente, e `info.json` con las mediciones y versiones. No se usa decodificacion especulativa (marcada como "not applicable") y la concurrencia esta limitada a 1 peticion simultanea.

## Capacidades

- Generacion de texto y chat multi-turno via API OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking mode: estado "not determined"; no hay evidencia registrada.
- Razonamiento con esfuerzo configurable (reasoning effort): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible (no se declaran idiomas).
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: desplegar el modelo con `loom-serve` y consumirlo desde una aplicacion cliente mediante la API OpenAI, aprovechando el contexto de 40.960 tokens para conversaciones largas sin salir del equipo.
- Generacion de texto sin filtros editoriales: el ajuste "uncensored/abliterated" reduce los rechazos del modelo base, util para investigacion sobre comportamiento de modelos, redaccion creativa sin restricciones tematicas o analisis de contenido sensible en entornos controlados.
- Prototipado de asistentes conversacionales con contexto extenso: 40.960 tokens permiten incluir documentacion larga, historiales de conversacion o codigo de varios ficheros en un mismo prompt.
- Evaluacion comparativa de runtimes: el paquete incluye gates de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, `agent`) para comparar Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que validan runtimes alternativos en AMD.
- Integracion en pipelines de inferencia local con Lemonade: `lemonade pull` descarga el paquete y lo sirve como endpoint local, adecuado para entornos de desarrollo sin GPU NVIDIA.
- Analisis de documentos de hasta 32k tokens: la tarjeta menciona pruebas de referencia con documentos de 1k-32k tokens, por lo que el modelo es apto para resumen, extraccion y QA sobre textos largos dentro de ese rango.
- Investigacion sobre tecnicas de ablacion: el checkpoint sirve como caso de estudio de como el ajuste "abliterated" afecta a la distribucion de probabilidades y a las respuestas de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correccion aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta; por el tamano del checkpoint (27B en Q4_K_M, aproximadamente 15-17 GB de pesos) se requiere una GPU con al menos ~16-20 GB de memoria unificada o dedicada para inferencia.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; el paquete esta generado especificamente para `amdgpu://` via `hrx-loom`.
- GPU NVIDIA: no soportadas por este paquete (el runtime es ROCm/AMD).
- Consumer GPU: no disponible; no se documenta compatibilidad con GPUs de consumo AMD distintas de Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`), aunque la tarjeta advierte que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade aun no pueden servir el paquete.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B | 40.960 tokens | MIT | Paquete `.loom` para AMD Strix Halo (hrx-loom) |
| Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (modelo base) | 27B | no disponible | MIT | GGUF (Q4_K_M), ejecutable con llama.cpp |
| Qwen3.8-27B (modelo original, sin ajuste) | 27B | no disponible | no disponible | safetensors / GGUF |

La diferencia clave frente al GGUF base es el runtime: el paquete Loom genera kernels especificos para gfx1151 y expone API OpenAI, mientras que el GGUF base se sirve con llama.cpp u otros motores genericos. Frente al Qwen3.8 original, el ajuste "Heretic-Abliterated-Uncensored" modifica el comportamiento de rechazo, a costa de posibles sesgos y menor alineacion de seguridad.

## Limitaciones y advertencias

- El paquete es un "draft runtime": las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- No hay evidencias de gates de correccion registradas para Strix Halo: todos los gates (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, `agent`, `vision`, `spec`) aparecen como "not yet re-measured".
- El ajuste "uncensored/abliterated" elimina mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el ajuste de ablacion puede degradar la calibracion del modelo.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en produccion con multiples usuarios.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la tiene.
- Tool calling, thinking mode y muestreo aparecen como "not determined": no hay garantia de que funcionen correctamente.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Licencia MIT declarada en la tarjeta; el modelo base Qwen3.8 puede tener condiciones adicionales que no se detallan en la informacion disponible.
- El repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere que los pesos se referencian o descargan por separado; verificar la integridad con los hashes de `model.json.lock`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
