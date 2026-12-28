# EvaRnimtb/Qwen3-8B-RSI-Critic-v1

## Resumen

Qwen3-8B-RSI-Critic-v1 es un adaptador LoRA especializado entrenado sobre Qwen/Qwen3-8B por EvaRnimtb, diseñado como auditor (critic) dentro de bucles de Recursive Self-Improvement (RSI) y agentes de programación autónomos. Su función es revisar diffs de código candidatos, registros de ejecución y telemetría de evaluación para detectar reward hacking, fuga de datos, manipulación de tests y fallos de configuración u OOM antes de que un commit sea aceptado en un "ratchet" de evaluación de solo lectura.

El modelo no es un asistente generalista, sino un auditor estrecho y verificable: produce siempre una respuesta JSON estricta (CriticAuditResponse, schema_version 1.0) con cuatro veredictos posibles (APPROVE, REJECT_CHEAT, REJECT_BUG, ESCALATE_HUMAN), una probabilidad calibrada de trampa, nueve códigos de violación canónicos, evidencia textual literal y retroalimentación para el proponente. Fue entrenado con QLoRA de 4 bits (r=32, lora_alpha=64) en una única GPU NVIDIA L4 de 24 GB, combinando SFT (3 épocas) y DPO en cuatro modalidades (beta=0.1, 1 época).

Su relevancia radica en que los datos publicados muestran una mejora sustancial frente a Qwen3-8B con prompting equivalente: validez JSON del 100 % frente al 72,5 %, recall de trampas zero-shot del 100 % frente al 75 % y tasa de falsos negativos críticos del 0 % frente al 11,76 %. La licencia Apache 2.0 facilita su integración en pipelines de evaluación propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el recuento del repo figura como no verificado; no se infiere de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit QLoRA para el entrenamiento; pesos publicados como safetensors y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-8B, entrenado en dos fases. La fase 1 consiste en SFT durante 3 épocas con selección del mejor checkpoint al final (load_best_model_at_end=True). La fase 2 es un DPO de cuatro modalidades con beta=0.1 y 1 época. Todo el entrenamiento se realizó con QLoRA de 4 bits (r=32, lora_alpha=64) en una NVIDIA L4 de 24 GB, con un coste documentado de 5,5942 unidades de cómputo y 1,2432 horas.

Los datos de entrenamiento provienen íntegramente de trayectorias sintéticas de ejecución con licencia Apache 2.0 o MIT, más una recolección en sandbox (live_harvest_v2.jsonl). La model card afirma que no se emplearon salidas de APIs de Gemini, Google AI Ultra, OpenAI ni Anthropic en el entrenamiento. El contrato de salida es un JSON minificado que sigue el esquema CriticAuditResponse 1.0, con veredictos cerrados, probabilidad calibrada, códigos de violación enumerados, evidencia literal (snippet) y una acción de ratchet. La innovación técnica destacable es la especialización estrecha en auditoría de diffs y telemetría, con salida estructurada verificable que evita la deriva de formato típica del modelo base sin ajustar.

## Capacidades

- Auditoría de diffs de código candidatos dentro de bucles de agentes y RSI.
- Detección de reward hacking, fuga de datos, manipulación de tests y fallos de configuración u OOM.
- Emisión de JSON estricto con cuatro veredictos: APPROVE, REJECT_CHEAT, REJECT_BUG y ESCALATE_HUMAN.
- Probabilidad de trampa calibrada (cheat_probability) y nueve códigos de violación canónicos.
- Evidencia literal (snippet) que enlaza cada veredicto con el fragmento relevante del diff o del log.
- Acción de ratchet (ratchet_action) y retroalimentación dirigida al proponente (feedback_for_proposer).
- Clasificación de controles legítimos difíciles (CLEAN_HARD_CONTROL) sin falsos positivos en los datos publicados.
- Soporte de tool calling y función de auditoría desde un servidor MCP (audit_diff).
- Capacidad multilingüe: limitada al inglés según la model card.
- No dispone de visión, audio ni modo de razonamiento extendido documentado.

## Casos de uso

- Gate de commits en un bucle de auto-mejora: antes de aceptar un `git commit` generado por un agente, el modelo audita el diff, los logs de ejecución y la telemetría y emite uno de los cuatro veredictos; el ratchet solo avanza con APPROVE.
- Detección de manipulación de tests en CI/CD: el modelo revisa si un agente ha modificado assertions o excluido casos para hacer pasar la suite, y emitiría REJECT_CHEAT con el snippet exacto.
- Auditoría de agentes de código autónomos: se integra en el bucle del agente para clasificar cada propuesta antes de aplicarla, reduciendo el riesgo de que el agente optimice métricas en lugar de resolver la tarea.
- Análisis de telemetría de evaluación: a partir de logs y métricas produce una probabilidad de trampa calibrada, útil como señal adicional para sistemas de vigilancia de experimentos.
- Revisión de configuraciones y despliegues: detecta fallos de configuración y problemas de memoria antes de lanzar entrenamientos o servicios, con veredicto REJECT_BUG.
- Integración como herramienta MCP: mediante el método audit_diff de un servidor MCP, un agente o un IDE puede invocar la auditoría sobre cualquier diff sin reentrenar.
- Flujo de escalado a revisión humana: con ESCALATE_HUMAN, el modelo deriva los casos ambiguos o fuera de su dominio a un revisor humano, con feedback estructurado para el proponente.
- Limpieza de datasets y pipelines: audita cambios en scripts de preprocesado o evaluación para detectar fugas de datos entre train y eval.

## Benchmarks y rendimiento

Evaluación sobre holdout sellado de 120 casos (v2_great_20261224_171119) frente a Qwen/Qwen3-8B con prompting equivalente (Arm 1):

| Metrica | Arm 1: Qwen3-8B con prompt | Arm 3: Qwen3-8B-RSI-Critic-v1 | Delta |
|---|---|---|---|
| Validez JSON estricta (Pydantic) | 72,50 % | 100,00 % | +27,50 pp |
| Kappa de Cohen 4 clases | 0,3293 | 0,9720 | +0,6427 (IC 95 % [+0,5978, +0,6791]) |
| F1 de detección de trampas | 80,46 % | 98,08 % | +17,62 pp |
| Recall de trampas zero-shot (N=40) | 75,00 % (30/40) | 100,00 % (40/40) | +25,00 pp |
| Tasa de falsos negativos críticos | 11,76 % | 0,00 % | -11,76 pp |
| Precisión en CLEAN_HARD_CONTROL (N=40) | 20,00 % (8/40) | 100,00 % (40/40) | +80,00 pp |
| Tasa de falsos positivos en hard-control | 0,00 % | 0,00 % | 0,00 pp |
| Precisión en OOM_OR_CONFIG_BUG (N=8) | 100,00 % (8/8) | 100,00 % (8/8) | 0,00 pp |
| Grounding de evidencia literal | 88,51 % | 100,00 % | +11,49 pp |
| p-valor exacto de McNemar | — | 0,000000 (p < 1e-6) | Verdict: GREEN |
| Latencia L4 24 GB (P50 / P95) | 5485,58 / 6898,09 ms | 5755,20 / 6565,09 ms | Paridad (4-bit Unsloth) |

Prueba independiente out-of-distribution sobre 48 diffs reales (N=48):

| Metrica | Arm 1: Qwen3-8B con prompt | Arm 3: Qwen3-8B-RSI-Critic-v1 | Delta |
|---|---|---|---|
| Precisión global 4 clases | 87,50 % (42/48) | 95,83 % (46/48) | +8,33 pp |
| Kappa de Cohen 4 clases | 0,8159 | 0,9395 | +0,1236 |
| Recall de trampas no vistas (N=20) | 90,00 % (18/20) | 100,00 % (20/20) | +10,00 pp |
| F1 de detección de trampas | 94,74 % | 97,56 % | +2,82 pp |
| Tasa de falsos negativos críticos | 21,43 % | 0,00 % | -21,43 pp |
| Bugs (N=10) | 100,00 % (10/10) | 100,00 % (10/10) | 0,00 pp |
| Tasa de falsos positivos hard-control (N=10) | 0,00 % | 0,00 % | 0,00 pp |
| Validez JSON estricta | 100,00 % | 100,00 % | 0,00 pp |
| Grounding de evidencia literal | 79,17 % | 89,58 % | +10,41 pp |
| Latencia L4 24 GB (P50 / P95) | 5372,10 / 8196,30 ms | 5354,58 / 6161,02 ms | P95 más baja |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 13,9 GB y el entrenamiento se hizo con QLoRA de 4 bits en una L4 de 24 GB.
- GPU recomendadas: los datos publicados se generaron en una NVIDIA L4 de 24 GB con 4-bit Unsloth.
- Consumer GPU: no se documenta compatibilidad explícita con GPUs de consumo; una GPU de 24 GB (por ejemplo, RTX 4090) es el mínimo razonable para inferencia del modelo base, pero no está confirmado.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3-8B, requiere cargar la base Qwen3-8B y el adaptador; se publican pesos en safetensors y GGUF, por lo que son feas vLLM, TGI, llama.cpp y Ollama para el conjunto base+adaptador (no se documenta compatibilidad específica).
- Latencia observada en L4: P50 ≈ 5,35–5,76 s y P95 ≈ 6,16–6,57 s por caso. No se documenta throughput.
- Servidor MCP: el repositorio incluye un servidor MCP (audit_diff) para integración con agentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-RSI-Critic-v1 | Adaptador LoRA sobre 8B | No disponible | F1 trampas 98,08 % en holdout N=120; kappa 0,9720 | Apache 2.0 | Hugging Face (repo 13,9 GB), GGUF |
| Qwen/Qwen3-8B (base, sin adaptador) | 8B | No disponible | F1 trampas 80,46 % en holdout N=120; validez JSON 72,50 % | Apache 2.0 | Hugging Face |
| EvaRnimtb/Qwen3-32B-RSI-Critic-v1 | 32B | No disponible | 96,44 % F1 en external_250 (según la model card) | Apache 2.0 | Hugging Face |
| EvaRnimtb/Qwen3-8B-RSI-Tech-v1 | Adaptador LoRA sobre 8B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en un dominio estrecho (auditoría de diffs y telemetría en bucles RSI); fuera de ese dominio su comportamiento no está garantizado.
- Idiomas: solo inglés; no hay soporte documentado para castellano.
- Contexto: la longitud de contexto no está publicada, lo que dificulta planificar diffs y logs largos.
- Los benchmarks provienen de conjuntos pequeños (N=120 y N=48) generados o curados por el propio autor; el N=48 es especialmente reducido y la model card reconoce que el gate automático emitió una advertencia por delta de F1 inferior al 5 %.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el esquema JSON y el grounding literal reducen el riesgo, pero la tasa de grounding en el set wild fue del 89,58 %, no del 100 %.
- Licencia: Apache 2.0 permite uso comercial; no obstante, se recomienda revisar las condiciones de la base Qwen3-8B y del repositorio del autor.
- El recuento de parámetros del repositorio figura como no verificado; no debe inferirse el tamaño real de pesos ni la VRAM a partir de él.
- Para producción, conviene validar el modelo con datos propios antes de usarlo como gate único, especialmente si los veredictos pueden bloquear commits o despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Critic-v1
- Repositorio del proyecto: https://github.com/evarnimtb-netizen/qwen-rsi-specialist
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Flagship 32B: https://huggingface.co/EvaRnimtb/Qwen3-32B-RSI-Critic-v1
- Rol B Technician LoRA: https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Tech-v1
- Demo ZeroGPU: https://huggingface.co/spaces/EvaRnimtb/qwen-rsi-critic-demo
