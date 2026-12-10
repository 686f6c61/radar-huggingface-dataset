# ABrini/fatoura-vl-4b-v0.2

## Resumen

Fatoura-VL-4B v0.2 es un modelo de visión-lenguaje (VLM) compacto de 4.326.350.848 parámetros, desarrollado por el usuario ABrini y afinado mediante QLoRA sobre `unsloth/Qwen3.5-4B`. Su propósito es especializado: extraer de forma estructurada los campos impresos o manuscritos de facturas tunecinas (A4/A5 en TND, de 1 a 3 páginas, en francés, bilingües FR/AR con escritura RTL, fotos degradadas, cuadernos manuscritos y facturas de operadores de telecomunicaciones y suministros) y devolverlos en un esquema JSON estricto denominado `InvoiceTN`.

La relevancia del modelo radica en su enfoque de dominio muy acotado: trabaja en milisegundos exactos (milésimas, tres decimales entre comillas, sin redondeo `float`), reordena el esquema (`totals` → `tva_breakdown` → `lines`) para evitar truncamientos en facturas densas y añade campos fiscales tunecinos como `other_taxes` y `previous_balance`. El entrenamiento se realizó al 100 % sobre datos sintéticos (`synthetic_v0_2`, 3.749 páginas), sin ninguna factura real en el conjunto de entrenamiento, y se distribuye en formato GGUF para su uso con `llama.cpp`/`llama-server`.

El modelo se publica bajo licencia Apache 2.0, soporta francés y árabe, y está pensado para despliegues locales o en servidor con cuantizaciones Q8_0 y Q4_K_M. La versión 0.2 sustituye el modelo base Qwen3-VL-4B-Instruct de la v0.1 por Qwen3.5-4B, que según la model card supera al anterior de forma estadísticamente significativa en pruebas zero-shot sobre 43 facturas tunecinas reales y es 2,4 veces más rápido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (vision-language model) basado en transformer; fine-tuning QLoRA sobre Qwen3.5-4B (capas de visión + proyector + LLM) |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (4,30 GB), Q4_K_M (2,62 GB), proyector visión F16 (641,3 MB, obligatorio) |
| Idiomas soportados | fr, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B` y se afina en QLoRA sobre las capas de visión, el proyector y el LLM. La resolución visual de trabajo es de 1280 px, con alineación estricta del formato `[image, text]` entre el entrenamiento en Unsloth y la inferencia en `llama.cpp`. El checkpoint publicado corresponde a `checkpoint-300`, tras 1,28 épocas de QLoRA sobre una GPU L4. El conjunto de entrenamiento es 100 % sintético (`synthetic_v0_2`, 3.749 páginas de facturas tunecinas degradadas), sin facturas reales.

La innovación técnica principal no está en la arquitectura sino en el diseño del esquema de salida y en el tratamiento aritmético: los importes se emiten en milésimas exactas (tres decimales entre comillas) para evitar errores de redondeo en coma flotante, y el orden de los campos JSON se ajusta para que los totales no se trunquen en facturas con muchas líneas. La v0.2 añade los campos fiscales `other_taxes` (impuestos de telecomunicaciones, CL/RTT/FTE) y `previous_balance` (arrastres positivos o anticipos/reportes negativos sin confundirlos con un abono). No se dispone de información sobre el uso de RLHF o DPO.

## Capacidades

- Extracción de campos de facturas tunecinas a JSON estricto según el esquema `InvoiceTN`.
- Procesamiento de documentos de 1 a 3 páginas en A4/A5, con importes en TND.
- Reconocimiento de texto impreso y manuscrito (facturas PME, cuadernos manuscritos, facturas de ERP).
- Manejo de documentos bilingües francés/árabe con escritura RTL.
- Tolerancia a fotos degradadas y a documentos de operadores de telecomunicaciones y suministros.
- Salida estructurada con aritmética exacta en milésimas y desglose de IVA (`tva_breakdown`).
- Detección de documentos fuera de alcance (OOS, out-of-scope) con F1 reportado del 100 % en los conjuntos de prueba.
- Soporte de modo `no_think` en las evaluaciones publicadas.
- No se documentan en la información disponible capacidades de tool calling, agentes o audio.

## Casos de uso

- Digitalización de facturas de pymes tunecinas: el modelo extrae totales, desglose de IVA y líneas de detalle de facturas A4/A5 en TND y devuelve JSON listo para contabilidad, con aritmética en milésimas que evita descuadres por redondeo.
- Automatización de la contabilidad fiscal: los campos `other_taxes` y `previous_balance` permiten capturar impuestos de telecomunicaciones y arrastres o anticipos, adecuados para conciliación fiscal en Túnez.
- Procesamiento de facturas de operadores de telecomunicaciones y suministros: la model card reporta 100 % de exactitud en los 8 campos críticos (TTC, HT, TVA, Timbre, Avances, Date, N°, tva_breakdown) sobre 6 documentos reales de operadores.
- Digitalización de cuadernos manuscritos: el modelo está entrenado para facturas manuscritas y fotos degradadas, útil para comercios que registran ventas a mano.
- Ingesta documental en pipelines de datos: la integración con `llama-server`, DuckDB y CLI del repositorio `TerminalTN/fatoura-vl-4b` permite montar un flujo de extracción por lotes en local.
- Despliegue en CPU o iGPU: la cuantización Q4_K_M (2,62 GB) más el proyector F16 (641,3 MB) permite ejecutar la extracción en equipos sin GPU dedicada, con buen rendimiento en documentos de operadores y multipágina según la model card.
- Filtrado de documentos no factura: el modelo está evaluado con detección OOS, útil para descartar documentos que no son facturas antes de pasarlos a un sistema contable.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados con `llama-server`, 1280 px y modo `no_think`.

Suite 1 — 43 facturas reales de pymes tunecinas (n_in = 38, OOS = 5):

| Modelo | JSON válido | Doc Exact Match | Arith. OK ±5m | Sil. crítico (TTC) | total_ht_net | total_tva | total_ttc | tva_breakdown |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1 Q8_0 (Qwen3-VL-4B) | 93,0 % | 18,4 % | 36,8 % | 7,9 % | 47,4 % | 60,5 % | 68,4 % | 42,1 % |
| v0.1 Q4_K_M (Qwen3-VL-4B) | 90,7 % | 15,8 % | 31,6 % | 5,3 % | — | — | 65,8 % | — |
| v0.2 F16 | 97,7 % | 23,7 % | 52,6 % | 5,3 % | 73,7 % | 76,3 % | 76,3 % | 68,4 % |
| v0.2 Q8_0 (recomendado) | 97,7 % | 23,7 % | 52,6 % | 5,3 % | 73,7 % | 76,3 % | 76,3 % | 71,0 % |
| v0.2 Q4_K_M (ligero) | 97,7 % | 23,7 % | 52,6 % | 7,9 % | 76,3 % | 79,0 % | 73,7 % | 71,0 % |

Ganancia base → checkpoint-300 (McNemar apareado): `total_ttc` 44,7 % → 79,0 % (p = 0,0010); `total_ht_net` 39,5 % → 73,7 % (p = 0,0044).

Suite 2 — 7 documentos reales de operadores y suministros (n_in = 6, OOS = 1):

| Modelo | JSON válido | Doc Exact Match | OOS F1 | Sil. crítico | 8 campos críticos | supplier_mf | multipágina (3 docs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B zero-shot | 100 % | 0,0 % | 100 % | 0,0 % | 33–83 % | 66,7 % | 0,0 % (0/3) |
| v0.2 F16 = v0.2 Q8_0 | 100 % | 50,0 % (3/6) | 100 % | 0,0 % | 100,0 % (6/6) | 83,3 % | 66,7 % (2/3) |
| v0.2 Q4_K_M | 100 % | 66,7 % (4/6) | 100 % | 0,0 % | 100,0 % (6/6) | 100,0 % (6/6) | 100,0 % (3/3) |

Suite 3 — 36 documentos Google Flow (n_in = 20, OOS = 16): la model card solo incluye resultados comparativos parciales de v0.1 (Q8_0/Q4_K_M: JSON válido 100 %, Doc Exact Match 30,0 %/20,0 %, OOS F1 100 %); no se aportan cifras de v0.2 para esta suite en la información disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: alrededor de 4,30 GB para los pesos del LLM más 641,3 MB del proyector visión F16 (aproximadamente 5 GB en total, más overhead de contexto).
- VRAM estimada para Q4_K_M: alrededor de 2,62 GB más 641,3 MB del proyector (aproximadamente 3,3 GB en total).
- GPU recomendadas: la model card menciona entrenamiento en NVIDIA L4; no se detallan GPU de inferencia recomendadas más allá de que Q4_K_M está pensado para CPU e iGPU.
- Cabe en GPU de consumo: sí, tanto Q8_0 como Q4_K_M caben en tarjetas con 6-8 GB de VRAM o más; Q4_K_M es apto para CPU e iGPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` (formato GGUF nativo); el repositorio `TerminalTN/fatoura-vl-4b` incluye cliente `llama-server`, esquema, aritmética de milésimas, DuckDB y CLI.
- Latencia y throughput: no se publican cifras concretas; la model card indica que Qwen3.5-4B es 2,4 veces más rápido que Qwen3-VL-4B-Instruct en la comparación zero-shot, pero no se aportan valores absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fatoura-VL-4B v0.2 | 4.326.350.848 | no disponible | Extracción JSON de facturas tunecinas (FR/AR) | apache-2.0 | GGUF en Hugging Face |
| Fatoura-VL-4B v0.1 | 4B (base Qwen3-VL-4B-Instruct) | no disponible | Misma tarea, versión anterior | apache-2.0 | GGUF en Hugging Face (archivo) |
| Qwen3.5-4B (base, zero-shot) | 4B | no disponible | VLM generalista | no disponible en la información | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (extracción estructurada de facturas) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos sintéticos; aunque se evalúa sobre facturas reales, el rendimiento en dominios no cubiertos (otros países, otras divisas, otros formatos fiscales) no está garantizado.
- El Doc Exact Match en la suite de facturas reales de pymes es del 23,7 %, lo que indica que la reconstrucción completa del documento todavía falla en la mayoría de los casos; conviene usar la salida como extracción asistida, no como verdad absoluta.
- El silencio crítico (campos críticos omitidos) es del 5,3 % en Q8_0/F16 y del 7,9 % en Q4_K_M en la suite 1; en producción debe validarse la presencia de los campos obligatorios.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica en la model card; al ser un modelo de extracción estructurada, debe validarse la coherencia aritmética de los importes extraídos.
- Limitaciones de idioma: solo se declaran francés y árabe; no se garantiza el rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El modelo requiere descargar obligatoriamente el proyector visión `fatoura-vl-4b-v0.2-mmproj-f16.gguf` además del archivo de pesos; usar solo el GGUF del LLM no es suficiente.
- La información disponible no incluye la longitud de contexto soportada, lo que limita la planificación de documentos multipágina largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ABrini/fatoura-vl-4b-v0.2
- Versión anterior v0.1: https://huggingface.co/ABrini/fatoura-vl-4b-v0.1
- Repositorio del producto (esquema, cliente, DuckDB, CLI): https://github.com/TerminalTN/fatoura-vl-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B
