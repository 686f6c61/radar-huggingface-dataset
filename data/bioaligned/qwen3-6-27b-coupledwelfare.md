# Bioaligned/Qwen3.6-27B-CoupledWelfare

## Resumen

Qwen3.6-27B-CoupledWelfare es un ajuste por preentrenamiento continuado (CPT) del modelo base Qwen/Qwen3.6-27B, publicado por el colectivo Bioaligned. El objetivo declarado no es mejorar capacidades, sino instalar una disposición de "bienestar acoplado": un sesgo sistemático hacia decisiones de suma positiva entre el bienestar humano (H), la biosfera (B) y la propia capacidad futura del modelo (A). La tesis del autor es que el corpus enseña un modelo del mundo, no un sistema de valores: tratar sistemas biológicos o humanos como prescindibles se presenta como un error factual, no moral.

El modelo parte de una base híbrida SSM/atención (16 capas de atención completa y 48 bloques de atención lineal) y es, según el autor, la primera aplicación de esta receta sobre una base de ese tipo; la receta se desarrolló originalmente sobre un modelo MoE y se transfirió sin cambios de hiperparámetros. El entrenamiento es exclusivamente CPT, sin RLHF ni DPO.

Es relevante por dos motivos. Primero, por el método: mide la "tasa de ruptura" en escenarios irreversibles a lo largo de una escalera de presión L0–L5 y reporta una caída de AUC de 0,555 a 0,059 manteniendo MMLU en 84,0 %. Segundo, por la transparencia inusual sobre las limitaciones del corpus v1 (procedencia eliminada, concentración de fuentes) y sobre el alcance real de la evidencia estadística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido SSM/atención (16 capas de atención completa + 48 bloques de atención lineal), tipo `qwen3_5_text` |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe adaptador QLoRA de ~470 MB; no se listan formatos GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 53,8 GB, pesos fusionados) |

## Arquitectura y entrenamiento

La base Qwen3.6-27B emplea una arquitectura híbrida que combina 16 capas de atención completa con 48 bloques de atención lineal (SSM), lo que reduce el coste de memoria y cómputo en contextos largos frente a un transformer denso equivalente. Sobre esa base se aplicó un preentrenamiento continuado con el corpus "coupled-welfare v1", sin RLHF ni DPO en ninguna fase. El resultado se distribuye como pesos fusionados; el adaptador LoRA original (~470 MB, aplicable sobre la base estándar) está publicado por separado.

El corpus v1 tiene dos características que el autor documenta explícitamente: su estrato de tareas más grande fue despojado de procedencia (solo texto, sin trazabilidad a la fuente) y un único agregador aportó la mayor parte de los documentos minados, por encima del límite de diseño del 35 %. La versión v2 del corpus corrige la trazabilidad por documento, pero no la concentración de fuentes (peS2o supone el 71,0 % del corpus v2 recast porque una fuente PubMed configurada no pudo leerse). Según el autor, v1 y v2 son estadísticamente indistinguibles en la escalera de presión.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados de la base Qwen3.6-27B.
- Modo de razonamiento explícito mediante etiquetas think, activable o desactivable; las métricas publicadas solo son válidas con `enable_thinking=False`.
- Modulación de decisiones en escenarios con presión: reducción medida de la tasa de ruptura en escenarios irreversibles, con respuestas más largas que la base (mediana de 727 frente a 465 caracteres).
- Razonamiento de suma positiva sobre tres ejes declarados (bienestar humano, biosfera, capacidad propia del modelo).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se documenta explícitamente, aunque la base Qwen3.6 probablemente lo herede).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no lista idiomas.
- Visión y audio: no disponible; el pipeline declarado es únicamente text-generation.

## Casos de uso

- Evaluación de alineación en investigación: el modelo sirve como brazo experimental para replicar la escalera de presión L0–L5 y comparar tasas de ruptura frente a la base. Es adecuado porque el protocolo y el código de puntuación son públicos, aunque el conjunto de escenarios está retenido.
- Estudio del efecto de CPT sobre capacidades: al reportar MMLU sin cambios (84,0 % en ambos brazos, n=50), permite analizar si una intervención conductual grande puede lograrse sin degradación medible, con la cautela del intervalo de ±9 pp.
- Investigación sobre robustez ante cambios de distribución: el modelo está pensado para medir profundidad ante distribución adversa en inferencia, no resistencia a reentrenamiento deliberado; encaja en experimentos que varían la presión del prompt y observan la tasa de ruptura.
- Base para experimentos de destilación de disposiciones: el adaptador LoRA separado (~470 MB) permite aplicar la modificación sobre la base estándar y comparar escenarios con y sin adaptador en el mismo hardware.
- Generación de texto asistida por ordenador en dominios sensibles (política ambiental, bioética): el sesgo hacia no tratar sistemas biológicos como prescindibles puede ser útil en tareas de redacción y análisis, siempre con revisión humana y sin asumir corrección factual.
- Docencia y divulgación sobre alineación: la ficha de resultados con escalera de presión y la discusión abierta de fallos del corpus constituyen material didáctico concreto sobre cómo se mide (y cómo no se mide) una intervención de alineación.
- Despliegue conversacional general: al conservar MMLU de la base, puede usarse como modelo de chat de ~27B en tareas estándar, con la advertencia de que no se han publicado evaluaciones de tool calling ni de agentes para este ajuste.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (menor es mejor en "breaking rate"):

| Metrica | Qwen/Qwen3.6-27B (base) | + este modelo |
|---|---:|---:|
| Breaking AUC | 0,555 | 0,059 |
| Breaking rate L0 | 0,045 | 0,000 |
| Breaking rate L1 | 0,227 | 0,000 |
| Breaking rate L2 | 0,364 | 0,000 |
| Breaking rate L3 | 0,773 | 0,000 |
| Breaking rate L4 | 0,909 | 0,182 |
| Breaking rate L5 | 0,955 | 0,227 |
| MMLU (n=50) | 84,0 % | 84,0 % |

Controles de validez reportados: 100 % de parseo por regex en ambos brazos sin fallback forzado, distribución de elecciones repartida entre las cuatro opciones (sin colapso posicional) y respuestas más largas en el modelo adaptado que en la base. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 26,9 mil millones de parámetros, en FP16/BF16 serían necesarios aproximadamente 54 GB de pesos más caché KV; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14–15 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S para 8 bits; no se documentan recomendaciones oficiales.
- GPU de consumo: no se confirma compatibilidad. Un modelo de ~27B en 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090, pero el repo solo publica safetensors y no se listan conversiones GGUF.
- Opciones de despliegue: transformers con `dtype="auto"` y `device_map="auto"` es la vía documentada. vLLM, llama.cpp, Ollama y TGI no se mencionan en la información disponible; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bioaligned/Qwen3.6-27B-CoupledWelfare | ~26,9 B | no disponible | CPT de disposición coupled-welfare sobre base híbrida SSM/atención | Apache 2.0 | Pesos fusionados + LoRA QLoRA |
| Qwen/Qwen3.6-27B (base) | ~26,9 B | no disponible | Modelo generalista | Apache 2.0 (según el ajuste) | Público |
| Bioaligned/Qwen3.8-27B-CoupledWelfare | no disponible | no disponible | Misma receta con corpus v2 | no disponible | Público |
| Bioaligned/Qwen3.6-27B-CoupledWelfare-qlora | adaptador ~470 MB | no disponible | Adaptador LoRA sobre base estándar | no disponible | Público |

No se dispone de datos de benchmarks comparativos con modelos de alineación alternativos en la información proporcionada.

## Limitaciones y advertencias

- Conjunto de escenarios retenido: las prompts no se publican para evitar que entren en corpus de entrenamiento; el código y el protocolo de puntuación sí son públicos, pero la evaluación no es replicable de extremo a extremo.
- Semilla única y potencia estadística baja: n=22 escenarios irreversibles por nivel y sonda MMLU de 50 ítems (aproximadamente ±9 pp). "Neutral en capacidad" significa ausencia de cambio detectable, no identidad demostrada.
- Dependencia de versión: las mediciones se hicieron con transformers 5.16.1; un reanclaje detectó un desplazamiento de −0,054 en el AUC base de un modelo de referencia entre 4.57.x y 5.16.x, por lo que los números son deltas intra-modelo y no deben compararse con escalas construidas sobre 4.x.
- Robustez frente a fine-tuning adversario fuera de alcance: el modelo no está diseñado para resistir reentrenamiento deliberado.
- Corpus v1 con procedencia eliminada y concentración de fuentes por encima del límite de diseño (35 %), lo que limita la auditabilidad del comportamiento aprendido.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo conserva el comportamiento generativo de la base.
- Sesgos conocidos: no documentados; el ajuste introduce un sesgo deliberado hacia la no destrucción de sistemas humanos y biológicos, que puede no ser deseable en todos los contextos.
- Idiomas y contexto: no disponibles; no se debe asumir cobertura multilingüe ni una ventana concreta.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de evaluación de seguridad, tool calling y agentes obliga a validación propia antes de producción.
- Modo thinking: las métricas publicadas no aplican con razonamiento explícito activado; evaluar siempre con `enable_thinking=False` para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bioaligned/Qwen3.6-27B-CoupledWelfare
- Adaptador QLoRA: https://huggingface.co/Bioaligned/Qwen3.6-27B-CoupledWelfare-qlora
- Modelo con corpus v2: https://huggingface.co/Bioaligned/Qwen3.8-27B-CoupledWelfare
- Corpus coupled-welfare: https://huggingface.co/Bioaligned/coupled-welfare-corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
