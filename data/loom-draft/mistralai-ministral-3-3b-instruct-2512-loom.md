# loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom

## Resumen

`loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom` es un paquete de ejecucion para el runtime AMD Loom (parte del ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Ministral-3-3B-Instruct-2512-Q4_K_M.gguf` de Mistral AI, sin modificar sus pesos. Lo publica el usuario `loom-draft` y se genera automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el proceso), produciendo programas `.loom` y una tarjeta `model.json` que permiten servir el modelo en GPUs AMD, en concreto en el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes practico no esta en el modelo en si (un transformer denso de 3B parametros de Mistral AI, cuantizado en Q4_K_M), sino en el formato de despliegue: expone una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD integrado, con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida. Es una publicacion en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion del paquete figuran como "not yet re-measured".

La relevancia ahora es acotada: sirve como prueba de concepto del pipeline Loom para portar GGUF a un runtime propio sobre ROCm, no como una alternativa lista para produccion frente a llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del checkpoint Mistral AI; el paquete no detalla capas ni atencion) |
| Parametros totales | 3B (segun el nombre del checkpoint base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom`; tokenizer en `tokenizer.json`; configuracion en `llm_config.json` |

Otros datos del paquete: esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`, salida maxima 4.096 tokens (preset `max_tokens`), concurrencia de 1 peticion simultanea, sin decodificacion especulativa, sin modo de razonamiento ni esfuerzo de razonamiento, sin entrada de audio.

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Ministral-3-3B-Instruct-2512-Q4_K_M.gguf` del repositorio `mistralai/Ministral-3-3B-Instruct-2512-GGUF` (revision `eb599d4`) y genera, mediante `loom-port` (commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e`), un conjunto de kernels y programas `.loom` mas un `model.json` con los ficheros fuente fijados por sha256. No hay informacion en la documentacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base uso RLHF o DPO.

La innovacion tecnica del paquete es el propio runtime: ejecucion nativa sobre AMD gfx1151 con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para validar la salida frente a llama.cpp, pero en la tarjeta todas aparecen como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI en `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la tabla de caracteristicas del paquete.
- Razonamiento o modo thinking: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (sampling): estado "not determined"; la puerta `sampling` cubre temperature, top_k, seed y penalizaciones, pero no hay medicion registrada.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible (los idiomas no estan declarados en la ficha).

## Casos de uso

- Evaluacion del runtime Loom en Strix Halo: usar el paquete para medir latencia y correccion de los kernels generados frente a llama.cpp sobre el mismo GGUF, como paso previo a decidir si el pipeline `loom-port` es viable para otros modelos.
- Asistente conversacional local en un equipo AMD Ryzen AI Max+ 395: servir el modelo con `loom-serve` y consumirlo desde una interfaz con API compatible con OpenAI, aprovechando el contexto de 40.960 tokens para conversaciones largas o documentos extensos.
- Analisis de documentos de hasta decenas de miles de tokens: resumen, extraccion de datos o preguntas y respuestas sobre contratos, informes o codigo, dentro del limite de 40.960 tokens de entrada y 4.096 de salida.
- Generacion y revision de codigo en local: al ser un modelo Instruct de 3B en Q4_K_M, cabe en memoria unificada de un equipo de sobremesa y sirve para autocompletado, explicacion de funciones o generacion de tests en entornos sin GPU dedicada NVIDIA.
- Clasificacion y etiquetado por lotes: la puerta `decision` del paquete contempla respuestas de eleccion y puntuacion, de modo que el modelo puede usarse para tareas de enrutamiento o scoring siempre que se validen antes las puertas de correccion.
- Reproduccion de referencia para desarrolladores de Loom: los ficheros `info.json` y `REPORT.md` documentan comandos y valores de cada ejecucion, lo que permite comparar resultados entre revisiones de `hrx-loom` y de `loom-port`.
- Pruebas de integracion con Lemonade: aunque la version publicada de Lemonade no sirve todavia estos programas, el paquete permite preparar el flujo `lemonade pull` de cara a una futura release de `hrx-loom` que incluya la revision necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. Como referencia del checkpoint base, un modelo de 3B en Q4_K_M ocupa del orden de 2 GB de pesos, pero la tarjeta no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma con seccion propia en la tarjeta.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se apoya en ROCm/hrx-system y en el dispositivo `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`), con la salvedad de que las versiones publicadas no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom` | 3B (Q4_K_M) | 40.960 tokens | `.loom` sobre hrx-loom (AMD gfx1151) | MIT | Borrador, puertas sin re-medir |
| `mistralai/Ministral-3-3B-Instruct-2512-GGUF` | 3B (Q4_K_M) | No disponible en la informacion | GGUF, ejecutable con llama.cpp y derivados | MIT | Checkpoint base, publicado |
| Alternativas de 3B en GGUF (por ejemplo, familias Llama 3.2 3B o Qwen 2.5 3B) | 3B | No disponible en la informacion | GGUF, amplio soporte en llama.cpp, Ollama, vLLM | Variables segun modelo | No comparadas en la informacion disponible |

La comparativa relevante es con el propio checkpoint base: el paquete Loom no cambia pesos ni precision respecto a `Ministral-3-3B-Instruct-2512-GGUF`, solo el runtime de ejecucion. Frente a llama.cpp, la tarjeta declara puertas de equivalencia (tokens greedy, top-5 log-probs, KL frente a la matematica exacta en f32) pero sin resultados registrados en Strix Halo.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `c78994a957` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las doce puertas de correccion aparecen como "not yet re-measured" en Strix Halo, por lo que no hay datos publicados que confirmen la equivalencia con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput frente a llama.cpp en la plataforma objetivo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios concurrentes.
- Tool calling y muestreo sin determinar: la propia tarjeta marca ambas caracteristicas como "not determined", lo que impide asumir un bucle de agentes fiable.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene; sin modo de razonamiento ni decodificacion especulativa.
- Salida acotada a 4.096 tokens por respuesta, independientemente del contexto de entrada.
- Idiomas soportados no declarados en la ficha; no se puede asumir cobertura multilingue sin verificacion.
- Licencia MIT declarada en el paquete; el checkpoint base es de Mistral AI y su licencia debe consultarse en el repositorio original antes de uso comercial.
- Riesgo de alucinacion propio de un modelo de 3B cuantizado a 4 bits: adecuado para tareas acotadas, no para generacion factual sin verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La busqueda web realizada devolvio unicamente resultados sobre la herramienta de grabacion de video Loom y la marca textil Loom, sin relacion con este runtime; no hay informacion externa adicional que contrastar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom
- Checkpoint base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
