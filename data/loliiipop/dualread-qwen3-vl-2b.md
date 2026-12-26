# loliiipop/DualRead-Qwen3-VL-2B

## Resumen

DualRead-Qwen3-VL-2B es un checkpoint de investigación para respuesta visual a preguntas (VQA) médicas que combina un actor Qwen3-VL-2B-Instruct afinado con GRPO y lectores de confianza separados ("readers") en tres ejecuciones independientes (seed-17, seed-29 y seed-43). El autor (loliiipop) publica los pesos como colección de artefactos acompañados del repositorio de código DualRead, asociado a un artículo aceptado en AAAI 2027 sobre calibración "dual-state" para modelos vision-language médicos entrenados con GRPO.

El modelo resuelve el problema de calibrar la confianza en diagnóstico por imagen médica: a partir de una imagen (por ejemplo, una modalidad radiológica o histopatológica) y una pregunta en inglés, el actor emite la respuesta y una puntuación verbalizada, mientras que el lector calcula una puntuación posterior a la respuesta con evidencia visual ("post-answer score"). El objetivo es separar la capacidad del modelo de la fiabilidad de su confianza, algo clave en aplicaciones clínicas de apoyo a la decisión donde la calibración es tan importante como la precisión.

El repositorio ocupa 14,7 GB y contiene tres seeds completos; cada seed es un run independiente con los pesos del actor y dos versiones de lector (`reader.safetensors` y `legacy/reader.safetensors`). La licencia Apache 2.0 permite reutilización amplia, siempre que se respeten las advertencias de uso clínico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-2B-Instruct, afinado completo) |
| Parametros totales | 2B (2 x 10^9, modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (actor y readers; coleccion de tres seeds) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-2B-Instruct`, un transformer vision-language de 2B parámetros, y se aplica un entrenamiento con GRPO (Group Relative Policy Optimization) de parámetro completo sobre `SLAKE-train` en inglés, durante tres épocas con tamaño de grupo 8, batch global 128, optimizador AdamW con lr 1e-6. Los actores guardados corresponden al paso 117. Además del actor, se entrenan dos "readers" (lectores): uno basado en `reader.safetensors` que combina solvencia pre-respuesta y evidencia visual post-respuesta, y otro "legacy" que añade un residual ajustado sobre diez estadísticas del decoder. La calibración de temperatura y el entrenamiento se realizan sobre subconjuntos disjuntos de imágenes dentro de SLAKE-train.

La innovación técnica es la separación entre capacidad (el actor) y confianza calibrada (los readers), que puntúa cada respuesta en función de la evidencia visual recuperada y de la solvencia de la pregunta, produciendo un valor `dualread` como confianza calibrada. El artículo de referencia es *Separating Capability from Confidence: Grounded Dual-State Calibration for GRPO-Trained Medical Vision-Language Models* (AAAI, 2027).

## Capacidades

- Generación de respuestas a preguntas visuales médicas (VQA) en inglés a partir de imágenes.
- Salida de una puntuación de confianza verbalizada por parte del actor.
- Cálculo de una confianza calibrada (`dualread`) mediante los lectores pre/post-respuesta.
- Evaluación de solvencia de la pregunta y evidencia visual posterior a la respuesta.
- Soporte de tres ejecuciones independientes (seed-17, seed-29, seed-43) para comparación multi-seed.
- No incluye tool calling, agents ni modos de thinking propios; la capacidad se hereda de Qwen3-VL-2B-Instruct sin adaptación adicional indicada.

## Casos de uso

- Evaluación de calibración en investigación médica: el modelo permite medir AUROC de confianza y CCG-AUC (Natural y Strict) sobre SLAKE-test y dominios OOD, comparando tres seeds para estudiar estabilidad de la calibración.
- Apoyo a la respuesta visual a preguntas clínicas en investigación: responder a preguntas del tipo "Which imaging modality was used?" sobre imágenes médicas en inglés y obtener una confianza calibrada que ayuda a filtrar respuestas poco fiables.
- Estudio de robustez frente a cambios de dominio: emplear las métricas OOD3/OOD6 (VQA-RAD, PathVQA, VQA-Med 2019) para analizar cómo degrada la confianza fuera de la distribución de entrenamiento.
- Benchmarking reproducible de métodos de calibración: el repositorio incluye scripts (`infer.py`, `load_reader`) y sumas SHA256 que permiten verificar exportaciones y reproducir resultados de las figuras y tablas del artículo.
- Análisis de variabilidad entre semillas: ejecutar los tres seeds de forma independiente para cuantificar la varianza de precisión y AUROC en un mismo pipeline de evaluación.
- Selección de política de abstención en pipelines de investigación: usar el valor `dualread` como umbral para decidir cuándo pedir revisión humana en experimentos académicos, sin destino clínico real.

## Benchmarks y rendimiento

Resultados medios de la Tabla 1 del artículo a lo largo de los tres seeds:

| Metrica | Valor |
|---|---:|
| ID Acc (SLAKE-test, 1.061 preguntas) | 0,639 |
| ID AUROC | 0,952 |
| ID Natural (CCG-AUC) | 0,784 |
| ID Strict (CCG-AUC) | 0,738 |
| OOD6 Acc | 0,494 |
| OOD6 AUROC | 0,666 |
| OOD3 Natural | 0,624 |
| OOD3 Strict | 0,561 |

OOD6 es la media macro de fiabilidad sobre seis dominios; OOD3 cubre VQA-RAD, PathVQA y VQA-Med 2019 cerrado. Los propios autores señalan que las estimaciones contrafactuales OOD3 son descriptivas por tamaños de muestra pequeños. No se han publicado comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- El actor base es un Qwen3-VL-2B (2B parámetros); en precisión bf16/fp16 requiere aproximadamente 4-5 GB de VRAM solo para los pesos, más overhead de imágenes y KV cache.
- En cuantización 8 bits el modelo ocuparía del orden de 2-3 GB; en 4 bits, alrededor de 1,5-2 GB (estimaciones generales para modelos de 2B; no se proporcionan medidas oficiales).
- GPU recomendadas: al tratarse de un modelo pequeño, es viable en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080; para lotes grandes o evaluación multi-seed conviene A100 40GB o H100 para paralelizar seeds.
- Opciones de despliegue: el repositorio oficial utiliza Transformers con `load_reader` y `infer.py`; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI, aunque el formato safetensors es compatible con servidores basados en Transformers.
- Latencia y throughput: no disponibles; el modelo es de 2B parámetros por lo que el coste por inferencia es bajo en una GPU 4090/A100, pero no hay cifras publicadas.
- Es importante mantener directorios de seeds separados (no mezclar actor y reader de seeds distintos) para no invalidar la verificación del digest del reader.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualRead-Qwen3-VL-2B | 2B (mas readers por seed) | no disponible | ID Acc 0,639; ID AUROC 0,952; OOD6 Acc 0,494 | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | 2B | no disponible | no disponible en esta informacion | Apache 2.0 (upstream) | Hugging Face |
| Alternativas medicas VQA abiertas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa comparable directamente identificable en la información proporcionada es el modelo base Qwen3-VL-2B-Instruct, del que DualRead hereda tamaño y arquitectura pero añade el ajuste GRPO y los readers de calibración.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: el autor explícitamente excluye despliegue clínico y cuidados autónomos de pacientes; no ha sido validado para seguridad clínica.
- La confianza puede degradarse bajo cambio de distribución (OOD); el propio artículo reporta caídas notables (ID AUROC 0,952 frente a OOD6 AUROC 0,666 y OOD6 Acc 0,494).
- La puntuación de confianza mide acuerdo con el evaluador del benchmark y no puede establecer un diagnóstico, localización anatómica ni seguridad clínica.
- Solo se soporta inglés en las métricas y datos de entrenamiento; no hay evidencia de capacidades multilingües en esta ficha.
- Los estimates OOD3 deben interpretarse con cautela por tamaños de muestra pequeños.
- No se mezclan actores y readers entre seeds; hacerlo invalida la verificación y puede producir confianza no calibrada.
- Los datos sensibles deben mantenerse privados; el modelo está entrenado sobre datos médicos y no debe usarse para propósitos clínicos ni con datos identificables sin las salvaguardas pertinentes.
- Riesgo de alucinación inherente a modelos vision-language de 2B parámetros; la confianza calibrada mitiga pero no elimina las respuestas erróneas.
- La licencia Apache 2.0 es permisiva para uso comercial, pero la propia documentación limita el uso previsto a investigación y desaconseja cualquier aplicación clínica.

## Enlaces

- Hugging Face: https://huggingface.co/loliiipop/DualRead-Qwen3-VL-2B
- Repositorio de código: https://github.com/EndoluminalSurgicalVision-IMR/DualRead
- Nota de reproducibilidad: https://github.com/EndoluminalSurgicalVision-IMR/DualRead/blob/main/docs/reproducibility.md
- Export checks: https://github.com/EndoluminalSurgicalVision-IMR/DualRead/blob/main/EXPORT_CHECKS.md
- Quick start: https://github.com/EndoluminalSurgicalVision-IMR/DualRead#quick-start
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
