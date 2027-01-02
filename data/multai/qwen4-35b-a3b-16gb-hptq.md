# MultAI/Qwen4-35B-A3B-16GB-HPTQ

## Resumen

MultAI/Qwen4-35B-A3B-16GB-HPTQ es una cuantizacion del modelo Qwen4-35B-A3B de Qwen, publicada por MultAI con su herramienta NEXUS Edge v0.5.0. El resultado es un checkpoint GGUF de tipo MoE (35 000 millones de parametros totales, 3000 millones activos segun la nomenclatura del modelo base) comprimido con la tecnica propietaria HPTQ-INT4 en modalidad MoeCompact, que empaqueta los expertos enrutados en "capsulas" alineadas a 256 bytes. El objetivo declarado es reducir el peso en disco y en memoria hasta un objetivo de 16 GB, de forma que un MoE de 35B pueda ejecutarse en hardware de consumo.

La publicacion es muy reciente (2 de enero de 2027) y no registra descargas ni valoraciones en Hugging Face. La model card se limita a describir el metodo de cuantizacion, el comando de arranque y el repositorio del runtime; no documenta capacidades, idiomas, contexto maximo del modelo base ni resultados de evaluacion.

Su relevancia practica reside en que demuestra una via de compresion especifica para MoE (tratar los expertos como bloques empaquetados en lugar de cuantizar tensor a tensor) y en que se distribuye con un runtime propio (`nexus-edge`) y wheels precompilados para consumo. Para evaluar el modelo en produccion habria que validar la perdida de calidad introducida por HPTQ-INT4, dato que no se publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35B (derivado del nombre del modelo base; no confirmado en la model card) |
| Parametros activos | 3B (derivado del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible en la model card; el comando de ejemplo usa `--max-seq 16384` |
| Tipos de cuantizacion | HPTQ-INT4 con empaquetado MoeCompact (expertos MoE en capsulas alineadas a 256 B); sidecar de embeddings n-grama en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-16GB-HPTQ.gguf` mas sidecar `Qwen4-35B-A3B-16GB-HPTQ-ple-ngram.gguf`); requiere `tokenizer.json` aparte |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos cuyo sufijo indica 3000 millones de parametros activos sobre 35 000 millones totales. Sobre el no se ha aplicado un reentrenamiento, sino una cuantizacion post-entrenamiento con NEXUS Edge v0.5.0 de MultAI: el esquema HPTQ-INT4 en modo MoeCompact agrupa los expertos enrutados en estructuras tridimensionales empaquetadas ("Compressed Expert Capsules") alineadas a fronteras de 256 bytes, pensadas para acceso eficiente en memoria durante el enrutado de tokens.

Ademas del checkpoint principal, se distribuye un sidecar compacto `Q4_0` de embeddings n-grama (PLE) que el runtime puede mantener residente en el host (`--host-embed`), de modo que parte del coste de memoria no ocupa VRAM. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO; tampoco documenta innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva mediante el runtime `nexus-edge` con backend GGUF.
- Razonamiento y generacion de codigo heradados del modelo base: no disponibles en la documentacion publicada de esta ficha.
- Modo de contexto extendido: el comando de ejemplo configura `--max-seq 16384` con KV cache cuantizada (`--kv k4v2`), es decir, claves en 4 bits y valores en 2 bits.
- Offload parcial de embeddings mediante sidecar n-grama residente en host (`--host-embed`), lo que reduce la huella en GPU.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo de consumo: el objetivo de 16 GB del checkpoint permite cargar un MoE de 35B en una GPU de 24 GB o incluso de 16 GB con el sidecar de embeddings en RAM del host, lo que facilita pruebas de prototipado sin acceso a clusters.
- Despliegue en portatiles con GPU de gama alta: al mantener solo los expertos activos en el calculo (3B) y las capsulas comprimidas en memoria, la latencia por token queda dominada por el ancho de banda de memoria, escenario adecuado para asistentes de escritorio.
- Evaluacion de cuantizacion en pipelines de investigacion: el par (checkpoint HPTQ-INT4 + sidecar Q4_0) sirve para medir la degradacion frente al Qwen4-35B-A3B original en tareas de razonamiento y codigo antes de adoptar el formato en produccion.
- Servicio de chat interno de equipos pequenos: con `--max-seq 16384` y KV en `k4v2` se puede sostener una ventana de 16K tokens con un unico acelerador, suficiente para documentos tecnicos medianos en una herramienta de consulta interna.
- Integracion en pipelines de CI con el runtime `nexus-edge`: las wheels precompiladas para consumo permiten instalar el runtime en imagenes de contenedor y ejecutar tareas de generacion o resumen reproducible sin drivers de servidor.
- Validacion de compatibilidad con GGUF: investigadores que necesitan un fichero GGUF de un MoE grande pueden comparar este empaquetado MoeCompact con cuantizaciones estandar y decidir el formato de distribucion de sus propios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el nombre del checkpoint indica un objetivo de 16 GB para los pesos cuantizados en HPTQ-INT4; a ello se suman el KV cache (`k4v2` a 16K tokens) y las activaciones, que la model card no cuantifica.
- Sidecar de embeddings: `Qwen4-35B-A3B-16GB-HPTQ-ple-ngram.gguf` en formato `Q4_0`, pensado para residir en memoria del host (`--host-embed`), no en VRAM.
- GPU recomendadas para consumo: RTX 4090 (24 GB), RTX 4080 (16 GB) y GPUs con 16 GB o mas si el KV cache se reduce o se offloadea. No hay datos de rendimiento en A100, H100 o L40S.
- Cabe en GPU de consumo: si, segun el objetivo de 16 GB declarado en el nombre del checkpoint, siempre que se acepte el KV cache en `k4v2` y el offload del sidecar.
- Opciones de despliegue: runtime `nexus-edge` (libreria `multai-nexus-edge`, wheels precompilados para consumo y `nexus-cli`); la model card no menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MultAI/Qwen4-35B-A3B-16GB-HPTQ | 35B totales / 3B activos (segun nomenclatura) | No disponible (ejemplo con 16384) | GGUF + sidecar Q4_0 | Apache-2.0 | Cuantizacion HPTQ-INT4 con MoeCompact; runtime `nexus-edge` |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (segun nomenclatura) | No disponible | No disponible en esta ficha | Apache-2.0 | Modelo base sin cuantizar; pesos completos |
| Otras cuantizaciones GGUF del mismo base | 35B totales / 3B activos | No disponible | GGUF (esquemas estandar) | Apache-2.0 tipicamente | No se ha identificado ninguna concreta en la informacion disponible |

No se dispone de resultados de benchmarks ni de otras variantes publicadas para hacer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Perdida de precision no documentada: la model card no publica comparaciones con el modelo base en HPTQ-INT4, asi que no se conoce el impacto sobre calidad.
- Formato propietario en la practica: el empaquetado MoeCompact y el sidecar PLE requieren el runtime `nexus-edge`; no se documenta la compatibilidad con llama.cpp, Ollama o vLLM.
- KV cache agresivo en el ejemplo: `--kv k4v2` cuantiza los valores a 2 bits, lo que penaliza especialmente tareas de recuperacion de informacion precisa en contextos largos.
- Idioma y cobertura: no se especifican idiomas soportados; el soporte del castellano no esta confirmado.
- Sesgos y alucinacion: no hay documentacion sobre sesgos ni evaluacion de alucinacion; al ser una cuantizacion de un modelo generalista, persisten los riesgos habituales y se agravan con la compresion.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni mantiene una traza de descargas (0 descargas, 0 likes), por lo que no hay evidencia comunitaria de estabilidad.
- Ventana de contexto del modelo base no confirmada: el valor de 16384 proviene del comando de ejemplo, no de una especificacion oficial.

## Enlaces

- Hugging Face: https://huggingface.co/MultAI/Qwen4-35B-A3B-16GB-HPTQ
- Repositorio del runtime NEXUS Edge: https://github.com/MultAI-Technologies-Inc/nexus-edge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
