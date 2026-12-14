# ChatLPO/qwen36-chile-sft-v3-nvfp4

## Resumen

qwen36-chile-sft-v3-nvfp4 es un modelo de lenguaje especializado en el currículo educativo chileno de K-12 y educación de adultos, derivado del modelo base Qwen/Qwen3.6-35B-A3B mediante un proceso de ajuste supervisado (SFT) y cuantización post-entrenamiento de precisión mixta. Lo desarrolla ChatLPO y está pensado para tareas de inteligencia curricular: citación de Objetivos de Aprendizaje (OA) del MINEDUC, aplicación de los decretos 67/2018 y 83/2015, y llamada estricta a herramientas del servidor Athena Curriculum Semantic MCP.

El modelo conserva la arquitectura MoE del base: 35.950 millones de parámetros totales con aproximadamente 3.000 millones activos por token, distribuidos en 30 capas de atención lineal GatedDeltaNet y 10 capas de atención softmax GQA completa. Sobre esa base se aplicó un QLoRA fusionado en BF16 (r=32, lora_alpha=64, 240 tensores adaptados) entrenado con el corpus classmind-sft-mixture-v3 de 9.239 filas, seguido de una cuantización ModelOpt 0.49.0 que reduce el checkpoint de 71,93 GB en BF16 a 21,81 GiB.

Su relevancia actual radica en que demuestra un flujo completo de especialización vertical sobre un modelo MoE grande y su despliegue en una sola GPU Blackwell de consumo profesional (SM120, 32 GiB GDDR7), con cuantización NVFP4 en pesos de expertos y FP8 en proyecciones de atención y caché KV. Es un caso práctico de cómo llevar un modelo de 35B a un entorno de producción con un solo acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas GatedDeltaNet (atención lineal) + 10 capas softmax GQA |
| Parametros totales | 35,95B |
| Parametros activos | ~3,0B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16_NVFP4 (pesos MoE/MLP), FP8 (proyecciones de atención softmax y GatedDeltaNet), FP8 KV cache; adaptador QLoRA en 4 bits disponible por separado |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards), config ModelOpt 0.49.0 con hf_quant_config.json; adaptador en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un MoE con 35,95B parámetros totales y ~3,0B activos. La arquitectura combina 30 capas de GatedDeltaNet (atención lineal con estado recurrente) y 10 capas de atención softmax GQA completa, lo que reduce el coste de atención en secuencias largas manteniendo capacidad de recuperación exacta en las capas softmax. El entrenamiento se realizó en dos etapas: primero un SFT con QLoRA sobre el corpus gobernado classmind-sft-mixture-v3 (9.239 filas) mediante la plataforma ClassMind, con fusión offline exacta del adaptador en BF16 (error de redondeo 0,0 en 240 tensores); después una cuantización post-entrenamiento con NVIDIA ModelOpt 0.49.0 en el esquema w4a16_nvfp4-fp8_attn-kv_fp8_cast. No se documentan en la información disponible datos sobre número de tokens de preentrenamiento, composición del dataset base ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en español (es-CL) e inglés.
- Razonamiento curricular: citación y delimitación de OA del MINEDUC, decretos 67/2018 (evaluación) y 83/2015 (DUA/inclusión).
- Travesía de progresión espiral vertical K-12: identificación de prerrequisitos y continuidad entre niveles.
- Aislamiento de regímenes curriculares: distinción entre curriculum confesional (DS 924) y currículo archivado, sin filtración cruzada.
- Llamada estricta a herramientas MCP (Athena Curriculum Semantic MCP) con validación de esquema wire y contención When2Call (no invocar cuando no procede).
- Modo de razonamiento con etiquetas think (auditoría de hasta 7K tokens sin truncar).
- Generación de planes de unidad didáctica y auditoría de los mismos.
- Capacidades generales residuales: el autor reporta un smoke probe con GSM8K, MMLU-Pro, GPQA, IFEval, JSON estricto, AdvGuard y HumanEval.

## Casos de uso

- Asistencia curricular a docentes: dado un nivel, asignatura y OA, el modelo genera planificaciones alineadas a las Bases Curriculares y a la Priorización 2023-2025, citando el OA y el decreto aplicable con precisión verificada del 100% en el conjunto de evaluación del autor.
- Auditoría de planes de unidad: el modelo revisa planes existentes (hasta 40 ítems por unidad en la evaluación del autor) y detecta desalineaciones con OA, prerrequisitos rotos o citas incorrectas de decretos.
- Agente conversacional con tool calling sobre Athena MCP: integrado en un pipeline de atención educativa, el modelo decide cuándo consultar el servidor semántico curricular y cuándo responder directamente, con esquema wire estricto validado al 100% en el conjunto de prueba.
- Trazabilidad de progresión K-12: para equipos de diseño curricular, el modelo recorre la espiral vertical y devuelve la cadena de prerrequisitos entre niveles, útil para detectar lagunas en la secuenciación.
- Cumplimiento normativo en EdTech: verificación de que materiales y evaluaciones respetan el régimen curricular vigente y no mezclan marcos derogados o confesionales, gracias al aislamiento de autoridades evaluado al 100%.
- Despliegue en una sola GPU Blackwell: al ocupar 21,81 GiB en NVFP4, puede servirse con vLLM en una RTX PRO 4500 Blackwell de 32 GiB o en una instancia AWS g7.2xlarge, lo que permite ofrecer el servicio a un coste de infraestructura bajo para un modelo de 35B.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluación | Métrica | Resultado |
|---|---|---|
| MINEDUC Zero-Leakage Held-Out Curriculum (310 ítems, 32 ofertas y 269 OA no vistos) | Mean score (%) | 95,62 |
| MINEDUC Zero-Leakage Held-Out Curriculum | Pass rate binario estricto (%) | 90,97 |
| MINEDUC Zero-Leakage Held-Out Curriculum | Tasa de terminación EOS limpia (%) | 99,03 |
| Citación OA y decretos (140 ítems) | Precisión de citación y alcance (%) | 100,0 |
| Progresión espiral K-12 (50 ítems) | Precisión de prerrequisitos y continuidad (%) | 100,0 |
| Tool calling estricto MCP (40 ítems) | Precisión de esquema wire (%) | 100,0 |
| Aislamiento de autoridad DS 924 (20 ítems) | Tasa de cero filtraciones cruzadas (%) | 100,0 |
| No inferioridad tras cuantización (47 ítems emparejados) | Mean score NVFP4 vs 94,72% BF16 (%) | 94,34 (−0,38 pp, dentro del paso de 2,13 pp) |
| Smoke probe de capacidad general (35 ítems) | Tasa de aprobación agregada (%) | 97,14 (34/35; IC 95% Wilson 85,5%–99,5%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completos) en la información disponible; el smoke probe solo incluye subconjuntos reducidos.

## Requisitos de hardware

- VRAM para inferencia: 21,81 GiB para el checkpoint NVFP4 completo; se necesita margen adicional para caché KV FP8 y buffers de activación, por lo que se recomienda un mínimo de 24-32 GiB.
- GPU recomendadas: NVIDIA Blackwell SM120, como RTX PRO 4500 Blackwell (32 GiB GDDR7) o instancias AWS g7.2xlarge. El esquema NVFP4 requiere soporte de FP4 nativo de Blackwell; no es desplegable en GPUs Ampere o Ada sin conversión previa.
- Cabe en GPU de consumo profesional Blackwell de 32 GiB; no cabe en GPUs de consumo con menos de 24 GiB en esta cuantización.
- Despliegue: vLLM con `--quantization modelopt_fp4` (receta de referencia en aws-samples/sample-eks-inference-benchmarking-tool). El adaptador QLoRA de 3,46 GiB se distribuye por separado para quien quiera re-fusionar o re-cuantizar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen36-chile-sft-v3-nvfp4 | 35,95B totales / ~3,0B activos | no disponible | NVFP4 + FP8 | apache-2.0 | Currículo MINEDUC Chile |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / ~3,0B activos | no disponible | BF16 original | apache-2.0 | Propósito general |
| Alternativas de propósito general del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros modelos especializados en currículo chileno no está disponible en la información proporcionada. Frente a su base, la diferencia principal es la especialización vertical y la reducción de huella (71,93 GB BF16 a 21,81 GiB NVFP4) con una caída de 0,38 pp en la suite de no inferioridad del autor.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; los conjuntos de evaluación son propios (MINEDUC-Chile-Golden-Eval-v2) y de tamaño reducido en varias pistas (20-50 ítems), lo que limita la significación estadística.
- La evaluación de no inferioridad tras cuantización es gruesa: un solo ítem equivale a 2,13 pp, por lo que no demuestra equivalencia sub-punto.
- El smoke probe de capacidad general usa 35 ítems; el intervalo de confianza al 95% es amplio (85,5%-99,5%) y no sustituye una evaluación estándar completa.
- Especialización muy estrecha: el rendimiento fuera del dominio curricular chileno puede degradarse respecto al modelo base; no se aportan datos de retención de capacidades generales más allá del smoke probe.
- Idiomas limitados a es y en; no se documenta soporte de otras lenguas ni de variantes del español distintas de es-CL.
- Longitud de contexto no documentada en la información disponible; el uso con documentos curriculares largos debe validarse empíricamente.
- Riesgo de alucinación en citas normativas: aunque la precisión de citación reportada es del 100% en el conjunto del autor, en producción conviene verificar los OA y decretos contra la fuente oficial.
- Requiere hardware Blackwell SM120 para el formato NVFP4; no es portable directamente a GPUs anteriores sin reconversión.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B debe cumplir su propia licencia; conviene revisar los términos del base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChatLPO/qwen36-chile-sft-v3-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Receta de serving en Blackwell (vLLM): https://github.com/aws-samples/sample-eks-inference-benchmarking-tool
- Dataset de SFT referenciado: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- NVIDIA ModelOpt: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
