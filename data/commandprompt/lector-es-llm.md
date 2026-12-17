# CommandPrompt/lector-es.llm

## Resumen

`lector-es.llm` es un artefacto de agente empaquetado en el formato propietario llm/1 (versión 0.3.1, en estado DRAFT) desarrollado por CommandPrompt. No contiene pesos de modelo: es un fichero zip de 9.478 bytes que actúa como directorio de modelo firmado con OpenSSF Model Signing (OMS) v1.0 en modo clave, descrito en JSON-LD contra la ontología æ. Su función es actuar como "lector de documentos" dentro de un sistema mayor denominado "Guionista æ": convierte imágenes de páginas en DocLang y Markdown apoyándose en el modelo base `ibm-granite/granite-docling-v2-500m`, añade entradas por página a un `sources.json` (fichero, página, sha256 de la imagen, fecha y cajas de figuras) y copia únicamente texto leído con citas a `notes.md`.

El interés del artefacto no reside en un modelo de IA nuevo, sino en el formato de empaquetado y gobernanza: un agente con herramientas restringidas (`read`, `ls`, `write` como propuesta), permisos de solo restricción, autoridad final humana (`HUMAN://ROOT`) y verificación criptográfica de cada fichero del paquete. El modelo base pineado es `ibm-granite/granite-docling-v2-500m` (licencia Apache-2.0), fijado a una revisión concreta con hashes sha256 por fichero; el paquete en sí se distribuye bajo licencia MIT.

Es relevante ahora como propuesta experimental de trazabilidad y autoría en agentes documentales: el contexto puede viajar entre entornos, pero la autoridad de escritura permanece en el humano, y todo el paquete es verificable con `model-signing` y un script de comprobación propio (`ae_oms.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de red neuronal: es un paquete de agente llm/1 (zip firmado con OMS v1.0). El modelo base pineado es `ibm-granite/granite-docling-v2-500m` |
| Parametros totales | No disponible para el paquete. El modelo base pineado tiene 500M según su nombre; no se detalla en la información disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el nombre `lector-es` sugiere orientación al español, pero no se declara en la model card) |
| Licencia | MIT (paquete); el modelo base es Apache-2.0 |
| Formato de pesos | El paquete no contiene pesos. Es un zip con `model.sig`, `llm.json`, `llm-context.jsonld`, `model.sha256`, `grants.json`, `memory/`, `receipts.jsonl` y `viewport/index.html`. Los pesos se descargan por separado desde el repo del modelo base en safetensors (`model.safetensors`, 1.153.217.716 bytes) |

## Arquitectura y entrenamiento

El artefacto no entrena ningún modelo. Es un contenedor de agente cuyo comportamiento se define en `llm.json` (JSON-LD con `@context = llm-context.jsonld`), donde se declaran el pin del modelo base, las herramientas, la política, el resumen de permisos (`grants_summary`), el flag `restrict_only` y la autoridad (`HUMAN://ROOT`). La memoria se guarda en `memory/` con `persona.json` y `source.llm0.json` (el bundle llm/0 original). Los recibos de ciclo de vida se registran en `receipts.jsonl` con eventos `LLM://PACK` y `LLM://RESIGN`.

El modelo base pineado es `ibm-granite/granite-docling-v2-500m` en la revisión `54ee27705cf09546fe711a6641a30fc65db52bf9`. El paquete fija hashes sha256 de siete ficheros del modelo base (`model.safetensors`, `tokenizer.json`, `config.json`, `generation_config.json`, `processor_config.json`, `chat_template.jinja` y `tokenizer_config.json`). La innovación técnica destacable es el propio formato llm/1: firma OMS estricta contra el esquema oficial v1.0 (sin campos extra en el predicado), verificación de cada fichero del zip, y reglas adicionales en `ae_oms.py` que validan versión, `restrict_only`, autoridad y coherencia entre `grants_summary` y `grants.json`. La versión 0.3.1 re-firma el paquete para que el predicado OMS valide estrictamente contra el esquema oficial; los campos llm/1 que la v0.3 duplicaba en `predicate.ae` pasan a vivir solo en `llm.json`, cubierto por la firma fichero a fichero.

## Capacidades

- Lectura de documentos: convierte imágenes de página en `sources/` a DocLang y Markdown usando `granite-docling`.
- Trazabilidad por página: añade entradas a `sources.json` con fichero, número de página, sha256 de la imagen, fecha y cajas de figuras.
- Extracción con citas: copia solo texto leído con citas a `notes.md`; explícitamente no resume, no traduce y no inventa.
- Herramientas restringidas: `read` (leer ficheros), `ls` (listar) y `write` (escribir como propuesta, no como escritura directa).
- Permisos de solo restricción: `read:sources/`, `propose-write:read/`, `propose-write:sources.json`, `propose-write:notes.md`; red deshabilitada (`none`); máximo 12 rondas; coste 0 USD.
- Flujo con aprobación humana: toda escritura o edición es una propuesta y el agente se detiene en `WAITING_FOR_HUMAN` hasta que el humano (`HUMAN://ROOT`) la sella.
- Verificación criptográfica: firma OMS v1.0 (modo clave, Sigstore bundle, in-toto v1) y script `ae_oms.py` para comprobación completa.
- Capacidades multilingües: no declaradas en la información disponible.
- Capacidades de visión: heredadas del modelo base `granite-docling-v2-500m` (procesador multimodal según `processor_config.json`), sin detalle adicional en la model card.

## Casos de uso

- Digitalización trazable de documentos: el agente lee imágenes de páginas de `sources/`, las convierte a DocLang y Markdown con `granite-docling` y registra por página el sha256 de la imagen y la fecha en `sources.json`. Adecuado cuando se necesita auditar qué imagen originó cada fragmento de texto.
- Extracción de notas con citas para revisión humana: el agente escribe propuestas en `notes.md` con citas del texto leído y se detiene en `WAITING_FOR_HUMAN`. Útil en flujos legales, académicos o de compliance donde el humano debe sellar cada edición.
- Auditoría de integridad de pipelines documentales: el paquete se verifica con `model-signing verify key` y `ae_oms.py check`, detectando cualquier fichero añadido, modificado o ausente. Aplicable a entornos regulados que exigen cadena de custodia del software.
- Distribución de agentes reproducibles entre entornos: al fijar el modelo base a una revisión concreta con hashes sha256 por fichero, cualquier host puede reconstruir exactamente el mismo agente descargando los pesos del repo base y ejecutando `sha256sum -c model.sha256`.
- Agentes de solo lectura con red deshabilitada: el paquete declara `network: none` y permisos de solo restricción, lo que permite desplegarlo en entornos aislados (air-gapped) donde no se permite salida a red.
- Integración en flujos de curaduría documental con límite de coste: el límite de 12 rondas y coste 0 USD acota el comportamiento del agente, útil para procesos batch donde se requiere previsibilidad de recursos.
- Propuesta de formato para agentes verificables: el propio llm/1 (DRAFT) sirve como caso de estudio para diseñar formatos de empaquetado de agentes con firma OMS estricta y autoridad humana explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, latencia ni throughput para el paquete ni para el modelo base pineado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base `granite-docling-v2-500m` (500M de parámetros según el nombre; el fichero `model.safetensors` ocupa 1.153.217.716 bytes, coherente con pesos en precisión de 16 bits).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 500M es de tamaño reducido, pero no se confirma en la model card.
- Opciones de despliegue: no se declaran servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El paquete se distribuye con `huggingface-cli download CommandPrompt/lector-es.llm lector-es.llm --local-dir .` y se verifica con `model-signing==1.1.1`, `certifi`, `pyopenssl` y `jsonschema`, más el script `ae_oms.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (paquetes de agente firmados con OMS en formato llm/1). Como referencia del modelo base, el propio paquete cita `ibm-granite/granite-docling-v2-500m` (Apache-2.0) como base, pero no se ofrecen alternativas ni métricas comparativas.

## Limitaciones y advertencias

- El formato llm/1 v0.3.1 está marcado como DRAFT y es una propuesta del autor; no es un estándar consolidado.
- El paquete no contiene pesos: sin descargar `ibm-granite/granite-docling-v2-500m` en la revisión `54ee27705cf09546fe711a6641a30fc65db52bf9` y verificar `model.sha256`, el agente no puede ejecutar la lectura.
- La licencia MIT del paquete no cubre el modelo base, que se distribuye bajo Apache-2.0; hay que cumplir ambas.
- La model card no declara idiomas soportados ni sesgos conocidos; el sufijo `-es` del nombre sugiere orientación al español pero no está confirmado.
- Riesgo de alucinación: la model card afirma explícitamente que el agente no resume, no traduce y no inventa, pero no se aportan métricas que lo respalden.
- Los permisos son de solo restricción: el host puede limitar más, pero nunca ampliar; si el host no aplica los grants, el paquete no los impone por sí mismo.
- Red deshabilitada por diseño (`network: none`): cualquier caso de uso que requiera acceso a red queda fuera del alcance del paquete.
- Límite de 12 rondas y coste 0 USD: puede resultar insuficiente para documentos muy extensos o flujos iterativos largos.
- La verificación exige dependencias específicas (`model-signing==1.1.1`, `certifi`, `pyopenssl`, `jsonschema`) y la clave pública `llm1-release-2026-12-p256.pub` con SPKI sha256 `95b744fa404f0c490ddfbaed7a1a59c588426b30cd87dc60f09a6eacb764d5a1`; sin ellas no se puede validar la firma.
- El paquete v0.3.1 sustituye al v0.3 (sha256 `ebdda2bdc663aee1dc326cd507bf484ba6e645fecf4be5b207a20fd0e9e6e981`); hay que asegurarse de usar la versión re-firmada.
- No se declara pipeline de Hugging Face ni idiomas; la integración con herramientas estándar (vLLM, TGI, Ollama) no está documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CommandPrompt/lector-es.llm
- Fichero del paquete: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/lector-es.llm
- Clave pública de release: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario llm/1: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/llm-context.jsonld
- Script de verificación: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/ae_oms.py
- Esquema del predicado OMS v1.0: https://huggingface.co/CommandPrompt/lector-es.llm/resolve/main/oms-v1.0-predicate.schema.json
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Revisión pineada del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/54ee27705cf09546fe711a6641a30fc65db52bf9
- Especificación llm/1 v0.3.1: https://huggingface.co/spaces/CommandPrompt/llm.store/blob/main/SPEC-llm1-v0.3.1.md
- Space llm.store: https://huggingface.co/spaces/CommandPrompt/llm.store
- Ontología æ: https://huggingface.co/spaces/CommandPrompt/ae-ontology
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency
