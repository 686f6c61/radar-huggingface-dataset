# mavaladezt/knurl-bolt-26b-v1

## Resumen

Knurl Bolt 26B v1 es un paquete de adaptadores LoRA en formato GGUF publicado por el usuario mavaladezt sobre el modelo base google/gemma-4-26B-A4B-it. El repositorio no contiene pesos completos, sino un manifiesto con hashes SHA-256 y siete adaptadores LoRA orientados a tareas de codigo y agentes (zig, sql, rattle, agent, hermes, openclaw y diff), disenados para cargarse sobre la variante cuantizada gemma-4-26B-A4B-it-UD-IQ4_XS mediante llama.cpp y la herramienta knurl.

El objetivo declarado es ofrecer especializacion por dominios de programacion sin duplicar el modelo base: los adaptadores se aplican sobre el mismo backbone y el resto de packs (cpp, go, jvm, py, reviewer, rust, testgen, ts) se enrutan directamente al Gemma 4 26B-A4B sin adaptador. La model card cifra el consumo en aproximadamente 13,3-13,85 GiB de RAM o VRAM con decodificacion especulativa ngram-simple de coste cero en memoria, lo que permite ejecutarlo en GPUs de 16-24 GB y en portatiles de 24 GB.

Su relevancia es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 0,3 GB y no incluye evaluaciones independientes. Es un artefacto experimental de distribucion de adaptadores, no un modelo publicado con garantias de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer Gemma 4 (MoE segun el sufijo A4B del modelo base) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; los adaptadores LoRA no exponen el total del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en UD-IQ4_XS; adaptadores distribuidos en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA) y manifiesto JSON con hashes SHA-256 |

## Arquitectura y entrenamiento

Knurl Bolt no es un modelo entrenado desde cero, sino una coleccion de adaptadores LoRA de rango bajo que se superponen a google/gemma-4-26B-A4B-it. El paquete incluye siete adaptadores especializados (zig, sql, rattle, agent, hermes, openclaw y diff) y deja otros ocho packs (cpp, go, jvm, py, reviewer, rust, testgen, ts) sin adaptador, resueltos directamente contra el modelo base. El proceso de inferencia combina el backbone cuantizado en UD-IQ4_XS con decodificacion especulativa basada en un modelo ngram-simple que, segun la model card, no consume RAM adicional.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la configuracion concreta de los LoRA (rango, alpha, modulos objetivo). Tampoco se detalla el metodo de fusion o carga de multiples adaptadores simultaneos.

## Capacidades

- Generacion de codigo especializada por lenguaje y dominio: los adaptadores cubren Zig, SQL, generacion de diffs y un adaptador especifico para codigo Rust denominado rattle.
- Uso como agente: los adaptadores agent, hermes y openclaw apuntan a flujos de razonamiento multi-paso y orquestacion de herramientas.
- Enrutado de tareas por tier: la herramienta knurl selecciona el adaptador adecuado o cae al modelo base para los packs sin LoRA (C++, Go, JVM, Python, Rust, revision, generacion de tests y TypeScript).
- Decodificacion especulativa integrada mediante ngram-simple, sin coste adicional de memoria.
- Capacidades heredadas del modelo base google/gemma-4-26B-A4B-it, que no estan documentadas en el repositorio.
- No se documenta soporte explicito de tool calling, vision, audio ni modo thinking mas alla de lo que aporte el modelo base.

## Casos de uso

- Generacion de codigo Zig en un pipeline local: cargando el adaptador zig sobre el modelo cuantizado se obtiene un asistente especifico de este lenguaje que cabe en una GPU de 16 GB.
- Consultas y migraciones SQL: el adaptador sql permite generar y revisar sentencias sobre esquemas dados, con la ventaja de un consumo de memoria de aproximadamente 13,3-13,85 GiB.
- Revision de cambios en formato diff: el adaptador diff se orienta a la generacion y explicacion de parches, util en revisiones de pull requests automatizadas.
- Flujos de agente en local: los adaptadores agent, hermes y openclaw habilitan iteraciones multi-paso sobre herramientas sin salir del entorno del desarrollador.
- Despliegue en portatiles de 24 GB: la combinacion de cuantizacion IQ4_XS y decodificacion especulativa ngram permite ejecutar el modelo en equipos de gama alta sin servidor dedicado.
- Enrutado por lenguaje en una plataforma interna: knurl puede seleccionar automaticamente adaptador o modelo base segun el tipo de tarea, lo que simplifica la gestion de un unico endpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "reproducible benchmark receipts" enlazados en https://knurl.build/AGENT_AUDIT.md, pero no se han proporcionado cifras verificables.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 13,3-13,85 GiB segun la model card, con el modelo base en UD-IQ4_XS y decodificacion especulativa ngram-simple.
- GPUs compatibles segun el autor: 16-24 GB, lo que incluye tarjetas de gama alta de consumo y portatiles con 24 GB.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas de VRAM; no se confirma compatibilidad con tarjetas de 12 GB o menos.
- Opciones de despliegue: llama.cpp como backend principal, gestionado mediante la herramienta knurl (`knurl up --tier bolt --pull`). No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Knurl Bolt 26B v1 | No disponible (adaptadores LoRA sobre Gemma 4 26B-A4B) | No disponible | Adaptadores LoRA para codigo y agentes en GGUF | Apache-2.0 | Repositorio HF con 0 descargas |
| google/gemma-4-26B-A4B-it | No disponible en esta ficha | No disponible | Modelo base instruct | No disponible en esta ficha | Modelo base oficial |
| Alternativas de codigo de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base declarado; no se dispone de informacion suficiente para contrastarlo con otros adaptadores o modelos de la misma categoria.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano ni VRAM.
- No se documentan idiomas soportados, contexto maximo ni el proceso de entrenamiento de los adaptadores.
- La licencia Apache-2.0 aplica al repositorio, pero el uso comercial queda condicionado por la licencia del modelo base google/gemma-4-26B-A4B-it, no incluida en la informacion disponible.
- La instalacion propone ejecutar un script remoto (`curl ... | sh`), lo que implica riesgos de seguridad que conviene evaluar antes de usar en entornos de produccion.
- Riesgo de alucinacion propio de los modelos de codigo sin evaluacion publicada.
- Dependencia de la herramienta knurl y de llama.cpp: no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/mavaladezt/knurl-bolt-26b-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Script de instalacion: https://knurl.build/install.sh
- Manifiesto y resultados declarados: https://knurl.build/AGENT_AUDIT.md
