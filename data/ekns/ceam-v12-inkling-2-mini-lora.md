# ekns/ceam-v12-inkling-2-mini-lora

## Resumen

`ekns/ceam-v12-inkling-2-mini-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` para una tarea muy concreta: reconciliar registros operativos conflictivos y devolver una respuesta respaldada por los identificadores de registro que la sustentan, o abstenerse explícitamente cuando la evidencia disponible no permite responder. El adaptador fue desarrollado por el usuario `ekns` y presentado a la pista `ft-inkling` de la White Circle Halo Competition.

La tarea consiste en leer un archivo de registros sintéticos junto con reglas de autoridad, alcance y vigencia temporal, y responder a una pregunta de opción múltiple con el formato exacto `ANSWER: X` / `EVIDENCE: REC-xxxx, REC-yyyy`, o `ANSWER: U` / `EVIDENCE: NONE` cuando no hay respuesta válida. El adaptador añade 11.092.992 parámetros entrenables (rango 23, alpha 46) sobre las proyecciones de atención de las 24 capas del modelo base, con un total de 240 tensores LoRA en BF16.

Su relevancia radica en que demuestra una mejora sustancial en una tarea de razonamiento en contexto con abstención: en 120 ejemplos de plantillas nuevas no vistas, el adaptador alcanza un 80,0 % de éxito estricto frente al 28,3 % del modelo base, reduciendo además la longitud media de salida de 30,0 a 15,2 tokens. Es un artefacto experimental orientado a estudiar la reconciliación de evidencia concisa sin módulo de recuperación externo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer con capas recurrentes con pesos compartidos |
| Parámetros totales | 11.092.992 parámetros entrenables en el adaptador (240 tensores BF16); parámetros del modelo base: no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 4.096 tokens (`max_length` de entrenamiento); prompts de evaluación de ~3.000 tokens |
| Tipos de cuantización | no disponible (adaptador en BF16; cuantizaciones del base no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, un modelo cuya arquitectura ejecuta las capas 6 a 17 en tres pasadas recurrentes con pesos compartidos. El LoRA adapta las proyecciones `q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj` (proyecciones `.linear`) de la autoatención en todas las capas 0 a 23, con rango 23, alpha 46 y dropout 0,0. Los pesos del modelo base y las compuertas recurrentes de mensajes permanecen congelados.

El entrenamiento se realizó mediante supervisión fina (SFT) con PEFT LoRA dentro de la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`, sobre 600 ejemplos (`train_sft.jsonl`) durante 120 pasos de optimizador, con `per_device_train_batch_size=1`, acumulación de gradientes de 8, learning rate 2e-4 con schedule coseno, 8 pasos de calentamiento, BF16, empaquetado de secuencias (`packing=true`), longitud máxima 4.096 y semilla 42. En evaluación se fija `reasoning_effort="none"`, solicitando respuestas directas sin traza de razonamiento dedicada, aunque el modelo sigue procesando el prompt completo de ~3.000 tokens y la computación recurrente interna.

## Capacidades

- Reconciliación de registros conflictivos: identifica la respuesta correcta entre opciones múltiples a partir de un archivo de registros y reglas de autoridad, alcance y vigencia.
- Razonamiento sobre supersesión de registros, referencias de dos saltos y cortes por fecha efectiva.
- Manejo de distractores cercanos (*near-miss*) y detección de evidencia ausente.
- Abstención explícita: devuelve `ANSWER: U` / `EVIDENCE: NONE` cuando los registros no establecen una respuesta.
- Citado de evidencia: devuelve los identificadores de registro en orden exacto que sustentan la respuesta.
- Formato de salida estricto y conciso: respuestas de ~15 tokens de media.
- Procesamiento de prompts largos (~3.000 tokens) en contexto sin recuperación externa.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Auditoría de registros operativos sintéticos: el adaptador lee un archivo completo de registros con reglas de vigencia y devuelve la respuesta respaldada por los IDs exactos, útil para validar pipelines de reconciliación de datos antes de llevarlos a producción.
- Sistemas de abstención en dominios regulados: cuando la evidencia es insuficiente, el modelo devuelve explícitamente `ANSWER: U`, un comportamiento deseable en flujos donde una respuesta inventada es peor que no responder.
- Investigación sobre razonamiento en contexto: sirve como artefacto reproducible para estudiar cómo un LoRA de bajo rango mejora la selección de contenido y la disciplina de formato sin módulo de recuperación externo.
- Evaluación de técnicas de SFT con PEFT: la configuración publicada (rango, alpha, módulos adaptados, schedule) permite replicar el experimento y comparar variantes de adaptación sobre arquitecturas recurrentes.
- Clasificación con cita de fuentes en conjuntos de opción múltiple: el patrón `ANSWER` + `EVIDENCE` es trasladable a tareas de preguntas y respuestas donde se exige trazabilidad de la fuente.
- Benchmarking de robustez a plantillas: los paneles de evaluación con plantillas familiares y no familiares permiten medir la generalización del adaptador ante cambios de formato de prompt.
- Filtrado de distractores en pipelines de datos: el modelo puede emplearse para descartar registros obsoletos o no aplicables según reglas de fecha efectiva y autoridad.

## Benchmarks y rendimiento

Evaluación con decodificación greedy sin padding (`B=1`), tope de 128 tokens para el base y 24 tokens para el adaptador (0 truncamientos del adaptador):

| Panel | Base (estricto) | Adaptador (estricto) | Tokens medios (base -> adaptador) |
|---|---:|---:|---:|
| Plantillas nuevas no familiares (`eval_ood_fresh_s9002`, 120 ítems) | 34/120 (28,3 %) | 96/120 (80,0 %) | 30,0 -> 15,2 |
| Plantillas nuevas familiares (`eval_id_fresh_s9001`, 120 ítems) | 47/120 (39,2 %) | 101/120 (84,2 %) | 22,6 -> 15,5 |
| Plantillas no familiares originales (`eval_ood_templates`, 120 ítems) | 25/120 (20,8 %) | 97/120 (80,8 %) | 30,5 -> 15,7 |

Auditoría de sensibilidad que permite solo espacios en blanco antes del marcador de fin de mensaje: el base sube a 42/120 (35,0 %), 50/120 (41,7 %) y 33/120 (27,5 %) en los tres paneles respectivamente, mientras el adaptador mantiene 96/120 (80,0 %). Los 240 ítems frescos produjeron salidas idénticas con semillas greedy 42, 101 y 202 (tres repeticiones de evaluación de un único checkpoint, no tres entrenamientos independientes). Los paneles frescos se excluyeron del entrenamiento y se usaron para selección de checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del modelo base `Inkling-2-Mini`, no especificado.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó en la imagen `halo:blackwell-1.3.0`, lo que sugiere hardware Blackwell, pero no se detalla el modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT LoRA sobre safetensors; puede cargarse con la librería `peft` sobre el modelo base. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; sí se conoce la longitud media de salida del adaptador (15,2 a 15,7 tokens) y que el prompt de entrada ronda los 3.000 tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ekns/ceam-v12-inkling-2-mini-lora` (adaptador) | LoRA sobre Inkling-2-Mini | 11.092.992 entrenables | 4.096 | 80,0 % estricto en OOD fresh | Apache 2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` (base) | Transformer con capas recurrentes | no disponible | no disponible | 28,3 % estricto en OOD fresh | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría o tarea en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto experimental: el propio autor indica que es un artefacto para estudiar reconciliación de evidencia en contexto y que un uso operativo real requeriría validación de dominio.
- Riesgo de alucinación: aunque el adaptador mejora la disciplina de formato y la abstención, no se mide de forma aislada el razonamiento interno; la mejora combina selección de contenido y disciplina de respuesta.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: idiomas soportados no disponibles; el contexto de entrenamiento es de 4.096 tokens y los prompts de evaluación rondan los 3.000 tokens.
- Restricciones de licencia: Apache 2.0 en el adaptador; la licencia del modelo base no se especifica en la información disponible, por lo que debe verificarse antes de uso comercial.
- Dependencia del modelo base: el adaptador requiere cargar `thinkingmachines/Inkling-2-Mini` en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`; los commits posteriores de documentación no alteran la revisión congelada del adaptador (`37001ad5e2463332ecb0cfd1c4b4f8acddd99767`).
- Evaluación limitada: los resultados provienen de un único checkpoint entrenado con 600 ejemplos y 120 pasos; las repeticiones con distintas semillas son de evaluación, no de entrenamiento.
- Formato de salida rígido: el grading canónico exige formato exacto, respuesta coincidente e IDs de registro en orden exacto; desviaciones de formato penalizan aunque el contenido sea correcto.
- Sin módulo de recuperación externa: el modelo depende de que el archivo completo de registros quepa en el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekns/ceam-v12-inkling-2-mini-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo y ejemplos: https://huggingface.co/spaces/ekns/ceam-v12-demo
- Dataset, código de evaluación y logs: https://huggingface.co/datasets/ekns/ceam-v12-benchmark/tree/8b28d95d5546af630c9d12baeea3fdb8f53674a5
- Configuración de entrenamiento: https://huggingface.co/datasets/ekns/ceam-v12-benchmark/blob/8b28d95d5546af630c9d12baeea3fdb8f53674a5/configs/ceam_v12_all_layers_matched_s42.yaml
- Script de auditoría y regrade: https://huggingface.co/datasets/ekns/ceam-v12-benchmark/blob/8b28d95d5546af630c9d12baeea3fdb8f53674a5/scripts/ceam_audit_and_regrade.py
- Resultados de regrade verificados: https://huggingface.co/datasets/ekns/ceam-v12-benchmark/blob/8b28d95d5546af630c9d12baeea3fdb8f53674a5/eval_receipts/b1_qual/verified_regrade.json
