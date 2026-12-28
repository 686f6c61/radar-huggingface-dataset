# mavaladezt/knurl-nano-9b-v1

## Resumen

Knurl Nano v1 (etiquetado internamente como v0.2.0) es una coleccion de adaptadores LoRA en formato GGUF publicados por el usuario mavaladezt (proyecto Knurl) sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es especializar un modelo de ~9.000 millones de parametros para generacion de codigo en dominios concretos (JVM, Zig, Rattle, TypeScript, Rust, Go, C++, Python, SQL, testing y revision de codigo) y para cargas de tipo agente, sin necesidad de reentrenar el modelo completo.

El paquete se distribuye como un repositorio de 0,4 GB que contiene un manifiesto con hashes SHA-256 y siete adaptadores LoRA activos, mientras que otros ocho paquetes declarados se enrutan directamente al Qwen3.5-9B original sin adaptador. La propuesta se apoya en decodificacion especulativa: empareja el modelo principal Qwen3.5-9B en cuantizacion Q4_K_M con un drafter Qwen3.5-0.8B-Q4_K_M, con un consumo declarado de 6,0 a 7,05 GiB de RAM/VRAM.

Su relevancia radica en el enfoque de despliegue: sirve para equipos que quieren inferencia local de codigo en GPU consumer de 8 a 12 GB o portatiles de 16 GB, con licencia Apache-2.0 y compatibilidad declarada con llama.cpp a traves del CLI `knurl`. No obstante, los datos publicados son escasos: el repositorio no incluye model card con especificaciones completas, no declara idiomas y no presenta resultados de benchmarks verificables fuera de las referencias al audit del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre Qwen/Qwen3.5-9B; decodificacion especulativa con drafter Qwen3.5-0.8B |
| Parametros totales | No disponible (el ID sugiere ~9B para el modelo base; alcance de recuento no verificado) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA y manifiesto JSON) |

## Arquitectura y entrenamiento

Knurl Nano no es un modelo entrenado desde cero, sino un conjunto de adaptadores LoRA de bajo rango que modifican selectivamente el modelo base Qwen/Qwen3.5-9B. El repositorio incluye un `manifest.json` con hashes SHA-256 fijados para el comando `knurl pull --tier nano`, lo que permite reproducibilidad del paquete. Los siete adaptadores activos corresponden a `jvm`, `zig`, `rattle`, `agent`, `hermes`, `openclaw` y `diff`; otros ocho (`cpp`, `go`, `py`, `reviewer`, `rust`, `sql`, `testgen`, `ts`) se enrutan limpiamente al Qwen3.5-9B sin adaptador, segun la model card.

El despliegue combina el modelo principal de 9B en Q4_K_M con un drafter Qwen3.5-0.8B-Q4_K_M para decodificacion especulativa, mecanismo que acelera la generacion al proponer tokens que el modelo grande valida en bloque. La model card no detalla el dataset de entrenamiento de los adaptadores, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta la infraestructura de entrenamiento ni hiperparametros LoRA (rango, alfa, modulos objetivo).

## Capacidades

- Generacion de codigo especializada en dominios concretos: JVM, Zig, Rattle, diff, TypeScript, Rust, Go, C++, Python y SQL, mediante adaptadores o enrutamiento al modelo base.
- Reescritura y generacion de parches de tipo diff.
- Capacidades de agente: los adaptadores `agent`, `hermes` y `openclaw` apuntan a flujos de razonamiento multi-paso y uso de herramientas, aunque no se detallan interfaces ni formatos de tool calling.
- Soporte de generacion de tests (`testgen`) y revision de codigo (`reviewer`) enrutados al modelo base.
- Despliegue local con llama.cpp como backend de inferencia GGUF.
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio, thinking mode o multimodalidad: no disponibles en la informacion publicada.

## Casos de uso

- Asistencia local de codigo en estaciones de trabajo con GPU consumer: el paquete cabe en 6,0-7,05 GiB de VRAM/RAM, lo que permite ejecutar el modelo principal de 9B y su drafter en una RTX 4060 Ti de 8 GB, una RTX 4070 de 12 GB o un portatil de 16 GB, obteniendo autocompletado y generacion de codigo sin depender de APIs externas.
- Especializacion en lenguajes nicho (Zig y Rattle): los adaptadores dedicados permiten generar codigo idiomatico para estos lenguajes, donde los modelos generalistas suelen producir sintaxis incorrecta; el usuario selecciona el adaptador correspondiente en el CLI `knurl`.
- Revision de pull requests y generacion de parches en CI: el adaptador `diff` y el enrutamiento `reviewer` al Qwen3.5-9B permiten producir cambios en formato unificado y comentarios de revision sobre fragmentos de codigo como paso previo a un job de integracion.
- Orquestacion de agentes de desarrollo de software: los adaptadores `agent`, `hermes` y `openclaw` estan pensados para tareas multi-paso como planificar cambios, ejecutar herramientas locales y sintetizar resultados, integrándose en un bucle de agente sobre llama.cpp.
- Generacion de tests unitarios para bases de codigo existentes: el paquete `testgen` enrutado al modelo base permite crear pruebas para funciones dadas su firma y cuerpo, como ayuda en repos con cobertura insuficiente.
- Migraciones y tareas desatendidas en entornos aislados: la distribucion en GGUF con hashes SHA-256 fijados en `manifest.json` facilita instalar el modelo en entornos sin salida a internet o con requisitos de reproducibilidad, utilizando `knurl up --tier nano --pull` como unica dependencia de aprovisionamiento.
- Prototipado sobre JVM: el adaptador `jvm` permite asistencia de codigo para Java o Kotlin en equipos con GPU modesta, evitando enviar codigo propietario a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "reproducible benchmark receipts" alojados en https://knurl.build/AGENT_AUDIT.md, pero no se incluyen cifras verificables en el repositorio de Hugging Face ni los resultados de esas pruebas.

## Requisitos de hardware

- VRAM/RAM estimada: 6,0 a 7,05 GiB segun la model card, correspondiente al modelo principal Qwen3.5-9B en Q4_K_M mas el drafter Qwen3.5-0.8B en Q4_K_M.
- GPU recomendadas: tarjetas de 8 a 12 GB de VRAM (por ejemplo, GeForce RTX 4060 Ti, RTX 4070, RTX 3080) y portatiles equipados con 16 GB de RAM para ejecucion en CPU o en modos mixtos.
- GPU de gama alta (A100, H100, RTX 4090): no son necesarias para esta configuracion; no hay datos sobre su rendimiento con este paquete.
- Despliegue: llama.cpp como backend indicado por el autor; el paquete se instala con `curl -fsSL https://knurl.build/install.sh | sh` y `knurl up --tier nano --pull`. Compatibilidad con vLLM, Ollama o TGI no esta declarada.
- Latencia y throughput: no disponibles; la decodificacion especulativa con el drafter 0.8B apunta a mejorar tokens/segundo frente a inferencia sin drafter, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Knurl Nano 9B v1 | No disponible (base Qwen3.5-9B) | No disponible | Apache-2.0 | GGUF (LoRA) | Repositorio HF con 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Repositorio oficial en Hugging Face |
| Adaptaciones LoRA GGUF sobre Qwen 9B de terceros | Variables | Variables | Apache-2.0 en su mayoria | GGUF | Distribuidas en HF, con rendimiento no verificado |

La comparativa con alternativas concretas (por ejemplo, otros adaptadores de codigo sobre Qwen o modelos de codigo de tamano equivalente) no puede realizarse con datos fiables porque no hay resultados de benchmarks publicados para Knurl Nano ni especificaciones de contexto o idiomas declaradas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validacion independiente.
- No se han publicado benchmarks en el repositorio de Hugging Face; las unicas referencias son al audit del proyecto en knurl.build, no verificables desde esta ficha.
- La model card no especifica longitud de contexto, idiomas soportados, composicion del dataset ni tipo de entrenamiento (SFT, RLHF, DPO) de los adaptadores; estas ausencias dificultan evaluar sesgos y robustez.
- Riesgo de alucinacion heredado del modelo base; en ademas, el drafter especulativo de 0.8B puede introducir degradaciones de calidad si su aceptacion de tokens es baja, aunque el modelo principal valida cada propuesta.
- El alcance del recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM adicionales a partir del nombre del modelo.
- La licencia Apache-2.0 aplica al paquete publicado, pero para uso comercial conviene revisar tambien las condiciones del modelo base Qwen3.5-9B y del drafter Qwen3.5-0.8B.
- La instalacion recomendada ejecuta un script remoto (`curl ... | sh`); en entornos corporativos debe auditarse antes de su uso.
- No hay garantia de compatibilidad con servidores de inferencia distintos de llama.cpp, ni documentacion de un formato de tool calling estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mavaladezt/knurl-nano-9b-v1
- Manifiesto y receipts del proyecto: https://knurl.build/AGENT_AUDIT.md
- Instalador del CLI: https://knurl.build/install.sh
