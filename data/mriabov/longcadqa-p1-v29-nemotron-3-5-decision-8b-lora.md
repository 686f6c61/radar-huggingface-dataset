# MRiabov/longcadqa-p1-v29-nemotron-3.5-decision-8b-lora

## Resumen

LongCAD-QA Nemotron 3.5 Decision 8B LoRA (p1 v29 balanced) es un adaptador LoRA entrenado por MRiabov sobre el modelo de decisión `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, un checkpoint de 8,58 mil millones de parámetros en BF16. No es un modelo generativo de texto libre: es un modelo de decisión tipada que puntúa un conjunto de opciones declaradas por el llamante en una sola pasada hacia delante y devuelve probabilidades sobre esas opciones.

El adaptador está especializado en LongCAD-QA, un conjunto de tareas de preguntas de valor cerrado sobre programas CadQuery: se proporciona un programa y pistas numeradas que describen un sólido 3D, y el modelo debe responder preguntas discretas sobre caras, aristas, regiones, estado del sólido, características o vértices. El adaptador se entrenó sobre una release local «p1 v29 balanced» de 3.789 tareas que cubren nueve significados de valor cerrado.

Su relevancia radica en que mejora la exactitud del modelo base en un split de test de 703 tareas de nueve significados, pasando de 33,14% a 54,77% (+21,62 puntos, McNemar p=1,01e-19), y supera en +9,39 puntos a un LoRA de 2B (d1-2B r=16). Es el adaptador v29 más fuerte de la matriz entrenada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión tipada (System One) sobre base transformer; adaptador LoRA sobre proyecciones de atención/MLP del encoder (238 módulos) |
| Parametros totales | 8,58B (modelo base); adaptador LoRA con 89.128.960 parámetros entrenables (1,04% del total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max tokens de entrenamiento: 8.192) |
| Tipos de cuantizacion | no disponible (base en BF16; adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors`, `adapter_config.json`, `automodel_peft_config.json`); no fusionado con los pesos base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` (revisión `cb83b363e8cbef0b2345a5f656eee0c5fc820146`), un modelo de decisión de 8,58B en BF16. La interfaz es de preguntas tipadas System One con tres tipos: `choice`, `noul` (booleano) y `score`, devolviendo probabilidades sobre el conjunto de opciones suministrado, sin generación de texto libre. El espacio de tareas renderizado cubre identidad, posición, área, volumen, longitud, ángulo (opción múltiple), rank (score de 10 vías), count (opción sobre 1..8) y membership (booleano).

El entrenamiento usó LoRA con r=32, alpha=64, dropout 0 sobre proyecciones de atención/MLP del encoder (238 módulos), con 89.128.960 parámetros entrenables. Se optimizó durante 2 épocas, 294 pasos, batch global 16, AdamW con LR 1e-4 coseno, 5% warmup, `canonical_fraction` 0,5, BF16, max tokens 8.192 y semilla 101. La selección fue por mejor exactitud de validación y menor NLL (`LOWEST_VAL`), eligiendo el paso 280. El entrenamiento se ejecutó en una RTX A6000 de 49 GB en Vast.ai con NeMo AutoModel `0.9.0+32e70a663`, en aproximadamente 102 minutos y sin preguntas omitidas.

El dataset fue la release `cadqarel:53ac4a4abf6bd3356e633d433f81aafb6aec2167b212ca99bd34b06b8fa32e66` (SHA-256 `64a8b564…`), con renderizado `longcadqa-decision-v3` y dominio de count 1..8, dividido en 2.353 train / 733 validación / 703 test.

## Capacidades

- Puntuación de opciones de valor cerrado en una sola pasada hacia delante, devolviendo probabilidades sobre el conjunto declarado por el llamante.
- Tres tipos de pregunta tipada: `choice`, `noul` (booleano) y `score`.
- Resolución de nueve significados: identidad, posición, área, volumen, longitud, ángulo, rank, count y membership.
- Razonamiento sobre programas CadQuery y pistas numeradas que describen sólidos 3D.
- Sin generación de texto libre: no es un modelo de chat ni un generador de CAD.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; solo texto/decisión tipada en este entrenamiento.

## Casos de uso

- Preguntas de valor cerrado sobre CAD en pipelines de diseño: el modelo puntúa opciones sobre caras, aristas, regiones o vértices de un sólido descrito por un programa CadQuery, devolviendo probabilidades directamente sin generar texto, lo que simplifica la integración en validadores automáticos.
- Verificación de propiedades geométricas en herramientas de ingeniería: dado un programa y pistas numeradas, se consulta posición, longitud, área o volumen de elementos concretos para comprobar restricciones de diseño.
- Clasificación de identidad de entidades CAD: seleccionar entre opciones declaradas qué entidad (cara, arista, región) corresponde a una descripción, con exactitud del 67,9% en el split de test de este adaptador.
- Ranking de candidatos geométricos: usar la interfaz `score` de 10 vías para ordenar alternativas en tareas de rank, útil cuando hay que priorizar entre múltiples candidatos generados por otro sistema.
- Recuento de elementos en un sólido: consultas de count sobre dominios 1..8 para auditar el número de características o elementos presentes en un modelo.
- Preguntas booleanas de pertenencia: comprobar si un elemento pertenece a una región o conjunto mediante la interfaz `noul`, integrándolo en reglas de validación.
- Evaluación comparativa de modelos de decisión: como referencia local para medir si un modelo de 8B de decisión supera a alternativas de 2B en distribuciones de nueve significados.

## Benchmarks y rendimiento

Resultados en el split de test de 703 tareas (paso 280 seleccionado):

| Brazo | Test | Exactitud | NLL |
|---|---:|---:|---:|
| Nemotron 3.5 Decision 8B + este LoRA | 385 / 703 | 54,77% | 1,248 |
| Nemotron 3.5 Decision 8B sin ajustar | 233 / 703 | 33,14% | 2,232 |
| d1-2B + LoRA r=16 (2B) | 319 / 703 | 45,38% | no disponible |

- Validación: 190/733 = 25,92% base → 389/733 = 53,07% ajustado.
- Delta emparejado base → LoRA en test: +21,62 puntos (IC bootstrap 95% +17,07..+26,03; McNemar p=1,01e-19; ambos correctos 164, solo LoRA 221, solo base 69, ambos incorrectos 249).
- Delta emparejado frente a d1-2B LoRA r=16: +9,39 puntos (IC 95% +5,69..+12,94; p=9,69e-07).
- Brier 0,570; ECE 0,113 en test.

Exactitud por significado (base → LoRA):

| Significado | n | Base | LoRA |
|---|---:|---:|---:|
| position | 185 | 28,6% | 73,0% |
| identity | 137 | 46,0% | 67,9% |
| length | 101 | 29,7% | 50,5% |
| volume | 36 | 16,7% | 41,7% |
| count | 35 | 45,7% | 42,9% |
| rank | 75 | 24,0% | 30,7% |
| area | 60 | 13,3% | 26,7% |
| membership | 67 | 50,7% | 47,8% |
| angle | 7 | 71,4% | 71,4% |

Trayectoria de validación: paso 0 25,92% → 40 40,38% → 80 48,84% → 120 50,20% → 160 52,80% → 200 52,11% → 240 52,93% → 280 53,07% → 294 52,66%. La selección temprana en el paso 280 evitó la pequeña caída final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se ejecutó en una RTX A6000 de 49 GB con el modelo base en BF16 y el adaptador LoRA.
- GPU recomendadas: no disponible; el único dato de ejecución es la RTX A6000 de 49 GB usada en entrenamiento.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT/Transformers con `trust_remote_code=True` (el checkpoint base aporta la implementación de decisión personalizada); el adaptador requiere el código personalizado y el tokenizador del modelo base. Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible; duración de entrenamiento ~102 minutos en una RTX A6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud test (703 tareas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Nemotron 3.5 Decision 8B + este LoRA | 8,58B (adaptador 89,1M entrenables) | no disponible | 54,77% | other | Hugging Face (adaptador LoRA) |
| Nemotron 3.5 Decision 8B sin ajustar | 8,58B | no disponible | 33,14% | other | Hugging Face (base) |
| d1-2B + LoRA r=16 | 2B | no disponible | 45,38% | no disponible | no disponible |

## Limitaciones y advertencias

- No debe usarse como modelo de chat general, generador de CAD ni sistema de reconstrucción de CAD: solo responde preguntas tipadas sobre opciones suministradas por el llamante.
- Solo texto/decisión tipada en este entrenamiento; sin capacidades de visión, audio ni generación libre.
- Evaluación con una sola semilla de entrenamiento y una sola GPU sobre una release local balanceada; algunos significados tienen poco soporte (angle n=7, count n=35, volume n=36).
- Las prioridades de etiquetas y el número de pasos de razonamiento están confundidos con el significado, por lo que conviene interpretar la exactitud por significado junto con la línea base aleatoria.
- En count y membership la exactitud queda ligeramente por debajo del modelo base (42,9% frente a 45,7% y 47,8% frente a 50,7%, respectivamente), aunque son porciones pequeñas.
- Es solo una etapa de adaptador, no un checkpoint fusionado: requiere el código personalizado y el tokenizador del modelo base.
- Licencia «other»: no se detallan restricciones de uso comercial en la información disponible; debe revisarse la licencia del modelo base y del adaptador antes de producción.
- Riesgo de alucinación y sesgos conocidos: no disponible.
- Los números de esta ficha corresponden al split de nueve significados de 703 tareas y no son directamente comparables con la ejecución anterior de 2026-12-24 (57,07% sobre el split DT-2 de cuatro significados y 389 tareas, base 39,07%).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MRiabov/longcadqa-p1-v29-nemotron-3.5-decision-8b-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset LongCAD-QA: https://huggingface.co/datasets/MRiabov/LongCAD-QA
