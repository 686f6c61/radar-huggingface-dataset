# CommandPrompt/guionista-es.llm

## Resumen

`guionista-es.llm` es un agente empaquetado en formato `llm/1` (versión 0.3.1 DRAFT) desarrollado por CommandPrompt para el proyecto llm.store. No es un modelo de pesos en el sentido habitual: el archivo `.llm` es un zip de 8.698 bytes que contiene una firma OpenSSF Model Signing (OMS) v1.0, un manifiesto JSON-LD con el pin del modelo base, grants restrictivos y una memoria de persona. El modelo base al que apunta es `LiquidAI/LFM3-1.7B-GGUF`, del que no se incluyen pesos y que debe descargarse aparte.

Su función concreta es actuar como guionista en español (es-419) para películas verticales 9:16 del sistema æ: lee `notes.md` y `sources.json`, y propone un `cues.md` con 12-15 líneas de voz en off, cada cifra con fuente y fecha, marcando las fuentes ausentes como `[FUENTE PENDIENTE]`. Es relevante como ejemplo de empaquetado de agentes con autoridad humana explícita (`HUMAN://ROOT`), permisos de solo restricción y verificación criptográfica reproducible, más que por sus capacidades de generación en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no contiene pesos; el modelo base es LFM3, familia lfm1.0) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo `LFM3-1.7B-Q4_K_M.gguf`, 1.099.627.808 bytes) |
| Idiomas soportados | es (español, variante es-419) |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo base); el paquete `.llm` es un zip con firma OMS, manifiesto JSON-LD y grants, sin pesos |

## Arquitectura y entrenamiento

El paquete `guionista-es.llm` no describe la arquitectura del modelo base más allá de identificarlo como `LiquidAI/LFM3-1.7B-GGUF` (familia `lfm1.0`), fijado a la revisión `cd0c74c575b5c416f3011b5b4c298077f26ca8c2`. No se indica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El runtime referenciado es `Lfm3ForCausalLM.js` alojado en un Space de WebGPU, lo que sugiere inferencia en navegador mediante WebGPU, aunque el paquete no lo declara como requisito.

La innovación técnica destacable no está en el modelo sino en el formato `llm/1`: un zip que es a la vez un directorio de modelo OMS firmado en modo clave con predicado OMS-strict, descrito en JSON-LD contra la ontología æ. Incluye `model.sig` (bundle Sigstore, in-toto v1), `llm.json` (pin del modelo, herramientas, política, `grants_summary`, `restrict_only`, autoridad), `model.sha256`, `grants.json`, `memory/` con `persona.json` y `source.llm0.json`, `receipts.jsonl` con recibos `LLM://PACK` y `LLM://RESIGN`, y una tarjeta estática `viewport/index.html` sin scripts. La versión 0.3.1 re-firma el paquete para que el predicado valide estrictamente contra el esquema oficial OMS v1.0, moviendo los campos duplicados a `llm.json`.

## Capacidades

- Generación de texto en español (es-419) orientada a guiones de voz en off para vídeo vertical 9:16.
- Lectura de archivos `notes.md` y `sources.json` mediante las herramientas `read` y `ls`.
- Propuesta de escritura de `cues.md` mediante `write`, siempre como propuesta sujeta a sellado humano.
- Trazabilidad de cifras: cada dato debe llevar fuente y fecha; las fuentes ausentes se marcan como `[FUENTE PENDIENTE]`.
- Flujo agente con límite de 6 rondas, coste 0 dólares y sin acceso a red.
- Parada explícita en estado `WAITING_FOR_HUMAN` para que `HUMAN://ROOT` selle la propuesta.
- Verificación criptográfica del paquete mediante `model-signing` y el script `ae_oms.py`.
- No se documentan capacidades de tool calling genérico, razonamiento multi-paso abierto, visión, audio ni modo de pensamiento.

## Casos de uso

- Producción de guiones para vídeo vertical 9:16: el agente lee las notas del proyecto y el fichero de fuentes, y devuelve un `cues.md` con 12-15 líneas de voz en off listas para revisión humana, con cada cifra fechada y trazada.
- Redacción con verificación de fuentes en entornos editoriales: al marcar `[FUENTE PENDIENTE]` cuando falta respaldo, permite a un editor detectar afirmaciones sin fuente antes de publicar.
- Flujos con aprobación humana obligatoria: cualquier escritura queda como propuesta y el agente se detiene en `WAITING_FOR_HUMAN`, lo que encaja en pipelines donde ninguna modificación se aplica sin sello de `HUMAN://ROOT`.
- Auditoría de procedencia de agentes: el paquete firmado con OMS y el pin `model.sha256` permiten verificar qué modelo base y qué revisión exacta se usaron, útil en cumplimiento y reproducibilidad.
- Despliegue en navegador: el runtime WebGPU referenciado (`Lfm3ForCausalLM.js`) permite ejecutar el modelo base en cliente sin servidor, adecuado para demos o herramientas internas de bajo coste.
- Integración en un sistema de agentes con permisos acotados: los grants restrict-only (`read:notes.md`, `read:sources.json`, `propose-write:cues.md`, red ninguna) sirven como plantilla para agentes que solo deben tocar ficheros concretos.
- Formación y experimentación con formatos de empaquetado de agentes: el paquete y su esquema `llm/1` son un caso práctico para estudiar firmas OMS aplicadas a agentes y no solo a pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el paquete. Como referencia del modelo base, un GGUF Q4_K_M de 1,7B ocupa 1.099.627.808 bytes (aproximadamente 1,1 GB), por lo que cabe holgadamente en GPUs de consumo, aunque el paquete no publica cifras de VRAM ni de latencia.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, por el tamaño del archivo cuantizado Q4_K_M del modelo base; no se especifican modelos concretos.
- Opciones de despliegue: runtime WebGPU `Lfm3ForCausalLM.js` referenciado en la model card; para el GGUF base, no se documentan opciones como llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el paquete se apoya en `LiquidAI/LFM3-1.7B-GGUF` (1,7B parámetros, licencia no indicada en la información disponible) y no incluye pesos propios, por lo que la comparación de rendimiento dependería del modelo base, del que tampoco hay benchmarks en la información disponible.

## Limitaciones y advertencias

- El paquete no contiene pesos: sin descargar `LFM3-1.7B-Q4_K_M.gguf` de la revisión fijada y verificar `model.sha256`, el agente no puede ejecutarse.
- El formato `llm/1` v0.3.1 es un DRAFT propuesto por el autor, no un estándar consolidado; su estabilidad futura no está garantizada.
- La clave pública de release es una clave de Hark para llm.store, no el sello de Martin; según la propia model card, no lleva autoridad de principal humano y el vínculo con el sello está pendiente.
- El alcance es muy estrecho: guionista en español es-419 para vídeo vertical 9:16, con entradas y salidas fijas; no es un modelo generalista.
- Sin acceso a red: no puede consultar fuentes externas, de modo que las cifras sin respaldo en `sources.json` quedan como `[FUENTE PENDIENTE]`.
- Límite de 6 rondas y coste 0 dólares: tareas más largas o complejas quedan fuera del flujo previsto.
- Riesgo de alucinación en cifras: el propio diseño exige marcar fuentes ausentes, lo que sugiere que el modelo base puede inventar datos si no se le restringe.
- Licencia MIT declarada para el paquete; la licencia del modelo base no se detalla en la información disponible, por lo que conviene verificarla antes de uso comercial.
- El paquete no incluye claves, sellos, tokens, sesiones ni secretos, y declara explícitamente que nunca deben estar dentro.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CommandPrompt/guionista-es.llm
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revisión fijada del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Especificación `llm/1`: https://huggingface.co/spaces/CommandPrompt/llm.store/blob/main/SPEC-llm1-v0.3.1.md
- Space llm.store: https://huggingface.co/spaces/CommandPrompt/llm.store
- Ontología æ: https://huggingface.co/spaces/CommandPrompt/ae-ontology
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
