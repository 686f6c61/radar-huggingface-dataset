# logic65/whittle-next-moe-test

## Resumen

Whittle-Next MoE (test) es un artefacto de investigación publicado por el desarrollador independiente logic65 (David) que documenta un experimento de "moeficación" sin entrenamiento: convertir un modelo denso de 14.758.885.632 parámetros (Qwen3.8-Whittle-tri-14.7B) en una arquitectura Mixture-of-Experts de 240 expertos con aproximadamente un 33% de parámetros activos, sin reentrenar ningún peso de experto. Solo se reasigna qué neuronas pertenecen a qué experto y se aprende el router mediante una pasada corta de alineamiento de asignación. El resultado se sirve con la arquitectura estándar `Qwen3_5MoeForCausalLM`, por lo que carga en `transformers` sin código personalizado.

El modelo es explícitamente experimental y no está pensado como asistente: carece de instruction tuning, de "chat healing" y de trabajo de seguridad en su forma MoE. El autor lo publica como registro reproducible de un método, y lo declara superado por Whittle-Next-27B-A3B y Whittle-Qwen-3.8-35B-A3B. Su interés técnico reside en que demuestra que un carve training-free preserva la calidad del modelo denso a k completo (CE 3.485 frente a 3.486) y que el alineamiento del router aporta aproximadamente 0,8 CE de mejora en cada nivel de dispersión.

La relevancia actual es metodológica: el modelo incluye mediciones honestas de fallo conversacional (tasas de fallo del 86-100% en el test de bucles) y un A/B con test de McNemar exacto que muestra que aumentar el número de expertos activos de k=58 a k=104, un cambio puramente de configuración sin entrenamiento, supera a todas las pasadas de entrenamiento probadas. Es material útil para quien investigue compresión, sparse upcycling o evaluación rigurosa de modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts sobre transformer denso (clase `Qwen3_5MoeForCausalLM`), 240 expertos |
| Parámetros totales | 14.758.885.632 |
| Parámetros activos | ~33% por defecto (k=58 de 240 expertos); variantes servidas a k=26, k=52, k=104 y k=240 |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF publicado); safetensors en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards en raíz y 7 en `kd-k104/`) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de un transformer denso de 14,7B y aplica un "carve" training-free: los pesos existentes se redistribuyen en 240 expertos sin reentrenar ninguno de ellos, de modo que la única decisión nueva es qué neuronas caen en cada experto y cómo se enrutan. Sobre esa partición se ejecuta una pasada corta de alineamiento de asignación aprendida (el router), que es lo único que se ajusta. La comprobación de corrección del método es que a k=240 (todos los expertos activos) el modelo reproduce exactamente el denso original, con CE 3.485 frente a 3.486.

La variante `kd-k104/` añade una pasada corta de knowledge distillation top-64 desde un profesor de 27B y se sirve a k=104. No hay datos publicados sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni instruction tuning; el autor indica explícitamente que no hubo ninguno de estos procesos en su forma MoE. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto autoregresiva y conversación multi-turno, con calidad conversacional deficiente según las propias mediciones del autor.
- Respuesta a sondas factuales: 5/5 en la batería de smoke test con el carve alineado a k=58.
- Razonamiento y código: no evaluados ni documentados en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo falla en el 100% de las pruebas estructuradas y de turnos tardíos.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.
- Reproducción del método de carve: es su capacidad principal verificable, con scripts de evaluación (`loop_test.py`) y artefactos de resultados incluidos.

## Casos de uso

- Reproducción del método de moeficación: cargar el checkpoint en `transformers` con la clase estándar y ejecutar el harness `loop_test.py` para verificar las tasas de fallo publicadas y validar la implementación del carve.
- Investigación en sparse upcycling sin entrenamiento: comparar el CE retenido a distintas k (26, 52, 58, 104, 240) para estudiar cómo decae la calidad al aumentar la dispersión de expertos.
- Estudio de alineamiento de routers: usar el par baseline/alineado para medir el efecto de una pasada corta de asignación sobre el CE, cuantificado en unos 0,8 CE en todos los niveles de k.
- Experimentos de destilación desde profesor mayor: la variante `kd-k104/` sirve como referencia de KD top-64 desde un modelo de 27B sobre un alumno disperso.
- Metodología de evaluación: el par de ficheros `ab_significance.json` y `loop_test_results.json` es material directo para estudiar potencia estadística con McNemar exacto en 246 generaciones pareadas.
- Docencia y divulgación sobre arquitecturas MoE: el modelo ilustra de forma tangible la diferencia entre parámetros totales y activos, y el coste real de servir un MoE a distintas k.
- Pruebas de carga de arquitecturas estándar: validar pipelines de despliegue con `Qwen3_5MoeForCausalLM` en entornos que exigen ausencia de código personalizado.

## Benchmarks y rendimiento

Entropía cruzada en held-out y batería factual de 5 sondas (misma evaluación; "baseline" es el carve idéntico antes del alineamiento):

| Expertos activos (k) | Baseline | Modelo alineado |
|---|---|---|
| 26 | CE 5,31 | CE 4,17 |
| 52 | CE 4,76; 2/5 | CE 3,94; 5/5 |
| 58 (por defecto) | CE 4,69; 4/5 | CE 3,91; 5/5 |
| 104 | CE 4,16 | CE 3,77 |
| 240 (todos) | CE 3,486 | CE 3,485 |

Test de bucles con Q4_K_M en A100, unas 90 generaciones (tasas de fallo, menor es mejor):

| Sección | Fallos | Loopy | Cortas |
|---|---|---|---|
| Single-turn 12x3 | 31/36 (86%) | 24 | 10 |
| Estructurado 6x3 | 18/18 (100%) | 11 | 9 |
| Multi-turno | 26/28 (93%) | 2 | 24 |
| Turnos tardíos (>=5) | 12/12 (100%) | 2 | 10 |

Comparación de cinco brazos, 94 generaciones, mismo harness y cuantización (fallos totales, menor es mejor):

| Brazo | Total | Single 12x3 | Estruct 6x3 | Multi | Tardíos >=5 |
|---|---|---|---|---|---|
| Baseline k=58 (publicado) | 87 | 31/36 | 18/18 | 26/28 | 12/12 |
| + chat SFT sobre 90 respuestas de profesor | 87 | 31/36 | 17/18 | 27/28 | 12/12 |
| + KD top-64 desde profesor 27B | 86 | 29/36 | 18/18 | 27/28 | 12/12 |
| k=104, sin entrenamiento | 80 | 30/36 | 16/18 | 24/28 | 10/12 |
| Pesos KD servidos a k=104 | 74 | 27/36 | 18/18 | 22/28 | 7/12 |

Verificación de significancia sobre 246 generaciones pareadas en tres bloques de semillas: baseline k=58 con 228/246 fallos (92,7%) frente a pesos KD a k=104 con 206/246 (83,7%), discordantes 37 frente a 15, McNemar exacto p = 0,0032.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 78,6 GB en safetensors; el GGUF Q4_K_M publicado reduce sustancialmente ese requisito, aunque el tamaño exacto del fichero no está disponible.
- GPU recomendadas: A100 (empleada por el autor para el test de bucles); H100 para servir a k alto con margen.
- GPU de consumo: no hay datos publicados sobre ejecución en RTX 4090 u otras; con 14,7B de parámetros totales y cuantización Q4_K_M es plausible en GPUs de 24 GB, pero no está verificado en la información disponible.
- Opciones de despliegue: `transformers` con la clase estándar `Qwen3_5MoeForCausalLM` sin parches; llama.cpp u Ollama para el GGUF Q4_K_M; vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles. El coste computacional depende linealmente de k (58 por defecto frente a 240 a plena densidad).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Calidad conversacional | Licencia |
|---|---|---|---|---|---|
| Whittle-Next MoE (test) | 14,7B | ~33% (k=58) | no disponible | Fallo 86-100% en test de bucles | Apache 2.0 |
| Whittle-Next-27B-A3B | no disponible | no disponible | no disponible | No disponible en esta información | no disponible |
| Whittle-Qwen-3.8-35B-A3B | no disponible | no disponible | no disponible | No disponible en esta información | no disponible |
| Whittle v2.1 (referencia del autor) | no disponible | denso | no disponible | Fallo 8/22/7/8% | no disponible |

El autor sitúa este checkpoint por debajo de Whittle-Next-27B-A3B, padre de Whittle-Qwen-3.8-35B-A3B, y compara su test de bucles con la release instruction-tuned Whittle v2.1, que falla en el 8%, 22%, 7% y 8% de las mismas secciones. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de ellos.

## Limitaciones y advertencias

- Modelo explícitamente experimental y no apto para producción; el autor lo describe como artefacto de investigación y no como asistente.
- Sin instruction tuning, sin chat healing como MoE y sin trabajo de seguridad: comportamiento conversacional deficiente, con bucles y respuestas demasiado breves.
- Tasas de fallo medidas del 86% en single-turn, 100% en estructurado, 93% en multi-turno y 100% en turnos tardíos.
- Sesgos conocidos: no documentados; al no haber alineamiento ni evaluación de sesgos, se heredan los del modelo base sin mitigación.
- Riesgo de alucinación: elevado en uso conversacional, coherente con el CE de 3,91 y la ausencia de ajuste instructivo.
- Limitaciones de contexto e idioma: no disponibles; no se documenta ventana de contexto ni cobertura lingüística.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su calidad lo desaconseja; el autor pide no usarlo en producción.
- La variante `kd-k104/` mejora el fallo del 92,7% al 83,7% (p = 0,0032), pero sigue siendo un modelo conversacional fallido.
- En una única ejecución de 94 generaciones el efecto de la mejor variante no fue significativo (p = 0,12); conviene tenerlo en cuenta si se usa el harness como puerta de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logic65/whittle-next-moe-test
- Modelo base: https://huggingface.co/logic65/Qwen3.8-Whittle-tri-14.7B
- Sucesor declarado: https://huggingface.co/logic65/Whittle-Next-27B-A3B
- Release actual de la familia: https://huggingface.co/logic65/Whittle-Qwen-3.8-35B-A3B
- Apoyo al autor: https://ko-fi.com/davida81328
