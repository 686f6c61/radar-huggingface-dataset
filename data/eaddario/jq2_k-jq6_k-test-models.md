# eaddario/JQ2_K-JQ6_K-Test-Models

## Resumen

JQ2_K-JQ6_K-Test-Models es un repositorio experimental publicado por el usuario eaddario en Hugging Face que contiene cuantizaciones GGUF de dos modelos base: IFM/K2-Horizon-7B (denso) y LiquidAI/LFM2.5-8B-A1B (MoE). No se trata de un modelo entrenado desde cero, sino de un banco de pruebas para cinco nuevos tipos de superbloque no lineales (JQ2_K a JQ6_K) implementados en un fork de llama.cpp. El objetivo es evaluar si estos formatos reducen el error de cuantización respecto a los tipos K estándar manteniendo, en la mayoría de los casos, el mismo tamaño de fichero.

La relevancia del repositorio es técnica: demuestra que es posible mejorar la fidelidad de la cuantización sin aumentar el peso en disco para los niveles JQ3_K, JQ4_K y JQ5_K. Según la model card, cuatro de los cinco tipos superan a su equivalente K en las cuatro métricas de distribución evaluadas (KLD media, KLD al 99%, Δp RMS y acuerdo top-1), con la excepción de JQ2_K. Los pesos están pensados para text-generation en inglés y requieren un fork específico de llama.cpp, por lo que no son compatibles con la versión estándar.

El repositorio tiene un tamaño de 440,5 GB y acumula 6450 descargas y 5 likes en el momento de la consulta. La licencia declarada es Apache 2.0, heredada de los modelos base. Los parámetros totales reportados en safetensors son 8.999.178.240, correspondientes al modelo denso de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base denso K2-Horizon-7B y MoE LFM2.5-8B-A1B); el repositorio contiene cuantizaciones GGUF, no pesos completos |
| Parametros totales | 8.999.178.240 (dato de safetensors del modelo base denso) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JQ2_K, JQ3_K, JQ4_K, JQ5_K, JQ6_K (superbloques no lineales de 256 pesos); también se comparan con Q2_K, Q3_K, Q4_K, Q5_K y Q6_K estándar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: publica cuantizaciones GGUF de dos modelos base. El primero, IFM/K2-Horizon-7B, es un transformer denso de aproximadamente 9.000 millones de parámetros. El segundo, LiquidAI/LFM2.5-8B-A1B, es un modelo MoE con 8B de parámetros totales y 1B activos según su denominación. Las cuantizaciones se generan con un fork de llama.cpp (rama `iqX_k-cpu`) que añade cinco tipos de superbloque no lineales, construidos sobre la familia IQ*_K de Iwan Kawrakow. Cada tipo JQ*_K emplea exactamente la misma carga de índice que su equivalente K, con bloques de 256 pesos y un número creciente de niveles de codebook (4, 8, 16, 32 y 64 para JQ2_K a JQ6_K respectivamente).

La innovación principal es el uso de superbloques no lineales que mantienen el mismo tamaño de bloque que los K-quants en JQ3_K, JQ4_K y JQ5_K (110, 144 y 176 bytes por 256 pesos), mientras que JQ2_K reduce el tamaño un 4,9% en K2-Horizon-7B y un 8,6% en LFM2.5-8B-A1B, y JQ6_K lo incrementa ligeramente (+0,7% y +0,9%). El calibrado utiliza el dataset eaddario/imatrix-calibration. No se especifican en la información disponible detalles sobre el dataset de preentrenamiento de los modelos base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada de los modelos base.
- Razonamiento y generación de código: no se documentan capacidades específicas en la model card, pero son funciones esperables en modelos de 7-9B parámetros de la familia K2-Horizon y LFM2.5.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidad especial: el repositorio en sí es un artefacto de evaluación de cuantización, no un modelo con modos especiales (thinking, vision, audio) documentados.

## Casos de uso

- Evaluación de formatos de cuantización: el repositorio sirve como banco de pruebas para comparar JQ*_K frente a Q*_K en métricas de divergencia (KLD, Δp RMS, acuerdo top-1) sobre dos arquitecturas distintas (densa y MoE).
- Investigación en compresión de modelos: permite reproducir los experimentos de la model card con el fork de llama.cpp y el dataset de calibración indicado.
- Despliegue en CPU con llama.cpp (fork): los ficheros JQ3_K, JQ4_K y JQ5_K ocupan exactamente lo mismo que sus equivalentes K, por lo que pueden sustituirlos en pipelines existentes que ya usen el fork.
- Inferencia local de bajo consumo: las variantes JQ2_K y JQ3_K de LFM2.5-8B-A1B ocupan 3,55 GiB (JQ3_K) y menos (JQ2_K), adecuadas para entornos con VRAM limitada.
- Comparación de robustez entre modelos densos y MoE frente a cuantización: la model card muestra que el MoE pierde menos calidad relativa en JQ3_K (KLD media 0,355572 frente a 0,459857 en Q3_K) que el denso.
- Validación de recetas de cuantización en producción: permite medir el impacto de cambiar el formato sin alterar el tamaño del artefacto, útil antes de adoptar un fork no estándar en un pipeline.

## Benchmarks y rendimiento

Los datos disponibles son métricas de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan a continuación.

K2-Horizon-7B (denso):

| Métrica | Q3_K | JQ3_K | Q4_K | JQ4_K | Q5_K | JQ5_K |
|---|---|---|---|---|---|---|
| Tamaño (GiB) | 4,81 | 4,81 | 5,67 | 5,67 | 6,48 | 6,48 |
| PPL Δ% vs F16 | +17,17% | +6,13% | +1,62% | +1,57% | +0,39% | +0,49% |
| KLD media | 0,179783 | 0,076225 | 0,023664 | 0,018340 | 0,007991 | 0,006262 |
| KLD 99% | 1,228516 | 0,603327 | 0,189978 | 0,152199 | 0,070236 | 0,059408 |
| Δp RMS | 10,888% | 7,132% | 3,895% | 3,456% | 2,290% | 2,043% |
| Acuerdo top-1 | 80,049% | 86,786% | 92,714% | 93,509% | 95,910% | 96,351% |

LFM2.5-8B-A1B (MoE):

| Métrica | Q3_K | JQ3_K | Q4_K | JQ4_K | Q5_K | JQ5_K |
|---|---|---|---|---|---|---|
| Tamaño (GiB) | 3,55 | 3,55 | 4,56 | 4,56 | 5,52 | 5,52 |
| PPL Δ% vs F16 | +15,45% | +9,16% | +2,94% | +3,14% | +3,39% | +0,52% |
| KLD media | 0,459857 | 0,355572 | 0,179660 | 0,153322 | no disponible en el extracto | no disponible en el extracto |

Resumen de mejoras relativas (JQ vs K): en K2-Horizon-7B, JQ3_K reduce la KLD media un 57,6% y JQ6_K un 60,2%; en LFM2.5-8B-A1B las mejoras van del 14,7% al 29,6%. JQ2_K empeora en ambos modelos (+26,2% y +5,0% de KLD media respectivamente).

## Requisitos de hardware

- VRAM estimada: para K2-Horizon-7B, entre 4,81 GiB (JQ3_K) y 6,48 GiB (JQ5_K); para LFM2.5-8B-A1B, desde 3,55 GiB (JQ3_K) en adelante. JQ2_K ocupa menos (reducción del 4,9% y 8,6% respectivamente).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, caben en GPU de consumo con 8-12 GB de VRAM; para el modelo denso en JQ5_K se recomienda al menos 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para los niveles JQ3_K a JQ5_K; JQ6_K requiere algo más de margen.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de EAddario (rama `iqX_k-cpu`). No compatible con llama.cpp estándar, vLLM, Ollama ni TGI según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| JQ2_K-JQ6_K-Test-Models (este repo) | 8,999B (denso) / 8B-A1B (MoE) | no disponible | GGUF JQ*_K | apache-2.0 | Solo fork de llama.cpp |
| IFM/K2-Horizon-7B (base) | ~9B | no disponible | safetensors / GGUF | no disponible | llama.cpp estándar |
| LiquidAI/LFM2.5-8B-A1B (base) | 8B totales, 1B activos | no disponible | safetensors / GGUF | no disponible | llama.cpp estándar |
| Cuantizaciones Q*_K estándar | mismos | no disponible | GGUF Q*_K | según base | llama.cpp estándar |

La comparativa relevante es frente a las cuantizaciones K estándar: JQ3_K, JQ4_K y JQ5_K ofrecen menor error con idéntico tamaño de fichero, pero pierden compatibilidad con el ecosistema llama.cpp general.

## Limitaciones y advertencias

- No compatibles con llama.cpp estándar: requieren el fork de EAddario (PR #30715), lo que limita su uso en producción y en herramientas que dependan de llama.cpp upstream.
- JQ2_K empeora las métricas frente a Q2_K en ambos modelos (KLD media +26,2% y +5,0%), por lo que no se recomienda como sustituto.
- JQ6_K aumenta ligeramente el tamaño (+0,7% y +0,9%) y en K2-Horizon-7B su PPL es peor que Q6_K (+0,49% frente a +0,39%), aunque mejora en KLD.
- Solo inglés: el campo `language` declara únicamente `en`.
- Repositorio experimental: la model card lo etiqueta como `experimental`; no hay garantías de mantenimiento ni de estabilidad del formato.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; dependen de los modelos base.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones de los modelos base (IFM/K2-Horizon-7B y LiquidAI/LFM2.5-8B-A1B) antes de uso comercial.
- Tamaño del repositorio: 440,5 GB, lo que exige planificación de almacenamiento para descargar todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eaddario/JQ2_K-JQ6_K-Test-Models
- Modelo base denso: https://huggingface.co/IFM/K2-Horizon-7B
- Modelo base MoE: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Fork de llama.cpp: https://github.com/EAddario/llama.cpp/tree/iqX_k-cpu
- Pull request de referencia: https://github.com/ggml-org/llama.cpp/pull/30715
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- ik_llama.cpp (referencia de Iwan Kawrakow): https://github.com/ikawrakow/ik_llama.cpp
- Dataset de calibración: https://huggingface.co/datasets/eaddario/imatrix-calibration
