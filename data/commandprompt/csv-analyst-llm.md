# CommandPrompt/csv-analyst.llm

## Resumen

`csv-analyst.llm` es un paquete de agente publicado por CommandPrompt bajo el formato experimental llm/1 (v0.3.1, en estado DRAFT), distribuido como un archivo zip firmado con OpenSSF Model Signing (OMS) v1.0. No contiene pesos: es un manifiesto JSON-LD que fija un modelo base concreto (`LiquidAI/LFM3-1.7B-GGUF`, revision `cd0c74c5...`), declara un conjunto de herramientas restringidas (lectura, listado, bash local sin red y escritura de propuestas) y define una política de autoridad en la que el humano (`HUMAN://ROOT`) sella cualquier escritura.

El objetivo declarado es analizar ficheros CSV mediante `awk` en bash: leer los datos, calcular lo solicitado y proponer un `report.txt` breve. Su relevancia no está en el rendimiento del modelo (1,7B parámetros, cuantizado Q4_K_M) sino en el formato de empaquetado: separa contexto, herramientas y permisos de los pesos, de modo que el paquete sea verificable criptográficamente y portable entre hosts sin arrastrar secretos ni claves.

El modelo base es un Liquid Foundation Model (arquitectura híbrida de LiquidAI), de 1,7B parámetros y ventana de contexto no especificada en la información disponible. El paquete pesa 7.768 bytes y no incluye los pesos, que deben descargarse aparte y verificarse con `model.sha256`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente llm/1 sobre modelo base Liquid Foundation Model (lfm1.0, híbrida) |
| Parametros totales | 1,7B (modelo base `LFM3-1.7B-GGUF`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero `LFM3-1.7B-Q4_K_M.gguf`, 1.099.627.808 bytes) |
| Idiomas soportados | en |
| Licencia | MIT (Copyright (c) 2026 CLI.LLC) |
| Formato de pesos | GGUF (no incluidos en el paquete; pin por sha256) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino un paquete de agente que fija el modelo base `LiquidAI/LFM3-1.7B-GGUF` en la revisión `cd0c74c575b5c416f3011b5b4c298077f26ca8c2` y un único fichero de pesos concreto (`LFM3-1.7B-Q4_K_M.gguf`, sha256 `3793e1e6...`). El modelo base pertenece a la familia Liquid Foundation Models de LiquidAI, de arquitectura híbrida (no transformer puro según la documentación del autor del modelo base, etiquetada como `other (lfm1.0)`). No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del paquete está en el formato llm/1: un zip que es a la vez un directorio de modelo OMS firmado con OMS v1.0 en modo clave y un predicado estricto conforme al esquema oficial. Dentro se incluyen `model.sig` (bundle Sigstore, in-toto v1), `llm.json` (JSON-LD con pin de modelo, herramientas, política, grants y autoridad), `llm-context.jsonld` (vocabulario llm/1 firmado), `model.sha256`, `grants.json`, `memory/` (persona y bundle llm/0 original), `receipts.jsonl` (recibos `LLM://PACK` y `LLM://RESIGN`) y `viewport/index.html` estático sin scripts. El paquete nunca incluye claves, sellos, tokens, sesiones, secretos ni pesos. La versión v0.3.1 (2026-12-04) re-firma el paquete para que el predicado OMS valide estrictamente contra el esquema oficial y mueve los campos llm/1 duplicados en `predicate.ae` a `llm.json`, cubierto por la firma fichero a fichero.

## Capacidades

- Análisis de ficheros CSV mediante `awk` ejecutado en bash local, sin acceso a red.
- Lectura y listado de ficheros del espacio de trabajo (`read`, `ls`).
- Ejecución de bash restringida (`bash`, red deshabilitada, máximo 8 rondas, coste $0).
- Propuesta de escritura de un informe breve en `workspace/report.txt` (`write` como propuesta, no como escritura directa).
- Flujo de agente con parada explícita en `WAITING_FOR_HUMAN`: toda escritura o edición requiere sello humano (`HUMAN://ROOT`).
- Permisos de solo restricción (restrict-only): los grants solo estrechan lo que permite el host, nunca lo amplían.
- Soporte de idioma inglés únicamente (`language: en`).
- No se declaran capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá del bucle de agente descrito.

## Casos de uso

- Auditoría de exportaciones CSV en local: el agente lee el fichero, ejecuta `awk` para calcular agregados (sumas, medias, conteos, agrupaciones) y propone un `report.txt` con los resultados; el analista revisa y sella la escritura.
- Validación de calidad de datos antes de ingesta: el agente inspecciona columnas, detecta filas mal formadas o valores atípicos con `awk` y deja un informe de incidencias sin tocar el fichero original.
- Generación de resúmenes reproducibles en pipelines de datos: al fijar el modelo base por revisión y sha256, el mismo paquete produce el mismo análisis en cualquier host, lo que facilita la trazabilidad en entornos regulados.
- Entornos con requisitos de confidencialidad: al no incluir pesos ni secretos y declarar red `none`, el paquete puede desplegarse en máquinas aisladas donde el CSV no debe salir del host.
- Verificación de cadena de custodia: un equipo de seguridad puede comprobar con `model_signing verify` y `ae_oms.py` que el paquete no ha sido alterado y que los grants declarados coinciden con `grants.json`.
- Formación y demostración de agentes con autoridad humana: sirve como ejemplo canónico de bucle agente con propuesta de escritura y sello humano, útil para enseñar diseño de permisos restrict-only.
- Análisis exploratorio rápido en portátil: el modelo base de 1,7B en Q4_K_M (aproximadamente 1,1 GB) cabe en equipos modestos y no requiere GPU dedicada para tareas de cálculo delegadas a `awk`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos Q4_K_M ocupa 1.099.627.808 bytes (aproximadamente 1,1 GB); con overhead de contexto y runtime, el consumo esperable está en el rango de 1,5 a 2,5 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: el autor referencia un runtime WebGPU (`Lfm3ForCausalLM.js` en un Space de Hugging Face); al ser un GGUF, es compatible con llama.cpp y Ollama, aunque el paquete no declara integración explícita con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.
- Verificación: requiere `pip install model-signing==1.1.1 certifi pyopenssl jsonschema` y ejecutar `model_signing verify` y `ae_oms.py check` sobre el zip desempaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `csv-analyst.llm` (CommandPrompt) | 1,7B (base LFM3) | no disponible | Paquete de agente llm/1 firmado con OMS sobre GGUF | MIT | Hugging Face, 0 descargas |
| `LiquidAI/LFM3-1.7B-GGUF` | 1,7B | no disponible | Modelo base GGUF sin capa de agente | no disponible en esta ficha | Hugging Face (modelo base) |
| Agentes basados en Llama 3.2 1B/3B | 1B-3B | 128K (según versión) | Modelo generalista con tool calling | Llama Community License | Amplia |

La comparativa se limita a estos tres por la información disponible; no se han encontrado paquetes llm/1 comparables en la búsqueda.

## Limitaciones y advertencias

- El formato llm/1 v0.3.1 está marcado como DRAFT y es una propuesta del autor; no es un estándar consolidado.
- La clave pública de release es una clave Hark de llm.store, no el sello de Martin: certifica que el fichero lo publicó llm.store, pero no otorga autoridad de principal humano. La vinculación con la clave æ / sello de Martin queda como trabajo abierto (spec §7).
- Solo soporta inglés (`language: en`); no hay declaración de soporte multilingüe.
- El paquete no incluye pesos: sin descargar `LFM3-1.7B-Q4_K_M.gguf` en la revisión fijada y verificar su sha256, el agente no es ejecutable.
- El acceso a red está deshabilitado y el bucle se limita a 8 rondas; tareas de análisis más complejas pueden requerir intervención humana.
- Toda escritura es una propuesta que exige sello humano; no es apto para flujos totalmente autónomos sin supervisión.
- Riesgo de alucinación del modelo base de 1,7B en interpretaciones de datos: los cálculos deben delegarse a `awk` y verificarse, no confiar en el texto generado.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Aunque la licencia del paquete es MIT, el modelo base `LiquidAI/LFM3-1.7B-GGUF` puede tener condiciones propias que deben revisarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CommandPrompt/csv-analyst.llm
- Fichero del paquete: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/csv-analyst.llm
- Clave pública de release: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario llm/1: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/llm-context.jsonld
- Script de verificación: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/ae_oms.py
- Esquema de predicado OMS: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/oms-v1.0-predicate.schema.json
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revisión fijada del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Especificación llm/1 v0.3.1: https://huggingface.co/spaces/CommandPrompt/llm.store/blob/main/SPEC-llm1-v0.3.1.md
- Space llm.store: https://huggingface.co/spaces/CommandPrompt/llm.store
- Ontología æ: https://huggingface.co/spaces/CommandPrompt/ae-ontology
- OpenSSF Model Signing: https://github.com/sigstore/model-transparency
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
