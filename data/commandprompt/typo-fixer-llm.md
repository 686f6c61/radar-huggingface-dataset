# CommandPrompt/typo-fixer.llm

## Resumen

`typo-fixer.llm` es un paquete de agente publicado por CommandPrompt bajo el identificador `CommandPrompt/typo-fixer.llm`. No se trata de un modelo de pesos nuevos, sino de un artefacto en formato propietario `llm/1 v0.3 (DRAFT)` que encapsula la configuración, las politicas y las herramientas de un agente corrector tipografico y gramatical. El paquete referencia como modelo base `LiquidAI/LFM3-1.7B-GGUF`, un modelo de 1.700 millones de parametros de LiquidAI en formato GGUF, pero no incluye los pesos: solo fija su revision y hash.

El agente se define como un "editor de copia cuidadoso" que lee un fichero y propone ediciones limitadas a ortografia y gramatica, sin alterar el significado. Las herramientas disponibles son `read`, `ls` y `edit`, con permisos restringidos a `workspace/`, sin acceso a red y con un maximo de 6 rondas de ejecucion. Toda escritura o edicion queda como propuesta y el agente se detiene en `WAITING_FOR_HUMAN`, de modo que la autoridad final recae siempre en una persona (`HUMAN://ROOT`).

La relevancia del artefacto es mas conceptual que de rendimiento: propone un formato de distribucion de agentes firmado con OpenSSF Model Signing (OMS) v1.0 y descrito en JSON-LD contra una ontologia propia (æ). El paquete incluye firma Sigstore, grants de solo restriccion y recibos de genesis, pero no aporta benchmarks ni datos de entrenamiento del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de agente sobre modelo base LiquidAI LFM3-1.7B (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero fijado `LFM3-1.7B-Q4_K_M.gguf`) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT para el paquete `.llm`; pesos del base bajo LFM Open License v1.0 (lfm1.0, `other`) de LiquidAI |
| Formato de pesos | GGUF (pesos no incluidos; solo pin sha256) |
| Formato del paquete | zip `llm/1 v0.3 (DRAFT)` con firma OMS v1.0 (modo clave) |
| Tamano del paquete | 7.654 bytes |
| Modelo base | `LiquidAI/LFM3-1.7B-GGUF` en revision `cd0c74c575b5c416f3011b5b4c298077f26ca8c2` |
| Herramientas | `read`, `ls`, `edit` (solo propuestas) |
| Acceso a red | ninguno |
| Rondas maximas | 6 |
| Coste declarado | 0 USD |

## Arquitectura y entrenamiento

El artefacto no contiene pesos ni documenta un proceso de entrenamiento propio. Es un contenedor de configuracion de agente: un zip que actua como directorio de modelo OMS, firmado con OMS v1.0 en modo clave y con predicados æ, y descrito en JSON-LD contra la ontologia `llm-context.jsonld`. El interior incluye `model.sig`, `llm.json`, `model.sha256`, `grants.json`, un directorio `memory/` con `persona.json` y `source.llm0.json`, `receipts.jsonl` y una vista estatica `viewport/index.html` sin scripts.

El modelo base referenciado es LFM3-1.7B de LiquidAI, del que la model card solo indica la etiqueta `other (lfm1.0)` y el fichero cuantizado Q4_K_M de 1.099.627.808 bytes. No se detalla en la informacion disponible la arquitectura interna del base, el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El runtime indicado para ejecucion es un modulo JavaScript de WebGPU (`Lfm3ForCausalLM.js`) alojado en un Space de la comunidad webml, con hash sha256 publicado.

La innovacion destacable del paquete es el modelo de autoridad: los grants son de solo restriccion (nunca amplian lo que el host permite), toda edicion es una propuesta y el agente se detiene a la espera de sellado humano. La firma de release es una clave de Hark para llm.store, no un sello de principal humano, y el propio autor reconoce que vincular releases a la æ Key o al sello de Martin queda como trabajo abierto (seccion 7 de la especificacion).

## Capacidades

- Correccion de ortografia y gramatica sobre ficheros de texto, con instruccion explicita de no alterar el significado.
- Lectura de ficheros (`read`) y listado de directorios (`ls`) dentro de `workspace/`.
- Propuesta de ediciones (`edit`) que el humano debe sellar antes de aplicarse.
- Ejecucion acotada a un maximo de 6 rondas y coste declarado de 0 USD.
- Aislamiento de red: sin acceso a internet durante la ejecucion.
- Capacidades multilingues: solo ingles declarado (`language: en`).
- No se documentan capacidades de razonamiento multi-paso general, tool calling arbitrario, vision, audio ni modo de pensamiento mas alla del bucle acotado de herramientas.

## Casos de uso

- Revision ortografica de documentacion tecnica en ingles: el agente lee los ficheros del workspace, propone correcciones de spelling y grammar y deja cada cambio pendiente de aprobacion humana, lo que encaja en flujos donde no se permite escritura automatica.
- Integracion en un pipeline de pull requests como paso de linting editorial: al no tener red y limitarse a `workspace/`, puede ejecutarse en un entorno aislado y producir propuestas que un revisor aplica manualmente.
- Correccion de textos de marketing o copy antes de publicacion: el limite de "solo ortografia y gramatica, nunca significado" reduce el riesgo de que el modelo reescriba el mensaje.
- Normalizacion de ficheros de traduccion o cadenas en ingles dentro de un repositorio, con trazabilidad mediante `receipts.jsonl`.
- Verificacion de integridad de la cadena de suministro: el paquete permite comprobar con `model_signing verify` y `ae_oms.py check` que el fichero y sus contenidos no han sido alterados, util en auditorias.
- Prototipado de agentes con autoridad humana en el bucle: sirve como referencia para disenar flujos donde el agente solo propone y el humano sella, gracias a `grants.json` de solo restriccion y al estado `WAITING_FOR_HUMAN`.
- Demostracion de ejecucion en navegador via WebGPU con el runtime indicado, para probar el modelo base cuantizado sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero fijado es Q4_K_M de aproximadamente 1,1 GB, por lo que la inferencia cabe en GPUs de consumo con 4 GB o mas de VRAM, aunque no se aportan mediciones oficiales.
- GPU recomendadas: no disponible en la informacion; por tamano del base, cualquier GPU consumer reciente con soporte WebGPU o CUDA deberia poder ejecutarlo.
- Cabe en GPU consumer: si, segun el tamano del fichero Q4_K_M; no se especifican modelos concretos.
- Opciones de despliegue: runtime JavaScript WebGPU (`Lfm3ForCausalLM.js`) alojado en un Space de la comunidad; al ser GGUF, es compatible en principio con llama.cpp u otros runners GGUF, aunque la model card solo documenta el runtime WebGPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `CommandPrompt/typo-fixer.llm` | 1.7B (base LFM3) | no disponible | MIT (paquete) + LFM Open License v1.0 (pesos) | Paquete llm/1 + GGUF Q4_K_M | Agente de correccion con autoridad humana y firma OMS |
| `LiquidAI/LFM3-1.7B-GGUF` | 1.7B | no disponible | LFM Open License v1.0 | GGUF | Modelo base sin capa de agente ni grants |
| Otros correctores gramaticales basados en LLM | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles declarado; no se documenta comportamiento en castellano ni en otros idiomas.
- El paquete no incluye pesos: hay que descargarlos por separado desde `LiquidAI/LFM3-1.7B-GGUF` en la revision fijada y verificar el sha256, lo que anade un paso manual y un punto de fallo.
- La licencia MIT cubre el paquete `.llm`, la especificacion llm/1, el vocabulario y las herramientas, pero no los pesos del modelo base, sujetos a la LFM Open License v1.0 de LiquidAI; el uso comercial de los pesos depende de esa licencia.
- El formato `llm/1 v0.3` es un borrador propuesto por el autor, no un estandar consolidado; puede cambiar y la interoperabilidad no esta garantizada.
- La firma de release es una clave de Hark para llm.store y no un sello de principal humano; no confiere autoridad de persona, segun admite la propia model card.
- Al ser un agente de correccion limitado a ortografia y gramatica, no debe usarse para reescritura, resumen o generacion de contenido nuevo.
- No hay benchmarks publicados ni datos de entrenamiento del base en la informacion disponible, por lo que el rendimiento real en tareas de correccion no esta cuantificado.
- Riesgo de alucinacion del modelo base no evaluado en esta ficha; el diseno mitiga el impacto porque toda edicion requiere aprobacion humana.
- El repositorio es privado: la descarga requiere sesion iniciada o el comando `huggingface-cli download`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CommandPrompt/typo-fixer.llm
- Fichero del paquete: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/typo-fixer.llm
- Clave publica de release: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario llm/1: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/llm-context.jsonld
- Script de verificacion æ: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/ae_oms.py
- Licencia: https://huggingface.co/CommandPrompt/typo-fixer.llm/blob/main/LICENSE
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revision del base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Space de la especificacion llm.store: https://huggingface.co/spaces/CommandPrompt/llm.store
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
- OpenSSF Model Signing: https://github.com/sigstore/model-transparency
