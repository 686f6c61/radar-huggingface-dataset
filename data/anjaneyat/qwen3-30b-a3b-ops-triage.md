# anjaneyat/qwen3-30b-a3b-ops-triage

## Resumen

Qwen3-30B-A3B-Ops-Triage es un ajuste fino del modelo Qwen3-30B-A3B-Instruct-2507, desarrollado por el usuario anjaneyat para la competicion WhiteCircle Halo (pista `ft-hf`). El modelo parte de una arquitectura Mixture-of-Experts (MoE) de 30.532 millones de parametros totales con aproximadamente 3.300 millones activos por token, y se ha entrenado con aprendizaje por refuerzo (GRPO asincrono multi-turno) sobre un dataset especifico de tareas de triaje operativo en entornos SRE e IAM/Kubernetes.

El problema que aborda es la resolucion autonoma de incidencias operativas: diagnostico de causa raiz (RCA) en sistemas de monitorizacion y gestion de permisos en clústeres Kubernetes. El ajuste busca que el modelo complete tareas de triaje en menos turnos de conversacion y con mayor tasa de exito que el modelo base, manteniendo practicamente intactas sus capacidades generales de razonamiento, matematicas e invocacion de herramientas.

Es relevante porque demuestra un caso de post-entrenamiento con RL puro (sin SFT de calentamiento) sobre un MoE abierto, con ganancias medibles de mas de 20 puntos porcentuales en tareas especificas de dominio, y porque conserva la licencia Apache-2.0 del modelo base, lo que facilita su evaluacion y reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe) |
| Parametros totales | 30.532.122.624 (30,5B) |
| Parametros activos | ~3,3B |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (vLLM `--max-model-len 32768`); el modelo base Qwen3-30B-A3B-Instruct-2507 soporta contexto nativo mayor, pero no se especifica en la informacion disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16; el adaptador LoRA se conserva en `adapter/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers); adaptador LoRA incluido en `adapter/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-30B-A3B-Instruct-2507: un transformer con capas de expertos enrutados y aproximadamente 3,3B de parametros activos por token sobre 30,5B totales. El post-entrenamiento se realizo con Halo 1.3.0 mediante GRPO asincrono multi-turno (`grpo/environmental`), sin fase previa de SFT. La configuracion reportada incluye perdida DAPO con `beta=0.02`, tasa de aprendizaje `2e-5` con decaimiento coseno, 8 pasos de calentamiento, 8 rollouts por prompt, 4 prompts por paso, 125 pasos totales, semilla 42 y un maximo de 1024 tokens por rollout.

El ajuste se aplico como LoRA nativo sobre expertos agrupados y atencion (`r=16`, `alpha=32`, modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj` y `experts`), fusionado en bf16 en la raiz del repositorio y conservado aparte en `adapter/`. El dataset de entrenamiento, `anjaneyat/ops-triage-rl` (fichero `data/ops_v3_f/train.jsonl`), contiene 707 tareas filtradas por dificultad en dos familias: `sre_rca` (analisis de causa raiz) e `iam_k8s` (permisos y rutas de acceso en Kubernetes).

## Capacidades

- Generacion de texto conversacional multi-turno orientada a tareas operativas.
- Razonamiento de diagnostico de causa raiz (RCA) sobre senales de monitorizacion y alertas SRE.
- Analisis de politicas IAM y RBAC en Kubernetes, incluida la deteccion de rutas de acceso y la ausencia de ruta valida (`no_path`).
- Invocacion de herramientas (tool calling) en formato compatible con el parser `hermes` de vLLM.
- Razonamiento multi-paso dentro de un bucle de agente con limite de turnos.
- Capacidades generales heredadas del modelo base: matematicas (GSM8K), seguimiento de instrucciones (IFEval), conocimiento general (MMLU) e invocacion de funciones (BFCL), mantenidas practicamente sin cambios tras el ajuste.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje automatizado de alertas SRE: el modelo recibe alertas y metricas y produce un diagnostico de causa raiz en pocos turnos; el ajuste reduce el porcentaje de tareas que agotan el limite de turnos del 38% al 11% en `heldout_id`, lo que se traduce en menor coste por incidencia.
- Gestion de permisos en Kubernetes: analiza solicitudes de acceso RBAC y determina si existe una ruta valida segun las politicas del clúster, aprovechando que las ganancias del ajuste se concentran en RBAC de Kubernetes y deteccion de `no_path`.
- Agente de operaciones dentro de un pipeline con vLLM: se despliega con `--enable-auto-tool-choice` y `--tool-call-parser hermes` para que el modelo invoque herramientas de consulta de estado del clúster o del sistema de monitorizacion de forma estructurada.
- Asistente de guardia para equipos de plataforma: conversaciones multi-turno con contexto de hasta 32.768 tokens permiten adjuntar logs, manifiestos YAML y trazas en una misma sesion de diagnostico.
- Evaluacion y entrenamiento de agentes con RL: el par modelo + dataset `ops-triage-rl` sirve como referencia reproducible para experimentos de GRPO multi-turno sobre tareas de operaciones.
- Clasificacion de incidencias y enrutado: dado que conserva BFCL y MMLU, puede combinarse con enrutado por herramientas para decidir que equipo o runbook aplicar ante una alerta.
- Base para ajustes de dominio adicionales: al publicarse el adaptador LoRA y los pesos fusionados, es posible partir de cualquiera de los dos formatos para nuevos entrenamientos sobre dominios operativos adyacentes.

## Benchmarks y rendimiento

Evaluacion del checkpoint `E4` (paso 125) frente al modelo base, 3 semillas, temperatura 0,7:

| Split | Tareas | Base | Ajustado | Ganancia (IC 95%) | `pass^3` | Tope de turnos |
|---|---:|---:|---:|---|---|---|
| `heldout_id` | 200 | 25,0% | 49,7% | +24,7 pp [19,2; 30,3] | 0,09 → 0,34 | 38% → 11% |
| `heldout_hard` | 150 | 15,8% | 40,2% | +24,4 pp [18,4; 30,2] | 0,03 → 0,27 | 50% → 13% |
| `heldout_ood` | 100 | 12,3% | 33,3% | +21,0 pp [13,7; 28,3] | 0,01 → 0,09 | 44% → 6% |
| `fresh` (semilla 1000000, 1×H200) | 200 | 22,2% | 48,0% | +25,8 pp [20,2; 31,7] | — | — |
| `fresh` (semilla 1000000, 1×B200) | 200 | 25,0% | 52,0% | +27,0 pp | 0,07 → 0,37 | — |

Capacidad general (decodificacion greedy, base → ajustado):

| Benchmark | Base | Ajustado |
|---|---:|---:|
| GSM8K flexible | 85,9 | 86,3 |
| IFEval prompt strict | 82,1 | 82,6 |
| MMLU | 80,2 | 80,1 |
| BFCL non-live AST | 87,5 | 87,3 |
| BFCL live | 77,8 | 77,7 |
| BFCL multi-turn | 37,8 | 38,3 |
| BFCL irrelevance | 78,5 | 78,4 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repositorio ocupa 62,8 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB, H200, B200) para servir los pesos completos sin cuantizar.
- Cuantizacion: no se publican pesos GGUF ni cuantizados en el repositorio; para reducir VRAM habria que generarlos a partir de los safetensors.
- GPU consumer: no cabe en GPUs de 24 GB (RTX 4090) en bf16; seria necesario cuantizar a 4 bits, opcion no validada en la informacion disponible.
- Despliegue recomendado: vLLM con la imagen `halo:vllm-0.32.0-1.3.0`, backend MoE `triton`, cache de prefijos activada y parser de herramientas `hermes`.
- Latencia y throughput: no disponibles. La evaluacion `fresh` se ejecuto en 1×H200 y 1×B200, lo que confirma que el modelo cabe en una sola GPU de esas familias.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Ops-Triage | 30,5B | ~3,3B | 32.768 (config. vLLM) | Apache-2.0 | Ajuste RL para triaje SRE/IAM |
| Qwen3-30B-A3B-Instruct-2507 | 30,5B | ~3,3B | No disponible en esta ficha | Apache-2.0 | Modelo base; 25,0% en `heldout_id` frente a 49,7% del ajustado |
| Alternativas de mismo tamano o tarea | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- Precision en tareas SRE sin fallo (`no_fault`): 0%. El modelo no detecta correctamente escenarios donde no existe incidencia real.
- Las ganancias en IAM se concentran en RBAC de Kubernetes y deteccion de `no_path`; las rutas multi-salto en AWS o entornos hibridos y las primitivas de escalado no vistas durante el entrenamiento no mejoran.
- Rendimiento en `heldout_ood` claramente inferior al de `heldout_id` (33,3% frente a 49,7%), lo que indica degradacion fuera de la distribucion de entrenamiento.
- `pass^3` bajo en todos los splits (maximo 0,37), es decir, la fiabilidad en ejecuciones repetidas es limitada.
- Riesgo de alucinacion en diagnosticos: el modelo puede generar causas raiz plausibles pero incorrectas; se recomienda validacion humana en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el dataset de entrenamiento esta orientado a tareas tecnicas en el dominio SRE/IAM.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al entrenado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de competicion sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anjaneyat/qwen3-30b-a3b-ops-triage
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/anjaneyat/ops-triage-rl
- Repositorio de Halo: https://github.com/whitecircle/halo
