# HarleyCooper/ac-repair-1959-llm-lejepa

## Resumen

`ac-repair-1959-llm-lejepa` es un repositorio de adaptadores LoRA y telemetria de evaluacion publicado por HarleyCooper, resultado de una ablacion controlada sobre tecnicas de entrenamiento auto-supervisado (LLM-JEPA, LeJEPA con SIGReg) y cuantizacion simulada (*fake quantization* con Substrate). El modelo no es un LLM nuevo: son adaptadores PEFT entrenados sobre dos modelos base de la familia Qwen, `Qwen/Qwen3-0.6B` (751M parametros densos) y `Qwen/Qwen3.5-2B` (2.27B parametros, arquitectura hibrida 3:1 DeltaNet).

El dominio de entrenamiento es un corpus muy especifico: `HarleyCooper/volume2gym-ac-repair-1959`, compilado a partir del manual de dominio publico de la Marina de EE. UU. *Utilities Man 1 & C* (`NAVPERS 10657-B`, 1959). El objetivo es medir el efecto de las perdidas JEPA y de la cuantizacion simulada sobre tareas de recuperacion de reglas (*rule_family*) en un regimen *closed-book*.

Su relevancia es metodologica mas que de producto: publica telemetria completa (KL entre precisiones, top-1 de acuerdo, cosine con el manual, curvas de perdida) de 8 ejecuciones con semilla, pasos, rango LoRA y tasa de aprendizaje identicos, lo que permite comparar regimenes de entrenamiento y cuantizacion de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer denso (Qwen3-0.6B) y transformer hibrido 3:1 DeltaNet (Qwen3.5-2B) |
| Parametros totales | 751M (base Qwen3-0.6B) y 2.27B (base Qwen3.5-2B); adaptadores LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_0 con imatrix (evaluados con Substrate) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA PEFT (rango 16, alpha 32) entrenados sobre dos bases distintas: `Qwen/Qwen3-0.6B`, un transformer denso de 751M parametros, y `Qwen/Qwen3.5-2B`, un modelo hibrido de 2.27B con atencion DeltaNet en proporcion 3:1. No se entrena un modelo desde cero: se parte de los pesos base y se anaden adaptadores de bajo rango.

Las ejecuciones se hicieron en NVIDIA A100-SXM4-80GB mediante Hugging Face Jobs (IDs `6b29c373b24e6835cb5e8a44` y `6b29d3de1ba84414f289d3cf`). Todos los regimenes comparten semilla (`1959`), 144 pasos de optimizador, 6 epocas, batch efectivo 8, tasa de aprendizaje 2e-4 con decaimiento coseno y formato *empty-think* de Substrate. Se comparan cuatro regimenes por base: `base_zero_shot`, `sft_only`, `llm_jepa` y `llm_lejepa_sigreg`. Los desplazamientos de consulta `[PRED]` y las cabezas predictoras multi-tap se descartan en inferencia, por lo que no anaden coste en tiempo de ejecucion. La novedad tecnica es la combinacion de perdidas JEPA (prediccion en espacio latente) y LeJEPA con regularizacion SIGReg, junto con cuantizacion simulada durante el entrenamiento.

## Capacidades

- Ajuste de dominio sobre conocimiento tecnico de un manual concreto (reparacion de instalaciones, *Utilities Man*, Marina de EE. UU., 1959).
- Recuperacion de reglas (*rule_family*) en regimen *closed-book*, es decir, sin acceso al documento en inferencia.
- Generacion de texto condicionada por adaptadores LoRA sobre Qwen3-0.6B y Qwen3.5-2B.
- Compatibilidad con cuantizacion Q8_0 y Q4_0 (imatrix) evaluada y medida en telemetria.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; el formato de entrenamiento usa etiquetas think vacias.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de metodos de entrenamiento auto-supervisado: el repositorio sirve como referencia reproducible para comparar SFT puro frente a LLM-JEPA y LeJEPA+SIGReg con hiperparametros fijados.
- Estudio de robustez a cuantizacion: la telemetria de KL(BF16 || Q8_0) y KL(BF16 || Q4_0_imatrix) permite analizar cuanto degrada cada precision a un adaptador de dominio.
- Recuperacion de conocimiento tecnico cerrado: el adaptador puede usarse para responder consultas sobre el manual NAVPERS 10657-B sin recuperar el documento en tiempo de inferencia.
- Experimentos de destilacion de dominio en modelos pequenos: util para validar si un modelo de 751M o 2.27B puede absorber un corpus tecnico acotado con LoRA.
- Evaluacion de arquitecturas hibridas: permite comparar el comportamiento de un transformer denso (Qwen3-0.6B) frente a un hibrido DeltaNet (Qwen3.5-2B) bajo el mismo regimen de entrenamiento.
- Base para pipelines de cuantizacion con imatrix: los datos de Q4_0_imatrix y top-1 de acuerdo con BF16 sirven para calibrar decisiones de despliegue en hardware limitado.
- Reproduccion de ablaciones: los JSON de resultados y las curvas de perdida permiten replicar el estudio o extenderlo a otros corpus.

## Benchmarks y rendimiento

Resultados de la ablacion controlada sobre el split de test `rule_family` no visto, regimen *closed-book*, n = 24:

| Modelo | Regimen | Val BF16 | Test BF16 | Test Q4_0_imatrix | KL(BF16 \|\| Q8_0) | KL(BF16 \|\| Q4_0_imatrix) | top-1(BF16, Q4_0) | Manual Cosine |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-0.6B (751M) | base_zero_shot | 0.0517 | 0.0258 | 0.0638 | 0.00253 | 0.14743 | 83.72% | 0.8267 |
| Qwen3-0.6B (751M) | sft_only | 0.0965 | 0.0724 | 0.0873 | 0.01533 | 0.94256 | 73.81% | 0.7386 |
| Qwen3-0.6B (751M) | llm_jepa | 0.1087 | 0.0838 | 0.1067 | 0.01554 | 0.80395 | 76.14% | 0.7476 |
| Qwen3-0.6B (751M) | llm_lejepa_sigreg | 0.0787 | 0.0832 | 0.0518 | 0.01727 | 0.94558 | 72.59% | 0.7214 |
| Qwen3.5-2B (2.27B) | base_zero_shot | 0.0777 | 0.0629 | 0.0532 | 0.00103 | 0.06590 | 89.34% | 0.7798 |
| Qwen3.5-2B (2.27B) | sft_only | 0.1432 | 0.1458 | 0.1165 | 0.00419 | 0.35759 | 84.00% | 0.6093 |
| Qwen3.5-2B (2.27B) | llm_jepa | 0.1262 | 0.1129 | 0.1255 | 0.00391 | 0.33115 | 84.98% | 0.6209 |
| Qwen3.5-2B (2.27B) | llm_lejepa_sigreg | 0.1390 | 0.1131 | 0.0590 | 0.00780 | 0.57204 | 79.89% | 0.6411 |

Observaciones derivadas de la tabla: en Qwen3-0.6B, `llm_jepa` obtiene el mejor Test BF16 (0.0838) y el mejor Test Q4_0_imatrix (0.1067) del grupo. En Qwen3.5-2B, `sft_only` logra el mejor Test BF16 (0.1458), mientras que `llm_jepa` logra el mejor Test Q4_0_imatrix (0.1255) y la menor KL frente a Q4_0 (0.33115). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia sobre Qwen3-0.6B: cabe en GPU de consumo; en BF16 ocupa aproximadamente 1.5 GB de pesos mas KV cache y overhead.
- Inferencia sobre Qwen3.5-2B: en BF16 ocupa aproximadamente 4.5 GB de pesos; requiere GPU con al menos 8 GB de VRAM para contexto moderado.
- Cuantizacion Q4_0_imatrix reduce el peso a aproximadamente 0.4 GB (0.6B) y 1.2 GB (2B), permitiendo despliegue en GPUs de consumo con 4-8 GB.
- GPU recomendadas: NVIDIA A100-SXM4-80GB fue la usada para entrenamiento; para inferencia bastan RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con los formatos base; los adaptadores LoRA PEFT pueden cargarse con la libreria `peft` o fusionarse en los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ac-repair-1959-llm-lejepa (Qwen3-0.6B) | 751M + LoRA r=16 | no disponible | Test BF16 0.0838, Q4_0 0.1067 | apache-2.0 | Hugging Face |
| ac-repair-1959-llm-lejepa (Qwen3.5-2B) | 2.27B + LoRA r=16 | no disponible | Test BF16 0.1129, Q4_0 0.1255 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 751M | no disponible | Test BF16 0.0258 (zero-shot) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2.27B | no disponible | Test BF16 0.0629 (zero-shot) | apache-2.0 | Hugging Face |

La comparativa se limita a las bases Qwen utilizadas en el propio estudio, ya que no se dispone de datos de modelos comparables en la misma tarea de recuperacion de reglas del manual NAVPERS 10657-B.

## Limitaciones y advertencias

- El dominio es extremadamente estrecho: el manual de 1959 sobre *Utilities Man*; fuera de ese ambito el adaptador no aporta valor y puede degradar el rendimiento de la base.
- El tamano de evaluacion es reducido (n = 24 en test *rule_family*), por lo que las diferencias entre regimenes deben interpretarse con cautela.
- Riesgo de alucinacion: los modelos pequenos (0.6B y 2B) tienden a fabricar detalles tecnicos cuando no tienen la regla en el contexto; el regimen *closed-book* agrava este riesgo.
- Sesgos conocidos: no documentados en la informacion proporcionada; el corpus de origen es un manual militar estadounidense de 1959, con el sesgo de su epoca.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el corpus de entrenamiento procede de un documento de dominio publico; conviene verificar la procedencia de los datos derivados.
- Los adaptadores se entrenaron con un formato *empty-think* especifico de Substrate; usarlos fuera de ese formato puede alterar el comportamiento.
- Los tags del repositorio incluyen `region:us`, lo que puede implicar restricciones de acceso segun la jurisdiccion del usuario.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingues ni ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarleyCooper/ac-repair-1959-llm-lejepa
- Dataset de entrenamiento: https://huggingface.co/datasets/HarleyCooper/volume2gym-ac-repair-1959
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
