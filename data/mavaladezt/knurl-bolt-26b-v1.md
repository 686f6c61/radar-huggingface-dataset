# mavaladezt/knurl-bolt-26b-v1

## Resumen

Knurl Bolt v1 (release interna v0.2.0) es un conjunto de adaptadores LoRA publicados por el usuario mavaladezt sobre el modelo base google/gemma-4-26B-A4B-it, una arquitectura Mixture-of-Experts de Google con 26 000 millones de parametros totales y 4 000 millones activos. El paquete se distribuye en formato GGUF y esta pensado para su uso con llama.cpp a traves del CLI y pasarela "knurl", no como un modelo independiente.

El objetivo del autor es ofrecer especializacion en dominios de programacion (Zig, SQL, agentes, formato Hermes, OpenClaw, generacion de diffs, entre otros) sin duplicar el modelo base: se entregan siete adaptadores LoRA y otros ocho "packs" que el enrutador de knurl asigna al Gemma 4 26B-A4B sin adaptador. Segun la model card, el conjunto integrado con decodificacion especulativa `ngram-simple` (sin coste de RAM extra) ocupa aproximadamente 13,3-13,85 GiB, lo que permite ejecutarlo en GPU de 16-24 GB y en portatiles de 24 GB.

Su relevancia radica en que muestra un patron de despliegue practico para modelos MoE grandes: base comun en cuantizacion IQ4_XS, adaptadores LoRA por tarea y una capa de enrutamiento para tool calling compatible con clientes OpenAI. Actualmente cuenta con 204 descargas y 1 like en Hugging Face, con un repositorio de solo 0,3 GB (los pesos base no se alojan aqui).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de google/gemma-4-26B-A4B-it (transformer Mixture-of-Experts); el repositorio contiene adaptadores LoRA, no pesos completos |
| Parametros totales | 26B en el modelo base (no disponible el detalle de parametros del adaptador) |
| Parametros activos | 4B en el modelo base (sufijo A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS (cuantizacion UD del modelo base referenciada por la model card); no se listan otras variantes |
| Idiomas soportados | No disponible (campo de idiomas vacio en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, mas adaptadores LoRA y un manifiesto JSON con hashes SHA-256 |

## Arquitectura y entrenamiento

El artefacto aqui alojado no es un modelo completo: es un paquete de adaptadores LoRA y metadatos para el modelo google/gemma-4-26B-A4B-it en su variante ya cuantizada `gemma-4-26B-A4B-it-UD-IQ4_XS`. La arquitectura efectiva es la del modelo base, una Mixture-of-Experts de 26B parametros con 4B activos por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. Sobre esa base se aplican adaptadores especificos por dominio y una decodificacion especulativa `ngram-simple` que no consume memoria adicional.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en la adaptacion. Se enumeran siete adaptadores —`zig`, `sql`, `rattle`, `agent`, `hermes`, `openclaw` y `diff`— y ocho packs adicionales (`cpp`, `go`, `jvm`, `py`, `reviewer`, `rust`, `testgen`, `ts`) que se enrutan al Gemma 4 base sin adaptador. La innovacion practica esta en el enrutado: la pasarela `knurl` reescribe prompt y formato de tool calls segun el adaptador activo, aplicando el formato `<tool_response>` de Gemma 4 en modo por defecto (`knurl-bolt` o `knurl-bolt:openclaw`) y reservando los formatos XML `<tool_call>` para `knurl-bolt:agent` y `knurl-bolt:hermes`.

## Capacidades

- Generacion de codigo asistida en dominios concretos: Zig y SQL tienen adaptadores dedicados; C++, Go, JVM, Python, Rust, TypeScript, generacion de tests y revision de codigo se atienden con el modelo base sin adaptador.
- Generacion de diffs (`diff`) y tareas de revision y test generation (`reviewer`, `testgen`).
- Tool calling y function calling mediante la pasarela knurl: normaliza peticiones de clientes compatibles con OpenAI, aplica el formato de herramientas de Gemma 4 y fija por defecto tool calls secuenciales.
- Flujos de agente multi-turno mediante los adaptadores `agent` (formato XML `<tool_call>`) y `openclaw`, orientados a ejecucion de herramientas encadenadas.
- Compatibilidad de despliegue con llama.cpp / `llama-server` (aunque la model card advierte que cargar los adaptadores directamente en `llama-server --lora` sin la reescritura de la pasarela provoca bucles en tool use multi-turno).
- Capacidades multilingues: no disponible; la model card no declara idiomas y hereda lo que soporte google/gemma-4-26B-A4B-it.
- Capacidades de razonamiento, matematicas o vision no documentadas en la informacion disponible; dependen del modelo base.

## Casos de uso

- Asistente de programacion en Zig y SQL: se activan los adaptadores `zig` o `sql` mediante la pasarela `knurl` y se obtiene especializacion por dominio sobre un MoE de 4B parametros activos, ejecutable en un portatil con 24 GB.
- Agentes con tool calling en integraciones compatibles con OpenAI: `knurl-bolt` como modelo por defecto (auto-ruteo a `openclaw`, tool calls secuenciales y formato `<tool_response>` de Gemma 4) evita el trabajo de adaptar prompts por cliente.
- Pipelines de revision de codigo y test generation: los packs `reviewer` y `testgen` reenvian al Gemma 4 base sin adaptador, lo que mantiene la huella de memoria del conjunto en 13,3-13,85 GiB con IQ4_XS.
- Generacion de parches y diffs: el adaptador `diff` se orienta a producir o revisar cambios de codigo, util en asistentes de PR o de refactoring en local.
- Despliegue en portatiles de alta gama y workstations de 16-24 GB: el presupuesto de RAM/VRAM declarado (~13,3-13,85 GiB) permite inferencia local sin GPU de datacenter.
- Reproducibilidad de despliegue en entornos regulados: el manifiesto `manifest_bolt_26b.json` con hashes SHA-256 y las "benchmark receipts" publicadas en knurl.build permiten fijar versiones exactas del modelo y de los adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reserva las cifras a las "reproducible benchmark receipts" en https://knurl.build/AGENT_AUDIT.md, pero los numeros concretos no aparecen en el material proporcionado.

## Requisitos de hardware

- Huella declarada por el autor: aproximadamente 13,3-13,85 GiB de RAM o VRAM con el modelo base en prompt IQ4_XS y decodificacion especulativa `ngram-simple` (sin consumo extra de RAM).
- GPU objetivo: tarjetas de 16-24 GB y portatiles con 24 GB; por tanto, si cabe en consumibles tipo RTX 4080/4090 o portatiles de 24 GB, aunque el autor no cita modelos concretos.
- No se mencionan A100, H100 ni otras GPU de datacenter; con 13-14 GiB de huella cabria en cualquier GPU con 16 GB o mas, pero es una inferencia a partir de la cifra, no un dato publicado.
- Opciones de despliegue: llama.cpp / `llama-server` y la pasarela y CLI `knurl` (instalacion via `curl -fsSL https://knurl.build/install.sh | sh` y `knurl up --tier bolt --pull`). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Knurl Bolt v1 (adaptadores sobre Gemma 4 26B-A4B) | 26B / 4B activos (base) | No disponible | Benchmarks no disponibles | Apache-2.0 (segunda copia de la licencia en el repo) | 204 descargas, 0,3 GB en HF |
| google/gemma-4-26B-A4B-it (base) | 26B / 4B activos | No disponible | No disponible | Segun model card del base (no disponible en esta busqueda) | Modelo base de referencia |
| Otros adaptadores LoRA comunitarios sobre Gemma 4 26B-A4B | 26B / 4B activos | No disponible | No disponible | Apache-2.0 en algunos repos; no disponible en general | No disponible en la informacion proporcionada |

La comparativa queda limitada: sorprende que el repositorio se declare Apache-2.0 cuando el modelo base es google/gemma-4-26B-A4B-it, cuya licencia no se ha verificado en esta ficha. No hay otros modelos comparables con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo utilizable de forma autonoma: los pesos base no estan en este repositorio (0,3 GB), es necesario descargar Google Gemma 4 26B-A4B en prompt IQ4_XS.
- Cargar los LoRA directamente en `llama-server --lora` sin la reescritura de la pasarela knurl provoca bucles en tool use multi-turno, segun la propia model card.
- Los adaptadores `agent` y `hermes` solo funcionan con formato XML `<tool_call>`; usarlos con clientes OpenAI requiere el modo `knurl-bolt` o `knurl-bolt:openclaw`.
- La licencia Apache-2.0 del repositorio puede no cubrir el modelo base Google; verificar la licencia efectiva de google/gemma-4-26B-A4B-it antes de uso comercial.
- No se documentan datos de entrenamiento, composicion del dataset ni evaluaciones, por lo que no hay evidencia publicada de calidad ni de sesgos.
- Idiomas soportados no disponibles; no se recomienda asumir rendimiento multilenguaje sin evaluar.
- Riesgo de alucinacion y comportamiento de tool calling no cuantificado: el autor remite a auditorias externas (AGENT_AUDIT.md) que no se han verificado aqui.
- Cifras de RAM/VRAM (13,3-13,85 GiB) aportadas por el autor para el conjunto base + ngram-simple; no son mediciones independientes.
- El enrutado de packs sin adaptador (`cpp`, `go`, `jvm`, `py`, `reviewer`, `rust`, `testgen`, `ts`) implica que la especializacion efectiva depende del modelo base, no del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mavaladezt/knurl-bolt-26b-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoria y manifiesto de benchmark: https://knurl.build/AGENT_AUDIT.md
- Instalador del CLI: https://knurl.build/install.sh
- Ficha de parametros del repo (0,3 GB, creado 2026-12-28): https://huggingface.co/mavaladezt/knurl-bolt-26b-v1/tree/main
