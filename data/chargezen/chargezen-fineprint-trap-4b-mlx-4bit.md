# Chargezen/Chargezen-FinePrint-Trap-4B-MLX-4bit

## Resumen

Chargezen-FinePrint-Trap-4B-MLX-4bit es un modelo derivado de Qwen/Qwen3.5-4B, cuantizado a 4 bits y fusionado con un adaptador LoRA para la auditoría automática de cláusulas de contratos comerciales en inglés. Lo desarrolla Chargezen y está orientado a tareas de detección de trampas contractuales (renovación automática, incrementos de precio sin tope, bloqueos unilaterales de IP o terminación) con salida JSON estructurada.

La propuesta técnica combina un hook determinista de hechos contractuales (`[COMPUTED_CONTRACT_FACTS]`) con un ajuste LoRA de rango 24 sobre el modelo base. Según la model card, esto eleva la exactitud multi-campo en el split de test de FinePrintTrapBench-2027 (n = 60 cláusulas) del 40,00 % (base sin adaptar) al 81,67 %, con un 100 % de validez de esquema JSON y sin necesidad de subir borradores confidenciales a la nube.

Es relevante para desarrolladores que necesitan triaje jurídico privado en hardware Apple Silicon: el repositorio ocupa 2,4 GB, se carga con `mlx_lm` y permite inferencia local de baja latencia sobre Macs de la serie M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), cuantizado a 4 bits con grupo de 64 y adaptador LoRA de rango 24 fusionado |
| Parametros totales | 4B (según el nombre del modelo y el modelo base Qwen/Qwen3.5-4B; recuento no verificado por la plataforma) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX, `group_size = 64` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se adapta mediante LoRA de rango 24 entrenado con masked-prompt sobre 480 cláusulas contractuales de entrenamiento, con 100 iteraciones. El proceso de ajuste redujo la pérdida de validación de 1,0980 a 0,0950 (−91,35 %) en 3,31 minutos sobre un Apple M5 Pro con un pico de 6,36 GB de memoria Metal. Después, el delta LoRA en bfloat16 se fusionó en el modelo base y se cuantizó a 4 bits mediante `mlx_lm.convert`, preservando la convención `+1.0` de RMSNorm de MLX.

Los datos de entrenamiento provienen de cláusulas reales de contratos comerciales del dataset Contract Understanding Atticus Dataset (CUAD v1, CC-BY-4.0), extraídas de presentaciones públicas de la SEC EDGAR, junto con el benchmark propio FinePrintTrapBench-2027. No se disponen de datos sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal es el desacoplamiento entre el cálculo determinista de fechas y plazos de preaviso (inyectado como `[COMPUTED_CONTRACT_FACTS]`) y la adaptación de pesos, de modo que cada capa resuelve un modo de fallo distinto: el hook determinista aporta aritmética exacta de días de preaviso (40,00 % → 51,67 % en el brazo B) y el LoRA alinea los umbrales de acción de procurement hasta el 81,67 % en el brazo C.

## Capacidades

- Clasificación de cláusulas contractuales en cuatro categorías: `benign_balanced_clause`, `auto_renewal_notice_trap`, `uncapped_or_floor_price_escalator` y `unilateral_ip_data_or_termination_lock`.
- Cálculo de días de preaviso (`notice_days`) a partir de expresiones temporales en lenguaje natural como "three calendar months" (= 90 días).
- Emisión de veredictos de acción (`PASS_STANDARD`, `FLAG_REDLINE`, `BLOCK_ESCALATE`) alineados con umbrales de procurement empresarial.
- Extracción de topes de incremento de precio (`max_price_increase_pct`), devolviendo `null` cuando no existen o son ilimitados.
- Generación de advertencias en inglés sencillo (`plain_english_warning`) de una sola frase.
- Salida JSON estructurada con 100 % de validez de esquema según la model card.
- Generación de texto conversacional en inglés (`pipeline: text-generation`).
- Soporte de modo thinking desactivable (`enable_thinking=False`).
- Inferencia nativa en Apple Silicon vía MLX.

## Casos de uso

- Triaje de cláusulas de renovación automática: el modelo detecta cláusulas evergreen y calcula los días de preaviso exactos para marcar alertas antes del vencimiento del plazo de cancelación.
- Auditoría previa a la firma en departamentos de compras: se procesan lotes de cláusulas para clasificar el riesgo y priorizar qué contratos requieren redline o escalada a legal.
- Generación de redlines preliminares: la salida `FLAG_REDLINE` con `max_price_increase_pct` permite a los equipos jurídicos preparar modificaciones estándar sin revisión manual íntegra.
- Integración en flujos de contract lifecycle management (CLM): el JSON de salida encaja directamente en pipelines que alimentan CRM, ERP o herramientas de gestión documental.
- Despliegue privado en estaciones de trabajo de bufetes o equipos legales: el modelo corre en local sobre Macs M-series sin enviar borradores confidenciales a APIs externas.
- Filtro previo combinado con un clasificador ligero ONNX: la model card cita `Chargezen/Chargezen-FinePrint-12M-ONNX` (7,888 ms con INT8) como puerta rápida antes del modelo de 4B.
- Demostración interactiva sin egreso de datos: el espacio `Chargezen/FinePrint-AutoRenewal-Trap-Detector` muestra el pipeline completo en navegador.
- Evaluación comparativa de contratos en investigación jurídica: el modelo sirve para reproducir los resultados del benchmark FinePrintTrapBench-2027 sobre cláusulas individuales.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el split de test disjunto de FinePrintTrapBench-2027 (n = 60, temperatura 0,0):

| Brazo de ablación | Validez de esquema JSON | Exactitud multi-campo (trap_class + action + notice_days) | Mejora vs. brazo A (IC bootstrap 95 %) | McNemar exacto p vs. brazo C |
|---|---|---|---|---|
| Brazo A: Qwen3.5-4B sin adaptar (solo cláusula) | 100,00 % | 40,00 % | línea base | 2,236e-05 |
| Brazo B: Qwen3.5-4B sin adaptar + `[COMPUTED_CONTRACT_FACTS]` | 100,00 % | 51,67 % | +11,67 % | 2,935e-03 |
| Brazo C: LoRA post-entrenado + `[COMPUTED_CONTRACT_FACTS]` | 100,00 % | 81,67 % | +41,67 % [+25,00 %, +58,33 %] | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 2,4 GB en pesos 4-bit; el ajuste LoRA reportado durante el entrenamiento alcanzó un pico de 6,36 GB de memoria Metal en un Apple M5 Pro (la inferencia con los pesos cuantizados requiere bastante menos).
- GPU recomendadas: hardware Apple Silicon (serie M) por el uso de MLX; no se indica soporte para CUDA, ROCm ni otros backends.
- Cabe en GPU de consumo: sí, en Macs equipados con Apple Silicon con al menos 8 GB de memoria unificada; el modelo no está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx_lm` (carga y generación nativa mediante `mlx_lm.load` y `mlx_lm.generate`). No hay pesos GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; como referencia indirecta, el modelo ONNX complementario de 12M reporta 7,888 ms con INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en auditoría de contratos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-FinePrint-Trap-4B-MLX-4bit | 4B (4-bit) | No disponible | 81,67 % exactitud multi-campo en FinePrintTrapBench-2027 | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.5-4B (base sin adaptar) | 4B | No disponible | 40,00 % en el mismo benchmark (brazo A) | Según el modelo base | Hugging Face |
| Chargezen/Chargezen-FinePrint-Trap-4B-LoRA | LoRA rango 24 sobre 4B | No disponible | Resultados equivalentes al brazo C con adaptador | No disponible | Hugging Face |
| Chargezen/Chargezen-FinePrint-12M-ONNX | 12M | No disponible | Clasificador rápido (7,888 ms INT8); accuracy no disponible | No disponible | Hugging Face |

No se dispone de información sobre otros modelos de auditoría contractual comparables en la búsqueda realizada.

## Limitaciones y advertencias

- Sesgos conocidos: los datos de entrenamiento provienen de presentaciones públicas estadounidenses en la SEC EDGAR (CUAD v1), por lo que el modelo está sesgado hacia derecho contractual de EE. UU. y puede no generalizar a marcos jurídicos de otros países.
- Riesgo de alucinación: aunque el 100 % de validez de esquema JSON está respaldado, la exactitud factual es del 81,67 %, de modo que aproximadamente 1 de cada 5 cláusulas puede clasificarse incorrectamente.
- Alcance limitado a cláusulas individuales de 130–740 caracteres: los contratos que distribuyen definiciones, fechas de renovación y tarifas entre anexos distintos no se procesan correctamente.
- Idioma: solo inglés; no hay soporte multilingüe.
- Longitud de contexto: no disponible; no debe asumirse ventana larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos CUAD subyacentes están bajo CC-BY-4.0 con atribución a The Atticus Project y su descargo de responsabilidad.
- Caveat de plataforma: formato MLX propietario de Apple Silicon; no es portable a GPUs NVIDIA ni AMD sin reconversión.
- No es asesoramiento jurídico con licencia: la model card lo describe explícitamente como un asistente privado de triaje para procurement.
- Repositorio con 0 descargas y 0 likes en el momento del análisis: poca validación comunitaria independiente.
- El recuento de parámetros no ha sido verificado por la plataforma y se basa en el nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chargezen/Chargezen-FinePrint-Trap-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-FinePrint-Trap-4B-LoRA
- Dataset de benchmark: https://huggingface.co/datasets/Chargezen/FinePrintTrapBench-2027
- Clasificador ONNX complementario: https://huggingface.co/Chargezen/Chargezen-FinePrint-12M-ONNX
- Demo en navegador: https://huggingface.co/spaces/Chargezen/FinePrint-AutoRenewal-Trap-Detector
- Dataset CUAD v1: https://huggingface.co/datasets/theatticusproject/cuad-qa
- Paper citado (Hendrycks et al., 2021): https://arxiv.org/abs/2103.06268
- The Atticus Project: https://www.atticusprojectai.org/cuad
- Descargo de The Atticus Project: https://www.atticusprojectai.org/disclaimer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset SEC EDGAR: https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR
