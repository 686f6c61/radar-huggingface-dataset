# ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF es un conjunto de cuantizaciones dinámicas en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un transformer de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y 6,7B parámetros activos, ventana de contexto de 1M tokens y capacidad de visión. El paquete lo publica el usuario ilmmatias e incluye el backbone BF16 sin pérdida, el proyector de visión (`mmproj-BF16.gguf`), una matriz de importancia de 5,73M tokens y los corpus de calibración y evaluación retenida, lo que permite reproducir íntegramente el proceso de cuantización.

El problema que resuelve es el coste de memoria y cómputo de un MoE de casi 95B parámetros: las variantes ZNQ comprimen el modelo desde 58,0 GB (BF16) hasta 32,7 GB en la variante más pequeña (`ZNQ2_S`), con una degradación de perplejidad del 5,627 % y una coincidencia de top-1 del 91,52 % frente a la referencia BF16. Las variantes de mayor fidelidad (`ZNQ7_L`, `ZNQ3_L`) mantienen respectivamente el 98,71 % y el 96,74 % de top-1 con KLD de 0,00130 y 0,00878.

Es relevante ahora porque demuestra que un MoE de ~95B con contexto de 1M puede ejecutarse en hardware de consumo mixto (32 GB de RAM del sistema más 12 GB de VRAM en la variante mínima) mediante cuantización guiada por matriz de importancia, con velocidades de decodificación de 44 a 63 t/s medidas en una RX 6750 XT de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM y proyector de visión (según los nombres de tensores de la receta: `ssm_conv1d`, `ssm_beta_alpha`, `attn_qkv_gate`, `ffn_latent_up/down`) |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | ~6,7B |
| Longitud de contexto | 1M tokens (según la model card del modelo base) |
| Tipos de cuantizacion | ZNQ dinámico en niveles ZNQ7_L, ZNQ3_L/M/S y ZNQ2_L/M/S; BF16 de referencia; expertos enrutados nativos en MXFP4; imatrix de 5,73M tokens |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp); `mmproj-BF16.gguf` para visión; `imatrix.gguf` como artefacto auxiliar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 95,2B parámetros totales con 6,7B activos por token, lo que permite un coste de inferencia por token comparable al de un modelo denso de ~7B pese a la capacidad total almacenada. La receta de cuantización revela componentes híbridos: tensores SSM (`ssm_conv1d`, `ssm_beta_alpha`, `attn_output`), atención con proyección fusionada `attn_qkv_gate`, un cuello de botella Latent MoE (`ffn_latent_up`/`ffn_latent_down`), expertos compartidos (`shexp`) y un indexador (`indexer.proj`, `indexer.attn_*`), compatible con mecanismos de atención dispersa. Los expertos enrutados se almacenan en el checkpoint original en MXFP4 nativo, mientras el tronco se convierte sin pérdida a BF16.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La innovación destacable de este repositorio no está en el entrenamiento sino en la cuantización: una matriz de importancia de 5,73M tokens (2.800 × 2.048) que cubre el 99,958 % de los expertos enrutados, con recetas de tiering asimétrico que protegen los tensores pequeños de control y enrutamiento (`ffn_gate_inp`, `ssm_conv1d`, `indexer.proj`, `hc_*` en F32; `ssm_beta_alpha` e `indexer.attn_*` en BF16) y mantienen los expertos compartidos y el cuello de botella Latent MoE en el nivel base alto. Se publican además el corpus de calibración (`imatrix-5M-tekken.txt`) y el de evaluación retenida (`eval-500K-tekken.txt`, 581.632 tokens) para reproducibilidad completa.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con endpoints.
- Razonamiento y matemáticas: no hay evaluación publicada en la información disponible, pero el modelo base está orientado a tareas de razonamiento.
- Generación de código: no disponible como dato específico, aunque es una capacidad esperable en un modelo de la familia Mistral.
- Visión: sí, mediante el proyector `NemoChonk-Nano-95B-A7B-Preview-mmproj-BF16.gguf` (3,38 GB).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el contexto de 1M tokens favorece tareas de agente de largo horizonte.
- Capacidades multilingües: no disponibles como lista; los idiomas soportados no están documentados.
- Capacidad especial: ventana de contexto de 1M tokens y arquitectura MoE con 6,7B parámetros activos, lo que reduce el coste por token frente a un denso de 95B.

## Casos de uso

- Atención al cliente automatizada con contexto largo: la ventana de 1M tokens permite mantener historiales de conversación muy extensos, documentación de producto y políticas internas en el mismo prompt sin recuperación externa, con un coste de decodificación de modelo de ~7B activos.
- Análisis de documentos extensos y contratos: el modelo puede procesar informes, expedientes o repositorios completos en una sola pasada; la variante `ZNQ3_L` (49,1 GB) ofrece un equilibrio de fidelidad (96,74 % top-1) adecuado para extracción estructurada.
- Asistentes de código en pipelines de CI/CD: con 1M de contexto se puede incluir un repositorio mediano y el historial de cambios; la cuantización `ZNQ2_M` (35,8 GB) permite desplegarlo en servidores con una sola GPU de 48 GB.
- Procesamiento de imágenes con el proyector `mmproj-BF16.gguf`: clasificación, descripción y extracción de información de capturas, diagramas o documentos escaneados combinando el tronco cuantizado con el proyector en BF16.
- Despliegue en estación de trabajo con GPU de consumo: la variante `ZNQ2_S` (32,7 GB) cabe en 32 GB de RAM del sistema más 12 GB de VRAM, con 63,3 t/s de decodificación medidos en una RX 6750 XT, lo que habilita prototipado local de un MoE de 95B.
- Servicio de inferencia de alto rendimiento: las variantes `ZNQ3_L` y `ZNQ2_S` alcanzan 1.014,6 y 1.122,7 t/s de prefill respectivamente en `pp1024`, adecuadas para servidores con vLLM o llama.cpp en modo servidor.
- Evaluación comparativa de cuantizaciones: el repositorio publica corpus de calibración y evaluación retenida junto con la matriz de importancia, útil para investigar el impacto de la cuantización dinámica en MoE.

## Benchmarks y rendimiento

Evaluación con `llama-perplexity --kl-divergence` sobre 284 fragmentos × 2.048 tokens (581.632 tokens) frente a la referencia BF16 (`Mean PPL(base) = 3,262545 ± 0,013101`):

| Cuantizacion | Tamano (GiB / GB) | PPL media | ΔPPL (%) | KLD media | KLD max | RMS Δp | Top-1 igual |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 54,02 / 58,00 | 3,2625 | 0,000 % | 0,00000 | 0,00 | 0,000 % | 100,00 % |
| ZNQ7_L | 49,29 / 52,92 | 3,2652 | +0,080 % | 0,00130 | 0,80 | 1,123 % | 98,71 % |
| ZNQ3_L | 45,72 / 49,09 | 3,2857 | +0,709 % | 0,00878 | 3,55 | 2,923 % | 96,74 % |
| ZNQ3_M | 42,87 / 46,03 | 3,2929 | +0,932 % | 0,01190 | 5,45 | 3,423 % | 96,27 % |
| ZNQ3_S | 38,83 / 41,69 | 3,3238 | +1,877 % | 0,02350 | 12,06 | 4,827 % | 94,73 % |
| ZNQ2_L | 35,50 / 38,12 | 3,3503 | +2,691 % | 0,03325 | 7,48 | 5,721 % | 93,73 % |
| ZNQ2_M | 33,36 / 35,82 | 3,3687 | +3,255 % | 0,03912 | 9,65 | 6,214 % | 93,15 % |
| ZNQ2_S | 30,41 / 32,65 | 3,4461 | +5,627 % | 0,06274 | 11,65 | 7,828 % | 91,52 % |

Rendimiento (`llama-bench` sobre RX 6750 XT 12 GB + Ryzen 9 9950X + 64 GiB DDR5, con `-t 16 -fa on -lm mlock -ngl 99 -ctk f16 -ctv f16 -eca 1 -ecw 2 -skr 16384 -b 2048 -ub 1024 -p 1024 -n 128 -r 10`):

| Cuantizacion | `-ecs` | pp1024 (d0) | tg128 (d0) | pp1024 (d32K) | tg128 (d32K) | pp1024 (d64K) | tg128 (d64K) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 20 | 608,5 t/s | 32,7 t/s | 595,8 t/s | 31,1 t/s | 575,0 t/s | 30,7 t/s |
| ZNQ7_L | 65 | 827,2 t/s | 48,6 t/s | 782,1 t/s | 45,3 t/s | 749,2 t/s | 44,4 t/s |
| ZNQ3_L | 85 | 1.014,6 t/s | 53,7 t/s | 924,7 t/s | 50,0 t/s | 863,7 t/s | 48,7 t/s |
| ZNQ3_M | 95 | 1.034,5 t/s | 54,9 t/s | 935,2 t/s | 50,9 t/s | 874,3 t/s | 49,7 t/s |
| ZNQ3_S | 105 | 1.067,0 t/s | 57,5 t/s | 958,9 t/s | 53,0 t/s | 894,4 t/s | 51,7 t/s |
| ZNQ2_L | 120 | 1.085,3 t/s | 59,0 t/s | 971,5 t/s | 54,3 t/s | 905,3 t/s | 53,1 t/s |
| ZNQ2_M | 130 | 1.099,1 t/s | 61,5 t/s | 972,3 t/s | 56,4 t/s | 904,2 t/s | 54,9 t/s |
| ZNQ2_S | 145 | 1.122,7 t/s | 63,3 t/s | 983,5 t/s | 57,7 t/s | 916,7 t/s | 56,3 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de perplejidad, divergencia KL y velocidad de llama.cpp.

## Requisitos de hardware

- VRAM y RAM estimadas: `ZNQ2_S` requiere ~27,2 GiB de RAM de CPU y ~3,1 GiB de VRAM (cabe en 32 GB de RAM más 12 GB de VRAM). `ZNQ2_M` ocupa 35,8 GB y `ZNQ2_L` 38,1 GB en disco; las variantes `ZNQ3` van de 41,7 a 49,1 GB y `ZNQ7_L`/BF16 de 52,9 a 58,0 GB.
- GPU recomendadas: el benchmark se realizó con una RX 6750 XT de 12 GB descargando capas a la CPU (`-ngl 99` con `-ecs` para limitar el tamaño de caché). Para carga completa en GPU se necesita una GPU con VRAM suficiente para el tamaño de la variante: 48 GB (A6000, L40S) para `ZNQ3_L`/`ZNQ3_M`, 80 GB (A100, H100) para BF16 o `ZNQ7_L` con contexto largo.
- Cabe en GPU de consumo: sí, en configuración mixta CPU+GPU; la variante `ZNQ2_S` está diseñada para 12 GB de VRAM más RAM del sistema. No cabe íntegramente en una GPU de 24 GB ni en las variantes mayores.
- Opciones de despliegue: llama.cpp (las cuantizaciones ZNQ requieren un build con soporte ZNQ, disponible en el repositorio github.com/ilmmatias/llama.cpp); el GGUF BF16, `mmproj-BF16.gguf`, `imatrix.gguf` y los corpus `.txt` funcionan en llama.cpp upstream siempre que los tensores fusionados `attn_qkv`/`attn_qkv_gate`/`ssm_beta_alpha` se desfusionen o el build los soporte. No se documenta compatibilidad con vLLM, Ollama ni TGI para las variantes ZNQ.
- Latencia y throughput: según la tabla anterior, de 32,7 a 63,3 t/s de decodificación y de 608,5 a 1.122,7 t/s de prefill en `pp1024` sobre la configuración de prueba; a 64K de contexto la decodificación baja a 30,7–56,3 t/s según la variante.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | GGUF (BF16, ZNQ7/3/2, MXFP4 en expertos) | Cuantizaciones dinámicas con imatrix de 5,73M tokens y corpus de evaluación publicados |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Checkpoint original (BF16 + MXFP4) | Referencia sin cuantizar; no es GGUF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables en la información disponible |

## Limitaciones y advertencias

- Las cuantizaciones ZNQ requieren un build específico de llama.cpp (github.com/ilmmatias/llama.cpp); con llama.cpp upstream solo se garantiza el GGUF BF16 y los artefactos auxiliares, y aun así con la condición de que los tensores fusionados estén soportados o desfusionados.
- El visor de GGUF de Hugging Face muestra celdas de precisión vacías para los tipos de tensor ZNQ personalizados; hay que consultar las recetas por tensor del repositorio.
- La variante más pequeña (`ZNQ2_S`) degrada la perplejidad un 5,627 % y baja el top-1 al 91,52 %; no es adecuada para tareas sensibles a la fidelidad sin validación previa.
- La licencia es `mistral-5-ecosystem-open-weight-license`, etiquetada como `other` en el Hub; es necesario revisar sus términos antes de uso comercial.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; los benchmarks publicados son de perplejidad y KLD, no de exactitud en tareas.
- El contexto de 1M tokens no está verificado en las pruebas de rendimiento, que solo llegan a 64K (`d64K`); el rendimiento a 1M no está medido.
- El repositorio ocupa 412,0 GB en total por incluir todas las variantes, el backbone BF16, el proyector y los corpus; la descarga selectiva es imprescindible.
- El modelo base es una versión Preview; su disponibilidad y soporte futuro no están garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/NemoChonk-Nano-95B-A7B-Preview-ZNQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
