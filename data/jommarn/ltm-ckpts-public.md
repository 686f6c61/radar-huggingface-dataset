# Jommarn/ltm-ckpts-public

## Resumen

`Jommarn/ltm-ckpts-public` es un archivo de investigación con checkpoints de un modelo derivado de `Qwen/Qwen3.5-0.8B` al que se le han añadido módulos de memoria de tamaño fijo integrados en capas concretas (capas 12, 18 y 22). El autor, Jommarn, los publica como artefactos de investigación asociados al preprint *"Bound but Not Known: Diagnosing Recall, Abstention and Capacity in a Fixed-Size In-Layer Memory for a Small Language Model"* (Pornsiri Thabunsri, Zenodo, 2026). El objetivo experimental es caracterizar cuántos hechos puede retener un módulo de memoria en capa, cómo se comporta el modelo al abstenerse ante preguntas nunca memorizadas y cómo se degrada la recuperación al aumentar el número de hechos almacenados.

No es un modelo de propósito general ni un asistente de producción: la propia model card advierte que la memoria se satura tras unas pocas decenas de hechos. Su interés es metodológico, ya que incluye evaluaciones cuantitativas de recall, falsos rechazos, fugas y separabilidad (d') sobre episodios multitarea, además de una comparativa entre variantes de entrenamiento y una técnica de lectura selectiva en inferencia (`READ_TOPK`). El repositorio ocupa 108,3 GB y contiene checkpoints `.pt` en formato PyTorch state dict, no pesos en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-0.8B con módulos de memoria de tamaño fijo en capas 12, 18 y 22 (`QwenMemoryWrapper`) |
| Parametros totales | No disponible (el modelo base es de 0,8B; los módulos de memoria añadidos no se cuantifican en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se evalúan en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict (`.pt`); los ficheros `*_mem.pt` contienen únicamente los pesos del módulo de memoria |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y le superpone un wrapper propietario (`QwenMemoryWrapper`) que inserta módulos de memoria de tamaño fijo en las capas 12, 18 y 22. La memoria se escribe mediante un mecanismo de pooling (`SEM_WRITE=pool`, `SEM_RLS=1`, `SEM_LAYER=21` en las variantes v19c y posteriores) y se lee a través de un ridge read en la capa 18, con coeficientes `cᵢ = wᵢ kᵢᵀ(G+λI)⁻¹q`. Los checkpoints se cargan con `train_v4.load_resized(wrapper, path)` tras construir `ProjectConfig(**train_nested.variant_options(<variant>))`, y requieren un conjunto específico de variables de entorno según la variante (por ejemplo `MEM_ABSTAIN=carbon`, `CONF_FEAT=bounded`, `CONF_BIAS=0.5`, `SLOT_TOPK=2`, `SLOT_TAU=0.25`, `SLOT_TEMP=15`).

El entrenamiento se organiza en familias de variantes (v9big, v19c, v20c2, v21a, v30e/f/g, v31a/b, v32a y la línea v2 de diciembre de 2026). La línea v2 explora pérdidas de alineamiento de claves (`KALIGN` ridge/history, participation-ratio, InfoNCE sobre coeficientes de lectura) y no consigue mejoras significativas frente al control (±0,02). La innovación destacada es la lectura selectiva `READ_TOPK=k`, aplicada solo en inferencia (no_grad) sobre la capa 18: se conservan las k escrituras con mayor |cᵢ| y se reescala el resultado a la norma original de h, lo que lleva el recall@K8 de 0,278 a 0,347 y el recall@K16 de 0,069 a 0,194, superando por primera vez el gate de evaluación (recall@K8 ≥ 0,30 y recall@K16 ≥ 0,15). El coste conocido es una caída del rechazo ante preguntas nunca contadas (K4 de 0,33 a 0,04; K8 de 0,17 a 0,12; K16 de 0,08 a 0,04), porque la concentración top-k no separa preguntas contadas de no contadas (AUROC ≈ 0,5).

## Capacidades

- Recuperación de hechos memorizados en episodios de K hechos (K1 a K32) mediante módulos de memoria en capa.
- Abstención calibrada ante preguntas no memorizadas, con variantes de política (`MEM_ABSTAIN=carbon`, `MEM_ABSTAIN=gate`) y rasgos de confianza acotados.
- Evaluación de separabilidad told/twin mediante métrica d' y análisis de fugas (leak).
- Lectura selectiva en inferencia (`READ_TOPK`) sobre la capa 18 sin reentrenamiento.
- Ajuste fino con LoRA en la variante v31b (`head retrain + LoRA`).
- Capacidades heredadas del modelo base Qwen3.5-0.8B (generación de texto, razonamiento básico, código): no documentadas en la model card.
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Investigación sobre memoria en capa: servir como banco de pruebas reproducible para medir recall, abstención y capacidad de módulos de memoria de tamaño fijo en modelos pequeños, usando los episodios de `dataset/multifact_test_paper233.jsonl` y el gate `ops/evals/v2_post_gate_eval.py`.
- Estudio de la curva de saturación: comparar variantes (v21a, v21c, v30e/f/g, v31a/b, v32a) para caracterizar cómo decae el recall al pasar de K1 a K32 hechos, algo útil para diseñar esquemas de memoria externa en asistentes.
- Análisis de calibración de abstención: emplear las métricas de false refusal, twin refusal y leak para evaluar políticas de rechazo en sistemas que deben decir "no lo sé" ante información no vista.
- Prototipado de lectura selectiva: probar `READ_TOPK=k` como técnica de inferencia que concentra la lectura en las escrituras más relevantes cuando las claves son colineales (cos ≈ 0,8), aplicable a mecanismos de recuperación con claves correlacionadas.
- Reproducción académica: validar los resultados del preprint de Zenodo con los checkpoints exactos y las variables de entorno documentadas, útil para revisión por pares o replicación independiente.
- Docencia y formación: ilustrar en un curso de interpretabilidad cómo un modelo de 0,8B con memoria explícita se satura y cómo se diagnostica la separabilidad told/never-told con AUROC y d'.

## Benchmarks y rendimiento

Resultados del preprint sobre 438 pares told/twin en held-out, fp32:

| Fichero | Nombre en el paper | Recall | False refusal | Twin refusal | Leak | d' |
|---|---|---|---|---|---|---|
| `v21a/unified_nested_L18_v21a_blank.pt` | base | 0,470 | 0,272 | 0,477 | 0,187 | 0,55 |
| `v30e/v30e_s50.pt` | double twins | 0,329 | 0,523 | 0,838 | 0,075 | 0,93 |
| `v30f/v30f_s50.pt` | single twin | 0,402 | 0,400 | 0,785 | 0,096 | 1,05 |
| `v30g/v30g_s100.pt` | balanced twins | 0,516 | 0,210 | 0,596 | 0,174 | 1,05 |
| `v31a/v31a_head_seed{7,11,12}.pt` | head retrain (AUROC 0,892/0,894/0,893) | 0,427 | 0,247 | 0,537 | 0,059 | 0,78 |
| `v31b/v31b_s100.pt` | head retrain + LoRA | 0,534 | 0,100 | 0,527 | 0,089 | 1,35 |
| `v32a/v32a_s100.pt` | capacity pilot (16-40 hechos) | 0,461 | 0,290 | 0,653 | 0,144 | ~0,95 |

Resultados de la línea v2 (gate: recall@K8 ≥ 0,30 y recall@K16 ≥ 0,15):

| Fichero | Descripción | K1 | K2 | K4 | K8 | K16 | K32 | Gate |
|---|---|---|---|---|---|---|---|---|
| `v2_1a/v21a_s320_best.pt` | v21a | 0,40 | 0,431 | 0,306 | 0,111 | 0,028 | 0,028 | No |
| `v2_1c/v21c_s172_best.pt` | v21c paso 172 | 0,28 | 0,353 | 0,264 | 0,222 | 0,056 | 0,028 | No |
| `v2_1c/v21c_s272_kaggle_best.pt` | v21c s272 (base) | 0,32 | 0,412 | 0,361 | 0,278 | 0,069 | 0,028 | No |
| `v2_1d/v21d_ctrl_s100_kaggle_best.pt` | control +100 pasos | 0,36 | 0,431 | 0,403 | 0,25 | 0,069 | 0,028 | No |
| `v2_1d/v21d_e1_s100_kaggle_best.pt` | KALIGN ridge/history | 0,32 | 0,412 | 0,375 | 0,264 | 0,069 | 0,028 | No |
| `v2_1d/v21d_keypr_s100_kaggle_best.pt` | participation-ratio loss | 0,32 | 0,471 | 0,444 | 0,264 | 0,097 | 0,028 | No |
| `v2_1e/v21e_k0_s100_kaggle_best.pt` | key-alignment off | 0,36 | 0,431 | 0,403 | 0,208 | 0,069 | 0,028 | No |
| `v2_1e/v21e_kneg_s100_kaggle_best.pt` | key-alignment sign flipped | 0,32 | 0,412 | 0,389 | 0,25 | 0,083 | 0,028 | No |
| `v2_1f/v21f_kread_s100_kaggle_best.pt` | InfoNCE sobre coeficientes ridge | 0,32 | 0,471 | 0,389 | 0,264 | 0,083 | 0,028 | No |
| `v2_1c/v21c_s272_kaggle_best.pt` + `READ_TOPK=8` | lectura selectiva, sin entrenamiento | 0,40 | 0,569 | 0,458 | 0,347 | 0,194 | 0,111 | Sí |
| `v2_1c/v21c_s272_kaggle_best.pt` + `READ_TOPK=4` | lectura selectiva, sin entrenamiento | 0,44 | 0,608 | 0,514 | 0,333 | 0,153 | 0,028 | Sí |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 0,8B y los checkpoints se evalúan en fp32, lo que sugiere que caben en GPU de consumo, pero el tamaño exacto del wrapper con módulos de memoria no se documenta.
- GPU recomendadas: no disponibles. Por el tamaño del modelo base (0,8B), cualquier GPU con al menos 8 GB de VRAM debería ser suficiente en fp32; no se especifican A100, H100 ni RTX 4090 en la información.
- Cabe en GPU de consumo: previsiblemente sí (modelo base de 0,8B), aunque no se confirma en la model card.
- Opciones de despliegue: carga mediante el código del repositorio LongTearmMemory (`Model/`, `train_nested.py`, `train_v4.py`, `train_v4.load_resized`) y evaluación con `ops/evals/v2_post_gate_eval.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; los pesos son `.pt`, no GGUF ni safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria en capa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jommarn/ltm-ckpts-public | Base 0,8B + módulos no cuantificados | No disponible | Sí (capas 12/18/22) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No | No disponible en la información | Hugging Face |
| Alternativas de memoria en capa comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que la memoria se satura tras unas pocas decenas de hechos y que el modelo no es un asistente de producción.
- El recall cae drásticamente con K: en la mejor variante sin lectura selectiva, recall@K16 es 0,069 y recall@K32 es 0,028.
- La lectura selectiva `READ_TOPK=8` mejora el recall pero degrada la abstención: el rechazo ante preguntas nunca contadas cae de 0,33 a 0,04 en K4, de 0,17 a 0,12 en K8 y de 0,08 a 0,04 en K16.
- La concentración top-k no separa preguntas contadas de no contadas (AUROC ≈ 0,5), por lo que no sirve como señal de abstención.
- Las claves de la memoria son altamente colineales (coseno por pares ≈ 0,8), lo que dispersa el peso de la lectura lineal y limita la precisión.
- Los checkpoints requieren variables de entorno específicas por variante; cargarlos sin las flags correctas produce resultados incorrectos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero el modelo base Qwen3.5-0.8B es pequeño y los módulos de memoria no mitigan los sesgos del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja el uso en producción por las limitaciones de capacidad.
- Idiomas soportados: no disponibles; la model card incluye una sección en tailandés, pero no se declara el conjunto de idiomas del modelo.
- El repositorio pesa 108,3 GB, lo que puede dificultar su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jommarn/ltm-ckpts-public
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24866763
- Repositorio de código LongTearmMemory: no disponible como URL directa en la información (se mencionan `Model/`, `train_nested.py`, `train_v4.py`, `ops/evals/v2_post_gate_eval.py`, `v2_1c/code_v21_overlay.tgz`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
