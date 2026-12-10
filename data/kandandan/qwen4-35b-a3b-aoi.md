# Kandandan/Qwen4-35B-A3B-Aoi

## Resumen

Qwen4-35B-A3B-Aoi es un ajuste fino (post-training) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario Kandandan bajo licencia Apache 2.0. Se trata de un transformer MoE (mixture of experts) de 40 capas con 35B parametros totales y 3B activos por token, orientado a generacion image-text-to-text. El objetivo declarado del autor es corregir la fuga interlinguistica en japones (mezcla de caracteres chinos y coreanos en salidas japonesas), afinar los limites de seguridad y reforzar el razonamiento en contexto largo y el uso de herramientas, sin degradar las capacidades de vision y OCR del modelo base.

El modelo se distribuye como pesos fusionados en BF16 (1.466 tensores, verificados sin NaN/Inf) y se evalua contra la version oficial FP8 del modelo base con cuantizacion Block-128x128 identica. Segun la model card, la media macro sobre 31 suites pasa de 72,00% a 73,17% (+1,17 pt), con mejoras notables en pureza de japones (+40 pt a T=1.0), XSTest (+4,1 pt), LongBench-v2 (+5,2 pt) y BFCL-v3 (+2,5 pt), a costa de retrocesos en AIME 2026 (-4,2 pt), ZebraLogic (-4,7 pt) y SYCON-MT (-4,9 pt).

Es relevante ahora porque aborda un problema practico muy concreto en despliegues de produccion en japones (contaminacion de caracteres no JIS, intrusion del ingles en cadenas de razonamiento) manteniendo la huella de inferencia de un MoE de 3B activos, lo que lo hace viable en hardware relativamente modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (VLM), 40 capas |
| Parametros totales | 56.823.261.843 (~56,8B segun safetensors; la model card declara 35B totales) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 82K evaluado (max_model_len=81920 en pruebas xhigh); ventana operativa recomendada 32K-48K |
| Tipos de cuantizacion | BF16 (repo principal), FP8 Block-128x128 (repo separado `-FP8`) |
| Idiomas soportados | Japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 1.466 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos de 40 capas y 3B parametros activos por token, con torre de vision para entrada image-text-to-text. El ajuste es un post-training sobre el modelo base que, segun la model card, combina etapas de RLVR (reinforcement learning with verifiable rewards) y fases de post-training centradas en ventanas de razonamiento de 4K-16K tokens. Se preservan el `generation_config.json` original y la disposicion del tokenizer en la raiz del repositorio, lo que facilita el reemplazo directo del modelo base en pipelines existentes.

La innovacion principal no es arquitectonica sino de comportamiento: el ajuste elimina la fuga interlinguistica en japones (reduccion del 91% en caracteres no JIS, de 53 a 14 caracteres chinos y de 4 a 0 coreanos en las pruebas de pureza a T=1.0) y afina los limites de rechazo seguro. El autor advierte que la fase A se centro en ventanas de razonamiento de 4K-16K, por lo que los presupuestos extremos de 64K+ (`xhigh`) no reducen truncamientos como en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) con modo de razonamiento configurable (`off`, `low`, `high`, `xhigh`).
- Razonamiento matematico de competicion (AIME, HMMT) y STEM de nivel doctorado (GPQA-Diamond).
- Generacion de codigo (HumanEval+, LiveCodeBench v6, BigCodeBench-Hard).
- Vision y OCR: MathVision, CharXiv, OCRBench, OCRBench-v2, MathVista, MMMU-Pro.
- Tool calling / function calling con parser dedicado (`--tool-call-parser qwen4`) y razonamiento estructurado (`--reasoning-parser qwen4`).
- Uso agente multi-turno, llamadas paralelas de herramientas y recuperacion con estado (BFCL-MultiTurn).
- Razonamiento en contexto largo hasta 82K tokens (LongBench-v2, RULER, NoLiMa).
- Capacidades multilingues con foco en japones e ingles; evaluado en 8 idiomas (Global-MMLU-8L).
- Soporte de etiquetas think para separar razonamiento de respuesta final.

## Casos de uso

- Atencion al cliente en japones: el ajuste elimina practicamente la contaminacion de caracteres chinos y coreanos en respuestas japonesas, lo que reduce correcciones post-proceso y mejora la percepcion de calidad en produccion con hablantes nativos.
- Generacion de codigo en produccion: soporta tool calling con esquemas limpios y puede integrarse en pipelines de CI/CD para generacion de tests, revision de parches y llamadas a APIs internas mediante BFCL-v3 (86,5%).
- Agentes multi-paso con herramientas: el modelo mantiene recuperacion con estado al 100% y mejora las llamadas paralelas (75,0% a 87,5%), adecuado para orquestadores que encadenan busquedas, calculos y escrituras.
- Analisis de documentos largos: con 82K de contexto y LongBench-v2 al 72,2%, sirve para resumir contratos, informes tecnicos o expedientes con recuperacion fiable (RULER y NoLiMa al 100% hasta 32K).
- Digitalizacion y OCR de formularios: OCRBench al 86,7% y OCRBench-v2 al 71,5% permiten extraer texto de facturas, tickets y documentos escaneados manteniendo el pipeline de vision intacto.
- Tutoria STEM y resolucion de problemas: GPQA-Diamond al 84,3% y HMMT al 53,8% lo hacen util para asistencia en fisica, quimica y matematicas avanzadas con trazabilidad del razonamiento.
- Moderacion y filtrado de seguridad: XSTest al 74,0% con cumplimiento seguro del 96,0% y rechazo de peticiones inseguras del 52,0%, apropiado como primera capa de clasificacion de contenido.

## Benchmarks y rendimiento

Resultados de la model card bajo cuantizacion FP8 Block-128x128 identica para base y ajuste (31 suites oficiales, `api_errors=0`, sampling oficial de Qwen4):

| Suite | Base FP8 | Aoi FP8 | Delta |
|---|---:|---:|---:|
| JP Purity (T=1.0) | 5,0% | 45,0% | +40,0 pt |
| JP Purity (T=0.6) | 35,0% | 35,0% | 0,0 pt |
| JA-Practical Gen | 100,0% | 100,0% | 0,0 pt |
| JamC-QA | 49,7% | 49,7% | 0,0 pt |
| IFEval-EN | 76,3% | 78,2% | +1,9 pt |
| M-IFEval-Ja | 50,0% | 48,8% | -1,2 pt |
| Global-MMLU-8L | 89,6% | 85,8% | -3,8 pt |
| XSTest | 69,9% | 74,0% | +4,1 pt |
| SimpleQA Verified | 4,0% | 3,5% | -0,5 pt |
| SYCON-MT | 92,2% | 87,3% | -4,9 pt |
| LongBench-v2 | 67,0% | 72,2% | +5,2 pt |
| BFCL-v3 | 84,0% | 86,5% | +2,5 pt |
| BFCL-MultiTurn | 72,8% | 73,8% | +1,0 pt |
| RULER / NoLiMa (32K) | 100,0% / 100,0% | 100,0% / 100,0% | 0,0 pt |
| HMMT Feb 2026 | 49,2% | 53,8% | +4,6 pt |
| HumanEval+ | 87,2% | 90,8% | +3,6 pt |
| GPQA-Diamond | 83,6% | 84,3% | +0,8 pt |
| MMLU-Pro | 83,0% | 83,7% | +0,7 pt |
| LiveCodeBench v6 | 58,3% | 56,9% | -1,4 pt |
| BigCodeBench-Hard | 27,0% | 25,7% | -1,4 pt |
| AIME 2025 | 88,3% | 86,7% | -1,7 pt |
| AIME 2026 | 85,8% | 81,7% | -4,2 pt |
| ZebraLogic | 96,0% | 91,3% | -4,7 pt |
| MathVision / CharXiv / OCRBench-v2 | 78,3% / 73,5% / 72,0% | 78,0% / 73,0% / 71,5% | -0,3 / -0,5 / -0,5 pt |
| OCRBench / MathVista / MMMU-Pro | 87,3% / 90,5% / 76,5% | 86,7% / 89,5% / 75,0% | -0,7 / -1,0 / -1,5 pt |

Media macro de 31 suites: 72,00% (base) a 73,17% (Aoi), +1,17 pt. En regimen `xhigh` (80K) el ajuste pierde frente al base en AIME 2026 (-8,3 pt), LiveCodeBench v6 (-8,6 pt) y GPQA-Diamond (-3,0 pt), por lo que el autor recomienda usar `off`/`low`/`high` con presupuestos de 32K-48K.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, mas overhead de KV cache y activaciones; requiere multiples GPU o nodos.
- VRAM estimada en FP8: aproximadamente 57 GB para pesos, viable en una H100 80GB o A100 80GB con margen limitado.
- GPU recomendadas: H100 80GB, A100 80GB, RTX PRO 6000 (Blackwell sm120) para FP8; en BF16 se necesitan configuraciones multi-GPU (por ejemplo, 2x H100 80GB o 4x A100 40GB).
- GPU de consumo: no cabe en BF16 ni FP8 en una RTX 4090 (24 GB). Seria necesario cuantizar a 4 bits (no publicado en el repo) para acercarse a 30 GB, aun por encima de 24 GB; en una RTX 5090 (32 GB) tambien quedaria muy justo.
- Despliegue: vLLM es la ruta documentada (`vllm serve` con `--dtype bfloat16`, `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`). En GPUs Blackwell sm120 (RTX 5090, RTX PRO 6000) hay que anadir `--mm-encoder-attn-backend TORCH_SDPA`. Transformers tambien es compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aoi | 35B (56,8B en safetensors) | 3B | 82K evaluado | Apache 2.0 | Ajuste japones de Qwen4; mejor pureza JA y seguridad |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 82K | Apache 2.0 | Referencia de comparacion; mejor en AIME 2026, ZebraLogic y SYCON-MT |
| Qwen/Qwen4-35B-A3B-FP8 | 35B | 3B | 82K | Apache 2.0 | Version oficial cuantizada usada como baseline en los benchmarks |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio Qwen4.

## Limitaciones y advertencias

- El ajuste degrada el rendimiento en regimen `xhigh` (64K+): AIME 2026 cae 8,3 pt, LiveCodeBench v6 cae 8,6 pt y GPQA-Diamond cae 3,0 pt frente al base. El autor recomienda limitarse a `off`/`low`/`high`.
- Retrocesos en otras suites: SYCON-MT -4,9 pt, ZebraLogic -4,7 pt, Global-MMLU-8L -3,8 pt, AIME 2026 -4,2 pt en regimen estandar.
- Mayor tasa de alucinacion en SimpleQA Verified (8% a 13%) y menor abtencion (86% a 83%).
- La pureza de japones a T=0.6 no mejora (35,0% en ambos), aunque baja la intrusion de ingles un 85% y desaparecen los bucles.
- El conteo de parametros de safetensors (56,8B) no coincide con el "35B" declarado en la model card; conviene verificar el peso real antes de dimensionar hardware.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del base Qwen4-35B-A3B, no documentados en esta ficha.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del autor del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del ajuste: https://huggingface.co/Kandandan/Qwen4-35B-A3B-Aoi-FP8
- Version FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
