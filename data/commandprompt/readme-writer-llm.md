# CommandPrompt/readme-writer.llm

## Resumen

`readme-writer.llm` es un artefacto publicado por CommandPrompt bajo el identificador `CommandPrompt/readme-writer.llm` que empaqueta un agente conversacional orientado a una tarea muy concreta: redactar un `README.md` claro para los ficheros presentes en un directorio `/workspace`, describiendo qué es cada cosa, cómo se usa y qué contiene. No es un modelo de pesos nuevo, sino un contenedor firmado en formato `llm/1` (versión 0.3.1, borrador del autor) que fija como modelo base `LiquidAI/LFM3-1.7B-GGUF`, en su revisión `cd0c74c575b5c416f3011b5b4c298077f26ca8c2`, y cuyo único fichero de pesos referenciado es `LFM3-1.7B-Q4_K_M.gguf` (1.099.627.808 bytes).

El interés del artefacto no reside en la arquitectura del modelo subyacente, sino en el mecanismo de empaquetado y verificación: el `.llm` es un zip que constituye un directorio de modelo OpenSSF Model Signing (OMS) firmado con OMS v1.0 en modo clave, con un predicado estricto contra el esquema oficial, y descrito en JSON-LD frente a la ontología `æ`. El propio zip ocupa 7.710 bytes e incluye firma, manifiesto de reglas, vocabulario, concesiones y recibos, pero nunca los pesos.

Es relevante ahora porque propone un patrón de distribución de agentes donde el contexto viaja con el artefacto y la autoridad permanece en el humano (`HUMAN://ROOT`), con permisos restrictivos y escrituras planteadas siempre como propuestas que requieren sellado humano. La especificación es un borrador del autor y no un estándar consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto no describe la arquitectura del modelo base; el pin apunta a `LiquidAI/LFM3-1.7B-GGUF`, etiquetado como `other (lfm1.0)`) |
| Parametros totales | no disponible (el nombre del modelo base sugiere 1,7 B, dato no confirmado en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero fijado `LFM3-1.7B-Q4_K_M.gguf`) |
| Idiomas soportados | en |
| Licencia | MIT (Copyright (c) 2026 CLI.LLC) |
| Formato de pesos | GGUF, referenciado mediante pin sha256 y no incluido en el artefacto; el contenedor es un zip `.llm` con firma OMS |

Otros datos del artefacto: formato `llm/1 v0.3.1 (DRAFT)`, identidad `llm:a0ddfac54b0e47e8`, biblioteca `ae-llm`, tamaño del zip 7.710 bytes, sha256 `02e0634ba51bb9c78e4085ccd63b18c9ee9a4570e5bf6898840a143095a1af70`.

## Arquitectura y entrenamiento

El artefacto no documenta arquitectura ni proceso de entrenamiento del modelo subyacente. Lo que describe es la estructura del contenedor: un zip con `model.sig` (bundle de Sigstore, in-toto v1, predicado v1.0 en modo OMS estricto, sin campos extra), `llm.json` (agente JSON-LD con `@context` apuntando a `llm-context.jsonld`, que incluye pin de modelo, herramientas, política, `grants_summary`, `restrict_only` y autoridad), `llm-context.jsonld` (copia offline del vocabulario `llm/1`, firmada), `model.sha256` (pin del modelo base, sin pesos), `grants.json` (concesiones solo restrictivas), `memory/` (`persona.json` y `source.llm0.json`, el bundle original `llm/0`), `receipts.jsonl` (recibo génesis `LLM://PACK` y `LLM://RESIGN` de la v0.3.1) y `viewport/index.html` (tarjeta estática sin scripts).

La versión 0.3.1, fechada el 2026-12-04, re-firma el artefacto para que el predicado OMS valide estrictamente contra el esquema oficial OMS v1.0; los campos `llm/1` que la v0.3 duplicaba en `predicate.ae` pasan a vivir solo en `llm.json`, cubierto por la firma fichero a fichero. Mantiene la misma clave de publicación, el mismo pin de modelo, las mismas concesiones y memoria, y añade el recibo `LLM://RESIGN`. Sustituye al fichero v0.3 (sha256 `9869d0fb40f9a6a43d6dfe8cbe67cf5cc05937710c7901b9cff10f3eeaffd5cd`).

El runtime referenciado es un módulo JavaScript `Lfm3ForCausalLM.js` alojado en un Space estático de WebGPU (sha256 `c6bb4050173e157b172161306c73515472551512a76025cf123d29d45e515c55`), lo que sugiere ejecución en navegador mediante WebGPU, aunque la información proporcionada no detalla el flujo de carga.

## Capacidades

- Redacción de documentación técnica: genera un `README.md` a partir de la inspección de los ficheros de `/workspace`.
- Inspección de ficheros mediante herramientas: `read` (leer ficheros), `ls` (listar ficheros) y `write` (escribir ficheros como propuestas).
- Flujo de agente con límite de rondas: máximo 6 rondas, coste declarado de 0 dólares y red deshabilitada (`network none`).
- Escritura supervisada: toda escritura o edición queda como propuesta y el agente se detiene en `WAITING_FOR_HUMAN`, donde el humano (`HUMAN://ROOT`) sella el cambio.
- Concesiones restrictivas: `read:workspace/` y `propose-write:workspace/README.md`; las concesiones solo estrechan lo que el host permite, nunca lo amplían.
- Idioma: inglés (`en`).
- Verificación criptográfica del artefacto mediante OMS y mediante el script `ae_oms.py`.
- No se documentan capacidades de razonamiento multi-paso general, matemáticas, visión, audio, tool calling genérico ni modo de pensamiento; el uso de herramientas está acotado a las tres anteriores.

## Casos de uso

- Documentación automática de repositorios pequeños: el agente recorre `/workspace` con `ls` y `read` y propone un `README.md` con descripción, uso y contenido, deteniéndose antes de escribir para que el humano revise y selle.
- Integración en pipelines de documentación con revisión obligatoria: al limitar la escritura a `propose-write:workspace/README.md`, encaja en flujos donde la generación automática no debe tener permiso de escritura efectivo y la aprobación humana es un paso explícito.
- Auditoría de procedencia de artefactos de IA: el zip firmado con OMS y el pin sha256 del GGUF permiten verificar qué fichero exacto se publicó y contra qué revisión del modelo base, útil en entornos con requisitos de trazabilidad.
- Despliegue en navegador sin servidor: el runtime WebGPU referenciado permite ejecutar el agente en cliente, con lo que no hay que exponer el directorio de trabajo a un servicio remoto.
- Entornos con red restringida o aislada: al declarar `network none` y coste 0, el artefacto es adecuado para máquinas sin salida a internet, siempre que los pesos se obtengan previamente del repositorio base en la revisión fijada.
- Prototipado de agentes con autoridad humana explícita: el campo `authority: HUMAN://ROOT` y el estado `WAITING_FOR_HUMAN` sirven como plantilla para diseñar agentes cuyo radio de acción esté acotado por concesiones restrictivas.
- Verificación de cadena de custodia en publicación de modelos: el par de comandos de verificación (OMS estándar más `ae_oms.py check`) permite comprobar firma, hashes de todos los ficheros y reglas de `llm.json` antes de consumir el artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de generación, latencia ni throughput para el agente ni para el modelo base.

## Requisitos de hardware

- El artefacto `.llm` no contiene pesos: ocupa 7.710 bytes y su coste de almacenamiento es despreciable.
- Los pesos deben obtenerse aparte del repositorio `LiquidAI/LFM3-1.7B-GGUF` en la revisión `cd0c74c575b5c416f3011b5b4c298077f26ca8c2`; el fichero fijado `LFM3-1.7B-Q4_K_M.gguf` mide 1.099.627.808 bytes (aproximadamente 1,1 GB) y debe validarse con `sha256sum -c model.sha256`.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con un GGUF Q4_K_M de ese tamaño, la cifra concreta depende de la ventana de contexto y del backend, datos no especificados.
- GPU recomendadas: no disponible. El runtime referenciado es un módulo WebGPU (`Lfm3ForCausalLM.js`), lo que implica ejecución en navegador con soporte WebGPU, pero no se detallan GPU concretas ni requisitos mínimos.
- Opciones de despliegue: ejecución en navegador mediante el runtime WebGPU referenciado; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A modo de referencia estructural:

| Aspecto | readme-writer.llm | LFM3-1.7B-GGUF (modelo base) | Otros agentes empaquetados en llm/1 |
|---|---|---|---|
| Naturaleza | Contenedor de agente firmado, sin pesos | Repositorio de pesos GGUF | No disponible |
| Parametros | No disponible | No disponible en la información proporcionada | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | MIT | No disponible en la información proporcionada | No disponible |
| Formato | Zip `.llm` con firma OMS y pin sha256 | GGUF | No disponible |

## Limitaciones y advertencias

- La especificación `llm/1 v0.3.1` es un borrador del autor, no un estándar ratificado; su estabilidad futura no está garantizada.
- La clave de publicación es una clave de release de `llm.store` y no el sello de Martin: certifica que el fichero lo publicó `llm.store`, pero no lleva autoridad de principal humano. La vinculación de releases con la clave `æ` figura como trabajo abierto en la sección 7 de la especificación.
- El agente solo escribe en `workspace/README.md` y siempre como propuesta; cualquier expectativa de edición autónoma de otros ficheros queda fuera de las concesiones declaradas.
- Límite de 6 rondas y red deshabilitada: tareas que requieran consultar documentación externa o iteraciones largas no son viables con esta configuración.
- Idioma declarado únicamente inglés (`en`); no hay evidencia de soporte multilingüe.
- Riesgo de alucinación en la descripción de ficheros: el agente puede inferir propósito o uso de un fichero a partir de su nombre o contenido parcial; la revisión humana previa al sellado es el control previsto.
- Dependencia de la disponibilidad del repositorio base y de la revisión fijada para obtener los pesos; si esa revisión desaparece, el pin no se puede resolver.
- La licencia MIT del artefacto no aclara por sí sola los términos de uso del modelo base, que no se detallan en la información proporcionada.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación por terceros.
- El runtime WebGPU referenciado se aloja en un Space estático de Hugging Face; su disponibilidad y su hash deben comprobarse antes de confiar en él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CommandPrompt/readme-writer.llm
- Descarga del artefacto: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/readme-writer.llm
- Clave pública de release: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario `llm/1`: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/llm-context.jsonld
- Script de verificación: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/ae_oms.py
- Esquema del predicado OMS v1.0: https://huggingface.co/CommandPrompt/readme-writer.llm/resolve/main/oms-v1.0-predicate.schema.json
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revisión fijada del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Especificación `llm/1`: https://huggingface.co/spaces/CommandPrompt/llm.store/blob/main/SPEC-llm1-v0.3.1.md
- Space de `llm.store`: https://huggingface.co/spaces/CommandPrompt/llm.store
- Ontología `æ`: https://huggingface.co/spaces/CommandPrompt/ae-ontology
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
