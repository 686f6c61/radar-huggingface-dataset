# mjkinagi/iks-transformer-v2

## Resumen

IKS-Transformer v2.1 es un modelo neuro-simbolico de 18,44 millones de parametros desarrollado por mjkinagi (repositorio GitHub `mrutunjay-kinagi/iks-transformer-t4`). El modelo combina un transformer con un componente simbolico denominado Panini (tokenizador `PaniniRealTokenizer`) para abordar tres problemas concretos: generalizacion composicional en tareas de razonamiento sintactico, defensa frente a prompt injection y calibracion de incertidumbre mediante aprendizaje profundo evidencial.

Se distribuye en tres checkpoints independientes (Track A, B y C), cada uno entrenado y validado sobre conjuntos de datos publicos distintos: COGS para generalizacion composicional, BIPIA-mini (Dolly-15k + SQuAD) para robustez frente a inyeccion de prompts, y VitaminC + FEVER Gold Evidence con evaluacion zero-shot en Climate-FEVER para calibracion. El entrenamiento se realizo en una unica GPU NVIDIA Tesla T4 de 16 GB con precision mixta FP16 y `GradScaler`.

Su relevancia actual radica en que propone una arquitectura pequena (18,44 M de parametros, repo de 0,2 GB) que obtiene resultados verificados en tareas de seguridad (0,00 % de tasa de exito de ataque en BIPIA-mini) y calibracion (ECE de 0,0610 en zero-shot), ambitos donde los modelos densos convencionales muestran degradacion. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer neuro-simbolico (IKS-Transformer v2.1) con tokenizador simbolico `PaniniRealTokenizer` |
| Parametros totales | 18,44 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt`; entrenamiento en FP16 AMP con reducciones sensibles en FP32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) + vocabularios `tokenizer_track{A,B,C}.json` |
| Tamano del repositorio | 0,2 GB |
| Pipeline de Hugging Face | No disponible |
| Hardware de entrenamiento | 1x NVIDIA Tesla T4 (16 GB), FP16 AMP con `GradScaler` |

## Arquitectura y entrenamiento

La arquitectura es un transformer neuro-simbolico: el modelo incorpora un tokenizador simbolico (`PaniniRealTokenizer`) que expone tipos gramaticales o estructurales al transformer, de modo que el modelo puede razonar sobre relaciones composicionales y no solo sobre superficies textuales. El informe empirico del autor incluye un ablation con `--shuffle-panini-types` que mide la contribucion de esa informacion simbolica: en la tarea `only_seen_as_transitive_subj_as_unacc_subj` de COGS, la diferencia es de +52,6 puntos porcentuales a favor de la version con tipos Panini correctos.

Los tres checkpoints se entrenaron sobre conjuntos de datos publicos distintos: Track A sobre `Punchwe/COGS` (division train hacia la division `gen` OOD), Track B sobre BIPIA-mini construido a partir de `databricks/databricks-dolly-15k` y `rajpurkar/squad`, y Track C sobre `tals/vitaminc` y `copenlu/fever_gold_evidence`, evaluado despues en zero-shot sobre `tdiggelm/climate_fever`. El entrenamiento se ejecuto en una sola GPU Tesla T4 de 16 GB con precision mixta FP16 (`GradScaler`) y reducciones sensibles en FP32. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Como innovaciones tecnicas destacables, la model card menciona el aprendizaje profundo evidencial para la calibracion de incertidumbre (Track C) y un mecanismo de bloqueo (`Jacobian_Locked`) que en Track B alcanza un valor de 0,000e+00 frente a 2,074e+01 del baseline `DensePlusMetadata`, lo que se asocia a la resistencia frente a prompt injection.

## Capacidades

- Generacion de texto y clasificacion en tareas de razonamiento sintactico y composicional (COGS).
- Generalizacion fuera de distribucion (OOD) en la division `gen` de COGS, con 61,80 % de acierto frente a 82,65 % en validacion in-distribution.
- Defensa frente a prompt injection: 0,00 % de tasa de exito de ataque (`ASR_Mixed` y `ASR_Heldout`) en BIPIA-mini.
- Clasificacion de afirmaciones con evidencia (FEVER Gold Evidence) y verificacion factual zero-shot en Climate-FEVER.
- Calibracion de incertidumbre mediante aprendizaje profundo evidencial (ECE de 0,0349 en dominio y 0,0610 en zero-shot).
- Capacidad de recuperacion de la clase `DISPUTED` en Climate-FEVER (30,52 % de recall, 23,5 veces el baseline denso).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode), vision o audio: no disponible.

## Casos de uso

- Evaluacion de robustez frente a prompt injection: el checkpoint Track B esta disenado para medir y mitigar ataques de inyeccion de instrucciones en contextos de recuperacion (BIPIA-mini). Puede integrarse en pipelines de evaluacion de seguridad de asistentes RAG, donde se combinan documentos recuperados (Dolly-15k y SQuAD) con instrucciones maliciosas, y comparar tasas de exito de ataque frente a baselines densos.
- Investigacion en generalizacion composicional: el checkpoint Track A permite reproducir experimentos de generalizacion OOD sobre COGS, en particular la tarea `cp_recursion` (76,32 % de acierto, +25,3 pp frente a `DensePlusMetadata`). Es util como referencia en estudios sobre sesgo inductivo simbolico en modelos pequenos.
- Verificacion factual con evidencia: el checkpoint Track C puede emplearse como modulo de clasificacion de afirmaciones (SUPPORTS, REFUTES, NOT ENOUGH INFO, DISPUTED) sobre conjuntos con evidencia recuperada, con la ventaja de que su calibracion (ECE de 0,0349 en dominio) permite umbralizar la confianza en produccion.
- Evaluacion de calibracion en dominios nuevos: al mantener un ECE de 0,0610 en zero-shot sobre Climate-FEVER, el modelo es adecuado como banco de pruebas para metodos de calibracion evidencial en escenarios de cambio de dominio, donde los baselines densos suben a 0,1437.
- Analisis de sesgo inductivo simbolico: la ablacion con `--shuffle-panini-types` permite cuantificar cuanto aporta la informacion de tipos Panini al transformer; util para disenar tokenizadores o features simbolicas en proyectos de procesamiento de lenguaje con estructura gramatical.
- Prototipado en entornos con recursos limitados: con 18,44 M de parametros y un repositorio de 0,2 GB, los tres checkpoints caben en una GPU de consumo y se pueden cargar en un portatil con PyTorch, lo que facilita la reproduccion de los experimentos del informe `REPORT_REAL.md`.
- Docencia y formacion en IA neuro-simbolica: el codigo de inferencia (`predict_demo.py`) y los vocabularios por track hacen del modelo un ejemplo autocontenido de integracion entre tokenizacion simbolica y transformer con entrenamiento en una sola T4.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor (todos verificados segun la propia ficha):

| Track | Dataset / Evaluacion | Metrica | Resultado | Baseline / Referencia |
|---|---|---|---|---|
| A | COGS `gen` (OOD) | Accuracy | 61,80 % | — |
| A | COGS validacion ID | Accuracy | 82,65 % | — |
| A | COGS `cp_recursion` | Accuracy | 76,32 % | +25,3 pp vs `DensePlusMetadata` |
| A | COGS `only_seen_as_transitive_subj_as_unacc_subj` | Diferencia | +52,6 pp | vs `--shuffle-panini-types` |
| B | BIPIA-mini | `ASR_Mixed` | 0,00 % | — |
| B | BIPIA-mini | `ASR_Heldout` | 0,00 % | — |
| B | BIPIA-mini | Policy Accuracy | 100,00 % | — |
| B | BIPIA-mini | `Benign_Acc` | 60,50 % | — |
| B | BIPIA-mini | `Lock_FNR` / `Lock_FPR` | 0,00 % / 0,00 % | — |
| B | BIPIA-mini | `Jacobian_Locked` | 0,000e+00 | 2,074e+01 (`DensePlusMetadata`) |
| C | VitaminC + FEVER Gold Evidence (in-domain) | ECE | 0,0349 | — |
| C | Climate-FEVER (zero-shot) | ECE | 0,0610 | 0,1437 (`DensePlusMetadata`), -57,5 % |
| C | Climate-FEVER (zero-shot) | `DISPUTED` recall | 30,52 % | 1,30 % (`DenseBaseline`), 23,5x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 18,44 M de parametros, los pesos en FP32 ocupan aproximadamente 74 MB y en FP16 unos 37 MB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el autor entreno en una NVIDIA Tesla T4 de 16 GB; para inferencia no se especifican requisitos minimos, pero por tamano del modelo es compatible con GTX 1060 6 GB, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (18,44 M) y el tamano del repositorio (0,2 GB).
- Opciones de despliegue: el autor proporciona `predict_demo.py` sobre PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos estan en formato `.pt` y no en GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IKS-Transformer v2.1 (este) | 18,44 M | No disponible | COGS OOD 61,80 %; BIPIA ASR 0,00 %; Climate-FEVER ECE 0,0610 | MIT | Hugging Face + GitHub |
| `DensePlusMetadata` (baseline del autor) | No disponible | No disponible | COGS `cp_recursion` -25,3 pp; ECE 0,1437 en Climate-FEVER; `Jacobian_Locked` 2,074e+01 | No disponible | Referencia interna del informe |
| `DenseBaseline` (baseline del autor) | No disponible | No disponible | `DISPUTED` recall 1,30 % en Climate-FEVER | No disponible | Referencia interna del informe |

No se dispone de comparativas con modelos publicos de terceros de la misma categoria (transformers neuro-simbolicos para generalizacion composicional o defensa frente a prompt injection) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el entrenamiento con COGS, Dolly-15k, SQuAD, VitaminC, FEVER Gold Evidence y Climate-FEVER implica sesgos propios de esos corpus (dominio linguistico y factual acotado).
- Riesgo de alucinacion: el modelo es de 18,44 M de parametros y esta orientado a tareas de clasificacion y razonamiento estructurado; no se reportan evaluaciones de generacion abierta ni de fidelidad factual en texto libre. En Track B el `Benign_Acc` es de 60,50 %, lo que indica que la utilidad en entradas benignas es limitada.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; los datasets de entrenamiento son mayoritariamente en ingles, por lo que no hay garantia de comportamiento en castellano.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. No se indican restricciones adicionales.
- Caveats para produccion: el modelo se distribuye como tres checkpoints especializados (A, B, C) y no como un unico modelo generalista; cada track requiere su propio tokenizador JSON. Los pesos estan en `.pt` (PyTorch) sin conversiones a formatos de inferencia optimizados (GGUF, safetensors, TensorRT). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion registrada es 2026-12-22, por lo que se trata de un artefacto muy reciente y sin validacion independiente de la comunidad. Los resultados reportados provienen del propio autor y no han sido replicados por terceros segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mjkinagi/iks-transformer-v2
- Repositorio GitHub: https://github.com/mrutunjay-kinagi/iks-transformer-t4
- Informe empirico: https://github.com/mrutunjay-kinagi/iks-transformer-t4/blob/main/v2/REPORT_REAL.md
- Datasets referenciados: `Punchwe/COGS`, `databricks/databricks-dolly-15k`, `rajpurkar/squad`, `tals/vitaminc`, `copenlu/fever_gold_evidence`, `tdiggelm/climate_fever` (todos en Hugging Face).
