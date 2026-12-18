# jshmhsb/sandwich-opd-math

## Resumen

`jshmhsb/sandwich-opd-math` es un repositorio de investigación que contiene 34 checkpoints de estudiante y todos los resultados de evaluación de un estudio sobre destilación on-policy (OPD) aplicada a razonamiento matemático. El modelo base de todos los checkpoints es Qwen/Qwen3.5-2B, destilado a partir del profesor Qwen/Qwen3.8-27B, y en algunos métodos se emplea además Qwen/Qwen3.5-0.8B como modelo de referencia "débil". Los tres modelos comparten tokenizador.

La pregunta de investigación es si la diferencia entre un profesor fuerte y un modelo más débil de la misma familia indica al estudiante dónde debe aprender. Se probaron dos mecanismos: `wgap` (ponderación por brecha, que escala la pérdida OPD de cada token según la divergencia KL entre profesor y modelo débil) y `cmp` (objetivo de contraste, que en lugar de igualar al profesor ajusta una distribución proporcional a `p_init · (p_teacher / p_weak)^c`). El checkpoint con ambos mecanismos (`cmp + wgap`) alcanza 87,7 en MATH500 y 32,8 de pass@1 en el conjunto AIME90, frente a 76,3 y 13,1 del estudiante sin entrenar.

El interés actual del repositorio es metodológico: demuestra que la señal de un modelo débil de la misma familia mejora la destilación on-policy de forma medible (+3,7 pass@1 en AIME90 con `wgap`, y aproximadamente +9 con `cmp`), y publica todos los checkpoints y resultados por semilla para permitir replicación. El tamaño del repo indicado en Hugging Face es 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | ~2B (modelo base Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en bf16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), tokenizer y chat template incluidos |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-2B, un transformer de aproximadamente 2.000 millones de parámetros. El entrenamiento es destilación on-policy: en cada ronda se generan rollouts del estudiante sobre prompts nuevos (temperatura 1.0, hasta 4.096 tokens nuevos, descartando rollouts truncados) y se aplica una pérdida de divergencia KL inversa sobre todo el vocabulario, evaluada en los tokens generados por el estudiante.

El conjunto de datos es DeepMath-103K filtrado por dificultad ≥ 4, con decontaminación mediante n-gramas de 13 contra los conjuntos de evaluación. El procedimiento consta de 32 rondas × 256 prompts nuevos, con 32 secuencias por paso de optimizador (aproximadamente 120-128 pasos), AdamW (β = 0.9, 0.95), learning rate constante de 1e-6 tras 8 pasos de warm-up, grad clip 1.0 y sin weight decay. El prompt es la pregunta seguida de `Please reason step by step, and put your final answer within \boxed{}.`, en la plantilla de chat de Qwen con `enable_thinking=False` (modo sin razonamiento explícito).

Las innovaciones metodológicas son dos. Primero, `wgap` pondera la pérdida de cada token con `w = 0.5 + 0.5 · min(g / ḡ, 5)` (renormalizado a media 1 por micro-batch), donde `g = KL(p_teacher ‖ p_weak)` en esa posición. Segundo, `cmp` sustituye el objetivo del profesor por `q ∝ p_init · (p_teacher / p_weak)^c` con c = 1, usando como base `p_init` el estudiante congelado sin entrenar (con el estudiante vivo, `cmp-self`, el entrenamiento colapsa). Las variantes `swgt`, `fwgt`, `wgap_init`, `tconf` y `tconf_hi` (ponderaciones derivadas del estudiante o de la confianza del profesor) no superan el nivel de OPD estándar.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con respuesta final en formato `\boxed{}`.
- Resolución de problemas de competición: MATH-500, AIME 2024/2025/2026, HMMT, BRUMO, CMIMC y SMT (evaluados en el estudio).
- Modo sin razonamiento explícito (`enable_thinking=False`) en todos los entrenamientos y evaluaciones.
- Generación en inglés únicamente.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en destilación on-policy: el repositorio permite reproducir y comparar variantes (`wgap`, `cmp`, `cmp + wgap`, `swgt`, `fwgt`, `tconf`) con resultados por semilla y scripts de evaluación, lo que lo hace adecuado para estudiar métodos de destilación sin entrenar desde cero.
- Evaluación de razonamiento matemático en modelos pequeños: los checkpoints sirven como referencia de hasta dónde llega un modelo de ~2B con destilación de un profesor de 27B en MATH-500 y AIME, útil para calibrar expectativas de tamaño frente a rendimiento.
- Generación de soluciones matemáticas con formato verificable: el modelo produce respuestas en `\boxed{}` que pueden validarse automáticamente con `math-verify`, lo que facilita integrarlo en pipelines de evaluación o corrección automática.
- Estudio de señales de contraste entre modelos de la misma familia: `cmp` y `wgap` demuestran que la diferencia profesor-modelo débil es una señal aprovechable, aplicable a otros dominios donde se disponga de un modelo fuerte y uno débil con el mismo tokenizador.
- Fine-tuning posterior sobre dominios matemáticos específicos: al ser un checkpoint de 2B con licencia Apache 2.0 y pesos safetensors estándar, puede partirse de él para ajustes adicionales con menos recursos que un modelo de mayor tamaño.
- Análisis de estabilidad entre semillas: los 34 checkpoints y sus resultados permiten medir varianza de entrenamiento (por ejemplo, `cmp` con 5 semillas: MATH500 entre 86,2 y 87,6; AIME90 pass@1 entre 30,4 y 31,2), útil para diseñar experimentos con réplicas.

## Benchmarks y rendimiento

Medias ± desviación estándar sobre semillas. MATH500 es avg@4; AIME24/25/26 son avg@16 (30 problemas cada uno). AIME90 agrupa los 90 problemas de AIME: pass@1 = avg@16 y pass@16 = proporción de problemas resueltos al menos una vez en 16 muestras.

| Metodo | Semillas | MATH500 | AIME24 | AIME25 | AIME26 | AIME90 pass@1 | AIME90 pass@16 |
|---|---|---|---|---|---|---|---|
| Estudiante sin entrenar (Qwen3.5-2B) | – | 76,3 | 13,3 | 14,2 | 11,9 | 13,1 | 50,0 |
| OPD | 3 | 82,0 ± 0,4 | 23,1 ± 0,4 | 20,8 ± 0,8 | 20,8 ± 0,9 | 21,6 ± 0,5 | 53,0 ± 4,5 |
| wgap | 3 | 83,9 ± 0,6 | 30,3 ± 2,5 | 20,8 ± 0,6 | 24,8 ± 1,6 | 25,3 ± 0,9 | 57,4 ± 4,5 |
| wgap + objetivo extrapolado (ext) | 3 | 86,0 ± 0,9 | 33,8 ± 2,5 | 23,8 ± 1,3 | 29,6 ± 0,7 | 29,0 ± 1,1 | 59,6 ± 3,6 |
| cmp | 5 | 86,8 ± 0,6 | 36,2 ± 1,0 | 23,9 ± 1,8 | 31,3 ± 1,2 | 30,5 ± 0,6 | 64,2 ± 2,5 |
| cmp + wgap | 5 | 87,7 ± 0,8 | 39,7 ± 1,8 | 25,9 ± 1,8 | 33,0 ± 0,8 | 32,8 ± 1,3 | 64,2 ± 3,2 |
| Profesor (Qwen3.8-27B) | – | 98,0 | 81,7 | 71,5 | 78,3 | 77,2 | 93,3 |

Hallazgos reportados con bootstrap emparejado sobre problemas y muestras:

- `wgap` mejora sobre OPD en +3,7 de pass@1 en AIME90 (IC 95 % [+1,6; +5,9]).
- La mejora depende de que la brecha provenga de un modelo más débil: las ponderaciones calculadas con la pérdida del propio estudiante (`swgt`, `fwgt`), con el estudiante congelado (`wgap_init`) o con la confianza del profesor (`tconf`, `tconf_hi`) dan resultados de nivel OPD.
- `cmp` aporta la mayor ganancia (cmp − OPD ≈ +9 pass@1). Añadir `wgap` suma +2,4 pass@1 ([+0,5; +4,3]) pero no mejora pass@16; los efectos por problema correlacionan con r ≈ 0,4.
- Reiniciar desde prefijos críticos no ayudó: 21,9 frente a 25,4 de `wgap` con la misma semilla. Mantener o recortar rollouts truncados (`keep`, `pfx`) dio resultados de una semilla a pocos puntos de `wgap`.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona en la información disponible. Como referencia por tamaño, un modelo de ~2B en bf16 ocupa aproximadamente 4-5 GB de pesos, más caché KV dependiente del contexto (contexto no disponible).
- GPU recomendadas: no se especifican en la información disponible.
- Encaje en GPU de consumo: no confirmado en la información disponible; por tamaño, un modelo de ~2B en bf16 o cuantizado suele caber en GPU de consumo, pero no hay datos publicados por el autor.
- Opciones de despliegue: la model card indica `library_name: transformers` y pesos safetensors; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH500 | AIME90 pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sandwich-opd-math (cmp + wgap) | ~2B | No disponible | 87,7 ± 0,8 | 32,8 ± 1,3 | Apache 2.0 | Hugging Face (jshmhsb) |
| Qwen3.5-2B (base sin entrenar) | ~2B | No disponible | 76,3 | 13,1 | No disponible en la ficha | Hugging Face (Qwen) |
| Qwen3.5-0.8B (modelo débil) | ~0,8B | No disponible | No disponible | No disponible | No disponible en la ficha | Hugging Face (Qwen) |
| Qwen3.8-27B (profesor) | ~27B | No disponible | 98,0 | 77,2 | No disponible en la ficha | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de otros modelos de ~2B ajenos a esta familia en la información proporcionada, por lo que no se incluye comparación con alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo está entrenado y evaluado en matemáticas y su comportamiento fuera de dominio no se caracteriza.
- Limitaciones de idioma: solo inglés (`en`); no hay evaluación multilingüe.
- Contexto: la longitud de contexto no está documentada; las evaluaciones generan hasta 15.360 tokens nuevos, pero no se indica la ventana máxima soportada.
- Licencia: Apache 2.0, permisiva para uso comercial, pero los modelos base Qwen subyacentes tienen sus propias condiciones que deben verificarse.
- Caveat de producción: el repositorio es un artefacto de investigación con 34 checkpoints y resultados por semilla; no hay una versión "recomendada" oficial, ni documentación de despliegue, ni garantías de calidad fuera de los conjuntos matemáticos evaluados.
- El método `cmp` depende de usar el estudiante congelado como base (`p_init`); con el estudiante vivo (`cmp-self`) el entrenamiento colapsa, lo que limita su aplicación directa sin acceso al checkpoint inicial.
- Las evaluaciones usan un formato de prompt concreto (`\boxed{}`, `enable_thinking=False`) y parámetros de muestreo fijos (temperatura 0,6, top-p 0,95); el rendimiento puede degradarse con otros formatos.
- El tamaño del repositorio indicado es 0,0 GB y las descargas y likes son 0, lo que sugiere que los pesos pueden no estar completamente subidos o que el repositorio es reciente; conviene verificar la disponibilidad de los archivos antes de planificar su uso.

## Enlaces

- Hugging Face: https://huggingface.co/jshmhsb/sandwich-opd-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo débil de referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- No se han proporcionado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
