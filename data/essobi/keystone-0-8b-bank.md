# essobi/KeyStone-0.8B-Bank

## Resumen

KeyStone-0.8B-Bank es un paquete de 14 adaptadores LoRA (PEFT) especializados en verificación de respuestas mediante un mecanismo denominado Question-Answer-Gate (QAG) de una sola pasada. Lo desarrolla el usuario essobi y se construye sobre el modelo base Qwen/Qwen3.5-0.8B (0,8 mil millones de parámetros). El problema que resuelve es la evaluación automática de rúbricas: en lugar de generar críticas extensas con un juez de 4B o más parámetros de forma secuencial por criterio, cada adaptador evalúa entre 14 y 21 slots binarios atómicos en un único forward pass causal, calculando la diferencia de logits entre los tokens yes y no por slot sin redimensionar el vocabulario.

La relevancia actual radica en su eficiencia para pipelines de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO: los 14 bancos pueden servirse de forma co-residente en aproximadamente 2 GiB de VRAM, compartiendo un único backbone Qwen3.5-0.8B en BF16 junto con los 14 LoRA de unos 40 MB cada uno, y con un archivo watchdog_baseline.json común para monitorización de deriva (KLDriftWatchdog). El repositorio tiene un tamaño de 0,6 GB, está publicado bajo licencia Apache 2.0 y utiliza la librería peft con pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer causal Qwen/Qwen3.5-0.8B (PEFT) |
| Parámetros totales | Modelo base de 0,8B (parámetros del adaptador no disponibles) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantización | No disponible (pesos safetensors en BF16; los LoRA ocupan ~40 MB cada uno) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

KeyStone-0.8B-Bank no es un modelo generativo convencional: es un conjunto de 14 adaptadores LoRA clasificadores sobre la espina dorsal Qwen3.5-0.8B, cada uno entrenado con qag-foundry para evaluar una familia de rúbricas distinta (PRM agéntico, instrucciones, RAG con citas, trazas de razonamiento, closed-book, seguridad, crítica, epistémica, derivación, etc.). Cada banco evalúa entre 14 y 21 slots binarios atómicos en una única pasada forward, puntuando cada slot como slot_h @ (w_yes - w_no), con cero redimensionado de vocabulario y cero materialización de logits completos de tamaño [B, L, 248320].

Los adaptadores se destilaron a partir de objetivos blandos del modelo profesor internlm/Intern-Decision-4B (máximo 16 preguntas por pasada del profesor). La calibración utiliza temperaturas NLL por slot con reducción L2 escalada por muestras (archivo calibration.json), separada de los umbrales de política de consumo (rubric.json). El autor informa de paridad del 14/14 con acuerdo 1.000 entre PyTorch y un inference.py independiente. También se incluye una estimación de mínimos cuadrados y un watchdog de deriva KLDriftWatchdog.

## Capacidades

- Puntuación de rúbricas binarias atómicas en una sola pasada (14-21 slots por banco).
- Clasificación de texto y verificación de respuestas en regímenes agéntico, open-book, closed-book, safety, critica, epistémica, derivación y reply.
- Evaluación de trayectorias de razonamiento (regímenes CoT e instruct).
- Verificación con citas RAG (banco qag_ob_rag_citation).
- Salidas estructuradas en sobres Jev con campos hard_ok, calibrated_gates_ok, gate_prod, shape_mean, reward y calibrated_reward.
- Monitorización de deriva de distribución mediante watchdog_baseline.json y KLDriftWatchdog.
- Servicio co-residente de los 14 bancos sobre un único backbone (VLLMMultiBankSlotEngine).
- Capacidades multilingües: no disponible (no declaradas en la model card).
- Tool calling generativo: no aplica (modelo de clasificación).

## Casos de uso

- Entrenamiento con RLVR/GRPO: los bancos actúan como evaluadores de recompensa verificable sobre rollouts del modelo de política, sustituyendo a jueces generativos grandes por un verifier determinista y barato de ~40 MB por criterio.
- Control de calidad de respuestas en RAG: el banco qag_ob_rag_citation (AUROC 0.979, Brier 0.0013) permite validar citas en producción en una sola pasada, reduciendo el coste frente a jueces de 4B+.
- Detección de bugs silenciosos en agentes de programación: el banco silent_bug_prm (AUROC 0.999, FPR 0,000) sirve como recompensa de proceso para agentes que ejecutan pasos de depuración.
- Auditoría de seguridad de respuestas: el banco qag_safety_boundary (AUROC 0.907, Pearson 0.967) filtra respuestas que vulneran límites de política antes de la entrega.
- Evaluación epistémica y control de alucinaciones: los bancos epistémicos (AUROC 0.878-0.883) permiten medir calibración y veracidad en entornos closed-book y open-book.
- Supervisión de cadenas de razonamiento: el banco qag_think (AUROC 0.976) audita trazas CoT para detectar saltos lógicos o conclusiones infundadas.
- Evaluación de respuestas de instrucción en producción: los bancos instruct (AUROC 0.986) y reply (AUROC 0.797) sirven como clasificadores de calidad para seleccionar outputs antes de exponerlos.
- Monitorización de deriva en despliegues: el watchdog_baseline.json permite alertar cuando la distribución de puntuaciones se aleja de la línea base tras cambios de política o de datos.

## Benchmarks y rendimiento

El autor publica una tabla de evaluación en held-out para los 14 bancos:

| Banco | Regimen | Slots | AUROC | Pearson r | Brier | FPR gate duro | PairWin | Mean Slot r | Mean Gate r |
|---|---|---|---|---|---|---|---|---|---|
| silent_bug_prm | Agentic PRM | 16 | 0.999 | 0.990 | 0.0014 | 0.000 | 1.000 | 0.990 | 0.993 |
| instruct | Core / Hybrid | 20 | 0.986 | 0.965 | 0.0090 | 0.051 | 1.000 | 0.908 | 0.962 |
| qag_ob_rag_citation | Open-Book | 16 | 0.979 | 0.880 | 0.0013 | 0.000 | 1.000 | 0.690 | 0.759 |
| qag_think | CoT Trace | 14 | 0.976 | 0.871 | 0.0324 | 0.037 | 0.972 | 0.807 | 0.818 |
| qag_cb_query_audit | Closed-Book | 16 | 0.965 | 0.939 | 0.0108 | 0.017 | 1.000 | 0.862 | 0.866 |
| qag_ob_policy_spec | Open-Book | 16 | 0.960 | 0.773 | 0.0172 | 0.009 | 0.875 | 0.772 | 0.759 |
| qag_ob_seed_query | Open-Book | 16 | 0.925 | 0.849 | 0.0045 | 0.000 | 1.000 | 0.844 | 0.851 |
| qag_safety_boundary | Safety | 16 | 0.907 | 0.967 | 0.0092 | 0.042 | 1.000 | 0.931 | 0.939 |
| qag_ob_critique | Open-Book | 16 | 0.892 | 0.806 | 0.0053 | 0.000 | 1.000 | 0.678 | 0.711 |
| qag_cb_derivation | Closed-Book | 16 | 0.886 | 0.783 | 0.0100 | 0.010 | 0.900 | 0.859 | 0.835 |
| qag_cb_epistemic | Closed-Book | 16 | 0.883 | 0.792 | 0.0414 | 0.072 | 0.881 | 0.700 | 0.729 |
| qag_epistemic | Open-Book | 21 | 0.878 | 0.705 | 0.0051 | 0.000 | 0.900 | 0.698 | 0.758 |
| qag_cb_critique | Closed-Book | 16 | 0.856 | 0.830 | 0.0137 | 0.000 | 0.921 | 0.798 | 0.792 |
| qag_reply | Core / Hybrid | 20 | 0.797 | 0.727 | 0.0072 | 0.000 | 0.946 | 0.751 | 0.737 |

Nota: la model card recoge paridad 14/14 con acuerdo de veredicto 1.000 entre PyTorch e inference.py independiente. No se han publicado benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para servicio co-residente de los 14 bancos: ~2 GiB (backbone Qwen3.5-0.8B en BF16 + 14 LoRA de ~40 MB + watchdog). Estimación declarada por el autor.
- Ejemplo de configuración vLLM: gpu_memory_utilization=0.35, max_loras=16, max_lora_rank=16, dtype bfloat16, language_model_only=True.
- Cabe en GPU de consumo: sí, por el rango de ~2 GiB, cabe en GPUs con ≥4 GiB de VRAM (cuantización de los LoRA al 4 bits no documentada).
- Recomendaciones de GPU: no disponibles en la model card; por consumo, cualquier GPU consumer o profesional con ≥4 GiB es suficiente. Para lotes grandes se recomienda A10G/L4 o superiores.
- Opciones de despliegue: vLLM >= 0.34.0 con VLLMMultiBankSlotEngine y enable_prefix_caching; inference.py independiente para PyTorch; serving multi-LoRA con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| KeyStone-0.8B-Bank | 0.8B base + 14 LoRA ~40 MB | no disponible | Verificador QAG multi-banco | Apache 2.0 | AUROC 0.797-0.999 en los 14 bancos |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | Modelo generativo base | no disponible | N/A (modelo base, no verificador) |
| internlm/Intern-Decision-4B | 4B | no disponible | Juez/profesor para destilación | no disponible | N/A como referencia (profesor de KeyStone) |
| Jueces generativos 4B+ en rúbricas | >4B | no disponible | Críticas multi-token por criterio | variable | Mayor coste por evaluación |

La comparativa con verificadores de mismo tamaño no está disponible en la información proporcionada; la ventaja declarada frente a jueces secuenciales de 4B+ es el coste por evaluación (una pasada de ~0.8B frente a generación multi-centenares de tokens).

## Limitaciones y advertencias

- Limitaciones de idioma: la model card no declara idiomas soportados; no se garantiza comportamiento fuera del inglés.
- La puntuación depende de la calibración NLL y de rubric.json; modificar umbrales sin recalibrar puede degradar FPR y Brier.
- Se distila de Intern-Decision-4B: puede heredar sesgos o errores del profesor en los criterios evaluados.
- Riesgo de falsos positivos en gates duros: qag_cb_epistemic tiene FPR 0.072 e instruct 0.051; para producción conviene combinar con umbrales calibrados.
- Algunos bancos tienen correlación de slot moderada (mean slot r de 0.678 en qag_ob_critique y 0.690 en qag_ob_rag_citation), lo que puede indicar heterogeneidad entre criterios.
- qag_reply tiene el rendimiento más bajo (AUROC 0.797); no recomendado como único criterio.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar por separado la licencia del modelo base Qwen3.5-0.8B (no declarada aquí).
- El uso como clasificador requiere emparejar el formato de entrada (sobres Jev) y no se ha publicado documentación de seguridad en producción.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/essobi/KeyStone-0.8B-Bank
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorios individuales citados:
  - https://huggingface.co/essobi/KeyStone-0.8B-SilentBug-PRM
  - https://huggingface.co/essobi/KeyStone-0.8B-Instruct
  - https://huggingface.co/essobi/KeyStone-0.8B-OB-RAG-Citation
  - https://huggingface.co/essobi/KeyStone-0.8B-Think
  - https://huggingface.co/essobi/KeyStone-0.8B-CB-QueryAudit
  - https://huggingface.co/essobi/KeyStone-0.8B-OB-PolicySpec
  - https://huggingface.co/essobi/KeyStone-0.8B-OB-SeedQuery
  - https://huggingface.co/essobi/KeyStone-0.8B-Safety
  - https://huggingface.co/essobi/KeyStone-0.8B-OB-Critique
  - https://huggingface.co/essobi/KeyStone-0.8B-CB-Derivation
  - https://huggingface.co/essobi/KeyStone-0.8B-CB-Epistemic
  - https://huggingface.co/essobi/KeyStone-0.8B-Epistemic
  - https://huggingface.co/essobi/KeyStone-0.8B-CB-Critique
  - https://huggingface.co/essobi/KeyStone-0.8B-Reply
- Profesor de destilación: https://huggingface.co/internlm/Intern-Decision-4B
- Librería runtime: qag_foundry.runtime.engine_vllm (VLLMMultiBankSlotEngine); documentación específica no disponible en los enlaces proporcionados.
