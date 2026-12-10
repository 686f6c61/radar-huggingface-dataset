# maurovidal/llm-notears-qwen2.5-3b-v1

## Resumen

`llm-notears-qwen2.5-3b-v1` es un adaptador LoRA sobre el modelo instructivo `Qwen/Qwen2.5-3B-Instruct` que actúa como predictor de restricciones causales por pares. Dado un par de variables ordenado `(first, second)` y una descripción del sistema en lenguaje natural, el modelo clasifica la relación en una de cuatro categorías mutuamente excluyentes: prohibido, dirección directa `first -> second`, dirección directa `second -> first`, o desconocido. Lo desarrolla el usuario maurovidal y se publica bajo licencia Apache-2.0.

El modelo no es un generador de texto en sentido estricto: es un clasificador de 4 vías que reutiliza las representaciones del backbone Qwen2.5-3B (sin `lm_head`) y añade una cabeza `LayerNorm + Linear(2048, 4)`. Su propósito es alimentar el descubrimiento causal NOTEARS con restricciones de aristas derivadas de lenguaje natural, mejorando la calidad del grafo descubierto en escenarios donde el texto aporta información sobre relaciones causales.

Es relevante porque demuestra que un LLM pequeño (3B) con un ajuste LoRA específico puede convertir descripciones en lenguaje natural en máscaras de aristas binarias que se imponen como cotas `(0, 0)` sobre `W+` y `W-` durante la optimización L-BFGS-B de NOTEARS lineal, reduciendo drásticamente el SHD y el tiempo de resolución frente a NOTEARS sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-3B-Instruct) + cabeza de clasificación `LayerNorm(2048) + Linear(2048, 4)` sobre el último token no de padding |
| Parametros totales | no disponible (adaptador LoRA `r=16, alpha=32` sobre un backbone de 3B; el repo ocupa 0.1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen2.5-3B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter/adapter_model.safetensors`, `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct` con un adaptador PEFT LoRA de rango `r=16` y `alpha=32`. En inferencia, el prompt se codifica con el backbone adaptado (sin `lm_head`), se toma la representación del último token no de padding y se puntúan 4 slots mutuamente excluyentes mediante `head.safetensors`: `0: forbidden`, `1: direct(first -> second)`, `2: direct(second -> first)`, `3: unknown`. Cada par no ordenado `{a, b}` se evalúa en ambas orientaciones y las probabilidades de los slots `direct` se alinean y promedian (inferencia simétrica promediada por orden), seleccionando la decisión bayesiana óptima bajo el Exam Score con penalización de prohibición `p = 3.0`.

El entrenamiento sigue una receta bifásica anclada (`exp0006p30`) sobre `train-v1` (5 familias de dominio, 21.620 ejemplos de pares orientados) y validación sobre `validation-v1` (2 familias no vistas). La fase 1 (pasos 1-250) aplica entropía cruzada pura con `lr_lora = 1e-4`, `lr_head = 1e-3`, batch efectivo 16 y `bfloat16` en NVIDIA L4, para aprender posteriores calibrados de 4 vías. La fase 2 (pasos 251-350) combina `L_exam(ban-penalty, p = 3.0) + 0.25 * L_CE` a 0.25x del learning rate, para calibrar la frontera entre comprometerse y abstenerse sin colapsar a abstención total. La selección entre `p in {1.5, 2.0, 3.0}` se fijó en validación antes de evaluar en test.

## Capacidades

- Predicción de restricciones causales por pares a partir de descripciones en lenguaje natural, con cuatro clases mutuamente excluyentes (prohibido, dos direcciones directas, desconocido).
- Inferencia simétrica promediada por orden para pares no ordenados.
- Decisión calibrada de compromiso frente a abstención mediante Exam Score con penalización de prohibición.
- Generación de máscaras binarias de aristas permitidas para NOTEARS lineal.
- Manejo de distintos niveles de divulgación de la descripción: `informative`, `paraphrased`, `partial`, `conflicting` y `terse`.
- Clasificación de texto (pipeline `text-classification`).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito; no es un modelo generativo de uso general.
- Capacidad multilingüe limitada al inglés (`en`).

## Casos de uso

- Descubrimiento causal asistido por lenguaje: integrar el modelo como paso previo a NOTEARS para convertir descripciones textuales de sistemas en máscaras de aristas permitidas, reduciendo el espacio de búsqueda y el SHD del grafo resultante.
- Auditoría de supuestos causales: dado un informe en lenguaje natural sobre un sistema, el modelo identifica pares de variables con dirección prohibida o directa, útil para contrastar el grafo aprendido con el conocimiento experto.
- Preprocesado de pipelines de causal discovery en producción: el modelo clasifica pares en 0.2-0.5 s y permite imponer restricciones duras durante la optimización L-BFGS-B de NOTEARS, acelerando la resolución frente a NOTEARS sin restricciones.
- Extracción de conocimiento desde documentación técnica: con descripciones `paraphrased` o `partial`, el modelo mantiene F1 estandarizado de 0.860 y 0.764 respectivamente, adecuado para documentación no canónica.
- Filtrado de relaciones espurias: el slot `forbidden` permite bloquear aristas que el texto descarta explícitamente, con una tasa de bloqueo de aristas verdaderas de solo 0.6% en test.
- Evaluación comparativa de LLMs para causal discovery: el checkpoint sirve como referencia para medir cuánto aporta un ajuste LoRA específico frente al backbone sin ajustar (F1 estandarizado 0.770 frente a 0.356).
- Gestión de descripciones conflictivas: en el nivel `conflicting`, el modelo alcanza F1 estandarizado de 0.796, útil cuando las fuentes textuales no son consistentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en `test-v1` (3 familias de dominio no vistas, 165 registros / 6.320 pares). Métricas no verificadas (`verified: false`).

| Pipeline | Condición | Exam(p=2)/par | Tasa bloqueo aristas verdaderas | Precisión dirección | F1 macro | Cobertura | F1 grafo descubierto | SHD | Tiempo |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NOTEARS solo | estandarizado | 0.000 | 0.0% | — | 0.089 | 0.0% | 0.362 | 14.97 | 2.1 s |
| Qwen2.5-3B sin ajustar + NOTEARS | estandarizado | +0.069 | 14.3% | 65.8% | 0.263 | 30.3% | 0.356 | 14.74 | 1.7 s |
| `llm-notears-qwen2.5-3b-v1` + NOTEARS | estandarizado | +0.803 | 0.6% | 99.0% | 0.621 | 80.5% | 0.770 | 4.96 | 0.2 s |
| Restricciones soportadas (techo) | estandarizado | +1.176 | 0.0% | 100.0% | 1.000 | 85.0% | 0.825 | 3.74 | 0.2 s |
| NOTEARS solo | raw | 0.000 | 0.0% | — | 0.089 | 0.0% | 0.887 | 2.67 | 1.9 s |
| Qwen2.5-3B sin ajustar + NOTEARS | raw | +0.069 | 14.3% | 65.8% | 0.263 | 30.3% | 0.725 | 6.55 | 1.8 s |
| `llm-notears-qwen2.5-3b-v1` + NOTEARS | raw | +0.803 | 0.6% | 99.0% | 0.621 | 80.5% | 0.951 | 1.13 | 0.5 s |
| Restricciones soportadas (techo) | raw | +1.176 | 0.0% | 100.0% | 1.000 | 85.0% | 0.979 | 0.49 | 0.4 s |

Métricas agregadas del model-index: F1 grafo descubierto (NOTEARS estandarizado) 0.77, SHD 4.96, F1 grafo descubierto (NOTEARS raw) 0.951, tasa de bloqueo de aristas verdaderas 0.006, precisión de dirección 0.99, Exam Score por par (p=2.0) 0.803.

F1 del grafo estandarizado por nivel de divulgación (`test-v1`):

| Nivel | NOTEARS solo | Qwen2.5-3B sin ajustar | `llm-notears-qwen2.5-3b-v1` | Soportadas (techo) |
|---|---:|---:|---:|---:|
| `informative` | 0.362 | 0.373 | 0.840 | 0.906 |
| `paraphrased` | 0.362 | 0.383 | 0.860 | 0.906 |
| `partial` | 0.362 | 0.311 | 0.764 | 0.832 |
| `conflicting` | 0.362 | 0.403 | 0.796 | 0.897 |
| `terse` | 0.362 | 0.310 | 0.599 | 0.596 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone es de 3B parámetros y el adaptador LoRA más la cabeza ocupan 0.1 GB, por lo que en `bfloat16` el modelo completo ronda los 6-7 GB, aunque el dato no se declara.
- GPU recomendadas: el autor entrenó en NVIDIA L4; para inferencia cabe en GPUs de consumo con suficiente VRAM (por ejemplo RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: PEFT con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un clasificador con cabeza propia no es directamente compatible con servidores de generación estándar.
- Latencia y throughput: el pipeline completo con NOTEARS tarda 0.2 s (estandarizado) y 0.5 s (raw) por conjunto de test, frente a 2.1 s y 1.9 s de NOTEARS solo; no se publica throughput por par individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | F1 grafo estandarizado | Licencia |
|---|---|---|---:|---:|---|
| `llm-notears-qwen2.5-3b-v1` | 3B + LoRA | no disponible | Predicción de restricciones causales | 0.770 | Apache-2.0 |
| Qwen2.5-3B-Instruct sin ajustar | 3B | no disponible en esta ficha | Generación instructiva general | 0.356 (con NOTEARS) | Apache-2.0 |
| NOTEARS solo | no aplica | no aplica | Descubrimiento causal | 0.362 | no disponible |

No se dispone de información sobre otros adaptadores LoRA comparables para predicción de restricciones causales en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo admite inglés (`en`); no se declara soporte para otros idiomas.
- Es un clasificador de 4 clases, no un generador: no puede usarse para chat, generación de código ni tareas generativas.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- En el nivel de divulgación `terse` el F1 estandarizado cae a 0.599, por debajo del techo de 0.596 en ese nivel, lo que indica degradación con descripciones muy escuetas.
- La tasa de bloqueo de aristas verdaderas es baja (0.6%) pero no nula; en producción puede eliminar relaciones causales reales.
- El entrenamiento con Exam Score puro desde inicialización aleatoria colapsa a abstención total; la receta bifásica anclada es necesaria y debe respetarse si se reentrena.
- La selección de hiperparámetros se fijó en validación antes de tocar test, pero el conjunto de test tiene solo 3 familias de dominio no vistas, lo que limita la generalización declarada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene sus propios términos que deben respetarse.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al ser un clasificador, el riesgo se traslada a predicciones de dirección o prohibición incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maurovidal/llm-notears-qwen2.5-3b-v1
- Dataset: https://huggingface.co/datasets/maurovidal/llm-notears-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
