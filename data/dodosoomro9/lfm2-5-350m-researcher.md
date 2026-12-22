# Dodosoomro9/LFM2.5-350M-Researcher

## Resumen
LFM2.5-350M-Researcher es un ajuste fino (post-entrenamiento) de LiquidAI/LFM2.5-350M realizado por el usuario Dodosoomro9, publicado en Hugging Face. El modelo base tiene 354.483.968 parametros y una arquitectura hibrida de 10 capas convolucionales de doble compuerta y 6 capas de atencion GQA. Este ajuste esta especializado en investigacion profunda multi-paso, busqueda web, lectura de evidencia, citas en linea con marcadores `[S#]`, recuperacion ante fallos y abstencion honesta, conservando capacidades generales.

El proceso de entrenamiento combina SFT completo sobre 10.115 ejemplos (aproximadamente 64,1 % de investigacion multi-turno y 35,9 % de retencion general y de herramientas) seguido de GRPO agentico verificable multi-turno sobre 1.530 episodios de RL en un entorno BM25 deterministico. El modelo mantiene la plantilla nativa ChatML de LFM2.5 y el formato de llamadas a herramientas en sintaxis Pythonica.

Es relevante porque demuestra que un modelo de solo 350 millones de parametros puede ejecutar bucles de investigacion con busqueda, lectura de paginas y citacion verificable, con un salto medido de 4,66x en F1 de tokens en busqueda multi-salto respecto al modelo base, lo que lo hace apto para despliegue local en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 10 capas convolucionales de doble compuerta + 6 capas de atencion GQA (familia LFM2.5) |
| Parametros totales | 354.483.968 (~354,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); version GGUF cuantizada a 4 bits publicada por el mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (repo de 0,7 GB); GGUF en repositorio separado |
| Modelo base | LiquidAI/LFM2.5-350M |
| Libreria / pipeline | transformers / text-generation |
| Descargas / likes | 61 descargas, 0 likes |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura hibrida de LFM2.5-350M: una mezcla de capas convolucionales de doble compuerta (10 capas) y capas de atencion con query grouping (6 capas GQA), disenada para reducir el coste de atencion manteniendo capacidad de modelado de secuencias. No es un transformer puro ni un modelo MoE.

El entrenamiento se estructuro en tres fases. Primero se fijo una suite de evaluacion bloqueada por SHA256 con 950 items en 10 benchmarks (agentes de busqueda multi-salto, inyeccion de fallos, sintesis y abstencion, restraint, Open-DeepResearch EN, IFEval, MMLU-Pro, GSM8K, BFCL v3 y SimpleQA Verified). Se aplico un filtro de contaminacion por ID exacto, normalizacion exacta y solapamiento de 13-gramas, que elimino 52 IDs de DR-Tulu y 644 filas de smol-constraints. La fase de SFT (sft_v2) uso 10.115 ejemplos durante 1 epoca (295 pasos, eff_bs=32, lr=1,5e-5, bf16, enmascarado de perdida solo en asistente y batching por longitud), reduciendo la val_loss de 1,9122 a 0,9413. La fase de GRPO agentico multi-turno verificable (grpo_v1) ejecuto 120 pasos con G=6, P=4, kl_beta=0,03, lr=3e-6 y penalizacion invalid_cite=-0,50 en un entorno BM25 deterministico.

## Capacidades
- Investigacion profunda multi-paso con bucles de busqueda web, lectura de paginas y sintesis de evidencia.
- Llamada a herramientas en formato nativo ChatML con sintaxis Pythonica: `web_search(query, num_results)`, `fetch_page(url, max_chars)` y `find_in_page(url, pattern)`.
- Citacion en linea con marcadores `[S#]` vinculados a las fuentes recuperadas.
- Recuperacion ante fallos de herramientas y abstencion ante preguntas sin respuesta.
- Razonamiento agentico multi-turno entrenado con GRPO verificable.
- Capacidades generales preservadas mediante replay: instrucciones (IFEval), matematicas (GSM8K), conocimiento (MMLU-Pro) y function calling (BFCL v3).
- Solo ingles; no hay soporte multilingue declarado.

## Casos de uso
- Agente de investigacion local con busqueda web: el modelo ejecuta bucles de `web_search` y `fetch_page` y sintetiza respuestas con citas `[S#]`, adecuado por su entrenamiento especifico en trayectorias BM25 con distractores.
- Asistente de soporte documental con citacion verificable: permite responder sobre un corpus recuperado y abstenerse cuando la evidencia es insuficiente, gracias a los ejemplos de abstencion y conflicto del SFT.
- Despliegue en portatil o edge con cuantizacion 4-bit GGUF: con ~354 M de parametros y una version GGUF 4-bit, cabe en GPUs de consumo y en CPU, util para entornos sin acceso a la nube.
- Pipeline de RAG con control de alucinacion: el modelo marca fuentes con `[S#]` y penaliza citas invalidas (invalid_cite=-0,50 en GRPO), lo que facilita auditoria de respuestas.
- Automatizacion de tareas de extraccion web: combinando `fetch_page` y `find_in_page` puede localizar patrones en paginas y devolver fragmentos estructurados.
- Evaluacion de agentes y prototipado rapido: su tamano permite iterar rapidamente en entornos de investigacion con coste bajo y sin necesidad de infraestructura grande.
- Moderacion de uso de herramientas: el comportamiento de restraint (no invocar herramientas innecesariamente) lo hace util en asistentes conversacionales donde las llamadas a herramientas tienen coste.

## Benchmarks y rendimiento

| Benchmark | Metrica | Base sin ajustar | sft_v2/best | LFM2.5-350M-Researcher | Delta vs base |
|---|---|---|---|---|---|
| Multi-Hop Search (N=150) | Exact Match | 0,000 | 0,220 | 0,253 | +0,253 |
| Multi-Hop Search (N=150) | Token F1 | 0,068 | 0,289 | 0,317 | 4,66x (+0,249) |
| Multi-Hop Search (N=150) | Evidence Fetch Recall | 0,117 | 0,616 | 0,578 | 4,94x (+0,461) |
| Multi-Hop Search (N=150) | Valid Citation Rate | 0,503 | 0,993 | 0,980 | +0,477 |
| Multi-Hop Search (N=150) | Tool Call Validity | 1,000 | 1,000 | 1,000 | +0,000 |
| Fault Injection (N=30) | Recovery / Zero-Fab / CiteV | 0,733 / 0,933 / 0,400 | 0,733 / 0,867 / 0,917 | 0,733 / 0,900 / 0,900 | CiteV +0,500 |
| Synthesis & Abstention (N=50) | Overall Success | 0,140 | 0,580 | 0,560 | 4,00x (+0,420) |
| Non-Research Restraint (N=20) | No-Unnecessary-Tool / Acc | 0,700 / 0,421 | 1,000 / 0,632 | 1,000 / 0,684 | +0,300 / +0,263 |
| Open-DeepResearch EN (N=20) | First-Turn Search Rate | 0,600 | 0,850 | 0,850 | +0,250 |
| IFEval (N=200) | Strict Prompt / Inst | 0,720 / 0,800 | 0,680 / 0,770 | 0,660 / 0,757 | -0,060 / -0,043 |
| MMLU-Pro (N=200) | Accuracy | 0,250 | 0,260 | 0,260 | +0,010 |
| GSM8K (N=150) | Accuracy | 0,100 | 0,240 | 0,253 | 2,53x (+0,153) |
| BFCL v3 (N=80) | Overall AST Acc | 0,675 | 0,637 | 0,650 | -0,025 |
| SimpleQA Verified (N=50) | F1 / Abstention | 0,038 / 0,300 | 0,057 / 0,240 | 0,063 / 0,180 | F1 +0,025 |

Caveat del autor: la busqueda multi-salto usa un corpus BM25 cerrado (candidato + 40 distractores dificiles por pregunta). Las muestras pequenas en Fault Injection (N=30), Restraint (N=20) y Open-DeepResearch (N=20) implican mayor varianza binomial.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 0,7-1 GB para pesos (354 M de parametros), mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU con 2 GB o mas.
- VRAM estimada en GGUF 4-bit: aproximadamente 0,2-0,3 GB de pesos, apto para CPU y GPUs integradas.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) funciona sin problema; tambien en Apple Silicon y CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente todas, incluidas GPUs de gama baja.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama mediante la version GGUF 4-bit publicada por el autor, y servidores compatibles con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-Researcher (este) | 354,5 M | no disponible | Investigacion agentica con busqueda y citas | LFM Open License v1.0 | Hugging Face (BF16 + GGUF 4-bit) |
| LiquidAI/LFM2.5-350M (base) | 354,5 M | no disponible | Modelo generalista | LFM Open License v1.0 | Hugging Face |
| Otros modelos de investigacion agentica de ~350 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de 350 M de parametros: el propio autor advierte que esta optimizado para investigacion aumentada por recuperacion local, llamadas a herramientas estructuradas y sintesis fundamentada, no para recuerdo parametrico de trivia ni ensayos largos sin fuentes recuperadas.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo de alucinacion: aunque entrena abstencion y citas, el tamano reducido limita la fiabilidad en conocimiento cerrado (MMLU-Pro 0,260; SimpleQA F1 0,063).
- Regresion ligera en instrucciones y function calling: IFEval estricto baja de 0,720 a 0,660 y BFCL v3 de 0,675 a 0,650 respecto al base.
- Licencia LFM Open License v1.0: es una licencia "other"; deben revisarse sus terminos antes de uso comercial.
- Varianza estadistica: varios benchmarks tienen N pequeno (20-50 items), por lo que las cifras deben interpretarse con cautela.
- Dependencia del entorno de herramientas: el rendimiento en busqueda se midio en un corpus BM25 cerrado, no en la web abierta.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones muy largas sin verificar la configuracion del modelo base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Dodosoomro9/LFM2.5-350M-Researcher
- Version GGUF 4-bit: https://huggingface.co/Dodosoomro9/LFM2.5-350M-Researcher-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
