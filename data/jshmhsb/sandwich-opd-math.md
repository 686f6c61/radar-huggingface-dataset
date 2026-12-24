# jshmhsb/sandwich-opd-math

## Resumen

`jshmhsb/sandwich-opd-math` es un repositorio de investigación publicado por el usuario jshmhsb que reúne 34 checkpoints de estudiante obtenidos mediante destilación on-policy (OPD) para razonamiento matemático, junto con todos los resultados de evaluación del estudio. Cada checkpoint es un ajuste fino de Qwen/Qwen3.5-2B (2.000 millones de parámetros, familia Qwen3.5) destilado a partir de un profesor Qwen/Qwen3.8-27B, y en algunos métodos se emplea además Qwen/Qwen3.5-0.8B como modelo de referencia "débil". Los tres modelos comparten tokenizador, lo que permite comparar distribuciones token a token.

La pregunta de investigación es si la diferencia entre un profesor fuerte y un modelo más débil de la misma familia indica al estudiante dónde debe aprender. Se prueban dos mecanismos: `wgap` (ponderación de la pérdida OPD por la divergencia KL entre profesor y modelo débil) y `cmp` (objetivo de contraste `q ∝ p_init · (p_teacher / p_weak)^c`, con `p_init` el estudiante congelado sin entrenar). La combinación `cmp + wgap` alcanza 87,7 en MATH500 y 32,8 de pass@1 agregado en AIME90, frente a 76,3 y 13,1 del estudiante sin entrenar, y 98,0 y 77,2 del profesor de 27B.

Es relevante porque documenta con semillas múltiples e intervalos de confianza qué señales de destilación funcionan realmente en modelos pequeños de razonamiento, y porque libera checkpoints completos en bf16 safetensors listos para usar con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | ~2.000 millones (2B, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; las evaluaciones generan hasta 15.360 tokens nuevos y el entrenamiento hasta 4.096 |
| Tipos de cuantizacion | no disponible (checkpoints publicados en bf16 safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), tokenizer y chat template incluidos en cada carpeta |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen/Qwen3.5-2B. El entrenamiento es destilación on-policy: en cada ronda el estudiante genera un rollout sobre un prompt nuevo y la pérdida se calcula sobre sus propios tokens con KL inversa de vocabulario completo `KL(p_student ‖ target)`. Se usan 32 rondas de 256 prompts nuevos de DeepMath-103K filtrados con dificultad ≥ 4 y decontaminación por 13-gramas contra los conjuntos de evaluación. Cada prompt produce un rollout a temperatura 1,0 con hasta 4.096 tokens nuevos; los rollouts truncados se descartan. El optimizador es AdamW (β = 0,9 y 0,95) con learning rate constante de 1e-6 tras 8 pasos de warm-up, grad clip 1,0 y sin weight decay, con 32 secuencias por paso (~120–128 pasos en total). El prompt es la pregunta seguida de `Please reason step by step, and put your final answer within \boxed{}.`, en la plantilla de chat de Qwen con `enable_thinking=False` (modo sin razonamiento explícito).

Las innovaciones técnicas son las dos variantes de destilación propuestas. `wgap` pondera cada token por `w = 0.5 + 0.5 · min(g / ḡ, 5)`, renormalizado a media 1 por micro-lote, donde `g = KL(p_teacher ‖ p_weak)`. `cmp` sustituye el objetivo del profesor por `q ∝ p_init · (p_teacher / p_weak)^c` con `c = 1`, usando como base el estudiante congelado sin entrenar (con el estudiante vivo, `cmp-self`, el entrenamiento colapsa) y limitando el ratio a tokens con probabilidad del profesor ≥ 1e-3. Los resultados muestran que la ponderación solo ayuda cuando la brecha proviene de un modelo más débil: variantes como `swgt`, `fwgt`, `wgap_init`, `tconf` y `tconf_hi` quedan en nivel OPD.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con respuesta final en formato `\boxed{}`.
- Resolución de problemas de competición (MATH-500, AIME 2024/2025/2026, HMMT, BRUMO, CMIMC, SMT).
- Modo sin razonamiento explícito (`enable_thinking=False`) en entrenamiento y evaluación.
- Capacidad multilingüe limitada al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el razonamiento se limita a la cadena de pasos dentro de una única generación.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de métodos de destilación: el repositorio sirve como banco de pruebas reproducible para comparar OPD, `wgap`, `cmp` y su combinación con múltiples semillas y resultados por checkpoint.
- Asistente de resolución de problemas matemáticos de nivel escolar y universitario: el modelo genera razonamiento paso a paso y encierra la respuesta en `\boxed{}`, formato directamente parseable por un corrector automático como `math-verify`.
- Generación de soluciones para problemas de competición: con 32,8 de pass@1 agregado en AIME90 y 64,2 de pass@16, es adecuado para muestrear varias soluciones y seleccionar por consenso o verificación.
- Fine-tuning posterior sobre dominios matemáticos específicos: al ser un checkpoint de 2B con licencia Apache 2.0 y safetensors estándar, se puede continuar el ajuste en una sola GPU de consumo.
- Investigación sobre señales de destilación: los checkpoints `wgap`, `cmp`, `swgt`, `fwgt`, `tconf`, `keep`, `pfx` y los experimentos de reinicio desde prefijos críticos permiten reproducir y extender el estudio.
- Prototipado de pipelines de evaluación matemática: los scripts y resultados por ejecución en `results/runs/<run>/` permiten validar arneses de evaluación con `math-verify` y muestreo a temperatura 0,6 y top-p 0,95.
- Despliegue en entornos con recursos limitados: un modelo de 2B en bf16 ocupa unos 4 GB de pesos, por lo que cabe en GPUs de consumo para inferencia interactiva de problemas matemáticos.

## Benchmarks y rendimiento

Medias ± desviación estándar sobre semillas. MATH500 es avg@4; AIME24/25/26 son avg@16 (30 problemas cada uno). AIME90 agrupa los 90 problemas: pass@1 = avg@16, pass@16 = proporción de problemas resueltos al menos una vez en 16 muestras.

| Método | Semillas | MATH500 | AIME24 | AIME25 | AIME26 | AIME90 pass@1 | AIME90 pass@16 |
|---|---|---|---|---|---|---|---|
| Estudiante sin entrenar (Qwen3.5-2B) | – | 76,3 | 13,3 | 14,2 | 11,9 | 13,1 | 50,0 |
| OPD | 3 | 82,0 ± 0,4 | 23,1 ± 0,4 | 20,8 ± 0,8 | 20,8 ± 0,9 | 21,6 ± 0,5 | 53,0 ± 4,5 |
| wgap | 3 | 83,9 ± 0,6 | 30,3 ± 2,5 | 20,8 ± 0,6 | 24,8 ± 1,6 | 25,3 ± 0,9 | 57,4 ± 4,5 |
| wgap + objetivo extrapolado (ext) | 3 | 86,0 ± 0,9 | 33,8 ± 2,5 | 23,8 ± 1,3 | 29,6 ± 0,7 | 29,0 ± 1,1 | 59,6 ± 3,6 |
| cmp | 5 | 86,8 ± 0,6 | 36,2 ± 1,0 | 23,9 ± 1,8 | 31,3 ± 1,2 | 30,5 ± 0,6 | 64,2 ± 2,5 |
| cmp + wgap | 5 | 87,7 ± 0,8 | 39,7 ± 1,8 | 25,9 ± 1,8 | 33,0 ± 0,8 | 32,8 ± 1,3 | 64,2 ± 3,2 |
| Profesor (Qwen3.8-27B) | – | 98,0 | 81,7 | 71,5 | 78,3 | 77,2 | 93,3 |

Hallazgos con bootstrap emparejado sobre problemas y muestras:

- La ponderación por brecha ayuda: `wgap − OPD = +3,7` en AIME90 pass@1 (IC 95 % [+1,6; +5,9]).
- Lo relevante es que la brecha provenga de un modelo más débil; `swgt`, `fwgt`, `wgap_init`, `tconf` y `tconf_hi` quedan en nivel OPD.
- El objetivo de contraste es la palanca principal (`cmp − OPD ≈ +9` pass@1). Añadir `wgap` aporta +2,4 pass@1 adicionales ([+0,5; +4,3]), sin ganancia en pass@16.
- Los dos efectos correlacionan por problema (r ≈ 0,4) y la mayor parte del pass@1 extra llega en problemas que `cmp` ya resuelve con cierta frecuencia.
- Reiniciar desde prefijos críticos no ayudó (21,9 frente a 25,4 de `wgap` con la misma semilla). Conservar o recortar rollouts truncados (`keep`, `pfx`) dio resultados de una sola semilla a pocos puntos de `wgap`.

Resultados por checkpoint destacados (semilla 0 salvo indicación): `v5l-opd-cmp-wgap` obtiene 87,8 / 42,5 / 28,5 / 34,2 y 35,1 de AIME90 pass@1; sus semillas 1–4 quedan entre 86,2 y 88,4 en MATH500 y 31,6–32,x en AIME90 pass@1. Los checkpoints `cmp` semillas 1–4 se mueven entre 86,3 y 87,6 en MATH500 y 30,4–31,2 en AIME90 pass@1.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4 GB de pesos en bf16 para el modelo de 2B, más KV cache. Con 15.360 tokens de generación y contexto largo, la caché puede añadir varios GB según el tamaño real de capa y número de cabezas (no disponible).
- GPU recomendadas: cualquier GPU con ≥ 8 GB para bf16 en contexto moderado; A100, H100 o L40S para evaluación con lotes grandes y 16 muestras por problema.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con holgura en bf16 y en GPUs de 8–12 GB con cuantización (aunque el repositorio solo publica bf16 safetensors).
- Opciones de despliegue: `transformers` (librería declarada), vLLM y TGI para servir con lotes; llama.cpp u Ollama requieren conversión previa a GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 162,6 GB por contener 34 checkpoints completos en bf16; para desplegar basta descargar una carpeta de `checkpoints/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH500 | AIME90 pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jshmhsb/sandwich-opd-math (cmp + wgap) | 2B | no disponible | 87,7 | 32,8 | apache-2.0 | Hugging Face, 34 checkpoints |
| Qwen/Qwen3.5-2B (sin destilar) | 2B | no disponible | 76,3 | 13,1 | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B (profesor) | 27B | no disponible | 98,0 | 77,2 | no disponible | Hugging Face (profesor) |
| Qwen/Qwen3.5-0.8B (referencia débil) | 0,8B | no disponible | no disponible | no disponible | no disponible | Hugging Face (referencia) |

La comparativa relevante es interna a la familia: el estudiante destilado con `cmp + wgap` supera al Qwen3.5-2B sin entrenar en +11,4 puntos de MATH500 y +19,7 de AIME90 pass@1, a costa de seguir muy por debajo del profesor de 27B (diferencia de 10,3 en MATH500 y 44,4 en AIME90 pass@1). No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo con datos matemáticos en inglés, el comportamiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: el modelo puede producir cadenas de razonamiento plausibles con resultados incorrectos; las métricas de pass@1 en AIME (32,8) implican que la mayoría de las respuestas individuales son erróneas.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto del modelo base no se detalla en la información proporcionada. Las evaluaciones usan modo sin razonamiento explícito (`enable_thinking=False`), por lo que el comportamiento con etiquetas think activadas no está caracterizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B y el profesor Qwen/Qwen3.8-27B tienen sus propias condiciones que deben verificarse antes de uso productivo.
- Caveats de producción: el repositorio está orientado a investigación (0 descargas, 0 likes, creado en diciembre de 2026), pesa 162,6 GB por los 34 checkpoints y no incluye versiones cuantizadas ni scripts de despliegue. Los resultados de una sola semilla (por ejemplo, `keep`, `pfx` o prefijos críticos) no son concluyentes. El método `cmp` depende de conservar el estudiante congelado como base; usar el estudiante vivo provoca colapso del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/jshmhsb/sandwich-opd-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de referencia débil: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
