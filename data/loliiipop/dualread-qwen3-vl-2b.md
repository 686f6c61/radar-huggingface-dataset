# loliiipop/DualRead-Qwen3-VL-2B

## Resumen

DualRead-Qwen3-VL-2B es un conjunto de checkpoints (actor y lectores de confianza) derivados de Qwen/Qwen3-VL-2B-Instruct, publicados por el usuario loliiipop como material de investigacion asociado al articulo "Separating Capability from Confidence: Grounded Dual-State Calibration for GRPO-Trained Medical Vision-Language Models" (AAAI 2027, autores Yangyang Xie, Ke Hao, Jiaqi Liu, Yun Gu y Xinglin Zhang). El modelo aborda la respuesta a preguntas visuales en el ambito medico (medical VQA) en ingles, anadiendo un mecanismo de calibracion de la confianza en dos estados (pre-respuesta y post-respuesta) para separar la capacidad de respuesta de la confianza declarada.

El repositorio no contiene un unico modelo, sino una coleccion organizada en tres carpetas independientes (`seed-17`, `seed-29` y `seed-43`). Cada semilla incluye un actor congelado del paso 117 y dos variantes de lector de confianza (`reader.safetensors` y `legacy/reader.safetensors`). El modelo base tiene 2B parametros y se ha ajustado con GRPO de parametros completos sobre SLAKE-train en ingles. Su relevancia actual radica en la evaluacion de calibracion y fiabilidad en dominios medicos, un area donde la confianza mal calibrada es un riesgo critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL-2B-Instruct) |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct, un modelo vision-language de 2B parametros, y se ajusta con GRPO (Group Relative Policy Optimization) de parametros completos sobre el conjunto SLAKE-train en ingles. El entrenamiento se realizo durante tres epocas con group size 8, batch global 128 y AdamW con tasa de aprendizaje 1e-6. Los actores RLVR guardados corresponden al paso 117.

Sobre cada actor congelado se entrenan dos lectores de confianza que consumen la solubilidad pre-respuesta y la evidencia visual post-respuesta obtenidas de una reproduccion de cada respuesta greedy. La calibracion de temperatura y el entrenamiento usan subconjuntos de SLAKE-train disjuntos por imagen. La innovacion tecnica principal es el esquema DualRead, que separa la capacidad generativa (actor) de la estimacion de confianza (lector), permitiendo una puntuacion calibrada (`dualread`) distinta de la puntuacion verbalizada por el propio actor.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (VQA) en ingles.
- Razonamiento visual sobre imagenes medicas (SLAKE, VQA-RAD, PathVQA, VQA-Med 2019).
- Estimacion de confianza calibrada mediante lector dual (estado de respuesta y evidencia visual).
- Puntuacion verbalizada propia del actor (sin lector) y puntuacion calibrada DualRead.
- Soporte de evaluacion contrafactual (OOD y CCG-AUC).
- No se documenta soporte de tool calling, agentes, ni capacidades multilingues.

## Casos de uso

- Investigacion en calibracion de modelos medico-visuales: el lector DualRead permite medir la fiabilidad de la confianza declarada frente a la exactitud real en SLAKE-test y dominios OOD, usando las tres semillas para comparacion multi-semilla.
- Evaluacion de robustez fuera de distribucion: los checkpoints permiten calcular metricas OOD6 y OOD3 (VQA-RAD, PathVQA, VQA-Med 2019) para estudiar el comportamiento bajo cambio de distribucion.
- Analisis contrafactual de respuestas medicas: el esquema de lectura pre/post respuesta facilita estudiar como cambia la confianza cuando se altera la evidencia visual.
- Reproduccion de resultados academicos: el repositorio y las notas de reproducibilidad permiten verificar las cifras de la Tabla 1 y la Figura 4 del articulo.
- Comparacion de variantes de lector: la seleccion `two_branch` frente a `legacy_with_decoder_stats` permite analizar el efecto de incluir estadisticas del decodificador en la confianza.
- Docencia e investigacion en RLVR aplicado a VLM: el pipeline GRPO con actores congelados en el paso 117 sirve como caso de estudio reproducible para tecnicas de refuerzo en modelos vision-language.

## Benchmarks y rendimiento

Medias de la Tabla 1 del articulo a traves de las tres semillas:

| Metrica | Valor |
|---|---:|
| ID Acc | 0.639 |
| ID AUROC | 0.952 |
| ID Natural (CCG-AUC) | 0.784 |
| ID Strict (CCG-AUC) | 0.738 |
| OOD6 Acc | 0.494 |
| OOD6 AUROC | 0.666 |
| OOD3 Natural (CCG-AUC) | 0.624 |
| OOD3 Strict (CCG-AUC) | 0.561 |

ID corresponde a SLAKE-test (1.061 preguntas). OOD6 es la media macro de fiabilidad sobre seis dominios. OOD3 cubre solo VQA-RAD, PathVQA y VQA-Med 2019 cerrado; las estimaciones contrafactuales son descriptivas por el tamano reducido de las muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repo es de 14,7 GB, lo que incluye tres semillas completas (actores y lectores), no un unico checkpoint.
- GPU recomendadas: no disponible; por el tamano del modelo base (2B) es plausible ejecutarlo en GPU consumer, pero no se documenta.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: el flujo documentado usa el script `infer.py` del repositorio DualRead con `--repo-id` o `--checkpoint`; el modelo Transformers y su procesador viven bajo `seed-43/actor/` y se cargan con la funcion `load_reader` del proyecto. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualRead-Qwen3-VL-2B | 2B | no disponible | VQA medica + calibracion dual | Apache 2.0 | Hugging Face (repo de investigacion) |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Otros VLM medicos de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion en VQA medica en ingles, calibracion y evaluacion contrafactual.
- La confianza puede fallar bajo cambio de distribucion (distribution shift).
- La puntuacion mide la concordancia con el evaluador del benchmark; no puede establecer un diagnostico, localizacion anatomica ni seguridad clinica.
- No se ha validado el despliegue clinico ni el uso autonomo en atencion al paciente.
- No mezclar lectores y actores entre semillas.
- El actor por si solo emite la respuesta original y su propia puntuacion verbalizada; la confianza calibrada requiere el valor `dualread` devuelto por el lector.
- Las estimaciones OOD3 son descriptivas por el tamano reducido de las muestras.
- Mantener los datos sensibles en privado.
- Licencia Apache 2.0 con avisos adicionales en `NOTICE` y cambios documentados en `MODIFICATIONS.md`.

## Enlaces

- Hugging Face: https://huggingface.co/loliiipop/DualRead-Qwen3-VL-2B
- Repositorio DualRead: https://github.com/EndoluminalSurgicalVision-IMR/DualRead
- Nota de reproducibilidad: https://github.com/EndoluminalSurgicalVision-IMR/DualRead/blob/main/docs/reproducibility.md
- Comprobaciones de exportacion: https://github.com/EndoluminalSurgicalVision-IMR/DualRead/blob/main/EXPORT_CHECKS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
