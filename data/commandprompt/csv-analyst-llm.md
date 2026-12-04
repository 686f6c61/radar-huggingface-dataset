# CommandPrompt/csv-analyst.llm

## Resumen

`csv-analyst.llm` es un paquete de agente publicado por CommandPrompt bajo el formato propietario llm/1 v0.3 (DRAFT) y distribuido a través de Hugging Face. No contiene pesos de modelo: es un archivo ZIP de 7.701 bytes que actúa como directorio de modelo firmado con OpenSSF Model Signing (OMS) v1.0 en modo clave, complementado con predicados æ y descrito en JSON-LD contra la ontología æ. Su función declarada es analizar ficheros CSV mediante `awk` en bash: lee los datos, calcula lo solicitado y propone un `report.txt` breve.

El paquete fija como modelo base `LiquidAI/LFM3-1.7B-GGUF`, en concreto el fichero `LFM3-1.7B-Q4_K_M.gguf` (1.099.627.808 bytes) en la revisión `cd0c74c575b5c416f3011b5b4c298077f26ca8c2`. Los pesos no se incluyen: el usuario debe descargarlos del repositorio original y verificarlos con `sha256sum -c model.sha256`. El runtime apuntado es un módulo WebGPU (`Lfm3ForCausalLM.js`) alojado en un Space estático de Hugging Face.

La relevancia del proyecto es más conceptual que de rendimiento: propone un formato de empaquetado de agentes con firma criptográfica, política de permisos restrictiva (`restrict_only`) y separación explícita entre contexto y autoridad (`HUMAN://ROOT`). Es un artefacto experimental con cero descargas y cero likes en el momento de la consulta, y su especificación está marcada como borrador por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de agente llm/1 v0.3 (DRAFT); modelo base LFM3 (arquitectura no detallada en la información disponible) |
| Parametros totales | 1,7B (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero fijado: `LFM3-1.7B-Q4_K_M.gguf`) |
| Idiomas soportados | en |
| Licencia | MIT para el paquete `.llm`; pesos bajo LFM Open License v1.0 (`license: other`, LiquidAI) |
| Formato de pesos | GGUF (pesos no incluidos; solo pin SHA-256) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un contenedor firmado. Internamente el ZIP contiene `model.sig` (bundle Sigstore, in-toto v1, predicate v1.0 más predicate.ae), `llm.json` (JSON-LD Agent con el pin del modelo, herramientas, política, `grants_summary`, `restrict_only` y autoridad), `llm-context.jsonld` (vocabulario llm/1 offline y firmado), `model.sha256` (pin del modelo base), `grants.json`, un directorio `memory/` con `persona.json` y `source.llm0.json`, `receipts.jsonl` con el recibo génesis `LLM://PACK` y `viewport/index.html` como tarjeta estática sin scripts. El paquete declara explícitamente que nunca contiene claves, sellos, tokens, sesiones, secretos ni pesos.

El modelo base es LFM3-1.7B de LiquidAI, en formato GGUF con cuantización Q4_K_M. La información disponible no detalla la arquitectura interna de LFM3 (transformer, híbrido u otra), los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO. La innovación técnica destacable del paquete es el uso de OMS para verificación de integridad: la comprobación falla ante cualquier fichero modificado, añadido o ausente, y el script `ae_oms.py` revalida además que `predicate.ae` coincida con `llm.json` y que `restrict_only` sea verdadero.

## Capacidades

- Análisis de ficheros CSV mediante comandos `awk` ejecutados en bash local.
- Lectura de ficheros del espacio de trabajo (`read:workspace/`).
- Listado de ficheros (`ls`).
- Ejecución de bash local con red deshabilitada (`network: none`).
- Propuesta de escritura de un informe en `workspace/report.txt` (toda escritura es una propuesta sujeta a sellado humano).
- Bucle de agente acotado a un máximo de 8 rondas y coste declarado de 0 dólares.
- Verificación criptográfica del paquete mediante OMS y comprobación æ.
- Idioma: únicamente inglés según el campo `language`.
- No se documentan capacidades de tool calling genérico, visión, audio, matemáticas avanzadas ni modo de razonamiento extendido más allá del flujo descrito.

## Casos de uso

- Auditoría rápida de exportaciones CSV: el agente lee el fichero, ejecuta `awk` para calcular agregados (sumas, medias, conteos por columna) y propone un `report.txt` con los resultados, sin salir del espacio de trabajo local.
- Validación de integridad en cadena de suministro: un equipo puede verificar con `model_signing verify key` y `ae_oms.py check` que el paquete no ha sido alterado antes de desplegarlo en un pipeline interno.
- Entornos con requisitos de confidencialidad: al declarar `network: none` y no incluir secretos ni pesos en el ZIP, encaja en flujos donde el análisis de datos no puede salir de la máquina.
- Prototipado de agentes con aprobación humana: el patrón `WAITING_FOR_HUMAN` con sellado por `HUMAN://ROOT` sirve como referencia para diseñar flujos donde ninguna escritura se aplica sin revisión.
- Docencia e investigación sobre formatos de paquetizado de agentes: el paquete y su especificación (borrador) permiten estudiar firma OMS, JSON-LD y políticas restrictivas en un caso real y pequeño.
- Experimentación con LFM3-1.7B en WebGPU: el runtime apuntado permite ejecutar el modelo base en navegador para pruebas ligeras de análisis tabular, aunque el paquete en sí no incluye los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q4_K_M pesa aproximadamente 1,1 GB, por lo que la inferencia requiere del orden de 1,5-2,5 GB de memoria considerando overhead de contexto (estimación a partir del tamaño del fichero; no confirmada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada. El runtime apuntado es WebGPU, lo que sugiere ejecución en navegador sobre GPU integrada o discreta compatible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; no confirmado explícitamente por el autor.
- Opciones de despliegue: runtime WebGPU `Lfm3ForCausalLM.js` alojado en el Space `webml-community-lfm3-1-7b-webgpu-pi`; al ser GGUF, es compatible con llama.cpp y derivados (Ollama, etc.) aunque no se documente explícitamente.
- Latencia y throughput: no disponible.
- Nota: el paquete `.llm` en sí no ejecuta el modelo; requiere descargar los pesos del repositorio base y verificar su SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| csv-analyst.llm (este) | 1,7B (base LFM3) | no disponible | Paquete llm/1 firmado + GGUF Q4_K_M | MIT (paquete) / LFM Open v1.0 (pesos) | Agente de análisis CSV con bash y `awk` |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | no disponible | GGUF | LFM Open License v1.0 | Modelo base sin agente ni firma |
| Agentes basados en Llama 3.2 1B/3B | 1B / 3B | 128K (según model card pública) | GGUF, safetensors | Llama Community License | Modelo generalista; el agente se construye aparte |
| Qwen2.5-Coder-1.5B | 1,5B | 32K (según model card pública) | GGUF, safetensors | Apache 2.0 | Generación de código; sin empaquetado firmado |

La comparación directa es limitada: `csv-analyst.llm` no es un modelo sino un contenedor de agente, por lo que su valor diferencial está en la firma OMS, la política restrictiva y el flujo de aprobación humana, no en métricas de calidad de modelo.

## Limitaciones y advertencias

- El paquete no incluye pesos: sin descargar `LiquidAI/LFM3-1.7B-GGUF` en la revisión fijada, el artefacto no es funcional por sí solo.
- La especificación llm/1 v0.3 está marcada como DRAFT por el propio autor; el formato puede cambiar sin compatibilidad.
- La clave de release es una "Hark release key" de llm.store y no el sello de Martin; según el autor, no confiere autoridad de principal humano y el vínculo con el sello æ es trabajo abierto (spec §7).
- Idioma limitado al inglés (`language: en`); no se documenta soporte multilingüe.
- Cero descargas y cero likes en el momento de la consulta: ausencia de validación por la comunidad.
- El modelo base LFM3-1.7B puede alucinar en tareas fuera de su distribución; el flujo de `awk` reduce el riesgo en cálculos, pero el agente podría proponer comandos incorrectos.
- La licencia MIT cubre solo el paquete, la especificación, el vocabulario y los scripts; los pesos quedan bajo LFM Open License v1.0, con posibles restricciones comerciales que deben revisarse en el repositorio original.
- El bucle de agente está limitado a 8 rondas y sin red, lo que restringe tareas que requieran datos externos.
- La verificación depende de `model-signing==1.1.1` y de la clave pública P-256 proporcionada; una rotación de clave invalidaría el flujo documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CommandPrompt/csv-analyst.llm
- Fichero del paquete: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/csv-analyst.llm
- Clave pública de release: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/llm1-release-2026-12-p256.pub
- Vocabulario llm/1: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/llm-context.jsonld
- Script de verificación æ: https://huggingface.co/CommandPrompt/csv-analyst.llm/resolve/main/ae_oms.py
- Licencia: https://huggingface.co/CommandPrompt/csv-analyst.llm/blob/main/LICENSE
- Space con la especificación: https://huggingface.co/spaces/CommandPrompt/llm.store
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revisión fijada del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Runtime WebGPU: https://webml-community-lfm3-1-7b-webgpu-pi.static.hf.space/runtime/Lfm3ForCausalLM.js
- OpenSSF Model Signing (OMS): https://github.com/sigstore/model-transparency
