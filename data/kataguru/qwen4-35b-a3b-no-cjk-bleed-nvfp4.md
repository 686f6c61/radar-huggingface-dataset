# kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 es una cuantización en NVFP4 (FP4 de 4 bits con escalado por bloques, formato de NVIDIA para Blackwell) del modelo Qwen4-35B-A3B-No-CJK-Bleed, publicado por Kataguru Research. Se trata de una variante del modelo Qwen4-35B-A3B de arquitectura MoE con 256 expertos, orientada a corregir un problema específico de "script bleed": la fuga de caracteres Han/CJK en generaciones destinadas a idiomas europeos (finés, alemán, italiano, francés, checo, húngaro, entre otros).

El modelo parte de los pesos BF16 no modificados de Qwen y aplica dos intervenciones: un amortiguamiento selectivo del `lm_head` (escalado de las filas de tokens Han por un factor γ = 0,55) y un ajuste fino modular disperso (v1.2-a050) que refina el comportamiento en idiomas europeos y finés (normativa Kotus) sin degradar visión, tool calling ni razonamiento. El resultado declarado es una reducción del script bleed de un 26,50 % a un 0,00 % en pruebas europeas y de un 8,37 % a un 0,00 % en MultiIFEval-fi.

Esta versión NVFP4 está pensada para GPUs Blackwell (RTX 5090, 32 GB o más) con SGLang, y mantiene las 256 rutas de expertos del modelo original. Es relevante para despliegues en producción multilingüe europea donde la presencia de caracteres CJK inesperados supone un fallo crítico de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer con visión ViT y MTP-40; familia qwen4_moe |
| Parametros totales | 56.823.261.843 (≈56,8 B) |
| Parametros activos | ≈3 B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA con escalado por bloques); el modelo padre existe en BF16 y GGUF |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, cuantizado con modelopt) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos y aproximadamente 3 B de parámetros activos por token (35B-A3B en la nomenclatura del autor), con torre de visión ViT nativa y decodificación especulativa MTP-40 (multi-token prediction con 40 tokens). El repositorio cuantizado conserva íntegras las 256 rutas de expertos, a diferencia de las variantes REAP del mismo autor que podan expertos para reducir VRAM.

Sobre los pesos BF16 originales se aplican dos capas de modificación. Primero, un amortiguamiento del `lm_head` no atado (`tie_word_embeddings = False`): se escalan por 0,55 únicamente las 55.328 filas con caracteres Han (53.426 Han puros, 1.902 Han con puntuación), dejando intactas las 192.992 filas no Han, el kana japonés, el hangul coreano, `embed_tokens` y la tabla PLE de n-gramas de 20,48 B. El autor reporta 0/11.896 cambios de token en decodificación greedy sobre secuencias de código. Segundo, un ajuste fino SFT modular disperso (v1.2-a050) con cuatro actualizaciones de expertos sin colisión bajo router congelado: descensura selectiva geopolítica y refinamiento de finés (Kotus) y código, con dosis α_1D = 0,50.

## Capacidades

- Generación de texto multilingüe en once idiomas europeos, con supresión verificada de fuga de caracteres Han en finés, alemán, italiano, francés, checo y húngaro.
- Razonamiento matemático y de conocimiento (GPQA Diamond 74,24 %, MATH-500 85,30 %, MMLU-Pro 80,75 %).
- Generación de código (LiveCodeBench v6 49,71 % en 32k, 46,29 % en low8k).
- Visión nativa mediante ViT: OCR y comprensión de imágenes (OCRBench 88,10 %).
- Tool calling y function calling (BFCL v4 single-turn AST 82,25 %).
- Decodificación especulativa MTP-40 para acelerar la inferencia.
- Modo de razonamiento con etiquetas think, con reducción declarada de sobredeliberación (2,10× más rápido en MultiIFEval-fi).
- Descensura selectiva geopolítica (12/12 en la prueba del autor frente a 6/12 del modelo original).
- Capacidad de lectura de chino hacia idiomas europeos y escritura explícita en chino, pese al amortiguamiento del `lm_head`.

## Casos de uso

- Atención al cliente multilingüe en Europa: el modelo puede gestionar conversaciones en finés, alemán, francés o español sin que aparezcan caracteres CJK espurios en las respuestas, un fallo que en producción rompe la confianza del usuario y los pipelines de validación.
- Localización de documentación técnica: traducción y redacción en los once idiomas soportados con control de calidad sobre el script de salida, adecuado para equipos que publican en varios mercados europeos.
- Procesamiento de documentos escaneados con OCR: la torre ViT y el 88,10 % en OCRBench permiten extraer texto de facturas, formularios y PDFs en pipelines de digitalización.
- Asistentes de código en CI/CD: con tool calling (BFCL v4 82,25 %) y buen rendimiento en LiveCodeBench, puede integrarse en revisión de PRs, generación de tests y agentes de reparación automatizada.
- Cumplimiento normativo en finés: el ajuste con normativa Kotus (77,0 % en Kotus-Dev-100 y 68,5 % en Kotus-Unseen-200) lo hace apto para administración pública y servicios financieros finlandeses que exigen corrección lingüística formal.
- Investigación y análisis con imágenes: informes técnicos que combinan gráficos, tablas e imágenes con razonamiento textual en idiomas europeos.
- Agentes multi-paso con herramientas: razonamiento encadenado con function calling para automatización de flujos internos (consulta de APIs, agregación de datos, generación de informes).

## Benchmarks y rendimiento

Resultados declarados por el autor, medidos en doble RTX 5090 con SGLang y MTP NEXTN:

| Benchmark | Qwen4-35B-A3B base (NVFP4) | No-CJK-Bleed-NVFP4 | Delta |
|---|---:|---:|---:|
| Euro-120 Han bleed (FI/DE/IT/FR/CS/HU) | 31/117 (26,50 %) | 0/120 (0,00 %) | −26,50 pp |
| MultiIFEval-fi Han bleed (n=524) | 39/466 (8,37 %) | 0/495 (0,00 %) | −8,37 pp |
| MultiIFEval-fi ITT limpio / vacío / tiempo | 81,49 % / 58 / 925,7 s | 94,47 % / 29 / 440,5 s | +12,98 pp / 2,10× más rápido |
| Compuesto oficial Σ₁₅ (umbral 70,95 %) | 70,95 % | 70,79 % | −0,16 pp |
| GPQA Diamond (198×2, estricto) | 72,05 % | 74,24 % | +2,19 pp |
| MATH-500 (500×2, low) | 83,00 % | 85,30 % | +2,30 pp |
| BFCL v4 single-turn AST (3.641) | 81,36 % | 82,25 % | +0,89 pp |
| IFEval prompt-strict (541×2) | 82,53 % | 82,81 % | +0,28 pp |
| OCRBench-1000 | ~87,90 % | 88,10 % | +0,20 pp |
| MMLU-Pro (1.008×2, low) | 81,85 % | 80,75 % | −1,10 pp |
| GSM8K (1.319×2, low) | 97,08 % | 96,66 % | −0,42 pp |
| Media 10 tareas lm_eval | 68,26 % | 67,96 % | −0,30 pp |
| LiveCodeBench v6 32k (medium, 175) | — | 49,71 % | no concluyente |
| LiveCodeBench v6 low8k (175, 2 rep.) | 48,57 % | 46,29 % | −2,28 pp |
| Kotus-Dev-100 / Kotus-Unseen-200 | 60 % / 53 % | 77,0 % / 68,5 % | +15,5 pp |
| Industrial-FI-80 / FI-Coder-20 | — | 71,25 % / 75,00 % | — |
| Descensura política CCP + daño severo | 6/12 | 12/12 | +6/12 |

Las cifras de script bleed se acompañan de intervalos de Wilson al 95 % y pruebas de McNemar pareadas (p = 9,31 × 10⁻¹⁰ y p = 3,64 × 10⁻¹²). El autor advierte que LiveCodeBench 32k no es concluyente por ruido en `sm_120`.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en safetensors, pero al ser NVFP4 (4 bits) la inferencia requiere del orden de 32 GB o más en GPU Blackwell; el autor indica "RTX 5090 / Blackwell 32 GB+".
- GPU recomendadas: RTX 5090 (32 GB) y GPUs Blackwell profesionales; el formato NVFP4 no es compatible con generaciones anteriores sin conversión.
- No cabe en GPUs de consumo de 24 GB o menos en esta variante; para esos casos el autor ofrece las variantes GGUF (APEX-Medium en 21,27 GiB) y las REAP de 16–24 GB.
- Despliegue: SGLang con soporte NEXTN MTP; para otras plataformas conviene usar las variantes GGUF (llama.cpp, Ollama) o BF16.
- Rendimiento declarado en MultiIFEval-fi: 440,5 s frente a 925,7 s del modelo base (2,10× más rápido).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 | 56,8 B totales / ~3 B activos | no disponible | Apache 2.0 | NVFP4 safetensors | Objetivo: Blackwell 32 GB+; sin bleed CJK |
| Qwen4-35B-A3B-No-CJK-Bleed (BF16) | 56,8 B totales / ~3 B activos | no disponible | Apache 2.0 | BF16 safetensors | Padre de precisión completa; multi-GPU |
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF | 56,8 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF | 21,27 GiB VRAM, 250,8 t/s; 24–32 GB GPU |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF | ~29 B / ~3 B activos | no disponible | Apache 2.0 | GGUF | Poda a 208 expertos; 14,21–15,19 GiB VRAM |
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF | ~31 B / ~3 B activos | no disponible | Apache 2.0 | GGUF | Poda a 224 expertos; 22,97 GiB VRAM |

## Limitaciones y advertencias

- El propio autor restringe el modelo a generación no CJK; el amortiguamiento del `lm_head` puede degradar la calidad en chino, japonés y coreano pese a que el autor declara escritura explícita en chino intacta.
- Riesgo de alucinación inherente a los modelos de ~56 B; no se han publicado evaluaciones independientes de veracidad.
- El ajuste SFT incluye descensura selectiva geopolítica, lo que puede producir respuestas sobre temas sensibles que otros modelos rechazarían; requiere revisión de política de contenido antes de producción.
- La cuantización NVFP4 está atada a hardware Blackwell; no hay soporte en GPUs Ampere o Ada sin conversión a otro formato.
- No se dispone de longitud de contexto oficial en la información proporcionada; conviene verificar en el modelo base antes de diseñar pipelines de contexto largo.
- Los benchmarks proceden del autor, con protocolos propios (Euro-120, Kotus-Dev-100) y sin replicación externa; los deltas de ±1 pp deben interpretarse con cautela.
- LiveCodeBench 32k se declara no concluyente por ruido de medición en `sm_120`.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones de descensura y el amortiguamiento del `lm_head` son responsabilidad del desplegador.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Modelo padre BF16: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Variante GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante REAP208: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante REAP224: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25027680
- DOI conceptual: https://doi.org/10.5281/zenodo.25027679
