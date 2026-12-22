# MstJeon410/microtensor_doc_parse-4b-general-v1

## Resumen

El modelo `MstJeon410/microtensor_doc_parse-4b-general-v1` es una submisión especializada del ecosistema Microtensor, publicada por el usuario MstJeon410 en Hugging Face. Se trata de un fine-tune cuantizado en 4 bits mediante GPTQ sobre la base `Qwen/Qwen3.5-4B`, orientado a tareas de análisis y extracción de documentos (doc parsing), según se desprende del identificador del modelo. El autor lo declara explícitamente como un "specialist model only" (componente `slm`), evaluado sobre el perfil de hardware P1 dentro del framework Microtensor.

El modelo está fijado en un `manifest.json` bajo el identificador `MstJeon410/mt_slm_doc_parse-4b-general-v1` y se distribuye junto con un template de minero Microtensor sin modificar (commit 014dd81), que incluye `main.py`, `config.json`, `requirements.txt`, los directorios `harness/` y `escalation/`, y el archivo `LICENSE`. La relevancia de esta ficha es limitada: se trata de una submisión con 6 descargas y 0 likes, sin documentación técnica detallada en la model card más allá de su origen y su licencia.

La información disponible no permite confirmar parámetros exactos, longitud de contexto, idiomas soportados ni resultados de benchmarks, por lo que varios campos de esta ficha se marcan como "no disponible" de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `Qwen/Qwen3.5-4B`; detalles internos no disponibles) |
| Parametros totales | 4B (según el identificador del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit GPTQ (según la model card) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (etiqueta `other`) |
| Formato de pesos | no disponible (la model card menciona GPTQ, pero no explicita el formato de archivo) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `Qwen/Qwen3.5-4B`, cuantizado a 4 bits mediante GPTQ. La model card no describe la arquitectura interna del modelo base ni los detalles del proceso de fine-tuning: no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT.

El contexto de publicación indica que el modelo forma parte de una submisión al framework Microtensor, un sistema de mineros y evaluación por perfiles de hardware (en este caso, el perfil P1). El paquete incluye un template de minero sin modificar (commit 014dd81) con scripts y directorios de evaluación (`harness/`, `escalation/`). No se documenta ninguna innovación técnica destacable más allá de la cuantización GPTQ de 4 bits.

## Capacidades

- Análisis y extracción de documentos (doc parsing), según el identificador del modelo y el propósito declarado de la submisión.
- Generación de texto derivada del modelo base `Qwen/Qwen3.5-4B` (capacidades concretas del fine-tune no documentadas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción estructurada de campos en documentos: el modelo puede emplearse para convertir documentos no estructurados (facturas, contratos, formularios) en representaciones estructuradas, dado su propósito declarado de doc parsing.
- Procesamiento por lotes de documentos en pipelines de ingesta: al ser un modelo de 4B cuantizado en 4 bits GPTQ, puede desplegarse en hardware modesto para clasificar y extraer información de grandes volúmenes documentales.
- Integración en el framework Microtensor: el modelo está diseñado para ejecutarse dentro del harness de evaluación del perfil P1, por lo que su caso de uso natural es la participación en la red de mineros Microtensor.
- Preprocesamiento para sistemas RAG: puede actuar como componente de extracción previa antes de indexar contenido documental en bases vectoriales.
- Evaluación comparativa de fine-tunes especializados: sirve como referencia dentro de submisiones Microtensor para comparar estrategias de cuantización GPTQ sobre el mismo modelo base.
- Prototipado local de asistentes documentales: su tamaño (4B, 4-bit) permite ejecutarlo en GPUs de consumo para validar flujos de parsing antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en 4-bit GPTQ (estimación basada en el tamaño de 4B parámetros; no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; el perfil de evaluación declarado es P1 (definición no disponible).
- Compatibilidad con GPU de consumo: previsiblemente sí, en GPUs con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4090), aunque no está confirmado.
- Opciones de despliegue: no disponible; la model card menciona un `main.py` y un `requirements.txt` del template Microtensor, pero no detalla motores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `MstJeon410/microtensor_doc_parse-4b-general-v1` | 4B (4-bit GPTQ) | no disponible | microtensor-submission | Hugging Face (6 descargas) |
| `Qwen/Qwen3.5-4B` (modelo base) | 4B | no disponible en esta ficha | según el modelo base (no disponible) | Hugging Face |
| Otros fine-tunes de doc parsing de ~4B | no disponible | no disponible | variable | Hugging Face |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas. El modelo base `Qwen/Qwen3.5-4B` es la referencia directa más cercana, pero no se han publicado métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas.
- No se especifica la longitud de contexto soportada, lo que impide evaluar su idoneidad para documentos largos.
- La licencia `microtensor-submission` (etiqueta `other`) no detalla condiciones de uso comercial; debe revisarse el archivo `LICENSE` del repositorio antes de cualquier uso en producción.
- El modelo se declara explícitamente como "specialist model only" y componente `slm` de una submisión Microtensor; no está pensado como modelo generalista.
- El número de descargas (6) y likes (0) indica que no ha sido validado por la comunidad.
- La cuantización GPTQ de 4 bits puede degradar la precisión en tareas de extracción sensible a detalles finos; no hay datos publicados que cuantifiquen esta degradación.
- La información disponible no permite verificar el pipeline de la tarea (`pipeline: no disponible`), lo que dificulta su integración automatizada en herramientas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/MstJeon410/microtensor_doc_parse-4b-general-v1
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Microtensor (referenciado en la model card, sin URL explícita): no disponible
