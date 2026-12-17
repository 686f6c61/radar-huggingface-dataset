# CommandPrompt/typo-fixer.llm

## Resumen

`typo-fixer.llm` es un agente de correccion de textos publicado por CommandPrompt bajo el identificador `llm:51ac496c0231d95a`. No es un modelo de pesos en el sentido habitual: es un fichero `llm/1` (un zip de 7.758 bytes) que actua como directorio de modelo firmado con OpenSSF Model Signing (OMS) v1.0 y descrito en JSON-LD contra la ontologia ae. Su funcion declarada es la de un corrector de estilo conservador que lee un fichero y propone ediciones limitadas a ortografia y gramatica, sin alterar el significado.

El agente no incluye pesos. Su `model.sha256` fija como modelo base `LiquidAI/LFM3-1.7B-GGUF` en la revision `cd0c74c575b5c416f3011b5b4c298077f26ca8c2`, concretamente el fichero `LFM3-1.7B-Q4_K_M.gguf` (1.099.627.808 bytes). El usuario debe descargar los pesos por su cuenta desde el repositorio base y verificar el hash antes de ejecutar el agente.

La relevancia de esta publicacion es mas de formato y gobernanza que de rendimiento: propone un contenedor firmado, verificable y con permisos restringidos (`read`, `ls`, `edit`) en el que toda escritura es una propuesta que requiere sello humano (`HUMAN://ROOT`). La especificacion `llm/1 v0.3.1` es un borrador del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la ficha del agente; heredada del modelo base LiquidAI/LFM3-1.7B (familia lfm1.0) |
| Parametros totales | 1,7 B (modelo base LFM3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero fijado `LFM3-1.7B-Q4_K_M.gguf`) |
| Idiomas soportados | en |
| Licencia | MIT (Copyright (c) 2026 CLI.LLC) |
| Formato de pesos | GGUF (pesos externos, fijados por hash); el agente se distribuye como zip `llm/1` con `model.sig`, `llm.json`, `model.sha256`, `grants.json`, `memory/`, `receipts.jsonl` y `viewport/index.html` |

## Arquitectura y entrenamiento

El agente `typo-fixer.llm` no entrena ni modifica pesos: es una capa de configuracion, permisos y firma sobre el modelo base `LiquidAI/LFM3-1.7B-GGUF`. La arquitectura subyacente corresponde a la familia LFM3 de LiquidAI (etiquetada como `lfm1.0` en el pin), de 1,7 mil millones de parametros y distribuida en GGUF cuantizado a Q4_K_M. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base dentro de la informacion disponible.

La innovacion tecnica destacable esta en el contenedor: un zip que es a la vez directorio de modelo OMS, firmado en modo clave con predicado OMS-strict (sin campos extra) y validable contra el esquema oficial OMS v1.0. La version v0.3.1 re-firma el paquete para que el predicado valide estrictamente y mueve los campos `llm/1` duplicados a `llm.json`, cubierto por la firma fichero a fichero. Se anade un recibo `LLM://RESIGN` y se declara que supersede la version v0.3 (sha256 `cc87a87f9848a9b807da8265ddf26be4312bdc0704941bcdbcefbc4b74d4bb39`). El runtime referenciado es `Lfm3ForCausalLM.js` servido desde un Space de WebGPU.

## Capacidades

- Edicion de texto limitada a ortografia y gramatica, sin cambios de significado, mediante propuestas de edicion sobre ficheros del espacio de trabajo.
- Acceso a ficheros en modo lectura (`read:workspace/`) y listado (`ls`).
- Generacion de propuestas de edicion (`propose-edit:workspace/`) que el agente no aplica por si mismo: se detiene en `WAITING_FOR_HUMAN` y el sello lo pone el humano (`HUMAN://ROOT`).
- Ejecucion acotada: maximo 6 rondas, coste declarado de 0 dolares y red deshabilitada (`network none`).
- Permisos restrict-only: las concesiones de `grants.json` solo pueden estrechar lo que permite el host, nunca ampliarlo.
- Verificacion criptografica del paquete mediante `model-signing==1.1.1` y el script `ae_oms.py`.
- Idioma declarado: ingles (`en`).
- No se declaran capacidades de tool calling generico, agentes multi-paso abiertos, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Correccion ortografica y gramatical en repositorios de documentacion: el agente lee ficheros Markdown o texto del workspace con `read`, propone ediciones con `edit` y deja la aplicacion al revisor humano, lo que encaja en flujos de revision de pull requests donde no se quiere escritura automatica.
- Normalizacion de textos antes de publicacion: al limitar los cambios a ortografia y gramatica, evita reescrituras de estilo no deseadas en articulos, notas de prensa o documentacion tecnica en ingles.
- Pipeline de correccion con aprobacion humana obligatoria: el estado `WAITING_FOR_HUMAN` permite integrar el agente en un flujo donde un editor sella cada propuesta, manteniendo trazabilidad de quien aprueba.
- Auditoria de integridad de artefactos de IA: el formato `llm/1` con firma OMS y `model.sha256` sirve para verificar que el agente y el pin del modelo base no han sido alterados antes de desplegarlo en un entorno interno.
- Entornos air-gapped o de coste cero: con red deshabilitada, maximo 6 rondas y coste declarado de 0 dolares, es adecuado para correccion local de ficheros en maquinas sin salida a internet.
- Correccion en navegador via WebGPU: el runtime `Lfm3ForCausalLM.js` referenciado permite ejecutar el modelo base de 1,7 B en un Space con WebGPU, util para demos o revisiones ligeras sin servidor dedicado.
- Control de cambios en documentacion regulada: los recibos `receipts.jsonl` (`LLM://PACK`, `LLM://RESIGN`) y la firma por fichero facilitan dejar constancia de que version del corrector se uso en cada revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero cuantizado `LFM3-1.7B-Q4_K_M.gguf` ocupa 1.099.627.808 bytes (aproximadamente 1,02 GiB); con overhead de contexto y runtime, el modelo de 1,7 B en Q4_K_M es ejecutable en GPUs consumer de gama media y en CPU.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano del fichero, cabe en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en A100/H100 si se requiere despliegue centralizado.
- Cabe en GPU consumer: si, dado el tamano del GGUF Q4_K_M; no se detalla el consumo exacto de VRAM por contexto.
- Opciones de despliegue: el runtime referenciado es `Lfm3ForCausalLM.js` sobre WebGPU; al ser un GGUF, es compatible con llama.cpp y con runners que acepten GGUF, aunque la informacion no confirma integraciones con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `CommandPrompt/typo-fixer.llm` | 1,7 B (base LFM3-1.7B) | no disponible | MIT | agente `llm/1` + GGUF externo Q4_K_M | Agente firmado con OMS, permisos restrict-only y aprobacion humana |
| `LiquidAI/LFM3-1.7B-GGUF` | 1,7 B | no disponible | no disponible en esta ficha | GGUF | Modelo base sin capa de agente ni firma OMS |
| Alternativas de correccion gramatical basadas en LLM de ~1-2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El agente no contiene pesos: sin descargar `LFM3-1.7B-Q4_K_M.gguf` desde el repositorio base en la revision fijada y verificar `model.sha256`, no es ejecutable.
- La especificacion `llm/1 v0.3.1` es un borrador del autor, no un estandar consolidado; la compatibilidad futura no esta garantizada.
- La clave publica de release es una clave de Hark para llm.store y no el sello de Martin: certifica que el fichero lo publico llm.store, pero no lleva autoridad de principal humano. El vinculo con la clave ae / sello de Martin queda como trabajo abierto segun la seccion 7 de la especificacion.
- Idioma declarado unicamente ingles (`en`); no hay soporte multilingue declarado.
- La red esta deshabilitada y el numero de rondas limitado a 6, lo que restringe tareas que requieran consulta externa o iteraciones largas.
- Toda edicion es una propuesta que requiere sello humano; no es apta para correccion completamente automatica sin supervision.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible; al ser un modelo de 1,7 B cuantizado a Q4_K_M, la calidad de las correcciones puede degradarse en textos largos o tecnicos.
- La licencia MIT cubre el paquete del agente; las condiciones de uso de los pesos del modelo base `LiquidAI/LFM3-1.7B-GGUF` deben consultarse en su propio repositorio, ya que no se detallan aqui.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Repositorio del agente: https://huggingface.co/CommandPrompt/typo-fixer.llm
- Fichero del agente: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/typo-fixer.llm
- Clave publica de release: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario llm/1: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/llm-context.jsonld
- Script de verificacion: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/ae_oms.py
- Esquema del predicado OMS: https://huggingface.co/CommandPrompt/typo-fixer.llm/resolve/main/oms-v1.0-predicate.schema.json
- Licencia: https://huggingface.co/CommandPrompt/typo-fixer.llm/blob/main/LICENSE
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revision fijada del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Especificacion llm/1 v0.3.1: https://huggingface.co/spaces/CommandPrompt/llm.store/blob/main/SPEC-llm1-v0.3.1.md
- Space llm.store: https://huggingface.co/spaces/CommandPrompt/llm.store
- Ontologia ae: https://huggingface.co/spaces/CommandPrompt/ae-ontology
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
