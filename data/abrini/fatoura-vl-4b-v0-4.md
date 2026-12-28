# ABrini/fatoura-vl-4b-v0.4

## Resumen

Fatoura-VL-4B v0.4 es un modelo visión-lenguaje de 4B parámetros desarrollado por ABrini, obtenido mediante ajuste fino QLoRA de Qwen/Qwen3.5-4B para la extracción offline de facturas tunecinas en dinares tunecinos (TND) con precisión de milésimas a un esquema JSON estricto denominado InvoiceTN. Resuelve la digitalización contable de documentos fiscales tunecinos —francófonos y bilingües francés/árabe con escritura RTL— en entornos sin conectividad, procesando facturas de 1 a 3 páginas, documentos manuscritos y fotografías degradadas.

La versión 0.4 introduce un modo rápido orientado a CPU (`extract_lines=False`) que extrae cabeceras, totales fiscales y desglose de IVA sin enumerar líneas de detalle, completando el proceso en aproximadamente 45–65 segundos por página en cuantización Q4_K_M con menos de 6 GB de RAM. Además incorpora una auterna en cascada (Pass-2 Self-Cascade) que cruza comprobaciones aritméticas deterministas en milésimas y la validación del Matricule Fiscal tunecino (módulo 23) con indicaciones OCR en texto plano.

El modelo se publica bajo licencia Apache 2.0, heredada de Qwen/Qwen3.5-4B, y está disponible en formato GGUF con el proyector visual separado como archivo obligatorio, lo que facilita su despliegue local mediante llama.cpp en máquinas sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + proyector multimodal + LLM), ajuste fino QLoRA mediante Unsloth |
| Parámetros totales | 4B (según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de ejemplo utiliza `-c 6144`) |
| Tipos de cuantización | GGUF Q4_K_M (2,6 GB) y Q8_0 (4,3 GB); proyector en F16 (641,3 MB); evaluación realizada en NF4 |
| Idiomas soportados | fr, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo y proyector visual separados); checkpoints en safetensors si se atiende al tamaño del repo (8,1 GB), no confirmado en la model card |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena con QLoRA mediante Unsloth sobre la totalidad de los componentes multimodales: codificador visual, proyector multimodal y modelo de lenguaje. La tarea objetivo es la extracción estructurada de campos de facturas tunecinas hacia un esquema JSON fijo (InvoiceTN) con totales expresados en milésimas exactas.

La innovación técnica más destacable es la cascada de autovalidación nativa (Pass-2 Self-Cascade), entrenada para revisar y reparar anomalías detectadas en la primera pasada mediante diagnósticos fiscales deterministas (aritmética en milésimas y verificación del Matricule Fiscal Mod-23) junto a indicaciones OCR en texto plano divididas en cabeza 60% / cola 40% para preservar los identificadores del pie de página. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Extracción de texto estructurado a JSON estricto desde imágenes de facturas tunecinas.
- Extracción de campos fiscales: `supplier_mf` (Matricule Fiscal), `invoice_number`, `invoice_date`, `total_ht_net`, `total_tva`, `total_ttc` y `tva_breakdown`.
- Alcance fiscal tunecino completo: FODEC 1% encadenado con IVA, Timbre Fiscal, impuestos sectoriales (`other_taxes`) y saldos anteriores (`previous_balance`).
- Manejo de facturas en francés, bilingües FR/AR con RTL, manuscritos y fotografías degradadas.
- Rechazo explícito de documentos fuera de alcance (`OUT_OF_SCOPE`).
- Modo rápido orientado a CPU (`extract_lines=False`) que omite el desglose línea por línea.
- Autovalidación fiscal en segunda pasada con diagnóstico determinista.
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`).

## Casos de uso

- Digitalización contable de facturas de pymes tunecinas: el modelo convierte documentos escaneados o fotografiados en JSON con totales en milésimas exactas, apto para su carga en bases de datos como DuckDB con tipo `DECIMAL(12,3)`.
- Asistentes locales sin conectividad: despliegue en llama.cpp en máquinas CPU-only con Q4_K_M (menos de 6 GB de RAM) para entornos que no pueden enviar documentos fiscales a servicios en la nube.
- Verificación automatizada con intervención humana: la combinación de comprobaciones aritméticas y Mod-23 permite marcar anomalías para revisión, reduciendo los errores silenciosos críticos en TTC a un rango de 0,0%–2,5% según los benchmarks publicados.
- Procesamiento de facturas bilingües franco-árabes: el modelo cubre documentos con RTL, manuscritos y fotografías degradadas del mercado tunecino.
- Rechazo de documentos no fiscales: la clasificación `OUT_OF_SCOPE` con F1 de 76,9% en el benchmark ciego permite filtrar entradas que no correspondan a facturas antes de procesar campos.
- Extracción rápida de cabeceras y totales: el modo `extract_lines=False` obtiene cabeceras, totales fiscales y desglose de IVA en aproximadamente 45–65 segundos por página en CPU, útil para triage previo en lotes grandes.
- Verificación de cumplimiento fiscal: el campo `supplier_mf` validado contra Mod-23 puede emplearse para detectar proveedores con identificadores inválidos o frágiles.

## Benchmarks y rendimiento

Evaluación ciega independiente (86 documentos: 80 facturas en alcance y 6 fuera de alcance), protocolo "fast + OCR Self-Cascade", NF4 con Unsloth, páginas a 1280 px:

| Versión | JSON válido | Exact match documento (71 páginas en vertical) | `supplier_mf` (71) | `invoice_number` | `invoice_date` | `total_ht_net` | `total_tva` | `total_ttc` (71) | `tva_breakdown` | Error silencioso crítico (TTC) | OOS F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.2 | 95,3% | 11,2% (11,3%) | 40,0% (38,0%) | 58,8% | 68,8% | 72,5% | 71,2% | 68,8% (74,6%) | 62,5% | 3,8% | 71,4% |
| v0.3 | 100,0% | 8,8% (9,9%) | 52,5% (53,5%) | 60,0% | 72,5% | 85,0% | 75,0% | 71,2% (77,5%) | 60,0% | 6,2% | 76,9% |
| v0.4 | 100,0% | 12,5% (14,1%) | 56,2% (57,7%) | 70,0% | 75,0% | 82,5% | 78,8% | 72,5% (78,9%) | 71,2% | 2,5% | 76,9% |

Evaluación local en CPU con Q4_K_M y corrección automática de orientación sobre los mismos 86 documentos: 100,0% JSON válido, 80,0% `total_ttc` (84,5% en páginas en vertical), 81,2% `invoice_number`, 61,3% `supplier_mf`, 85,7% OOS F1 y 1,2% de error silencioso crítico, con p=0,0010 en `supplier_mf` y p=0,0078 en `invoice_number` frente a v0.3 Q4_K_M (McNemar pareado exacto).

Suites complementarias:

| Suite y versión | JSON válido | Error silencioso crítico (TTC) | OOS F1 | `supplier_mf` | `invoice_number` | `invoice_date` | `total_ht_net` | `total_tva` | `total_ttc` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SME (n=43) — v0.3 | 100,0% | 10,5% | 66,7% | 55,3% | 86,8% | 84,2% | 76,3% | 97,4% | 81,6% |
| SME (n=43) — v0.4 | 100,0% | 0,0% | 88,9% | 60,5% | 94,7% | 84,2% | 76,3% | 94,7% | 84,2% |
| Utilities/Telecom (n=7) — v0.4 | 100,0% | 0,0% | 100,0% | 83,3% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% |

## Requisitos de hardware

- RAM para inferencia: menos de 6 GB con Q4_K_M en modo CPU-first; Q8_0 (4,3 GB) requiere más memoria y está orientado a GPU o máquinas con RAM alta.
- Archivo obligatorio adicional: el proyector visual `fatoura-vl-4b-v0.4-mmproj-f16.gguf` (641,3 MB) debe cargarse con `--mmproj`.
- GPU: apto para GPU de consumo con `-ngl 99` (CUDA o Vulkan); la model card no especifica modelos concretos como RTX 4090, A100 o H100.
- CPU: despliegue válido con `-ngl 0 -t 8`; latencia observada de aproximadamente 45–65 s por página en Q4_K_M con `extract_lines=False`.
- Despliegue: llama.cpp (`llama-server`) con `--jinja`, `--reasoning-budget 0`, `--chat-template-kwargs '{"enable_thinking": false}'` y `-c 6144`; resolución de entrada con `--max-side 1280`.
- Recomendaciones operativas: `temperature=0.0`, validación aritmética externa en milésimas enteras (nunca `float`) y comprobación Mod-23 de `supplier.matricule_fiscal`.
- No se proporcionan datos de throughput más allá del rango anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Fatoura-VL-4B v0.4 | 4B | No disponible | Exact match documento 12,5% (14,1% en vertical) en el benchmark de 86 documentos; error silencioso crítico 2,5% | Apache 2.0 | GGUF y proyector, llama.cpp |
| Fatoura-VL-4B v0.3 | 4B | No disponible | Exact match documento 8,8% (9,9%) en el mismo benchmark; error silencioso crítico 6,2% | Apache 2.0 | GGUF |
| Fatoura-VL-4B v0.2 | 4B | No disponible | JSON válido 95,3% en el mismo benchmark | Apache 2.0 | GGUF |
| Otros modelos de extracción de facturas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de alternativas de la misma categoría ajenas a este linaje de versiones.

## Limitaciones y advertencias

- Las fotografías de smartphone gravemente degradadas, los escaneos rotados sin preprocesamiento de orientación, los Matricules Fiscales del pie de página pequeños o borrosos y los manuscritos densos aún requieren verificación humana.
- El rendimiento de la extracción de campos concretos es bajo en varios indicadores: `supplier_mf` alcanza 56,2% globalmente y 61,3% en Q4_K_M local; `invoice_number` alcanza 70,0% y `invoice_date` 75,0% en el benchmark ciego.
- El modelo está diseñado para operar con validación externa determinista (aritmética de milésimas con tolerancia ±5 y Mod-23) y no como extractor autónomo sin supervisión.
- El alcance está limitado a facturas tunecinas en TND y a los idiomas fr y ar; se desconoce el comportamiento fuera de ese dominio más allá del rechazo `OUT_OF_SCOPE`.
- No se documentan sesgos conocidos ni datos de entrenamiento; el uso en producción debe evaluarse con muestras locales del propio dominio.
- Uso comercial permitido por la licencia Apache 2.0, heredada de Qwen/Qwen3.5-4B, sin restricciones específicas adicionales recogidas en la model card.
- El modelo no dispone de descargas ni likes en el momento de la consulta (0/0), por lo que la validación en producción debe realizarse de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ABrini/fatoura-vl-4b-v0.4
- Repositorio de código y CLI (Python + DuckDB): https://github.com/TerminalTN/fatoura-vl-4b
- Versión anterior v0.2: https://huggingface.co/ABrini/fatoura-vl-4b-v0.2
- Versión anterior v0.1: https://huggingface.co/ABrini/fatoura-vl-4b-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
