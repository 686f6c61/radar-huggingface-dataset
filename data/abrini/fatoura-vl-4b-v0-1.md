# ABrini/fatoura-vl-4b-v0.1

## Resumen

Fatoura-VL-4B v0.1 es un modelo de vision-lenguaje especializado en la extracción estructurada de datos de facturas tunecinas, publicado por el usuario ABrini en Hugging Face. Se trata de un fine-tune QLoRA del modelo base Qwen/Qwen3-VL-4B-Instruct, que combina un codificador visual, un proyector multimodal y un modelo de lenguaje de 4.022 millones de parámetros para transformar imágenes de facturas en un JSON estricto conforme al esquema Pydantic `InvoiceTN`. El modelo está entrenado exclusivamente con facturas sintéticas degradadas generadas a partir de 16 plantillas HTML/CSS renderizadas con Playwright Chromium, e incluye casos de facturación tunecina como el IVA en milimes, el FODEC al 1%, el Timbre Fiscal y la cascada hacia el IVA, además de una categoría de rechazo `OUT_OF_SCOPE`.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, ataca un problema concreto de digitalización documental en el contexto tunecino, con soporte para francés, árabe bilingüe con escritura RTL y manuscritos. La model card es explícita al calificarlo como "research preview" no listo para producción sin revisión humana, y advierte que existe una versión posterior v0.2 basada en Qwen3.5-4B con mejoras en importes de pymes, árabe RTL, fotos degradadas, manuscritos y operadores tunecinos. El repositorio v0.1 se conserva como archivo para reproducibilidad.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 7,6 GB con pesos en formato GGUF (Q8_0, Q4_K_M y proyector multimodal F16). El modelo acumula 921 descargas y ningún "like" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (codificador visual + proyector multimodal + LLM), fine-tune QLoRA sobre Qwen/Qwen3-VL-4B-Instruct |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens recomendados en llama.cpp (la model card indica usar `-c 8192` o superior) |
| Tipos de cuantización | GGUF Q8_0, GGUF Q4_K_M, proyector multimodal F16; entrenamiento en NF4 (QLoRA) |
| Idiomas soportados | Francés (fr), árabe (ar), con casos bilingües FR-AR RTL |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; el repo publica GGUF Q8_0, Q4_K_M y mmproj F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal con codificador visual, proyector multimodal y modelo de lenguaje. Sobre esta base se aplica un fine-tune QLoRA (cuantización NF4 durante el entrenamiento) que ajusta conjuntamente el codificador visual, el proyector y el LLM, según indica la model card. El objetivo es la extracción estructurada: dada una imagen de factura, el modelo debe emitir un JSON que cumpla el esquema Pydantic `InvoiceTN`.

Los datos de entrenamiento son 100% sintéticos: 16 plantillas HTML/CSS renderizadas con Playwright Chromium y sometidas a degradaciones visuales, con un split estricto a nivel de plantilla. No se usaron facturas reales ni privadas en el entrenamiento. El dominio cubierto incluye importes en dinares tunecinos (TND) en milimes exactos, facturación francesa, bilingüe FR-AR con RTL, manuscritos, la cascada FODEC 1% → IVA, el Timbre Fiscal y la categoría de rechazo `OUT_OF_SCOPE`. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las plantillas y degradaciones mencionadas, ni indica si hubo RLHF o DPO.

Como innovación técnica destacable, el modelo está diseñado para validación aritmética externa en milimes enteros (nunca en coma flotante) y recomienda temperatura 0.0 para extracción pura.

## Capacidades

- Extracción de datos estructurados de imágenes de facturas tunecinas a JSON conforme al esquema `InvoiceTN`.
- Procesamiento de facturas en francés, árabe y formato bilingüe FR-AR con escritura RTL.
- Manejo de casos de facturación tunecina: importes en milimes, FODEC 1%, Timbre Fiscal y cascada al IVA.
- Rechazo explícito de documentos fuera de alcance mediante la categoría `OUT_OF_SCOPE`.
- Procesamiento de imágenes de facturas degradadas y, según la model card, manuscritos (aunque con rendimiento limitado en evaluación real).
- Soporte de inferencia en llama.cpp con servidor compatible con endpoints.
- Capacidad conversacional e image-text-to-text heredada del modelo base Qwen3-VL-4B-Instruct.
- No se documenta soporte específico de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas de proveedores tunecinos: el modelo convierte imágenes de facturas en JSON estructurado con campos como `supplier_mf` y `total_ttc`, adecuado para pipelines de contabilidad que necesiten prellenar registros antes de la validación humana.
- Automatización de la extracción de importes con IVA y FODEC: al conocer la cascada FODEC 1% → IVA y el Timbre Fiscal, puede generar los desgloses fiscales que un sistema de gestión necesita, siempre con validación aritmética externa en milimes enteros.
- Procesamiento de facturas bilingües FR-AR en empresas tunecinas: el soporte de árabe RTL y francés permite abordar documentos mixtos, aunque la model card reporta 0/4 en el estrato bilingüe real, por lo que requiere revisión humana.
- Filtrado y clasificación documental: la categoría `OUT_OF_SCOPE` permite descartar documentos que no son facturas tunecinas antes de enviarlos a un extractor más costoso, con un F1 de 80% en el conjunto real y 100% en el stress-test.
- Despliegue en entornos con CPU o GPU limitada: la cuantización Q4_K_M (2.381,6 MB) permite ejecutar el modelo en hardware modesto mediante llama.cpp, con una pérdida de exactitud documental moderada frente a Q8_0.
- Prototipado e investigación en extracción documental: al ser un baseline sintético con licencia Apache 2.0, sirve para experimentar con esquemas Pydantic, validación aritmética y evaluación de extracción estructurada antes de pasar a la versión v0.2.
- Integración en flujos de pre-validación contable: el modelo puede generar un borrador de JSON que un humano o un motor de reglas verifique después, reduciendo el trabajo manual en facturas impresas francesas limpias, donde alcanza 6/20 de exactitud documental.

## Benchmarks y rendimiento

La model card reporta dos conjuntos de evaluación. El conjunto real (`N = 43`, `in_scope = 38`, `OOS = 5`) sirvió como diagnóstico entre v2 y v3 y no es un test ciego no visto. El stress-test de Google Flow (`N = 36`, `in_scope = 20`, `OOS = 16`) usa facturas fotorrealistas generadas por IA a 1024×576.

Conjunto real de facturas tunecinas (`N = 43`, `in_scope = 38`, `OOS = 5`):

| Runtime / modelo | JSON válido (k/43) | Doc Exact Match (k/38) | Aritmética OK ±5m | Crítico silencioso (TTC erróneo) | Detalle silencioso | F1 OOS | `supplier_mf` | `total_ttc` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| HF/Unsloth base (NF4, 1024 tok) | 30/43 (69,8%) | 1/38 (2,6%) | 7/38 (18,4%) | 0/38 (0,0%) | 2/38 (5,3%) | 0,0% | 26,3% | 44,7% |
| HF/Unsloth v3 (NF4, 1024 tok) | 38/43 (88,4%) | 8/38 (21,1%) | 12/38 (31,6%) | 1/38 (2,6%) | 1/38 (2,6%) | 80,0% | 60,5% | 68,4% |
| llama.cpp F16 (2048 tok) | 40/43 (93,0%) | 7/38 (18,4%) | 15/38 (39,5%) | 3/38 (7,9%) | 1/38 (2,6%) | 80,0% | 52,6% | 71,1% |
| llama.cpp Q8_0 (2048 tok) | 40/43 (93,0%) | 7/38 (18,4%) | 14/38 (36,8%) | 3/38 (7,9%) | 1/38 (2,6%) | 80,0% | 52,6% | 68,4% |
| llama.cpp Q4_K_M (2048 tok) | 39/43 (90,7%) | 6/38 (15,8%) | 12/38 (31,6%) | 2/38 (5,3%) | 1/38 (2,6%) | 66,7% | 47,4% | 65,8% |

Stress-test con facturas fotorrealistas de Google Flow (`N = 36`, `in_scope = 20`, `OOS = 16`):

| Runtime / modelo | JSON válido (k/36) | Doc Exact Match (k/20) | Aritmética OK ±5m | Crítico silencioso (TTC erróneo) | Detalle silencioso | F1 OOS | `supplier_mf` | `total_ttc` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| HF/Unsloth base | 23/36 (63,9%) | 0/20 (0,0%) | 3/20 (15,0%) | 0/20 (0,0%) | 0/20 (0,0%) | 22,2% | 25,0% | 60,0% |
| HF/Unsloth v3 | 36/36 (100,0%) | 7/20 (35,0%) | 11/20 (55,0%) | 0/20 (0,0%) | 0/20 (0,0%) | 100,0% | 60,0% | 100,0% |
| llama.cpp F16 | 36/36 (100,0%) | 7/20 (35,0%) | 12/20 (60,0%) | 0/20 (0,0%) | 4/20 (20,0%) | 100,0% | 70,0% | 95,0% |
| llama.cpp Q8_0 | 36/36 (100,0%) | 6/20 (30,0%) | 12/20 (60,0%) | 0/20 (0,0%) | 4/20 (20,0%) | 100,0% | 65,0% | 95,0% |
| llama.cpp Q4_K_M | 36/36 (100,0%) | 4/20 (20,0%) | 9/20 (45,0%) | 0/20 (0,0%) | 1/20 (5,0%) | 100,0% | 55,0% | 100,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB para Q8_0 y 2,4 GB para Q4_K_M, más el proyector multimodal F16 de 797,4 MB que debe cargarse junto al modelo.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar Q4_K_M; para Q8_0 se recomienda 8 GB o más. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, con Q4_K_M (2.381,6 MB) y Q8_0 (4.082,1 MB), siempre acompañado del mmproj F16.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`, `-c 8192` y `--jinja`; la model card no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ABrini/fatoura-vl-4b-v0.1 | 4.022 M | 8192 tok (recomendado) | Extracción de facturas tunecinas a JSON | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4.000 M aprox. | No disponible en la información | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| ABrini/fatoura-vl-4b-v0.2 | No disponible | No disponible | Extracción de facturas tunecinas, base Qwen3.5-4B | No disponible | Hugging Face |

La model card no proporciona comparativas con otros modelos de extracción documental; la comparación con el modelo base se limita a los resultados de la tabla de evaluación, donde el fine-tune supera al base en JSON válido y Doc Exact Match.

## Limitaciones y advertencias

- No listo para producción sin verificación humana: el Doc Exact Match real es de 7/38 (18,4%) en Q8_0, concentrado en facturas impresas francesas limpias (`fr_clean`: 6/20, 30%).
- Estratos reales sin resolver: bilingüe FR/AR (0/4), manuscritos (0/5), fotos muy degradadas (1/8) y facturas multipágina (0/1, infrarepresentadas).
- Anclaje al prompt en escaneos ilegibles: en 1-2 fotos reales muy degradadas el modelo recurre al ejemplo `"1191.000"` del system prompt e inventa un total con IVA del 19% autoconsistente (`1417.290`).
- Facturas densas (más de 30 líneas) pueden superar los 2048 tokens de salida.
- Riesgo de alucinación en importes: la model card reporta 3/38 casos críticos silenciosos (TTC erróneo) en Q8_0 sobre el conjunto real, por lo que se recomienda validación aritmética externa en milimes enteros, nunca en coma flotante.
- Entrenamiento exclusivamente sintético: no se usaron facturas reales, lo que limita la generalización a documentos reales y explica el bajo Doc Exact Match.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la propia model card desaconseja producción sin revisión humana.
- Existe una versión posterior v0.2 con base Qwen3.5-4B y mejoras declaradas; el repositorio v0.1 se conserva como archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ABrini/fatoura-vl-4b-v0.1
- Versión posterior v0.2: https://huggingface.co/ABrini/fatoura-vl-4b-v0.2
- Modelo base Qwen/Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos corresponden a una persona homónima sin relación con el proyecto.
