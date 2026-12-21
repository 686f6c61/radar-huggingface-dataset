# evgenyG/gemma-4-e4b-bitrix-dev-lora

## Resumen

`evgenyG/gemma-4-e4b-bitrix-dev-lora` es un adaptador LoRA no oficial para el modelo base `unsloth/gemma-4-E4B-it-qat-q4_0-unquantized` (Gemma 4 E4B-it en version QAT de 4 bits). Lo desarrolla el usuario de Hugging Face evgenyG y su proposito es especializar un modelo pequeno de Gemma 4 en el desarrollo sobre 1C-Bitrix / Bitrix24 en ruso: responder preguntas tecnicas y generar codigo PHP (framework D7) y JavaScript para controladores, componentes, ORM, modulos, eventos y agentes.

El adaptador se ha reentrenado varias veces (versiones 2, 3 y 4, esta ultima el 20 de diciembre de 2026) con un foco claro en corregir errores recurrentes de la version anterior: estructura de ficheros de idioma (`$MESS` con `Loc::getMessage()` en lugar de `return [...]`), rutas de plantillas de componentes en `/local/templates/...`, filtros `ActionFilter\Base` con firma `onBeforeAction(Event $event)` y registro de modulos sin clase `CModule`. Es relevante porque demuestra el patron de especializacion de un modelo de ~4B con LoRA sobre un dominio muy concreto y con evaluacion empirica publicada en la propia model card, incluyendo resultados comparados con y sin RAG.

El adaptador se distribuye en dos formatos: safetensors para transformers + PEFT/Unsloth y un GGUF f16 para llama.cpp, LM Studio u Ollama. La licencia declarada es Apache 2.0, aunque el modelo base Gemma 4 tiene sus propias condiciones que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Gemma 4 E4B-it (QAT); adaptador PEFT |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el repo ocupa 0,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131 072 tokens con KV cache `q8_0` (`-fa on -ctk q8_0 -ctv q8_0`); 32 768 en la configuracion de ejemplo de llama.cpp |
| Tipos de cuantizacion | Base QAT 4 bits (`q4_0` / `UD-Q4_K_XL`); adaptador en safetensors y GGUF f16 |
| Idiomas soportados | Ruso (declarado en la model card y en los tags) |
| Licencia | Apache 2.0 (adaptador); el modelo base tiene su propia licencia Gemma |
| Formato de pesos | `adapter_model.safetensors`, `adapter_config.json`, GGUF f16 (`gemma-4-e4b-bitrix-dev-lora-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (entrenado con QLoRA y Unsloth, segun los tags) aplicado sobre Gemma 4 E4B-it en su variante QAT de 4 bits. La model card indica que el adaptador se entreno sobre pesos QAT, por lo que rinde mejor emparejado con la version 4 bits de la base (por ejemplo, `gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf` de Unsloth). La longitud de secuencia de entrenamiento se incremento a 4096 tokens en la version 3 para no truncar ejemplos con modulos completos.

El entrenamiento se ha hecho por iteraciones con limpieza de datos y validacion automatica de reglas D7. En la version 3 se eliminaron o corrigieron unas 3000 pares con errores tipicos (API ORM inventada, registro incorrecto de modulos, `getById()` sin `->fetch()`, `getRow($id)` escalar). En la version 2 se generaron 358 pares nuevos siguiendo convenciones uniformes de estructura de modulos (clases en `lib/`, namespaces registrados con `Loader::registerNamespace`, filtros de validacion como subclase de `ActionFilter\Base`, plantillas en el template del sitio) y se retiraron 53 pares que las contradecian. En la version 4 se anadieron 78 ejemplos de ficheros de idioma verificados uno a uno, se corrigieron unos 110 respuestas de rutas de plantillas y 49 de rutas de componentes, y mas de 80 respuestas de filtros de controlador; tambien se anadio una comprobacion que descarta instaladores de modulo sin clase `CModule`. No se indica en la informacion disponible si hubo RLHF, DPO u otra fase de alineamiento adicional.

## Capacidades

- Generacion de codigo PHP (D7) para 1C-Bitrix: controladores, componentes, ORM, modulos, eventos y agentes.
- Generacion de JavaScript para interactuar con acciones de Bitrix, por ejemplo mediante `BX.ajax.runAction`.
- Respuesta a preguntas tecnicas sobre desarrollo en 1C-Bitrix / Bitrix24 en ruso.
- Generacion de ficheros de idioma con el patron `$MESS['CLAVE'] = '...'` y `Loc::getMessage()`.
- Generacion de filtros de controlador basados en `ActionFilter\Base` con `onBeforeAction(Event $event)` y retorno de `EventResult::ERROR`.
- Generacion de instaladores de modulo con registro de namespace y estructura de `lib/`.
- Conversacion multi-turno segun el pipeline declarado (`text-generation`, `conversational`).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de desarrollo en Bitrix24 para equipos internos: el modelo responde en ruso preguntas sobre estructura de modulos, eventos y ORM, con contexto de hasta 131 072 tokens si se configura el KV cache en `q8_0`, lo que permite pegar varios ficheros del proyecto en el prompt.
- Generacion de controladores D7 en produccion de agencias: dado un requisito funcional, el modelo produce controladores con acciones y filtros `ActionFilter\Base` correctamente configurados, reduciendo el tiempo de andamiaje en proyectos Bitrix.
- Generacion de componentes y plantillas: el adaptador conoce la convencion de rutas `/local/templates/<plantilla>/components/<ns>/<componente>/<plantilla>/` y `/local/components/<ns>/<componente>/`, por lo que sirve para crear componentes completos con su estructura de ficheros.
- Migracion y correccion de codigo legacy: el modelo puede reescribir instaladores antiguos basados en `CModule` hacia el patron moderno con `Loader::registerNamespace` y clases en `lib/`.
- Soporte a integradores externos: con el GGUF f16 y llama.cpp se puede desplegar en una estacion de trabajo con 6 GB de VRAM (segun la model card) para que un integrador consulte dudas de D7 sin enviar codigo a la nube.
- Generacion de ficheros de idioma: automatizar la creacion de `lang/ru/*.php` con el formato `$MESS` y el uso correspondiente de `Loc::getMessage()` en el codigo, tarea propensa a errores en Bitrix.
- Evaluacion de pipelines RAG sobre documentacion de Bitrix: la model card reporta resultados con y sin RAG (30/39 con RAG frente a 38/39 sin RAG en el test principal de la version 4), por lo que el modelo puede usarse como generador en un sistema RAG interno siempre que se valide el impacto.
- Generacion de codigo JavaScript para llamadas `BX.ajax.runAction` desde componentes frontend, integrable en un flujo de revision humana.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion interna del autor en la model card, sin comparacion con modelos externos:

| Evaluacion | Version 4 sin RAG | Version 4 con RAG | Version 3 con RAG (test retenido) |
|---|---|---|---|
| Test principal | 38/39 | 30/39 | no disponible |
| Test retenido | no disponible | no disponible | 28/48 (v3) frente a 23/48 (v2) |
| Cumplimiento de convenciones de modulo | 2 tareas de 7 incumplidas | no disponible | no disponible |

Notas de la model card: con RAG el resultado baja a 30/39 y las respuestas son cortas e incompletas (unos 170 tokens), lo que el autor atribuye a varianza de una sola ejecucion sin repetir. Los benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) no se han publicado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica que el modelo con adaptador cabe en 6 GB de VRAM usando la base QAT 4 bits en GGUF (`gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf`) y el adaptador f16.
- Contexto largo: con KV cache `q8_0` (`-fa on -ctk q8_0 -ctv q8_0`) se alcanzan hasta 131 072 tokens dentro de ese presupuesto de VRAM, segun la model card.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el presupuesto de 6 GB, cualquier GPU consumer con 8 GB o mas deberia poder ejecutarlo en llama.cpp, aunque esto no esta verificado en la model card.
- Cabe en GPU consumer: si, segun el dato de 6 GB de la model card (no se enumeran modelos concretos).
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), LM Studio, Ollama (via GGUF) y transformers + PEFT/Unsloth con safetensors.
- Parametros de muestreo sugeridos en llama.cpp: `--temp 1.0 --top-p 0.95 --top-k 64`; en transformers, `temperature=0.25`, `max_new_tokens=1500`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. Como referencia estructural, el adaptador se apoya en Gemma 4 E4B-it (QAT 4 bits) y comparte su licencia y arquitectura con el modelo base de Unsloth; no hay datos de rendimiento frente a alternativas como modelos de codigo especializados en PHP o en Bitrix.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evgenyG/gemma-4-e4b-bitrix-dev-lora` | No disponible (base ~4B, no confirmado en la ficha) | Hasta 131 072 con KV `q8_0` | LoRA especializado en Bitrix/D7 en ruso | Apache 2.0 (adaptador) | Hugging Face, safetensors + GGUF |
| `unsloth/gemma-4-E4B-it-qat-q4_0-unquantized` | No disponible | No disponible | Modelo base generalista QAT 4 bits | Licencia Gemma | Hugging Face |
| Alternativas especializadas en PHP/Bitrix | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo no oficial: no esta afiliado ni aprobado por 1C-Bitrix; "1C-Bitrix" y "Bitrix24" son marcas de sus titulares.
- Modelo pequeno: la propia model card advierte de que es un modelo pequeno y que el codigo generado debe verificarse antes de usarlo en produccion.
- Idioma: solo se declara ruso; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea pobre.
- Alucinacion de API: las versiones anteriores generaban API ORM inventada, `getById()` sin `->fetch()` y otros errores; la version 4 reduce estos fallos pero no los elimina.
- Inconsistencia con RAG: en la evaluacion de la version 4, el resultado con RAG (30/39) es peor que sin RAG (38/39) y las respuestas son mas cortas; no se ha repetido la evaluacion para descartar varianza.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el modelo base Gemma 4 tiene su propia licencia con condiciones de uso que deben revisarse antes de uso comercial.
- Emparejamiento con la base: el adaptador se entreno sobre pesos QAT 4 bits y la model card recomienda usarlo con la version QAT de la base; el comportamiento con otras cuantizaciones no esta documentado.
- Sin datos de benchmarks estandar: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede comparar objetivamente con otros modelos.
- Repositorio con pocas senales de adopcion: 156 descargas y 0 likes en el momento de la consulta, y el recuento de parametros del repo no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/evgenyG/gemma-4-e4b-bitrix-dev-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-q4_0-unquantized
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
