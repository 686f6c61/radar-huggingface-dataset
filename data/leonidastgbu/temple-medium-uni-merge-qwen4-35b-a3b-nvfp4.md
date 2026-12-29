# LeonidasTGBU/Temple-Medium-Uni-Merge-Qwen4-35B-A3B-NVFP4

## Resumen

Temple-Medium-Uni-Merge-Qwen4-35B-A3B-NVFP4 es una variante cuantizada en NVFP4 (formato E2M1 con bloques de 16) del modelo fusionado Uni-Merge-Qwen4-35B-A3B-General-10in1 de inclusionAI, publicado por el usuario LeonidasTGBU. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen4, con 32.612.769.975 parámetros totales en los pesos del repositorio y 35B activos nominales según la nomenclatura A3B del nombre. El modelo base proviene de una fusión 10 en 1 orientada a uso general.

La relevancia de esta ficha está en la cuantización: los pesos pasan de 113,66 GB en BF16 a 37,56 GB en NVFP4 (compresión de 3,03×, coseno medio de 0,99577 con cero deriva), con una pérdida de macro media de solo 0,46 puntos porcentuales en una suite de 10 benchmarks respecto al modelo en BF16. El autor acompaña la cuantización con varios componentes auxiliares (sidecars): un módulo Engram v2 de capa L2, un drafter DFlash-2 con KV-QAT, y un esquema WS-Loop con k=3.

El repositorio ocupa 37,6 GB, se publica bajo licencia Apache 2.0 y está etiquetado como 8-bit (NVFP4). No hay información sobre idiomas soportados ni sobre el pipeline de inferencia en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) de la familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 32.612.769.975 (metadatos del Hub) |
| Parametros activos | 3B nominales según la nomenclatura A3B del nombre (no confirmado en la model card) |
| Longitud de contexto | No disponible (se mencionan pruebas de 16K long-horizon, sin especificar ventana máxima oficial) |
| Tipos de cuantizacion | NVFP4 E2M1 con bloques de 16 (NVFP4A16), cuantización de 8 bits; también se referencia una variante SuperTern-v3.5 ternaria (17,68 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 37,6 GB; 745 tensores cuantizados) |
| Modelo base | inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo parte de un MoE Qwen4 fusionado en 10 componentes (Uni-Merge-Qwen4-35B-A3B-General-10in1). Sobre ese punto de partida, el autor aplica cinco palancas aditivas secuenciales con α=0,40:

- Lever 1: KL-LoRA sobre 42 proyecciones fusionadas con sopa en FP32.
- Lever 2: Engram v2 de capa L2, con caída relativa de NLL del 54,8% (NLL_on=0,14845 frente a NLL_off=0,32852; 812 hits).
- Lever 3: drafter DFlash-2 con sidecar KV-QAT calibrado en 40 capas (MSE de 5,31252 a 0,02355).
- Lever 4: WS-Loop k=3 (NLL_k1=0,22967 frente a NLL_k3=0,22698; KL=0,00031).
- Lever 5: cuantización NVFP4 de 745 tensores con compresión 3,03× y coseno medio 0,99577.

No se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). El proceso de fusión de 10 modelos en uno mediante Uni-Merge, junto con las técnicas de destilación/merge de LoRA y quantization-aware training en KV, es la innovación técnica señalada.

## Capacidades

- Generación de texto y razonamiento general (ARC-Challenge 94,37% en NVFP4).
- Razonamiento científico de alto nivel (GPQA-Diamond 66,67%).
- Razonamiento matemático (GSM8K 95,30%; MATH-500 90,40%).
- Generación de código (HumanEval+ 84,15%; MBPP+ 74,07%).
- Tool calling / function calling (BFCL 100,00%, 40/40 en NVFP4).
- Seguimiento de instrucciones (IFEval prompt-strict 76,16%; inst-strict 82,25%).
- Ventanas largas: supera el benchmark 16K Long-Horizon con 20/20.
- Estabilidad de formato: 0 fugas de tokens especiales en Coherency-64 (64/64).
- Decodificación especulativa mediante el drafter DFlash-2.
- Soporte de bucle WS-Loop k=3 como proceso de inferencia incremental.

## Casos de uso

- Atención al cliente multi-turno: el modelo gestiona conversaciones con buen seguimiento de instrucciones (IFEval 82,25% inst-strict) y coherencia estable (0 fugas de tokens), lo que reduce fallos de formato en produccion.
- Generación de código asistida: HumanEval+ 84,15% y MBPP+ 74,07% permiten integrarlo en asistentes de IDE y pipelines de CI/CD donde se generen tests o parches automáticos.
- Orquestación de agentes con herramientas: BFCL 100% en NVFP4 lo hace apto para agentes que invocan funciones y APIs de forma fiable en bucle cerrado.
- Razonamiento científico y resolución de problemas de nivel avanzado: GPQA-Diamond 66,67% y MATH-500 90,40% encaminan su uso en tutoría STEM y análisis técnico.
- Tareas de contexto largo (documentación, análisis de expedientes): supera el benchmark 16K long-horizon 20/20, útil para resumen y Q&A sobre documentos extensos.
- Despliegue en una sola GPU de 48-96 GB: los 37,6 GB de pesos NVFP4 caben en aceleradores de una GPU (RTX PRO 6000 Blackwell, A100 80GB, H100), lo que abarata el coste por inferencia frente a la versión BF16 de 113,66 GB.
- Evaluación con decodificación especulativa: el drafter DFlash-2 con MSE reducido a 0,02355 permite acelerar la generación en escenarios de alto throughput.

## Benchmarks y rendimiento

Datos declarados por el autor, ejecutados con vLLM 0.36.0 sobre RTX PRO 6000 Blackwell:

| Benchmark (split) | BF16 | NVFP4 (e2m1 blk16) | Delta NVFP4 vs BF16 | SuperTern-v3.5 |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172) | 93,94% | 94,37% | +0,43 pp | 37,54% |
| GPQA-Diamond (198) | 61,62% | 66,67% | +5,05 pp | — |
| GSM8K (1319) | 96,74% | 95,30% | −1,44 pp | 3,64% |
| MATH-500 (500) | 91,60% | 90,40% | −1,20 pp | — |
| IFEval Prompt Strict (541) | 79,11% | 76,16% | −2,95 pp | — |
| HumanEval+ (164) | 87,80% | 84,15% | −3,65 pp | — |
| MBPP+ (378) | 76,46% | 74,07% | −2,39 pp | — |
| BFCL Tool Calling (40) | 100,00% | 100,00% | 0,00 pp | 2,50% |
| Coherency-64 (0 leaks) (64) | 98,44% | 100,00% | +1,56 pp | 50,00% |
| 16K Long-Horizon (20) | 100,00% | 100,00% | 0,00 pp | — |
| Macro promedio 10-bench | 88,57% | 88,11% | −0,46 pp | 23,42% (4-bench MC/smoke) |

IFEval detallado NVFP4: prompt-strict 76,16%, inst-strict 82,25%, prompt-loose 79,30%. No se aportan comparativas con modelos externos de referencia (Llama, Qwen base, etc.).

## Requisitos de hardware

- VRAM estimada de inferencia: los pesos NVFP4 ocupan 37,56 GB; con KV cache y overhead de runtime se necesita del orden de 48-64 GB en FP16 de KV, y algo menos con KV-QAT/8-bit.
- GPU recomendadas: RTX PRO 6000 Blackwell (configuración usada por el autor), A100 80GB, H100 80GB. La versión BF16 (113,66 GB) exige configuración multi-GPU.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB); la variante SuperTern-v3.5 (17,68 GB) sí podría entrar con overhead, aunque no está confirmado por el autor.
- Opciones de despliegue: vLLM 0.36.0 (verificado en la card). No se detallan soporte de llama.cpp, Ollama o TGI para NVFP4.
- Latencia y throughput: no se publican métricas de latencia; se documenta mejora en NLL del WS-Loop k=3 y del drafter DFlash-2, sin cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Uni-Merge-Qwen4-35B-A3B-NVFP4 (este) | 32,6B totales (3B activos nominales) | No disponible (16K probado) | Macro 88,11% en 10 benchmarks (NVFP4) | Apache 2.0 | Hugging Face |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (base, BF16) | 35B (3B activos) | No disponible | Macro 88,57% en 10 benchmarks (BF16) | Apache 2.0 | Hugging Face (inclusionAI) |
| Variante SuperTern-v3.5 (referenciada) | 35B (3B activos) | No disponible | 23,42% macro (4-bench MC/smoke); 17,68 GB | Apache 2.0 | Referenciada en la card |

No se han aportado comparativas con modelos externos de la misma categoría (p. ej. otros Qwen MoE de 30-40B o Llama MoE).

## Limitaciones y advertencias

- La variante SuperTern-v3.5 obtiene rendimientos muy bajos en varias pruebas (GSM8K 3,64%, BFCL 2,50%, macro 23,42%), lo que evidencia que una compresión altamente agresiva degrada de forma severa el razonamiento en tareas complejas.
- En NVFP4 se pierden entre 1,2 y 3,65 puntos porcentuales en HumanEval+, MBPP+, IFEval y GSM8K respecto a BF16; en aplicaciones sensibles a la precisión conviene usar BF16.
- No se especifican sesgos conocidos ni los idiomas evaluados (lista de idiomas no disponible).
- Riesgo de alucinación no cuantificado en la card; los benchmarks mostrados son de respuesta cerrada o ejecutable, no exhaustivos de fidelidad factual.
- Requiere verificar compatibilidad de NVFP4 en el runtime antes de producción; el autor solo reporta pruebas en vLLM 0.36.0 sobre Blackwell.
- Licencia Apache 2.0 permite uso comercial, pero los componentes auxiliares (Engram v2, DFlash-2, WS-Loop) no cuentan con documentación legal independiente en la card.
- Repositorio sin descargas ni likes públicos en el momento de la ficha (0/0), con autor no corporativo: madurez y soporte inciertos.
- La nomenclatura "35B" del nombre no coincide exactamente con los 32,6B del repositorio; los parámetros activos (3B) proceden del nombre y no están confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Uni-Merge-Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Repositorio de referencia del autor: no disponible
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
