# CommandPrompt/lector-es.llm

## Resumen

`lector-es.llm` es un paquete de agente publicado por CommandPrompt bajo el identificador `CommandPrompt/lector-es.llm` en Hugging Face. No contiene pesos de modelo: es un archivo zip de 9.386 bytes que funciona como directorio de modelo firmado con OpenSSF Model Signing (OMS) v1.0 en modo clave, con predicados propios de la ontología æ y descrito en JSON-LD. Su función declarada es actuar como lector de documentos: convierte imágenes de páginas en DocLang y Markdown, añade entradas por página a `sources.json` y copia texto leído con citas a `notes.md`, sin resumir, traducir ni inventar.

El modelo subyacente al que apunta es `ibm-granite/granite-docling-v2-500m` (licencia Apache 2.0), fijado en la revisión `54ee27705cf09546fe711a6641a30fc65db52bf9`. El paquete no incluye los pesos: solo fija sus hashes SHA-256 en `model.sha256`, de modo que el usuario debe descargarlos por separado desde el repositorio base y verificar su integridad.

La relevancia de este artefacto es más de formato y gobernanza que de capacidades de modelado: propone un contenedor «llm/1 v0.3 (DRAFT)» que transporta contexto, herramientas, política y concesiones restrictivas junto al pin del modelo, con firmas verificables y un flujo en el que toda escritura es una propuesta que debe sellar un humano (`HUMAN://ROOT`). Es, por tanto, una pieza de infraestructura para agentes auditables, no un modelo entrenado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no incluye pesos; el modelo base es granite-docling-v2-500m) |
| Parametros totales | no disponible (el modelo base se denomina 500m; no se confirma en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete, spec llm/1, vocabulario y herramientas); los pesos del modelo base quedan bajo Apache 2.0 y no se incluyen |
| Formato de pesos | no incluidos; el paquete es un zip `.llm` con `model.sig`, `llm.json`, `model.sha256`, `grants.json`, `memory/`, `receipts.jsonl` y `viewport/index.html`. El pin apunta a `model.safetensors` (1.153.217.716 B) del repo base |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal propia: el paquete delega la inferencia en `ibm-granite/granite-docling-v2-500m`, un modelo de la familia Granite de IBM orientado a docling (lectura y estructuración de documentos). La información disponible no detalla capas, atención, número de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base; esos datos corresponden al repositorio de IBM, no a esta ficha.

La innovación técnica del artefacto está en el contenedor: formato llm/1 v0.3 (DRAFT) que empaqueta un directorio de modelo OMS firmado con Sigstore (in-toto v1, predicate v1.0 más predicate.ae), un `llm.json` en JSON-LD contra el vocabulario `llm-context.jsonld`, concesiones restrictivas (`restrict_only: true`), memoria de persona y bundle original, y un recibo génesis `LLM://PACK`. La verificación se hace en dos pasos: `model_signing verify key` sobre la firma y todos los hashes, y `ae_oms.py check`, que exige que `predicate.ae` coincida con `llm.json` y que `restrict_only` sea verdadero. El paquete declara explícitamente que nunca contiene claves, sellos, tokens, sesiones, secretos ni pesos.

## Capacidades

- Lectura de documentos: convierte imágenes de página en DocLang y Markdown mediante el modelo base granite-docling.
- Trazabilidad por página: registra en `sources.json` el archivo, la página, el SHA-256 de la imagen, la fecha y las cajas de figuras.
- Extracción con citas: copia únicamente texto leído, con citas, a `notes.md`; no resume, no traduce y no inventa.
- Herramientas declaradas: `read` (leer archivos), `ls` (listar archivos) y `write` (escribir propuestas).
- Concesiones restrictivas: `read:sources/`, `propose-write:read/`, `propose-write:sources.json`, `propose-write:notes.md`; red deshabilitada; máximo 12 rondas; coste declarado de 0 dólares.
- Flujo con aprobación humana: toda escritura o edición es una propuesta y el agente se detiene en `WAITING_FOR_HUMAN` hasta que `HUMAN://ROOT` la sella.
- Verificación criptográfica: firma OMS v1.0 en modo clave con clave pública P-256 y comprobación de integridad de todos los archivos del zip.
- No se documentan capacidades de tool calling genérico, agentes multi-paso fuera del flujo descrito, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de archivos documentales con auditoría: el agente procesa las imágenes de `sources/` y genera Markdown y DocLang por página, dejando en `sources.json` el hash SHA-256 de cada imagen y la fecha, lo que permite demostrar qué se leyó y cuándo.
- Extracción de notas para investigación: a partir de documentos escaneados, produce `notes.md` con texto literal y citas, sin paráfrasis, adecuado para revisiones legales o académicas donde la fidelidad al original es requisito.
- Pipeline con revisión humana obligatoria: cualquier escritura queda como propuesta y se detiene en `WAITING_FOR_HUMAN`, de modo que un revisor sella los cambios antes de que entren en el repositorio de destino.
- Distribución de agentes con integridad verificable: el paquete firmado con OMS permite que un tercero compruebe que el agente y su pin de modelo no han sido alterados antes de ejecutarlo en su infraestructura.
- Entornos sin red: al declarar red deshabilitada y coste cero, el agente puede ejecutarse en máquinas aisladas donde solo se permite lectura de `sources/` y escritura propuesta en rutas acotadas.
- Catalogación de figuras y tablas: el registro de cajas de figuras por página facilita la localización posterior de elementos gráficos en flujos de publicación o archivística.
- Integración en cadenas de custodia documental: los recibos (`receipts.jsonl`, génesis `LLM://PACK`) y la firma permiten enlazar cada lote de documentos procesados con un artefacto verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base `granite-docling-v2-500m`, cuyos requisitos deben consultarse en su repositorio.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el paquete no incluye servidor de inferencia; la verificación se realiza con `model-signing==1.1.1` (con `certifi` y `pyopenssl`) y el script `ae_oms.py`. El modelo base se obtiene del repositorio de IBM y se sirve con las herramientas que ese repositorio indique.
- Latencia y throughput: no disponibles.
- Almacenamiento del paquete: 9.386 bytes para `lector-es.llm`; los pesos del modelo base, fijados por hash, ocupan 1.153.217.716 bytes para `model.safetensors` según el pin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `CommandPrompt/lector-es.llm` | no disponible (delega en granite-docling-v2-500m) | no disponible | MIT (paquete); Apache 2.0 (pesos base) | zip `.llm` firmado con OMS; pesos no incluidos | Agente lector de documentos con concesiones restrictivas y aprobación humana |
| `ibm-granite/granite-docling-v2-500m` | no disponible | no disponible | Apache 2.0 | safetensors y artefactos del repo base | Modelo base de lectura de documentos; es el que ejecuta la inferencia |
| Otros paquetes de agente firmados con OMS | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la información proporcionada |

La comparación directa con otros modelos de la misma categoría no está disponible: `lector-es.llm` no es un modelo de lenguaje entrenado, sino un contenedor de agente con pin a un modelo ajeno.

## Limitaciones y advertencias

- El paquete no contiene pesos: sin descargar `granite-docling-v2-500m` en la revisión fijada y verificar `model.sha256`, el agente no puede ejecutar inferencia.
- La especificación llm/1 v0.3 está marcada como DRAFT y es una propuesta del autor; no es un estándar consolidado.
- La clave de release es una clave de Hark para llm.store, no el sello de Martin: certifica que el archivo lo publicó llm.store, pero no otorga autoridad de principal humano. El vínculo con la æ Key / sello de Martin figura como trabajo abierto en la sección 7 de la spec.
- El repositorio se describe como privado: la descarga requiere sesión iniciada o `huggingface-cli download`.
- Las concesiones son estrictamente restrictivas: solo estrechan lo que el host permite y nunca lo amplían; la red está deshabilitada y el número de rondas limitado a 12.
- El agente no resume, traduce ni infiere: su utilidad depende de la calidad del OCR y de la estructuración que produzca el modelo base, cuyas limitaciones (sesgos, alucinación, idiomas) no se detallan en esta información.
- Licencia: MIT cubre el paquete, la spec, el vocabulario y las herramientas; no cubre los pesos del modelo base, sujetos a Apache 2.0 y a las condiciones del repositorio de IBM.
- No se dispone de datos sobre sesgos, idiomas soportados ni rendimiento en producción; cualquier uso comercial debe evaluarse contra el repositorio del modelo base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/CommandPrompt/lector-es.llm
- Archivo `lector-es.llm`: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/lector-es.llm
- Clave pública de release: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario `llm-context.jsonld`: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/llm-context.jsonld
- Script de verificación `ae_oms.py`: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/ae_oms.py
- Licencia: https://huggingface.co/CommandPrompt/lector-es.llm/blob/main/LICENSE
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Revisión fijada del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/54ee27705cf09546fe711a6641a30fc65db52bf9
- Spec llm/1 (Space llm.store): https://huggingface.co/spaces/CommandPrompt/llm.store
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency
