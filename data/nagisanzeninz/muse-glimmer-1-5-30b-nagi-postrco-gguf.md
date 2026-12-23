# nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-PostRCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Nagi-PostRCO-GGUF es una cuantización GGUF de 2 bits del modelo Muse-Glimmer-1.5-30B, publicada por el usuario nagisanzeninz. Se trata de un refinamiento denominado "Post-RCO OPKL" aplicado sobre la cuantización existente ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF, en concreto sobre el fichero IQ2_XS de 10,23 GiB. El autor lo describe como un reemplazo directo ("drop-in replacement") en llama.cpp, llama-server, Ollama, LM Studio y KoboldCpp sin cambios de formato ni modificaciones del código C++.

El modelo tiene 27.854.794.240 parámetros según los metadatos del Hub y un tamaño de repositorio de 11,0 GB. La licencia es Apache 2.0. La propuesta técnica consiste en optimizar los super-escalas (super-scales) de las matrices cuantizadas y los RMSNorm mediante un motor diferenciable, minimizando la divergencia KL (forward KL) frente al profesor BF16 en un conjunto de 221 secuencias, modificando solo el 1,53 % de los bytes del tensor original.

El interés actual radica en que demuestra que es posible mejorar la calidad de una cuantización de 2 bits sin aumentar el tamaño del fichero, lo que resulta relevante para desplegar modelos de ~28B en hardware con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 capas de transformer según la model card; detalles completos no disponibles) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 2-bit IQ2_XS (con mezcla de IQ1_S, IQ1_M, Q2_0, IQ2_* en el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura completa del modelo base, pero sí indica que contiene 52 capas de transformer y 417 matrices cuantizadas, además de 313 RMSNorm en FP32. La cuantización base ISTA-DASLab GSQ-RCO IQ2_XS mantiene el tensor `token_embd.weight` (202.048 × 6.656) en BF16 (2,69 GiB, un 26 % del fichero) y comprime las 52 capas en tensores de muy bajo bit: 47 tensores IQ1_S/IQ1_M, 21 Q2_0 y 176 IQ2_*.

El proceso Post-RCO OPKL del autor optimiza conjuntamente los 313 RMSNorm en FP32, los super-escalas FP16 de las 417 matrices cuantizadas (incluido `dmin` en Q2_K) y los sub-escalas enteros de 6 bits del LM-head Q3_K mediante `SalientRMSMomentum`. La minimización de la KL forward Top-128+Tail frente al profesor `ggml-org/Muse-Glimmer-1.5-30B-BF16.gguf` se realizó sobre 221 secuencias (FineWeb-Edu y auto-rollouts del profesor en Code/Math/Science/Instruct) en 8,3 minutos (499,5 s) sobre una sola GPU H200, con 120 pasos más 20 de pulido continuo. El parche se aplica in-place sobre el GGUF original, con 0 bytes de diferencia de tamaño y 1,53 % de bytes modificados. El autor afirma haber verificado la homogeneidad positiva y bi-homogeneidad en Lean 4 (61 teoremas, 0 sorry).

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento matemático: la model card reporta 75,60 % en MATH-500 (378/500).
- Generación de código: 95,73 % en HumanEval ejecutable (157/164).
- Conocimiento STEM: 78,50 % en MMLU-Pro STEM (157/200).
- Cumplimiento de JSON estricto: 99,50 % (199/200) en el conjunto de 200 prompts con JSON-Schema estricto.
- Modo de razonamiento configurable mediante `reasoning_effort` (la model card usa `low` en las evaluaciones).
- Compatibilidad con `--jinja` y plantillas de chat en llama-server.
- No se documentan capacidades de visión, audio ni tool calling.

## Casos de uso

- Despliegue en GPU de consumo: con 10,23 GiB de pesos en IQ2_XS, el modelo cabe en tarjetas de 12 GB (por ejemplo RTX 3060 12 GB o RTX 4070) dejando margen para la caché KV, lo que permite ejecutar un modelo de ~28B en hardware asequible.
- Razonamiento matemático en local: el 75,60 % en MATH-500 lo hace adecuado para asistencia en problemas de matemáticas de nivel competitivo en entornos sin conexión.
- Generación de código en pipelines locales: el 95,73 % en HumanEval ejecutable permite usarlo como asistente de código en IDE o en scripts de revisión, siempre que se acepte la pérdida de calidad frente a cuantizaciones mayores.
- Salidas estructuradas para integración con APIs: el 99,50 % en JSON estricto lo hace viable para extracción de datos y respuestas con esquema fijo en servicios internos.
- Sustitución directa en despliegues existentes de llama.cpp/Ollama: al ser un drop-in replacement del IQ2_XS de ISTA-DASLab, se puede cambiar el fichero sin tocar el código ni el formato.
- Evaluación de técnicas de cuantización: el repositorio y los resultados de KL held-out sirven como caso de estudio reproducible para investigadores que comparan métodos de refinamiento post-cuantización.
- Prototipado de agentes conversacionales con presupuesto de VRAM reducido: el modo `reasoning_effort` permite ajustar el coste de razonamiento según la tarea.

## Benchmarks y rendimiento

Resultados reportados por el autor en una suite greedy de 1.064 prompts (MATH-500 500 + HumanEval ejecutable 164 + MMLU-Pro STEM 200 + JSON estricto 200), con `llama-server` sin modificar, `temp=0.0` y `reasoning_effort=low`:

| Modelo (Muse-Glimmer-1.5-30B) | Tamano (GiB) | KL held-out | MATH-500 | HumanEval | MMLU-Pro STEM | Media 3 benchmarks | JSON estricto | Bucles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ISTA-DASLab GSQ-RCO IQ2_XS (base) | 10,2346 | 0,159015 | 73,80 % | 92,07 % | 80,00 % | 81,96 % | 100,00 % | 0,0 % |
| Nagi Post-RCO OPKL (este modelo) | 10,2346 | 0,114425 | 75,60 % | 95,73 % | 78,50 % | 83,28 % | 99,50 % | 0,0 % |
| Unsloth UD-IQ2_XS (referencia, +0,48 GiB) | 10,7179 | no disponible | 78,20 % | 96,95 % | 84,50 % | 86,55 % | 100,00 % | 0,0 % |

Desglose de KL held-out (32 secuencias disjuntas de 1.024 tokens): global 0,114425 frente a 0,159015 (-28,04 %); FineWeb-Edu 0,148220 frente a 0,195179 (-24,06 %); Code 0,065486 frente a 0,101893 (-35,73 %); Math+Science 0,095773 frente a 0,143809 (-33,40 %). El autor reporta además un tiempo de ejecución 2× más rápido en HumanEval (141,4 s frente a 283,4 s).

## Requisitos de hardware

- VRAM estimada para inferencia: ~10,23 GiB de pesos en IQ2_XS; con caché KV y overhead de contexto, se recomienda un mínimo de 12 GB de VRAM.
- GPU recomendadas: H200 para el proceso de entrenamiento/refinamiento (8,3 minutos según el autor); para inferencia, cualquier GPU con ≥12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, A10, L4).
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más; en 8 GB no cabe con contexto razonable.
- Opciones de despliegue: llama.cpp, llama-server, Ollama, LM Studio, KoboldCpp (todos compatibles según la model card). No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles de forma agregada; el autor reporta tiempos de evaluación en HumanEval (141,4 s frente a 283,4 s del base) pero no tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano GGUF | Contexto | Media 3 benchmarks | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Nagi Post-RCO OPKL (este) | ~27,85B | 10,23 GiB | no disponible | 83,28 % | Apache 2.0 | Hugging Face (nagisanzeninz) |
| ISTA-DASLab GSQ-RCO IQ2_XS | ~27,85B | 10,23 GiB | no disponible | 81,96 % | Apache 2.0 | Hugging Face (ISTA-DASLab) |
| Unsloth UD-IQ2_XS | ~27,85B | 10,72 GiB | no disponible | 86,55 % | Apache 2.0 | Hugging Face (Unsloth) |

El modelo de Unsloth obtiene mejores resultados porque cuantiza el embedding a Q3_K (~0,55 GiB) y libera ~2,62 GiB para las capas, con 144 tensores Q4_K, 12 Q5_K, 89 IQ3_S, 88 IQ3_XXS, 76 IQ2_S, 8 IQ2_XXS y cero tensores de 1 bit. El refinamiento Post-RCO OPKL es ortogonal a esa asignación de bits y, según el autor, podría aplicarse también a cuantizaciones dinámicas con embedding Q3_K.

## Limitaciones y advertencias

- Cuantización de 2 bits: la compresión extrema (47 tensores IQ1_S/IQ1_M) implica pérdida de calidad frente al modelo BF16 original; los benchmarks son del propio autor y no han sido replicados de forma independiente.
- El MMLU-Pro STEM empeora ligeramente respecto al base (78,50 % frente a 80,00 %), aunque la media de tres benchmarks mejora.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se especifican la longitud de contexto, los idiomas soportados ni la composición del dataset de entrenamiento del modelo base.
- Los resultados de KL y benchmarks provienen de una única fuente (el autor); no hay verificación externa.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base ISTA-DASLab y del original Muse-Glimmer-1.5-30B.
- Riesgo de alucinación inherente a modelos de 2 bits en dominios fuera de los evaluados (STEM, código, matemáticas); no hay datos sobre tareas de conocimiento general.
- No se documentan capacidades de tool calling ni de agentes multi-paso, por lo que no debería asumirse su soporte en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-PostRCO-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base alternativo (ggml-org): https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de código y pruebas Lean 4: https://github.com/nagisanzenin/shq-opkl
- Pruebas formales Lean 4: https://github.com/nagisanzenin/shq-opkl/blob/main/formal/PostRCO_HybridSSM_Proofs.lean
- DOI Zenodo: 10.5281/zenodo.25540637
