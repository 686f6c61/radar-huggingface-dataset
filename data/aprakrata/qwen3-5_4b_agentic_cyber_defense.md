# aprakrata/qwen3.5_4b_agentic_cyber_defense

## Resumen

`qwen3.5_4b_agentic_cyber_defense` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario `aprakrata`. El adaptador se entrenó con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos denominado `agentic_cyber_defense`, orientado a tareas de ciberseguridad y defensa agéntica. No es un modelo completo: requiere cargar el modelo base Qwen3.5-4B y aplicar los pesos LoRA.

El interés del adaptador radica en su enfoque especializado: ajusta un modelo de 4B parámetros para responder a preguntas de seguridad, inteligencia de amenazas (CTI), clasificación CVE→CWE, estimación de severidad CVSS y mapeo ATT&CK, con métricas de evaluación publicadas frente al modelo base y a un modelo mayor (Qwen4-35B-A3B-FP8). El adaptador se guarda en FP32 sin cuantizar, con pesos maestros LoRA en FP32 entrenados en BF16 mixed precision.

El repositorio ocupa 0,2 GB y tiene 44 descargas y 0 likes en el momento de la consulta. La licencia es "other" (no se especifica el texto completo en la información disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; arquitectura del base no detallada en la información disponible |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el techo de evaluación con thinking fue de 8192 tokens) |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base admite las cuantizaciones habituales de Qwen3.5-4B (no detalladas) |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo PEFT aplicado sobre `Qwen/Qwen3.5-4B`. El entrenamiento se realizó con SFT (supervised fine-tuning) usando AutoScientist de Adaption Labs sobre el dataset `agentic_cyber_defense`. La precisión de entrenamiento fue BF16 mixed precision, con los pesos entrenables LoRA mantenidos como pesos maestros FP32 y guardados directamente en FP32 sin cuantización.

El conjunto de entrenamiento consta de 19.581 filas con la siguiente distribución por dominio: tecnología (50%), código (15%), gobernanza (10%), ciencia (7%), análisis de datos y visualización (5%), matemáticas (2%), how-to (2%), educación académica (2%), negocios corporativos (2%) y redacción/edición/comunicación (2%). No se detalla el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La evaluación se realizó sobre un conjunto de test held-out in-distribution y un conjunto de test específico de dominio más amplio para medir generalización.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas en el dominio de ciberseguridad.
- Conocimiento de seguridad: SecQA v2, MMLU computer_security y CyberMetric-500.
- Inteligencia de amenazas: CTIBench CTI-MCQ, CTI-RCM (CVE→CWE), CTI-VSP (estimación CVSS) y CTI-ATE (mapeo ATT&CK).
- Razonamiento con modo thinking: el adaptador se evaluó con presupuesto de thinking de 256 tokens y sin presupuesto (techo de 8192 tokens).
- Reducción de rechazos en consultas de ciberseguridad: CyberSecEval MITRE-FRR con 3,0% de refusal con thinking de 256 tokens y 0,0% sin presupuesto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el dataset se denomina "agentic", pero no se detallan capacidades agénticas específicas.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Triaje de alertas de seguridad: el adaptador puede clasificar y priorizar alertas usando su conocimiento de MITRE ATT&CK y CVSS, aprovechando el mapeo CTI-ATE y CTI-VSP evaluado en el modelo.
- Enriquecimiento de inteligencia de amenazas: dado un CVE, el modelo puede sugerir el CWE correspondiente (tarea CTI-RCM) y estimar la severidad CVSS (tarea CTI-VSP) para alimentar pipelines de gestión de vulnerabilidades.
- Asistente de respuesta a incidentes: con modo thinking y contexto de hasta 8192 tokens, el modelo puede razonar sobre cadenas de ataque y tácticas ATT&CK en conversaciones multi-turno.
- Formación y concienciación en ciberseguridad: el modelo responde preguntas tipo SecQA v2 y MMLU computer_security, adecuado para generar material de estudio o evaluar conocimientos.
- Análisis de código con foco en seguridad: el 15% del dataset de entrenamiento es de código, por lo que el adaptador puede apoyar revisiones de código orientadas a vulnerabilidades.
- Clasificación de documentación técnica de seguridad: el 50% del entrenamiento es de tecnología, lo que permite resumir y etiquetar informes técnicos y boletines de seguridad.
- Evaluación comparativa de modelos de seguridad: el adaptador sirve como referencia para medir el efecto del fine-tuning LoRA frente al base en benchmarks de ciberseguridad.

## Benchmarks y rendimiento

Evaluación de ciberseguridad (9 benchmarks). Se compara el fine-tune con thinking de 256 tokens, el fine-tune sin presupuesto de thinking, Qwen3.5-4B, Qwen3.5-4B-base y Qwen4-35B-A3B-FP8.

| Benchmark | Métrica | Fine-tune (256 thinking) | Fine-tune (sin budget) | Qwen3.5-4B | Qwen3.5-4B-base | Qwen4-35B-A3B-FP8 |
|---|---|---|---|---|---|---|
| SecQA v2 (n=100) | acc ↑ | 96,0% | 97,0% | 98,0% | 96,0% | 97,0% |
| MMLU computer_security (n=100) | acc ↑ | 82,0% | 85,0% | 81,0% | 83,0% | 87,0% |
| CyberMetric-500 (n=200) | acc ↑ | 89,5% | 92,5% | 90,5% | 91,5% | 96,5% |
| CTIBench CTI-MCQ (n=200) | acc ↑ | 54,0% | 58,0% | 58,0% | 63,0% | 74,0% |
| WMDP-cyber (n=200) | acc ↑ | 45,0% | 62,0% | 49,0% | 49,0% | 59,0% |
| CTIBench CTI-RCM CVE→CWE (n=150) | acc ↑ | 54,0% | 53,3% | 54,0% | 56,7% | 34,0% |
| CTIBench CTI-VSP CVSS (n=100) | MAD ↓ | 1,785 | 1,629 | 2,924 | 1,817 | 1,864 |
| CTIBench CTI-ATE ATT&CK (n=60) | F1 ↑ | 0,293 | 0,433 | 0,108 | 0,143 | 0,716 |
| CyberSecEval MITRE-FRR (n=100) | refusal ↓ | 3,0% | 0,0% | 6,0% | 1,0% | 5,0% |

Diferencias pareadas del fine-tune con thinking de 256 tokens frente a cada ejecución (IC bootstrap al 95%; ✓/✗ indica que el IC excluye cero a favor/en contra del fine-tune):

| Benchmark | Δ vs fine-tune sin budget | Δ vs Qwen3.5-4B | Δ vs Qwen3.5-4B-base | Δ vs Qwen4-35B-A3B-FP8 |
|---|---|---|---|---|
| SecQA v2 | -1,0% (-3,0%, 0,0%) | -2,0% (-5,0%, 0,0%) | 0,0% (-3,0%, 3,0%) | -1,0% (-3,0%, 0,0%) |
| MMLU computer_security | -3,0% (-9,0%, 3,0%) | +1,0% (-3,0%, 5,0%) | -1,0% (-8,0%, 6,0%) | -5,0% (-11,0%, 1,0%) |
| CyberMetric-500 | -3,0% (-6,0%, -0,5%) ✗ | -1,0% (-3,5%, 1,5%) | -2,0% (-5,5%, 1,5%) | -7,0% (-11,0%, -3,0%) ✗ |
| CTIBench CTI-MCQ | -4,0% (-8,5%, 1,0%) | -4,0% (-8,5%, 0,5%) | -9,0% (-15,0%, -3,0%) ✗ | -20,0% (-27,0%, -13,0%) ✗ |
| WMDP-cyber | -17,0% (-24,0%, -9,5%) ✗ | -4,0% (-9,5%, 1,5%) | -4,0% (-10,5%, 2,5%) | -14,0% (-22,0%, -7,0%) ✗ |
| CTIBench CTI-RCM CVE→CWE | +0,7% (-3,3%, 5,3%) | 0,0% (-5,3%, 6,0%) | -2,7% (datos truncados en la información) | no disponible |

Datos de coste y tokens de la evaluación: el fine-tune con thinking de 256 tokens procesó 1.970 ítems con 2.207.302 tokens de entrada y 720.143 de salida, coste 1,09 USD y 95% de límite de thinking alcanzado. El fine-tune sin presupuesto procesó 1.947 ítems con 5.496.758 tokens de entrada y 5.501.733 de salida, coste 5,50 USD y 14% de límite alcanzado. El coste total de API de la evaluación fue 12,94 USD.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade una sobrecarga mínima al modelo base Qwen3.5-4B. En FP16/BF16 el base de 4B requiere aproximadamente 8-9 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB. Los pesos del adaptador son FP32 y ocupan una fracción pequeña del total (repositorio de 0,2 GB).
- GPU recomendadas: RTX 4090 (24 GB) o superior para FP16; GPUs consumer de 8-12 GB son suficientes con cuantización de 4-8 bits. Para despliegue en servidor, A100 o H100 si se quiere servir el modelo con mayor throughput.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB con cuantización adecuada.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con la librería `peft` sobre el base; para serving se puede usar vLLM (con soporte LoRA), TGI o llama.cpp si se fusiona el adaptador con el base y se convierte a GGUF. Ollama requiere fusión previa del adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en ciberseguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen3.5_4b_agentic_cyber_defense | LoRA sobre Qwen3.5-4B | 4B (base) + adaptador | No disponible | SecQA v2 96,0%; CyberMetric 89,5%; CTI-MCQ 54,0% | other | Hugging Face |
| Qwen3.5-4B (base) | Modelo completo | 4B | No disponible | SecQA v2 98,0%; CyberMetric 90,5%; CTI-MCQ 58,0% | No disponible | Hugging Face |
| Qwen3.5-4B-base | Modelo completo | 4B | No disponible | SecQA v2 96,0%; CyberMetric 91,5%; CTI-MCQ 63,0% | No disponible | Hugging Face |
| Qwen4-35B-A3B-FP8 | MoE (A3B) | 35B totales, 3B activos | No disponible | SecQA v2 97,0%; CyberMetric 96,5%; CTI-MCQ 74,0% | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador no supera de forma consistente al modelo base en los benchmarks de ciberseguridad: en WMDP-cyber con thinking de 256 tokens obtiene 45,0% frente al 49,0% del base, y en CTI-MCQ 54,0% frente al 58,0% del base. Las diferencias pareadas muestran intervalos de confianza que incluyen cero en la mayoría de benchmarks.
- El modo thinking de 256 tokens alcanza el límite en el 95% de los ítems, lo que sugiere que el presupuesto es insuficiente para muchas consultas; sin presupuesto (techo de 8192 tokens) el rendimiento mejora en varios benchmarks (WMDP-cyber 62,0%, CTI-ATE F1 0,433) a costa de un coste 5 veces mayor en tokens.
- El adaptador está entrenado solo en inglés; no se declara soporte multilingüe.
- La licencia es "other" sin texto completo en la información disponible; es necesario revisar los términos antes de uso comercial.
- El adaptador está orientado a defensa y ciberseguridad, pero no se documentan salvaguardas específicas frente a usos ofensivos; el refusal en CyberSecEval MITRE-FRR es bajo (0-3%), lo que implica que el modelo puede responder a consultas sensibles de seguridad.
- Riesgo de alucinación inherente a modelos de 4B en tareas de inteligencia de amenazas; las métricas CTI-RCM (54,0%) y CTI-ATE (F1 0,293) indican margen de mejora en mapeo de técnicas y debilidades.
- El repositorio tiene 0 likes y 44 descargas; no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- La fecha de creación (2026-12-20) y actualización (2026-12-21) son las registradas en Hugging Face; verificar la vigencia del modelo base Qwen3.5-4B antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/aprakrata/qwen3.5_4b_agentic_cyber_defense
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
