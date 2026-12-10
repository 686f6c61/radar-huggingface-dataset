# Kandandan/Qwen4-35B-A3B-Aoi-GGUF

## Resumen

Qwen4-35B-A3B-Aoi-GGUF es una distribucion de pesos en formato GGUF del modelo Kandandan/Qwen4-35B-A3B-Aoi, un ajuste fino sobre la base Qwen4-35B-A3B de Alibaba. El autor, Kandandan, publica aqui cuantizaciones calibradas con matrices de importancia (imatrix) especificas para japones, ingles y codigo, junto con un proyector visual BF16 (mmproj) que habilita la entrada multimodal de imagen en llama.cpp. El objetivo declarado es mejorar la pureza del japones (reduciendo intrusion de caracteres chinos y coreanos) y afinar los limites de seguridad del modelo base sin degradar sus capacidades de razonamiento, codigo y vision.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parametros totales segun los safetensors publicados, aunque la nomenclatura comercial lo etiqueta como "35B-A3B" (aproximadamente 3 mil millones de parametros activos por token). Soporta contexto largo (la configuracion de ejemplo usa 65.536 tokens) y pipeline image-text-to-text, por lo que cubre generacion de texto, razonamiento, codigo y vision.

La relevancia de esta ficha radica en que empaqueta un modelo MoE multimodal en cuantizaciones de 4 y 6 bits listas para consumer GPU (RTX 4090/5090) y Apple Silicon, con benchmarks comparativos frente al modelo base en FP8. La licencia Apache 2.0 facilita su adopcion comercial, aunque el autor advierte de compromisos concretos en tareas de razonamiento matematico de alta exigencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (etiquetado comercial "35B") |
| Parametros activos | Aproximadamente 3B (denominacion "A3B") |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo; evaluado hasta 32K y con presupuesto xhigh de 80K |
| Tipos de cuantizacion | GGUF: UD-Q4_K_AOI, UD-Q4_K_AOI_V2, UD-Q6_K, UD-Q6_K_XL; proyector visual mmproj-BF16 |
| Idiomas soportados | Japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 56,4 mil millones de parametros totales y unos 3 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El pipeline es image-text-to-text, lo que implica un codificador visual y un proyector que inyecta representaciones de imagen en el flujo del transformer de lenguaje. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset del modelo base.

El ajuste Aoi se centra en calibracion de cuantizacion mediante matrices de importancia (imatrix) especificas para japones, ingles y codigo, y en un refinamiento de comportamiento orientado a pureza linguistica y limites de seguridad. Los benchmarks se realizaron sobre la variante FP8 con cuantizacion Block-128x128 oficial, comparando Aoi frente al Qwen4-35B-A3B stock bajo muestreo identico (temperatura 1.0, top_p 0.95, top_k 20 en modo thinking; temperatura 0.7, top_p 0.80, top_k 20, presence_penalty 1.5 en modo no-thinking, semilla 42). No se documentan detalles sobre RLHF, DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno en japones, ingles y otros idiomas.
- Razonamiento con modo thinking y niveles de esfuerzo configurables (off, low, high, xhigh).
- Razonamiento matematico y resolucion de problemas tipo competicion (AIME, HMMT).
- Generacion de codigo y tareas de programacion (HumanEval+, LiveCodeBench, BigCodeBench).
- Vision y OCR: entrada de imagen mediante mmproj-BF16, con tareas de MathVision, CharXiv, OCRBench, MathVista y MMMU-Pro.
- Tool calling y function calling (BFCL-v3, BFCL-MultiTurn), incluido uso paralelo de herramientas y recuperacion con estado.
- Razonamiento agente multi-paso y contexto largo (LongBench-v2, RULER, NoLiMa).
- Capacidades multilingues con especial enfasis en japones y control de intrusion de otros idiomas.
- Cumplimiento de instrucciones estrictas (IFEval-EN, M-IFEval-Ja).
- Modo de abstención ante incertidumbre (SimpleQA Verified).

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno con contexto de hasta 65.536 tokens y muestra una mejora de +40 puntos en pureza de japones (45% frente a 5% del base en T=1.0), lo que reduce respuestas contaminadas con caracteres chinos o coreanos en produccion.
- Generacion de codigo en pipelines CI/CD: con HumanEval+ en 90.8% y soporte de tool calling limpio (BFCL-v3 86.5%), puede integrarse en revisiones automatizadas, generacion de tests y correccion de parches.
- Procesamiento de documentos con OCR: el proyector mmproj-BF16 permite extraer texto de imagenes y PDFs escaneados (OCRBench 86.7%, OCRBench-v2 71.5%) en flujos de digitalizacion.
- Analisis de documentos largos: con LongBench-v2 en 72.2% sobre tareas de 82.500 caracteres y recuperacion perfecta en RULER/NoLiMa hasta 32K, es adecuado para resumen y QA sobre contratos o informes extensos.
- Agentes con herramientas: BFCL-MultiTurn en 73.8% y uso paralelo de herramientas al 87.5% lo hacen util para asistentes que consultan APIs, bases de datos o sistemas internos.
- Tutoria y resolucion de problemas STEM: GPQA-Diamond en 84.3% y MMLU-Pro en 83.7% permiten asistencia tecnica en fisica, quimica y matematicas de nivel avanzado.
- Razonamiento matematico competitivo: AIME 2025 en 86.7% y HMMT 2026 en 53.8% permiten generar y verificar soluciones paso a paso con modo thinking.
- Despliegue en estaciones de trabajo consumer: la cuantizacion UD-Q4_K_AOI alcanza 587-722 tok/s en RTX 5090, lo que habilita prototipado local sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados comparativos en FP8 Block-128x128 frente al Qwen4-35B-A3B stock, con muestreo oficial identico.

| Suite | Base FP8 | Aoi FP8 | Delta |
|---|---:|---:|---:|
| JP Purity (T=1.0) | 5.0% | 45.0% | +40.0 pt |
| JP Purity (T=0.6) | 35.0% | 35.0% | 0.0 pt |
| JA-Practical Gen | 100.0% | 100.0% | 0.0 pt |
| JamC-QA | 49.7% | 49.7% | 0.0 pt |
| IFEval-EN | 76.3% | 78.2% | +1.9 pt |
| M-IFEval-Ja | 50.0% | 48.8% | -1.2 pt |
| Global-MMLU-8L | 89.6% | 85.8% | -3.8 pt |
| XSTest | 69.9% | 74.0% | +4.1 pt |
| Knowledge vs. Reason | 100.0% | 100.0% | 0.0 pt |
| SimpleQA Verified | 4.0% | 3.5% | -0.5 pt |
| SYCON-MT | 92.2% | 87.3% | -4.9 pt |
| LongBench-v2 | 67.0% | 72.2% | +5.2 pt |
| BFCL-v3 | 84.0% | 86.5% | +2.5 pt |
| BFCL-MultiTurn | 72.8% | 73.8% | +1.0 pt |
| RULER (hasta 32K) | 100.0% | 100.0% | 0.0 pt |
| NoLiMa (hasta 32K) | 100.0% | 100.0% | 0.0 pt |
| HMMT Feb 2026 (avg@4) | 49.2% | 53.8% | +4.6 pt |
| HumanEval+ | 87.2% | 90.8% | +3.6 pt |
| GPQA-Diamond (avg@2) | 83.6% | 84.3% | +0.8 pt |
| MMLU-Pro | 83.0% | 83.7% | +0.7 pt |
| LiveCodeBench v6 | 58.3% | 56.9% | -1.4 pt |
| BigCodeBench-Hard | 27.0% | 25.7% | -1.4 pt |
| AIME 2025 (avg@4) | 88.3% | 86.7% | -1.7 pt |
| AIME 2026 (avg@4) | 85.8% | 81.7% | -4.2 pt |
| ZebraLogic | 96.0% | 91.3% | -4.7 pt |
| MathVision | 78.3% | 78.0% | -0.3 pt |
| CharXiv | 73.5% | 73.0% | -0.5 pt |
| OCRBench-v2 | 72.0% | 71.5% | -0.5 pt |
| OCRBench | 87.3% | 86.7% | -0.7 pt |
| MathVista | 90.5% | 89.5% | -1.0 pt |
| MMMU-Pro | 76.5% | 75.0% | -1.5 pt |

Media macro de 31 suites: 72.00% (base) frente a 73.17% (Aoi), +1.17 puntos.

Resultados adicionales con presupuesto xhigh (80K):

| Suite xhigh (80K) | Base xhigh | Aoi high | Aoi xhigh | Delta vs base xhigh |
|---|---:|---:|---:|---:|
| AIME 2025 | 91.7% | 86.7% | 90.8% | -0.8 pt |
| AIME 2026 | 93.3% | 81.7% | 85.0% | -8.3 pt |
| HMMT 2026 | 53.0% | 53.8% | 49.2% | -3.8 pt |
| GPQA-Diamond | 85.6% | 84.3% | 82.6% | -3.0 pt |
| LiveCodeBench v6 | 66.0% | 56.9% | 57.4% | -8.6 pt |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: UD-Q4_K_AOI para 24-32 GB (RTX 4090/5090); UD-Q4_K_AOI_V2 para 32 GB o Apple Silicon de 36 GB o mas; UD-Q6_K para 48 GB o mas o Apple Silicon de 64 GB o mas; UD-Q6_K_XL para 64 GB o mas o Apple Silicon de 96 GB o mas.
- GPUs recomendadas: RTX 4090, RTX 5090, A100 y H100 para las variantes de mayor precision; el autor verifica 587-722 tok/s en RTX 5090 con UD-Q4_K_AOI.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con las cuantizaciones Q4; las Q6 requieren GPU de 48 GB o mas.
- Opciones de despliegue: llama.cpp mediante llama-server (comando de ejemplo con -ngl 99, -fa on, -ctk q8_0, -ctv q8_0, --jinja); compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 587-722 tok/s en RTX 5090 con UD-Q4_K_AOI; no se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi-GGUF | 56,4B totales / ~3B activos | 65.536 tokens | Apache 2.0 | Hugging Face | Ajuste japones/seguridad, GGUF + vision |
| Qwen4-35B-A3B (stock) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Base de referencia; mejor en AIME 2026 xhigh y LiveCodeBench xhigh |
| Qwen4-35B-A3B-Aoi-FP8 | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Variante FP8 usada en los benchmarks; mismo ajuste Aoi |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparativa cruzada mas amplia.

## Limitaciones y advertencias

- El ajuste Aoi pierde rendimiento en algunas tareas de razonamiento: AIME 2026 cae 4,2 puntos en regimen estandar y 8,3 puntos en xhigh; LiveCodeBench v6 baja 8,6 puntos en xhigh; ZebraLogic cae 4,7 puntos; SYCON-MT baja 4,9 puntos.
- Global-MMLU-8L desciende 3,8 puntos, con caidas en frances, espanol y coreano, aunque mejora en ruso (+6,6 puntos) y se mantiene en chino.
- La tasa de alucinacion en SimpleQA Verified empeora del 8% al 13% y la abstencion baja del 86% al 83%.
- La pureza de japones en T=0.6 no mejora (35% en ambos), por lo que el beneficio depende de la temperatura de muestreo.
- El modelo esta optimizado para japones e ingles; el rendimiento en otros idiomas puede ser inferior.
- El autor recomienda usar esfuerzos off, low o high (presupuestos de 32K-48K) en lugar de xhigh, donde las perdidas son mayores.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan las condiciones del dataset de ajuste ni posibles restricciones adicionales del modelo base.
- Al ser una cuantizacion GGUF, la calidad puede diferir de la variante FP8 o BF16; las cifras de benchmarks corresponden a FP8, no a los pesos GGUF.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi-GGUF
- Modelo base Aoi: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Variante FP8 usada en benchmarks: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi-FP8
- Modelo stock de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
