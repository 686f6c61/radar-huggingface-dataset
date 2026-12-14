# anjaneyat/qwen3-30b-a3b-ops-triage

## Resumen

PagerLM-30B-A3B (checkpoint `anjaneyat/qwen3-30b-a3b-ops-triage`) es un modelo de triaje de guardia y seguridad en la nube, ajustado a partir de Qwen/Qwen3-30B-A3B-Instruct-2507 mediante GRPO asíncrono multi-turno con la herramienta Halo 1.3.0, sin fase previa de SFT. Lo desarrolla anjaneyat (Anjaneya Tripathi) para la competición White Circle Halo (pista `ft-hf`). El modelo está especializado en dos dominios: análisis de causa raíz de microservicios (SRE) y remediación de IAM en AWS y RBAC en Kubernetes.

Al ser un modelo MoE con 30,5B de parámetros totales y aproximadamente 3,3B activos por token, puede ejecutarse en una única GPU on-premise, lo que permite procesar logs, trazas y políticas IAM sensibles sin que salgan de la red corporativa. El ajuste se realizó con 125 pasos de RL en 2×H200 durante 6h 25m (coste aproximado de 66 USD), y según la model card duplica la tasa de resolución de incidentes en conjuntos held-out (25,0% → 49,7%) manteniendo los benchmarks generales dentro de ±0,5 pp respecto al modelo base.

La relevancia actual radica en que demuestra que un ajuste por RL de bajo coste sobre un MoE abierto puede especializarse en tareas de agentes con uso de herramientas (13 herramientas repartidas en dos modos) sin degradar capacidades generales, y con un modelo que cabe en infraestructura de una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen3 MoE), con adaptadores LoRA fusionados en expertos y atención |
| Parametros totales | 30,5B (según model card) |
| Parametros activos | ~3,3B por token |
| Longitud de contexto | No disponible en la información proporcionada; la configuración de vLLM de ejemplo usa `--max-model-len 32768` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 62,8 GB); adaptador LoRA preservado en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-30B-A3B-Instruct-2507 (revisión `0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe`), un transformer MoE con 30,5B de parámetros totales y ~3,3B activos. El ajuste se realizó con Halo 1.3.0 mediante GRPO asíncrono multi-turno (`grpo/environmental`), sin SFT de arranque. La configuración de RL incluye pérdida DAPO, KL con β=0,02, learning rate coseno de 2e-5 con 8 pasos de warmup, 4 prompts × 8 rollouts por paso, 125 pasos, 1.024 tokens por turno y semilla 42.

La recompensa combina un verificador binario `solved ∈ {0,1}` con costes de eficiencia aplicados solo a episodios resueltos (limitados a 0,5) y penalizaciones por estancamiento: −0,20 si no hay llamada a herramienta, −0,10 por alcanzar el límite de turnos y −0,05 por corte de longitud. Se entrenaron adaptadores LoRA agrupados sobre expertos MoE y proyecciones de atención (r=16, α=32, `q/k/v/o_proj` más expertos), fusionados en bf16 en la raíz del repositorio y conservados en `adapter/`. El dataset de entrenamiento es `anjaneyat/ops-triage-rl` (`data/ops_v3_f/train.jsonl`), con 707 tareas filtradas por dificultad (345 de `sre_rca` y 362 de `iam_k8s`, con `pass@4 ∈ {1,2,3}` en el modelo base).

## Capacidades

- Triaje de incidentes SRE (`sre_rca`, 7 herramientas): consulta logs, métricas, trazas, despliegues y configuraciones en DAGs de 6 a 15 servicios para emitir `(root_service, fault_class, culprit_id)` respaldado por evidencia efectivamente inspeccionada.
- Remediación de IAM en AWS y RBAC en Kubernetes (`iam_k8s`, 6 herramientas): recorre grafos de IAM, RBAC e IRSA para detectar rutas de escalada de privilegios (o falsos positivos) y proponer un parche JSON mínimo que cierre todas las rutas manteniendo el 100% de cargas activas (`in_use_must_keep`).
- Uso de herramientas y function calling: 13 herramientas en total, con soporte de tool calling en vLLM (`--enable-auto-tool-choice --tool-call-parser hermes`).
- Razonamiento multi-paso y comportamiento de agente: episodios multi-turno con límite de 16 turnos en evaluación.
- Capacidades generales preservadas: generación de texto, matemáticas (GSM8K), conocimiento (MMLU), seguimiento de instrucciones (IFEval) y function calling general (BFCL), dentro de ±0,5 pp del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje automático de incidentes en guardia SRE: el modelo consulta logs, métricas y trazas de DAGs de 6 a 15 microservicios para identificar el servicio raíz, la clase de fallo y el culpable concreto, reduciendo el tiempo de primera respuesta en alertas nocturnas.
- Detección de rutas de escalada de privilegios en AWS IAM: recorre grafos de políticas IAM e IRSA para localizar cadenas de escalada y proponer un parche JSON mínimo que las cierre sin romper cargas en producción.
- Auditoría de RBAC en Kubernetes: analiza roles, bindings y service accounts para detectar permisos excesivos o falsos positivos, con validación de que las cargas activas siguen operativas tras el parche.
- Asistente de guardia on-premise con datos sensibles: al ejecutarse en una sola GPU y con ~3,3B parámetros activos, permite procesar logs y políticas que no pueden salir de la red corporativa.
- Automatización de runbooks de remediación: el modelo emite parches JSON verificables que pueden integrarse en pipelines de aprobación humana o despliegue automatizado.
- Evaluación de alertas y reducción de falsos positivos en seguridad cloud: aunque la model card indica que la detección de `no_fault` en `sre_rca` está en 0%, el modelo sí detecta ausencia de ruta de escalada en `iam_k8s` (33% → 54%).
- Integración en plataformas de observabilidad: mediante vLLM con prefix caching y tool calling, puede servir como backend de un copiloto de operaciones que consulte APIs de métricas y trazas.

## Benchmarks y rendimiento

### Conjuntos held-out de triaje (3 semillas, T=0,7, límite de 16 turnos)

| Split | Tareas | Base | PagerLM | Ganancia (IC 95%) | pass^3 | Turn cap |
|---|---:|---:|---:|---:|---:|---:|
| heldout_id | 200 | 25,0% | 49,7% | +24,7 pp [19,2; 30,3] | 0,09 → 0,34 | 38% → 11% |
| heldout_hard | 150 | 15,8% | 40,2% | +24,4 pp [18,4; 30,2] | 0,03 → 0,27 | 50% → 13% |
| heldout_ood | 100 | 12,3% | 33,3% | +21,0 pp [13,7; 28,3] | 0,01 → 0,09 | 44% → 6% |
| fresh (seed=1000000) | 200 | 22,2% | 48,0% | +25,8 pp [20,2; 31,7] | — | — |

Reproducción en 1×B200 (14,90 min, 0 episodios fallidos): heldout_id 49,7%, heldout_hard 39,8%, heldout_ood 34,7%, fresh 52,0% (pass^3 0,37).

### Desglose por dominio

- SRE (`sre_rca`): +38 a +41 pp en todos los splits (25,7% → 64,0% en ID; 20,0% → 60,4% en hard; 8,0% → 48,7% en `dns_regression` no visto). Los aciertos de límite de turnos bajan de 64% a 19% en ID. En incidentes resueltos conjuntamente, PagerLM usa −19,9% llamadas a herramientas y −40,3% tokens de salida en ID (−23,2% / −36,2% en hard).
- IAM y K8s (`iam_k8s`): +11,0 pp en ID (24,3% → 35,3%), +8,4 pp en hard (11,6% → 20,0%), +1,3 pp en OOD (no significativo). Mejoras en RBAC de Kubernetes (31% → 55%) y detección de ausencia de ruta (33% → 54%).
- Controles diagnósticos: con 2× turnos para el base (32 frente a 16) sigue ganando por 12-19 pp (37,2% → 49,7% en ID; 21,1% → 40,2% en hard; 15,0% → 33,3% en OOD) y mantiene +21,0 pp con esquemas de herramientas aislados por modo (23,0% → 44,0%).
- Anclas del mundo real (5 semillas): IAM Vulnerable 53,3% → 56,7% (12 tareas); Kubernetes Goat / rbac-police 51,4% → 62,9% (14 tareas).

### Capacidad general (greedy)

| Modelo | GSM8K | MMLU | IFEval (strict) | BFCL AST | BFCL Live | BFCL Multi-Turn | BFCL Irrel. |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base | 85,9 | 80,2 | 82,1 | 87,5 | 77,8 | 37,8 | 78,5 |
| PagerLM | 86,3 | 80,1 | 82,6 | 87,3 | 77,7 | 38,3 | 78,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 62,8 GB en safetensors bf16, lo que orienta a ~60 GB de VRAM en bf16 sin cuantizar.
- GPU recomendadas: 2×H200 para entrenamiento; 1×B200 para reproducción de evaluación (14,90 min); la model card afirma que cabe en una única GPU on-premise.
- GPU de consumo: no disponible en la información proporcionada; el tamaño en bf16 (62,8 GB) excede la VRAM de GPUs de consumo habituales, por lo que requeriría cuantización no documentada.
- Despliegue: vLLM (imagen `halo:vllm-0.32.0-1.3.0`) con `--max-model-len 32768`, `--moe-backend triton`, `--enable-prefix-caching`, `--enable-auto-tool-choice` y `--tool-call-parser hermes`. Otras opciones como llama.cpp, Ollama o TGI no están documentadas.
- Latencia y throughput: no disponible; la evaluación completa (16 turnos por tarea en 650 tareas) se reproduce en 14,90 min en 1×B200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PagerLM-30B-A3B | 30,5B totales / ~3,3B activos | No disponible (ejemplo vLLM: 32.768) | heldout_id 49,7%; heldout_hard 40,2%; heldout_ood 33,3% | Apache-2.0 | Hugging Face (50 descargas) |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (base) | 30,5B totales / ~3,3B activos | No disponible | heldout_id 25,0%; heldout_hard 15,8%; heldout_ood 12,3% | Apache-2.0 | Hugging Face |
| Otros modelos especializados en triaje SRE/IAM | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Falsos positivos en SRE: según la model card, la detección de `no_fault` en `sre_rca` permanece en 0%; el filtrado por dificultad eliminó la mayoría de casos sin fallo, por lo que el modelo tiende a asumir que existe un fallo.
- Especialización estrecha: el ajuste está orientado a 13 herramientas concretas de SRE e IAM/K8s; fuera de ese esquema de herramientas su comportamiento no está caracterizado más allá de los benchmarks generales.
- Riesgo de alucinación: el modelo debe respaldar sus conclusiones en evidencia inspeccionada, pero no hay garantía de que no invente identificadores o rutas; conviene validar los parches JSON antes de aplicarlos.
- Mejora limitada en IAM OOD: +1,3 pp sin significación estadística en `iam_k8s` sobre datos fuera de distribución.
- Idiomas: no disponibles en la información proporcionada; la model card está en inglés y no documenta cobertura multilingüe.
- Licencia: Apache-2.0, permisiva para uso comercial, pero hereda las condiciones del modelo base Qwen3-30B-A3B-Instruct-2507.
- Advertencia de producción: el modelo se entrenó con 125 pasos de RL sobre 707 tareas; el sobreajuste al esquema de herramientas y a los formatos de salida esperados es un riesgo relevante.
- El recuento de parámetros del repo no está verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anjaneyat/qwen3-30b-a3b-ops-triage
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset: https://huggingface.co/datasets/anjaneyat/ops-triage-rl
- Space con el writeup: https://huggingface.co/spaces/anjaneyat/PagerLM
- Código y configuración: https://github.com/AnjaneyaTripathi/halo/tree/work
- Repositorio Halo: https://github.com/whitecircle/halo
- Configuración GRPO: https://github.com/AnjaneyaTripathi/halo/blob/work/ops/configs/grpo_ops_qwen3_30b_a3b.yaml
