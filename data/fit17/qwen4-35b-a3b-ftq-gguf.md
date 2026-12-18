# FIT17/Qwen4-35B-A3B-FTQ-GGUF

## Resumen

Qwen4-35B-A3B-FTQ-GGUF es una cuantización en formato GGUF del modelo Swift-Qwen4-35B-A3B (desarrollado por UkisAI sobre la familia Qwen4 MoE de Alibaba), publicada por el usuario FIT17. El objetivo es comprimir el backbone de texto de un modelo MoE de 35.000 millones de parámetros totales hasta un archivo de 10,01 GiB (frente a los 66,86 GiB del BF16 original, una reducción del 85,0 %), manteniendo la decodificación especulativa MTP y la capacidad de entrada de imagen mediante un codificador visual separado.

La pieza técnica distintiva es el esquema de cuantización FTQ (desarrollado por Feiteng Li, autor del repositorio `lifeiteng/FTQ`), que combina cuantización de bajo peso por bits con una tabla n-gram por capas (`--ple`) cargada aparte. Según la model card, el backbone de texto ocupa 2,30 bits por peso (bpw) excluyendo MTP, y la coincidencia Top-1 con el BF16 de referencia alcanza el 87,81 % en posiciones de respuesta, por encima del 85,23 % de GGUF IQ2_XXS.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 35B en GPU de consumo con llama.cpp (rama `ftq`), algo inviable con los pesos originales. El modelo base Swift está orientado a razonamiento con menos tokens, lo que reduce coste de inferencia en despliegues locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4, con MTP (multi-token prediction) para decodificación especulativa |
| Parámetros totales | 35.037.607.040 pesos en el backbone de texto (excluyendo MTP y tabla n-gram); parámetros activos no disponibles |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantización | FTQ (2,30 bpw en el backbone de texto), FTQ8_0_ROW, FTQ4_5_ROW, IQ4_NL (tablas n-gram); mmproj en BF16 y FTQ8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, rama `ftq`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen4, en su variante de 35B totales con aproximadamente 3B activos según la nomenclatura A3B. Sobre esa base, UkisAI publicó Swift-Qwen4-35B-A3B, un ajuste orientado a razonar con menos tokens de salida. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se incluyen aquí.

La innovación destacable de esta release es la cuantización FTQ: un esquema de cuantización de bajo bitrate (2,30 bpw en el backbone) que además separa la tabla de embeddings n-gram por capas (160 millones de filas, según la model card) en archivos independientes que se cargan con el flag `--ple` de llama.cpp. Esa tabla puede almacenarse en FTQ8_0_ROW (19,37 GiB), FTQ4_5_ROW (11,03 GiB) o IQ4_NL (10,73 GiB). El modelo conserva el módulo MTP dentro del archivo principal de 10,01 GiB, lo que permite activar decodificación especulativa con `--spec-type draft-mtp --spec-draft-n-max 1`. El codificador visual (mmproj) se distribuye aparte, en BF16 (861 MiB) o FTQ8_0 (443 MiB).

## Capacidades

- Generación de texto y razonamiento con menos tokens de salida (herencia de Swift).
- Comprensión de imagen: pipeline `image-text-to-text` con codificador visual mmproj separado.
- Decodificación especulativa mediante MTP integrado en el archivo principal.
- Uso de tabla n-gram por capas (`--ple`) para mejorar la fidelidad de la cuantización.
- Compatibilidad con llama.cpp (rama `ftq`), incluyendo `llama-server` con interfaz web.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Chat local multimodal en GPU de consumo: con 10,01 GiB de backbone más una tabla n-gram compacta (10,73–11,03 GiB), el modelo cabe en GPUs de 24 GB (RTX 3090/4090) y permite conversaciones con entrada de imagen usando el mmproj FTQ8_0 de 443 MiB.
- Asistente de razonamiento de bajo coste: el ajuste Swift está diseñado para razonar con menos tokens, lo que reduce el coste por consulta en despliegues con presupuesto de latencia ajustado.
- Análisis de documentos con imagen: el pipeline image-text-to-text permite procesar capturas, diagramas o páginas escaneadas junto con texto, útil en tareas de extracción y resumen.
- Prototipado de agentes con decodificación especulativa: activando `--spec-type draft-mtp --spec-draft-n-max 1` se acelera la generación en entornos donde la latencia importa, sin necesidad de un modelo draft externo.
- Evaluación de cuantizaciones de bajo bitrate: el repo incluye comparativas de coincidencia Top-1 frente a BF16, IQ2_XXS, IQ2_S y Q4_K_M, útil para investigadores que estudian el impacto de la cuantización en modelos MoE.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al reducir el peso de 66,86 GiB a 10,01 GiB, el modelo puede servirse con llama-server en hardware consumer, algo inviable con los safetensors originales.
- Integración en pipelines de visión por computador con LLM: la separación entre backbone de texto y mmproj permite sustituir el codificador visual (BF16 o FTQ8_0) según el equilibrio precisión/memoria deseado.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente al BF16 de referencia (Swift-Qwen4-35B-A3B), no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Variante Swift | Modelo principal (incl. MTP) | bpw del backbone (excl. MTP) | Coincidencia Top-1 en posiciones de respuesta ↑ | Coincidencia Top-1 WikiText-2 ↑ |
|---|---:|---:|---:|---:|
| FTQ 10GiB | 10,01 GiB | 2,30 | 87,81 % | 76,97 % |
| GGUF IQ2_XXS | 11,06 GiB | 2,60 | 85,23 % | 76,94 % |
| GGUF IQ2_S | 13,06 GiB | 3,09 | 88,42 % | 81,20 % |
| GGUF Q4_K_M | 22,04 GiB | 5,27 | 94,57 % | 90,70 % |
| Swift BF16 | 66,86 GiB | 16,00 | 100 % (referencia) | 100 % (referencia) |

Comparativa FTQ frente a Unsloth UD-IQ1_M a ~10 GiB (mismas 206.439 posiciones de respuesta, referencia Swift BF16):

| Modelo principal | Tamaño | Top-1 ↑ | KL ↓ | JSD ↓ | TVD ↓ |
|---|---:|---:|---:|---:|---:|
| FTQ 10GiB | 10,01 GiB | 87,81 % | 0,18546 | 0,05014 | 0,11491 |
| Unsloth UD-IQ1_M | 10,08 GiB | 86,19 % | 0,20187 | 0,06229 | 0,13709 |

Notas de la model card: la evaluación de WikiText-2 usa 100 ventanas de 512 tokens; la coincidencia Top-1 de FTQ se midió localmente con la tabla `FTQ8_0_ROW`; cinco de las 100 muestras retenidas tuvieron generaciones incompletas, por lo que la comparativa cubre las 95 restantes. Con tabla IQ4_NL, los pesos de texto FTQ ocupan 20,74 GiB (un 80,3 % menos que los 105,01 GiB de Swift BF16); con FTQ4_5_ROW, 21,04 GiB; con FTQ8_0_ROW, 29,38 GiB.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ocupa 10,01 GiB; añadiendo una tabla n-gram compacta (10,73 GiB con IQ4_NL o 11,03 GiB con FTQ4_5_ROW), el total ronda 20,7–21,0 GiB sin codificador visual. Con mmproj FTQ8_0 (443 MiB) se añade menos de 0,5 GiB. Con la tabla FTQ8_0_ROW (19,37 GiB) el total sube a ~29,4 GiB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para la configuración compacta con IQ4_NL o FTQ4_5_ROW; A100 40/80 GB o H100 para la configuración con FTQ8_0_ROW y mayor margen de contexto.
- Cabe en GPU consumer: sí, en GPUs de 24 GB con tabla compacta; en GPUs de 16 GB no cabe el modelo completo con tabla n-gram, aunque el backbone solo (10,01 GiB) podría caber con cuantización adicional no documentada.
- Opciones de despliegue: llama.cpp en la rama `ftq` (repositorio `lifeiteng/llama.cpp/tree/ftq`), con `llama-server` y flags `--ple` (tabla n-gram), `--mmproj` (codificador visual) y `--spec-type draft-mtp --spec-draft-n-max 1` (decodificación especulativa). vLLM, TGI y Ollama no están documentados en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FTQ-GGUF (esta ficha) | 35B totales (backbone 35.037.607.040 pesos) | no disponible | 87,81 % (respuesta), 76,97 % (WikiText-2) | Apache 2.0 | GGUF, llama.cpp rama `ftq` |
| Swift-Qwen4-35B-A3B-GGUF IQ2_XXS | 35B totales | no disponible | 85,23 % (respuesta), 76,94 % (WikiText-2) | Apache 2.0 (según repo base) | GGUF, llama.cpp estándar |
| Swift-Qwen4-35B-A3B-GGUF Q4_K_M | 35B totales | no disponible | 94,57 % (respuesta), 90,70 % (WikiText-2) | Apache 2.0 (según repo base) | GGUF, llama.cpp estándar |
| Unsloth UD-IQ1_M (Qwen4-35B-A3B) | 35B totales | no disponible | 86,19 % (respuesta) | Apache 2.0 (según repo base) | GGUF, llama.cpp estándar |

La ventaja de FTQ frente a IQ2_XXS es de ~1 GiB menos de tamaño con ~2,6 puntos más de coincidencia Top-1; frente a Q4_K_M pierde ~6,8 puntos de fidelidad a cambio de menos de la mitad del tamaño (10,01 GiB frente a 22,04 GiB). Frente a Unsloth UD-IQ1_M, FTQ es ligeramente más pequeño y con mejor coincidencia Top-1, aunque parte de un modelo base distinto (Swift frente a Qwen4 original), lo que la model card señala explícitamente.

## Limitaciones y advertencias

- La cuantización a 2,30 bpw implica pérdida de fidelidad: la coincidencia Top-1 con BF16 es del 87,81 %, y en WikiText-2 baja al 76,97 %. Para tareas sensibles a precisión conviene usar Q4_K_M o el BF16 original.
- Cinco de las 100 muestras retenidas produjeron generaciones incompletas durante la evaluación; la model card no detalla la causa.
- El uso requiere la rama `ftq` de llama.cpp, no la rama principal; la compatibilidad con otras herramientas (vLLM, TGI, Ollama) no está documentada.
- La tabla n-gram (`--ple`) es un componente separado que debe cargarse explícitamente; sin ella el comportamiento del modelo puede diferir del reportado.
- El contexto máximo del modelo no se especifica en la model card; el ejemplo usa 4096 tokens, pero no debe asumirse como límite real.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que herede el modelo base.
- Tool calling, function calling y soporte de agentes no están documentados en la información proporcionada; no deben asumirse en producción sin validación.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Swift-Qwen4-35B-A3B y de Qwen4 original, ya que la ficha solo confirma la licencia de esta release.
- Los parámetros activos no están confirmados; la nomenclatura A3B sugiere ~3B, pero no se ha verificado en la información disponible.
- El recuento de parámetros de Hugging Face está marcado como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/FIT17/Qwen4-35B-A3B-FTQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Benchmarks del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B#benchmarks
- Cuantizaciones GGUF del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Evaluación de cuantizaciones de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF#quantization-quality--full-18-quant-kld-vs-swift-bf16-parent
- Repositorio FTQ: https://github.com/lifeiteng/FTQ
- Rama `ftq` de llama.cpp: https://github.com/lifeiteng/llama.cpp/tree/ftq
- Cuantización Unsloth comparada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-IQ1_M
- README en chino: https://huggingface.co/FIT17/Qwen4-35B-A3B-FTQ-GGUF/blob/main/README.zh-CN.md
- X del autor de FTQ: https://x.com/FeitengLi
