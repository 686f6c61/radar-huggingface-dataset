# CommandPrompt/guionista-es.llm

## Resumen

`guionista-es.llm` es un paquete de agente publicado por CommandPrompt bajo el identificador `llm:885c73afd0a02111`, concebido como un guionista en castellano (etiquetado es-419) para los films verticales 9:16 del ecosistema æ. No es un modelo de pesos nuevos: es un contenedor en formato llm/1 v0.3 (DRAFT) que fija un modelo base externo, `LiquidAI/LFM3-1.7B-GGUF`, en la revision `cd0c74c575b5b416f3011b5b4c298077f26ca8c2` y en el fichero `LFM3-1.7B-Q4_K_M.gguf` (1.099.627.808 bytes). El paquete en si ocupa solo 8.611 bytes e incluye firma OMS, vocabulario JSON-LD, grants y memoria de persona, pero no los pesos.

Su funcion concreta es leer `notes.md` y `sources.json` y proponer un `cues.md` con entre 12 y 15 lineas de voz en off, cada cifra con fuente y fecha, y marcando con `[FUENTE PENDIENTE]` cualquier dato sin respaldo documental. El agente opera con permisos restrictivos: solo lectura de esos dos ficheros, escritura propuesta sobre `cues.md`, sin red, con un maximo de 6 rondas y coste declarado de 0 dolares.

La relevancia es mas de formato y gobernanza que de capacidad bruta: el paquete se presenta como un fichero llm/1 verificable, firmado con OpenSSF Model Signing (OMS) v1.0 en modo clave y descrito contra la ontologia æ, con la autoridad final reservada al humano (`HUMAN://ROOT`). Conviene tratarlo como artefacto experimental y de nicho: cero descargas y cero likes en el momento de la consulta, y una especificacion marcada explicitamente como borrador por su autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el paquete; el modelo base LFM3-1.7B es de tipo LFM (familia LiquidAI, tag `other (lfm1.0)`) |
| Parametros totales | 1,7B en el modelo base (LFM3-1.7B) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M en el fichero fijado (`LFM3-1.7B-Q4_K_M.gguf`) |
| Idiomas soportados | Espanol (es) |
| Licencia | MIT para el paquete `.llm`, la spec llm/1, el vocabulario y las herramientas; los pesos del modelo base quedan bajo LFM Open License v1.0 (`license: other`, LiquidAI) |
| Formato de pesos | GGUF (pesos externos, fijados por hash); el paquete es un zip con estructura OMS |
| Tamano del paquete | 8.611 bytes |
| Identidad | `llm:885c73afd0a02111` |
| Formato de especificacion | llm/1 v0.3 (DRAFT) |
| Firma | OMS v1.0 (modo clave) + `predicate.ae` |
| Herramientas | `read`, `ls`, `write` (solo propuestas) |
| Acceso a red | Ninguno |
| Rondas maximas | 6 |
| Coste declarado | 0 USD |

## Arquitectura y entrenamiento

El paquete no entrena ni distribuye pesos. Su arquitectura logica es la de un agente llm/1: un zip que a su vez es un directorio de modelo OMS, con `model.sig` (bundle Sigstore, in-toto v1, predicate v1.0 mas `predicate.ae`), `llm.json` en JSON-LD contra `llm-context.jsonld`, `model.sha256` con el pin del modelo base, `grants.json` de permisos restrictivos, `memory/` con `persona.json` y el bundle original `source.llm0.json`, `receipts.jsonl` con el recibo genesis `LLM://PACK` y un `viewport/index.html` estatico sin scripts.

El modelo que ejecuta la generacion es LFM3-1.7B en cuantizacion Q4_K_M, servido mediante un runtime WebGPU publicado por la comunidad (`Lfm3ForCausalLM.js`, con sha256 fijado). No se aportan datos sobre tokens de entrenamiento, composicion del corpus, RLHF/DPO ni innovaciones de atencion del modelo base. La parte diferencial esta en la capa de gobernanza: grants que solo restringen lo que el host permite (nunca amplian), escritura siempre como propuesta con parada en `WAITING_FOR_HUMAN` y sellado humano, y verificacion en dos pasos (OMS estandar y comprobacion æ que exige `restrict_only` verdadero y coincidencia entre `predicate.ae` y `llm.json`).

## Capacidades

- Generacion de guiones de voz en off para piezas verticales 9:16, con 12 a 15 lineas por propuesta.
- Lectura de notas y fuentes en ficheros locales (`read:notes.md`, `read:sources.json`) y listado de directorio (`ls`).
- Escritura de propuestas sobre `cues.md` (`propose-write:cues.md`), sin edicion directa ni publicacion.
- Marcado explicito de datos sin respaldo como `[FUENTE PENDIENTE]`, con exigencia de fecha y origen por cifra.
- Operacion sin red: no consulta fuentes externas ni descarga datos durante la ejecucion.
- Trazabilidad y verificacion criptografica del paquete mediante OMS y `ae_oms.py check`.
- Memoria de persona y grants persistidos en el bundle (`memory/persona.json`, `grants.json`).
- No se documentan capacidades de tool calling generico, agentes multi-paso abiertos, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Produccion de cortos verticales 9:16: el agente recibe las notas editoriales y el JSON de fuentes y devuelve un `cues.md` con 12-15 lineas de voz en off listas para revision, lo que encaja con el flujo de films de æ.
- Verificacion de cifras en piezas informativas: al exigir fuente y fecha por cada dato y marcar `[FUENTE PENDIENTE]`, sirve como primer filtro de calidad antes de la revision humana.
- Redaccion asistida en castellano para equipos pequenos: el modelo base de 1,7B en Q4_K_M permite ejecucion local con requisitos modestos, adecuado para estaciones de trabajo sin GPU dedicada.
- Auditoria de procedencia de contenido: el paquete firmado con OMS y el pin por sha256 del GGUF permiten demostrar que un guion se genero con un artefacto y unos pesos concretos y no manipulados.
- Integracion en pipelines editoriales con aprobacion humana: el limite de 6 rondas y la parada en `WAITING_FOR_HUMAN` encajan en flujos donde ningun texto se publica sin sellado.
- Formacion y prototipado de agentes restringidos: util como ejemplo reproducible de grants restrict-only, memoria de persona y recibos genesis para quien disene agentes con permisos minimos.
- Entornos con requisito de cero coste y cero red: al declarar coste 0 y no tener acceso a red, puede desplegarse en maquinas aisladas para generar borradores a partir de ficheros locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos: un unico GGUF de 1.099.627.808 bytes (aproximadamente 1,02 GiB) en Q4_K_M; la VRAM necesaria para inferencia no esta publicada, aunque por tamano del fichero deberia ser del orden de 1 a 2 GB mas el overhead de contexto.
- GPU recomendadas: no disponibles. El runtime referenciado es WebGPU (`Lfm3ForCausalLM.js`), lo que sugiere ejecucion en navegador o en entornos con soporte WebGPU.
- GPU de consumo: por el tamano del GGUF es plausible que quepa en tarjetas de consumo con 4 GB o mas de VRAM, pero no hay confirmacion en la documentacion.
- Despliegue: el paquete fija un runtime WebGPU concreto con sha256; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto, aunque el formato GGUF del modelo base es compatible con dichos motores en teoria.
- Latencia y throughput: no disponibles.
- Almacenamiento: el paquete `.llm` ocupa 8.611 bytes; los pesos se descargan aparte desde el repositorio base en la revision fijada y se validan con `sha256sum -c model.sha256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guionista-es.llm (CommandPrompt) | 1,7B (base LFM3) | no disponible | Agente empaquetado llm/1 con gobernanza y firma OMS | MIT (paquete) + LFM Open License v1.0 (pesos) | Hugging Face, repo privado con descarga autenticada |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | no disponible | Modelo base GGUF para inferencia local | LFM Open License v1.0 | Hugging Face, publico |
| Modelos de guion en es de 1-3B (genericos) | 1-3B | variable | Fine-tune conversacional sin capa de gobernanza | variable | variable |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificables: no se dispone de benchmarks propios ni de un conjunto de modelos equivalentes de guion en castellano con empaquetado llm/1. La diferencia principal frente al modelo base no es de capacidad, sino de permisos, trazabilidad y firma.

## Limitaciones y advertencias

- El paquete no incluye pesos: sin descargar el GGUF desde el repositorio base en la revision exacta, el artefacto no es funcional.
- La especificacion llm/1 v0.3 esta marcada como DRAFT por el propio autor; puede cambiar sin compatibilidad.
- La firma OMS es una clave de release de llm.store ("Hark release key"), no el sello de un principal humano; no confiere autoridad humana, segun la propia model card.
- El repositorio es privado: la descarga requiere estar autenticado o usar `huggingface-cli` con credenciales.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa ni comunidad que reporte comportamiento en produccion.
- Modelo base de 1,7B en Q4_K_M: esperable menor calidad de redaccion y mayor tasa de alucinacion que modelos mayores; el marcado `[FUENTE PENDIENTE]` mitiga pero no elimina el riesgo.
- Ambito linguistico limitado a espanol (etiqueta es-419, variante americana), no castellano de Espana de forma explicita.
- Sin acceso a red: no puede verificar fuentes en linea, solo las presentes en `sources.json`.
- La licencia MIT no cubre los pesos del modelo base, sujetos a LFM Open License v1.0 de LiquidAI; revisar condiciones antes de uso comercial.
- El limite de 6 rondas y la escritura solo como propuesta implican que no sirve para generacion masiva desatendida.
- No hay datos publicados de contexto maximo, latencia ni rendimiento, lo que dificulta dimensionar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CommandPrompt/guionista-es.llm
- Fichero del paquete: https://huggingface.co/CommandPrompt/guionista-es.llm/resolve/main/guionista-es.llm
- Clave publica de release: https://huggingface.co/CommandPrompt/guionista-es.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario llm/1: https://huggingface.co/CommandPrompt/guionista-es.llm/resolve/main/llm-context.jsonld
- Herramienta de verificacion: https://huggingface.co/CommandPrompt/guionista-es.llm/resolve/main/ae_oms.py
- Licencia: https://huggingface.co/CommandPrompt/guionista-es.llm/blob/main/LICENSE
- Space con la especificacion llm/1: https://huggingface.co/spaces/CommandPrompt/llm.store
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revision fijada del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency
