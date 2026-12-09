# GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh

## Resumen

Qwen4-35B-A3B-ja-DPO-NVFP4-nozh es una variante en japonés del modelo Qwen4-35B-A3B, publicada por GenomeOnc. Se trata de un ajuste fino mediante DPO (Direct Preference Optimization) sobre LoRA que corrige un problema concreto del modelo base: la contaminación de las respuestas en japonés con caracteres simplificados chinos, fragmentos de hangul coreano y vocabulario chino escrito con grafía japonesa. Además, la versión "nozh" aplica una máscara sobre la capa de salida que impide generar 33.187 tokens correspondientes a caracteres exclusivos del chino simplificado y del coreano.

El modelo parte de la cuantización NVFP4 de RadixArk (Qwen4-35B-A3B-NVFP4) y le sintetiza el adaptador LoRA entrenado sobre la versión BF16 original. La arquitectura es un transformer MoE con atención lineal y atención completa, con 56.823.261.843 parámetros totales según los safetensors del repositorio y aproximadamente 35.000 millones de parámetros activos por token (de ahí la denominación A3B). El repositorio ocupa 46,9 GB en formato NVFP4 de 4 bits.

Es relevante para desarrolladores que despliegan asistentes médicos o de propósito general en japonés sobre hardware Blackwell, ya que elimina por completo la mezcla de escrituras en las pruebas publicadas y mantiene el rendimiento en el examen nacional de medicina japonés (93,2 % con razonamiento activado) y en benchmarks generales como MMLU (90,6 %) o GSM8K (96,0 %). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y atención completa (qwen4_moe) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 35.000 millones (denominación A3B) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó 4.096 tokens y el razonamiento llegó a 32K |
| Tipos de cuantizacion | NVFP4 (4 bits, formato ModelOpt), pesos en 8-bit según tags; el adaptador LoRA original se entrena en BF16 |
| Idiomas soportados | Japonés (ja); no puede generar chino ni coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4) |
| Modelo base | RadixArk/Qwen4-35B-A3B-NVFP4 (revision 7d83fac3c8f038eebf69d6373e332853fb5001a7) |
| Modelo original BF16 | Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920) |
| Tamano del repositorio | 46,9 GB |
| Hardware requerido | GPU NVIDIA Blackwell con soporte NVFP4 (DGX Spark / GB10, B200, RTX PRO 6000 Blackwell) |
| Motor de inferencia | SGLang con soporte Qwen4 y trust-remote-code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) que combina capas de atención lineal con capas de atención completa. El adaptador LoRA se aplicó sobre las proyecciones de atención lineal (in_proj_qkv, in_proj_z, out_proj), las proyecciones de autoatención (q/k/v/o_proj) y los expertos compartidos del MoE (gate/up/down_proj), con rango 16, alpha 32 y dropout 0,05, lo que supone 19,17 millones de parámetros entrenables. No se modificaron los expertos individuales ni la capa lm_head durante el entrenamiento del LoRA.

El entrenamiento DPO utilizó 1.584 pares (1.504 de entrenamiento y 80 de validación, de los cuales 262 con razonamiento activado) generados a partir de 1.915 preguntas médicas en japonés (medicina interna, oncología, farmacología, hematología y genómica). La estrategia de preferencia es de "reescritura mínima": el par rechazado es la respuesta original del modelo y el elegido es la misma respuesta con solo los términos contaminantes sustituidos por su equivalente japonés correcto, de modo que la señal de aprendizaje se limita a la elección léxica. Se usó pérdida sigmoid DPO con beta 0,1 más SFT sobre el ejemplo elegido con peso 1,0, una época, tasa de aprendizaje 5e-5, batch efectivo 16 y longitud máxima de 4.096 tokens, sobre el supercomputador TSUBAME 4.0.

La innovación principal es la máscara de salida de la versión nozh: se pusieron a cero las filas de lm_head correspondientes a 33.187 tokens que contienen caracteres hangul o exclusivos del chino simplificado (ausentes en CP932), conservando caracteres médicos japoneses como 瘙, 痒 o 痤. La lista de identificadores está en nozh_mask.json. La fusión del LoRA sobre NVFP4 se realizó sumando directamente el delta (B·A·alpha/r) a las partes BF16 del modelo cuantizado (todo excepto los expertos), sin necesidad de recuantizar.

## Capacidades

- Generación de texto en japonés con razonamiento explícito activable o desactivable (modo thinking).
- Razonamiento médico y respuesta a preguntas de medicina interna, oncología, farmacología, hematología y genómica en japonés.
- Resolución de preguntas tipo examen nacional de medicina japonés (formato de opción múltiple).
- Generación de código a partir de instrucciones en japonés (JHumanEval).
- Aritmética y razonamiento matemático (GSM8K en inglés).
- Conocimiento general en japonés (JMMLU) e inglés (MMLU).
- Tool calling y function calling, con formato compatible con BFCL.
- Capacidad de razonamiento multi-paso mediante el modo thinking, con presupuesto de hasta 32K tokens en las evaluaciones.
- No puede generar chino ni coreano en la versión nozh; la versión LoRA sin máscara sí puede.
- Capacidades multilingües limitadas al japonés (y parcialmente inglés por herencia del modelo base).

## Casos de uso

- Asistente de documentación clínica en japonés: el modelo mantiene un 93,2 % de acierto en el examen nacional de medicina con razonamiento activado y genera respuestas libres sin contaminación de caracteres chinos, lo que reduce el trabajo de revisión lingüística en informes y resúmenes médicos.
- Chatbot de atención al paciente en japonés: la máscara de salida garantiza que nunca aparezcan caracteres hangul o simplificados en las respuestas, algo crítico en entornos sanitarios donde la mezcla de escrituras genera desconfianza.
- Generación de código en pipelines de CI/CD: soporta tool calling (90,6 % de invocación correcta de herramientas) y JHumanEval con 84,1 %, por lo que puede integrarse en asistentes de desarrollo que reciben instrucciones en japonés.
- Sistemas de formación médica: puede resolver y explicar preguntas de examen de medicina con razonamiento paso a paso, útil para plataformas de estudio que necesitan respuestas en japonés correcto y trazabilidad del razonamiento.
- Procesamiento de documentación administrativa y legal en japonés: aunque la contaminación de vocabulario chino con grafía japonesa persiste en un 15-20 % de respuestas largas no médicas, la ausencia total de caracteres chinos y coreanos lo hace apto para clasificación, extracción y resumen donde el léxico especializado no sea el núcleo.
- Evaluación de modelos y control de calidad lingüística: sirve como referencia de cómo el DPO con reescritura mínima y la máscara de salida corrigen sesgos de mezcla de escrituras sin degradar benchmarks generales (variaciones de ±1,3 puntos).
- Despliegue en estaciones de trabajo Blackwell: al ocupar 44 GB en NVFP4, puede ejecutarse en DGX Spark o RTX PRO 6000 Blackwell para prototipos locales de asistentes médicos en japonés.

## Benchmarks y rendimiento

Resultados publicados por el autor (temperatura 0, SGLang, NVFP4):

| Benchmark | Modelo original (NVFP4) | DPO + máscara (nozh) |
|---|---|---|
| Examen nacional de medicina japonés, 297 preguntas, sin razonamiento | 84,6 % | 86,2 % |
| Examen nacional de medicina japonés, 297 preguntas, con razonamiento | 94,8 % | 93,2 % |
| JMMLU (952 preguntas) | 83,0 % | 84,3 % |
| MMLU (969 preguntas) | 90,0 % | 90,6 % |
| GSM8K (500 preguntas) | 95,2 % | 96,0 % |
| JHumanEval (164 preguntas) | 85,4 % | 84,1 % |
| Tool calling (32 casos, invocación / coincidencia exacta) | 90,6 % / 84,4 % | 90,6 % / 84,4 % |

Contaminación lingüística (respuestas libres médicas, 30 preguntas no usadas en entrenamiento):

| Modelo | Simplificado/hangul sin razonamiento | Con razonamiento | Vocabulario chino con grafía japonesa sin razonamiento | Con razonamiento |
|---|---|---|---|---|
| Original | 29/90 (32 %) | 8/30 (27 %) | 22/90 | 18/30 |
| Solo máscara de salida | 0/90 | 0/30 | 23/90 | 11/30 |
| Solo DPO | 0/90 | 0/30 | 6/90 | 3/90 |
| DPO + máscara (nozh) | 0/90 | 0/30 | 8/90 | 0/30 |

Contaminación en textos no médicos (40 preguntas, evaluación ciega por otro modelo):

| Modelo | Caracteres sin razonamiento | Con razonamiento | Vocabulario chino sin razonamiento | Con razonamiento | Cualquier contaminación sin razonamiento | Con razonamiento |
|---|---|---|---|---|---|---|
| Original | 19/40 | 23/40 | 6/40 | 19/40 | 23/40 (58 %) | 32/40 (80 %) |
| nozh | 0/40 | 0/40 | 6/40 | 8/40 | 6/40 (15 %) | 8/40 (20 %) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 44 GB para los pesos en NVFP4, más overhead de contexto y caché KV.
- GPU compatibles: NVIDIA Blackwell con soporte NVFP4 (DGX Spark / GB10, B200, RTX PRO 6000 Blackwell). No es compatible con generaciones anteriores (Ampere, Hopper) sin conversión.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) en su formato nativo; requeriría cuantizaciones adicionales no publicadas.
- Motor de despliegue: SGLang con soporte Qwen4 y flag trust-remote-code. El autor indica que funciona directamente en SGLang; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Se sabe que las respuestas sin razonamiento tienen una longitud media de 306 tokens (frente a 357 del original).
- El adaptador LoRA (76 MB) puede fusionarse sobre el modelo BF16 original para otros formatos de cuantización, pero requiere hardware capaz de cargar el modelo BF16 (no disponible el tamaño exacto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Examen médico japonés (con razonamiento) | JMMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-DPO-NVFP4-nozh | 56,8B totales / ~35B activos | No disponible | 93,2 % | 84,3 % | Apache 2.0 | Hugging Face, NVFP4, SGLang |
| Qwen4-35B-A3B (original NVFP4) | 56,8B totales / ~35B activos | No disponible | 94,8 % | 83,0 % | Apache 2.0 | Hugging Face, NVFP4 |
| Qwen4-35B-A3B-ja-DPO-LoRA (adaptador) | 56,8B + 19,17M entrenables | No disponible | 91,6 % | No disponible | Apache 2.0 | Hugging Face, adaptador LoRA |
| Otros modelos japoneses de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: persisten errores factuales del modelo base (el autor cita confundir durvalumab con "degalisib" y errores en nombres de fármacos). Toda salida médica debe ser revisada por un profesional.
- Con razonamiento activado, el modelo puede alargar excesivamente la cadena de pensamiento: en el examen de 297 preguntas, los casos que agotaron el límite de 32K pasaron de 1 a 5.
- La versión nozh no puede generar chino ni coreano en absoluto; si se necesita salida multilingüe, debe usarse el adaptador LoRA sobre el modelo base.
- En textos largos no médicos persiste vocabulario chino con grafía japonesa en un 15-20 % de las respuestas (por ejemplo, 比如, 充電站, 在家勤務, 塔里木盆地, 黒白テレビ, 牛鞭効果), porque el entrenamiento DPO se limitó al dominio médico.
- Los conjuntos de evaluación son pequeños (30 preguntas médicas, 40 no médicas, 297 del examen nacional) y el juicio sobre vocabulario contaminante lo realizó otro modelo de IA, no un panel humano.
- El vocabulario de evaluación médica (149 términos) se extrajo de respuestas del modelo original a las mismas preguntas de entrenamiento, por lo que las cifras pueden favorecer al DPO en ese dominio.
- Requiere hardware Blackwell con NVFP4 y SGLang con trust-remote-code; no hay soporte documentado para otros motores.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento clínico.
- Los datos de entrenamiento DPO no se publican por proceder de fuentes internas; no se usaron datos de pacientes en entrenamiento ni evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh
- Adaptador LoRA: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-LoRA
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación del tokenizador: README-tokenizer.md (incluido en el repositorio)
- Lista de tokens enmascarados: nozh_mask.json (incluido en el repositorio)
- Script de fusión del LoRA: scripts/merge_lora.py (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
