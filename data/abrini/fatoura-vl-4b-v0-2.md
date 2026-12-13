# ABrini/fatoura-vl-4b-v0.2

## Resumen

Fatoura-VL-4B v0.2 es un modelo vision-lenguaje compacto de 4.326 millones de parámetros, desarrollado por ABrini, especializado en la extracción estructurada de datos de facturas tunecinas. Parte del modelo base Qwen3.5-4B y se ha afinado mediante QLoRA sobre un conjunto de datos 100 % sintético de facturas degradadas, con el objetivo de producir un JSON estricto conforme al esquema `InvoiceTN`. Resuelve un problema muy concreto: convertir documentos fiscales tunecinos heterogéneos (A4/A5 en dinares tunecinos, una a tres páginas, francés y bilingüe FR/AR con escritura de derecha a izquierda, fotos degradadas, facturas manuscritas y documentos de operadores de telecomunicaciones y servicios públicos) en campos estructurados con aritmética exacta en milésimas.

El modelo es relevante porque aborda la extracción documental en un dominio escasamente cubierto por los modelos generalistas: la fiscalidad tunecina, con campos específicos como `other_taxes` (impuestos de telecomunicaciones, CL/RTT/FTE) y `previous_balance` (arrastres positivos o anticipos/reportes negativos sin confundirlos con un abono). La versión 0.2 sustituye el modelo base de la 0.1 (Qwen3-VL-4B-Instruct) por Qwen3.5-4B, seleccionado tras un benchmark zero-shot sobre 43 facturas tunecinas reales, y mejora la resolución visual a 1280 px con un alineamiento estricto `[image, text]` entre el entrenamiento y la inferencia en llama.cpp.

La distribución incluye pesos GGUF en cuantizaciones Q8_0 y Q4_K_M, además del proyector visual obligatorio en F16, lo que permite su despliegue en CPU, iGPU y GPU de consumo. La licencia es Apache 2.0 y los idiomas declarados son francés y árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en transformer Qwen3.5-4B con codificador visual y proyector multimodal; ajuste QLoRA sobre capas de visión, proyector y LLM |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4,30 GB) y Q4_K_M (2,62 GB); proyector visual en F16 (641,3 MB) |
| Idiomas soportados | fr, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 8,1 GB |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5-4B, con un codificador visual y un proyector multimodal que se ajustaron junto con el LLM mediante QLoRA. El entrenamiento se realizó sobre el dataset sintético `synthetic_v0_2`, compuesto por 3.749 páginas de facturas tunecinas degradadas, con 1,28 épocas sobre una GPU L4 y selección del checkpoint-300. No se utilizaron facturas reales en el conjunto de entrenamiento: todo el material de entrenamiento es sintético, lo que constituye una decisión metodológica explícita del autor.

Entre las innovaciones técnicas destacan el reordenamiento del esquema `InvoiceTN` (`totals` → `tva_breakdown` → `lines`) para evitar la truncación de totales en facturas densas, la resolución visual fija de 1280 px y el alineamiento estricto del formato `[image, text]` entre el pipeline de Unsloth y la inferencia en llama.cpp. La aritmética se realiza en milésimas exactas con tres decimales entre comillas, sin redondeo en coma flotante. El modelo se evaluó en modo `no_think`, es decir, sin etiquetas think activas en la generación.

## Capacidades

- Extracción de campos impresos y manuscritos de facturas tunecinas en formato JSON estricto según el esquema `InvoiceTN`.
- Procesamiento de documentos de una a tres páginas en A4/A5, con importes en dinares tunecinos (TND).
- Soporte de facturas monolingües en francés y bilingües francés/árabe con escritura de derecha a izquierda.
- Manejo de fotografías degradadas, cuadernos manuscritos y facturas de pymes y ERP.
- Cobertura de facturas de operadores de telecomunicaciones y servicios públicos tunecinos.
- Campos fiscales específicos: `other_taxes` (impuestos de telecomunicaciones, CL/RTT/FTE) y `previous_balance` (arrastres y anticipos).
- Aritmética exacta en milésimas, sin redondeo en coma flotante.
- Salida estructurada validable como JSON.
- Integración con `llama-server` para inferencia multimodal.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas de pymes tunecinas: el modelo extrae los campos fiscales y los totales de facturas en papel o fotografiadas y los devuelve en JSON validable, lo que permite ingerirlas en un ERP o en una base de datos contable sin transcripción manual.
- Automatización de la contabilidad de operadores de telecomunicaciones y servicios públicos: la versión 0.2 cubre plantillas de operadores tunecinos con campos como `other_taxes` y `previous_balance`, adecuados para conciliar facturas recurrentes de servicios.
- Procesamiento de facturas bilingües FR/AR: el soporte de árabe con escritura de derecha a izquierda permite tratar documentos de proveedores que emiten en ambos idiomas sin un pipeline OCR separado por idioma.
- Extracción de facturas manuscritas: la versión 0.2 mejora el rendimiento en la estrata `handwritten` (de 0 % a 20,0 % en Document Exact Match sobre facturas reales de pymes), lo que la hace útil para cuadernos y albaranes manuscritos.
- Ingesta de documentos degradados: las fotografías de baja calidad son un caso de uso explícito del entrenamiento, adecuado para capturas móviles en campo o escaneos deficientes.
- Validación y auditoría fiscal: la aritmética exacta en milésimas y la salida JSON estricta permiten comprobar totales, desgloses de IVA y timbres fiscales de forma programática en flujos de auditoría.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M (2,62 GB) permite ejecutar la extracción en CPU o iGPU, útil para sucursales o dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Los benchmarks publicados comparan la versión 0.2 con la 0.1 sobre facturas reales, en `llama-server`, a 1280 px y en modo `no_think`.

Suite 1: 43 facturas reales de pymes tunecinas (conjunto de validación y selección, `n_in = 38`, OOS = 5).

| Modelo | JSON valido (IC95) | Doc Exact Match (IC95) | Aritmetica OK ±5m | Silencio critico (TTC) | Silencio detalle | total_ht_net | total_tva | total_ttc | tva_breakdown |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v0.1 Q8_0 (Qwen3-VL-4B) | 93,0 % | 18,4 % [9-33 %] | 36,8 % | 7,9 % | 2,6 % | 47,4 % | 60,5 % | 68,4 % | 42,1 % |
| v0.1 Q4_K_M (Qwen3-VL-4B) | 90,7 % | 15,8 % [7-30 %] | 31,6 % | 5,3 % | 2,6 % | no disponible | no disponible | 65,8 % | no disponible |
| v0.2 F16 (referencia 8 GB) | 97,7 % [88-100 %] | 23,7 % [13-39 %] | 52,6 % | 5,3 % | 2,6 % | 73,7 % | 76,3 % | 76,3 % | 68,4 % |
| v0.2 Q8_0 (recomendado) | 97,7 % [88-100 %] | 23,7 % [13-39 %] | 52,6 % | 5,3 % | 2,6 % | 73,7 % | 76,3 % | 76,3 % | 71,0 % |
| v0.2 Q4_K_M (ligero) | 97,7 % [88-100 %] | 23,7 % [13-39 %] | 52,6 % | 7,9 % | 5,3 % | 76,3 % | 79,0 % | 73,7 % | 71,0 % |

Ganancia del ajuste sobre el modelo base (McNemar apareado): `total_ttc` de 44,7 % a 79,0 % (p = 0,0010) y `total_ht_net` de 39,5 % a 73,7 % (p = 0,0044).

Suite 2: 7 documentos reales de servicios públicos y telecomunicaciones tunecinos (in-distribution, `n_in = 6`, OOS = 1).

| Modelo | JSON valido | Doc Exact Match | OOS F1 | Silencio critico | TTC / HT / TVA / Timbre / Avances / Date / N.º / tva_bd | supplier_mf | multipagina (3 docs) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B (zero-shot) | 100 % | 0,0 % | 100 % | 0,0 % | 33-83 % | 66,7 % | 0,0 % (0/3) |
| v0.2 F16 = v0.2 Q8_0 | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor advierte que la Suite 1 sirvió como conjunto de validación para seleccionar el checkpoint-300, por lo que sus puntuaciones pueden ser ligeramente optimistas, y que la Suite 2 es in-distribution sobre una muestra muy pequeña, por lo que mide la transferencia sintético-real sobre plantillas conocidas y no la generalización a operadores desconocidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB con Q8_0 más 0,64 GB del proyector F16; aproximadamente 2,6 GB con Q4_K_M más 0,64 GB del proyector.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4; para inferencia son suficientes GPU de consumo con 8 GB o más de VRAM para Q8_0.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 4-6 GB y con Q8_0 en GPUs de 8 GB o más; Q4_K_M está pensado también para CPU e iGPU.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con el fichero de pesos LLM y el proyector `fatoura-vl-4b-v0.2-mmproj-f16.gguf` obligatorio. También se distribuye un cliente `llama-server` junto con integración en DuckDB y CLI en el repositorio del producto.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que Qwen3.5-4B es 2,4 veces más rápido que Qwen3-VL-4B-Instruct en la comparación zero-shot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fatoura-VL-4B v0.2 (este modelo) | 4,33 B | no disponible | Extraccion JSON de facturas tunecinas | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (modelo base) | 4 B (aproximado) | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |
| Qwen3-VL-4B-Instruct (base de v0.1) | 4 B (aproximado) | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |

La comparación cuantitativa disponible se limita a la Suite 1 y la Suite 2 frente a Qwen3-VL-4B-Instruct (v0.1) y Qwen3.5-4B zero-shot. No se dispone de comparaciones con otros modelos de extracción documental.

## Limitaciones y advertencias

- Entrenamiento 100 % sintético: no se usaron facturas reales en el entrenamiento, por lo que la generalización a diseños de factura no representados en el dataset sintético no está garantizada.
- Sesgo de selección: la Suite 1 de 43 facturas se usó como conjunto de validación para elegir el checkpoint-300, por lo que sus métricas pueden ser optimistas; el autor indica que falta un blind test de pymes totalmente independiente.
- Muestra pequeña en la Suite 2: solo 7 documentos de operadores, con 6 in-distribution y 1 OOS, lo que limita la fiabilidad estadística de esas cifras.
- Rendimiento absoluto moderado: el Document Exact Match es del 23,7 % en la Suite 1, lo que implica que la mayoría de documentos no se extraen de forma completamente exacta.
- Riesgo de alucinación en campos fiscales: los campos ausentes o ilegibles pueden generar valores plausibles; la validación aritmética y el esquema JSON estricto mitigan pero no eliminan este riesgo.
- Cobertura de idiomas limitada a francés y árabe; no se documenta soporte de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar el procesamiento de documentos muy densos o de muchas páginas.
- Dependencia del proyector visual F16: es obligatorio descargarlo junto con los pesos LLM; usar solo el fichero GGUF del LLM no es suficiente para el modo multimodal.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la exactitud fiscal de las extracciones en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ABrini/fatoura-vl-4b-v0.2
- Versión anterior (archivo Qwen3-VL-4B-Instruct): https://huggingface.co/ABrini/fatoura-vl-4b-v0.1
- Repositorio del producto (esquema InvoiceTN, cliente llama-server, DuckDB y CLI): https://github.com/TerminalTN/fatoura-vl-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base alternativo: https://huggingface.co/unsloth/Qwen3.5-4B
