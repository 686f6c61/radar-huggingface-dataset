# GenomeOnc/Qwen4-35B-A3B-ja-DPO-LoRA

## Resumen

Qwen4-35B-A3B-ja-DPO-LoRA es un adaptador LoRA entrenado con DPO sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por GenomeOnc. Su objetivo es corregir un sesgo lingüístico específico del modelo base: cuando responde en japonés, Qwen4-35B-A3B mezcla caracteres simplificados chinos, fragmentos de hangul coreano y vocabulario chino escrito con grafía japonesa (por ejemplo, 化療 en lugar de 化学療法). Según las mediciones del autor, aproximadamente el 30% de las respuestas médicas en japonés presentaban este tipo de contaminación.

El adaptador no modifica el contenido médico de las respuestas, sino únicamente la selección léxica. Para ello se construyeron pares DPO donde el ejemplo rechazado es la respuesta original del modelo y el elegido es la misma respuesta con las palabras contaminadas sustituidas por su equivalente correcto en japonés, manteniendo idénticos estructura, longitud y contenido. El adaptador tiene unos 76 MB y entrena 19,17 millones de parámetros sobre las proyecciones de atención lineal, atención propia y los expertos compartidos del MoE.

La relevancia del modelo es doble: por un lado, aborda un problema práctico de calidad lingüística en un modelo grande con arquitectura MoE (35B totales, 3B activos según el nombre); por otro, el autor publica una segunda versión fusionada en NVFP4 con enmascaramiento de tokens, lo que permite desplegar un modelo japonés especializado en GPUs Blackwell. No obstante, el alcance es limitado: el entrenamiento se centró en dominios médicos y la corrección fuera de ese ámbito es parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35B totales, 3B activos, según nomenclatura) |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla la configuración exacta) |
| Longitud de contexto | No disponible (máximo de entrenamiento del adaptador: 4.096 tokens) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe versión fusionada en NVFP4 |
| Idiomas soportados | Japonés (ja); el adaptador busca eliminar contaminación de chino y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, ~76 MB); versión NVFP4 fusionada (~44 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE). El LoRA tiene rango 16, alpha 32 y dropout 0,05, y se dirige a las proyecciones de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`), a las proyecciones de autoatención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y a las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos compartidos del MoE. No se tocan los expertos individuales ni la capa de salida (`lm_head`). El entrenamiento se realizó sobre la revisión `849378c8db0d4537b7c6731738147378729d8920` del modelo base en BF16.

El entrenamiento combina una pérdida DPO sigmoide (beta 0,1) con una pérdida SFT sobre los ejemplos elegidos (peso 1,0). Se usaron 1.915 preguntas médicas en japonés (medicina interna, oncología, farmacología, hematología y genómica) y se generaron respuestas con el modo de razonamiento desactivado (temperaturas 0 y 0,7) y activado. La tabla de sustitución de términos contaminados contiene 2.732 palabras, validada mediante dos revisores de IA independientes y revisión médica puntual. El conjunto final consta de 1.584 pares (1.504 de entrenamiento y 80 de validación, de los cuales 262 con razonamiento activado). Se entrenó durante una época con tasa de aprendizaje 5e-5, batch efectivo de 16 y longitud máxima de 4.096 tokens en el supercomputador TSUBAME 4.0. Un prototipo previo de dos épocas con peso SFT de 0,2 eliminaba la contaminación pero provocaba bucles de repetición en 3 de 90 respuestas; la configuración final reduce a una época y refuerza el SFT.

La versión NVFP4 fusionada añade un enmascaramiento de la capa de salida: se ponen a cero las filas correspondientes a 33.187 tokens que contienen caracteres no usados en japonés (ausentes en CP932 o exclusivos del chino simplificado), conservando caracteres médicos japoneses como 瘙, 痒 o 痤. El resultado es un modelo que no puede emitir chino ni coreano en absoluto.

## Capacidades

- Generación de texto en japonés con reducción drástica de contaminación por caracteres chinos simplificados y hangul.
- Respuestas médicas en japonés con sustitución léxica corregida (por ejemplo, 化療 por 化学療法).
- Razonamiento multi-paso mediante modo de pensamiento (thinking mode) del modelo base, con soporte de etiquetas think.
- Generación de código a partir de instrucciones en japonés (evaluado con JHumanEval).
- Capacidades matemáticas y de conocimiento general heredadas del modelo base (GSM8K, MMLU, JMMLU).
- Soporte de tool calling y function calling (evaluado con 32 casos, incluidos 12 propios y 20 en formato BFCL).
- Capacidades multilingües del modelo base, aunque el adaptador está orientado al japonés; la versión nozh elimina por completo la salida en chino y coreano.
- Despliegue compatible con SGLang, incluyendo decodificación especulativa NEXTN y parsers de razonamiento y tool calling para Qwen4.

## Casos de uso

- Asistencia médica en japonés: el adaptador corrige la terminología en respuestas de medicina interna, oncología o farmacología, lo que reduce el riesgo de que un profesional reciba términos híbridos chino-japoneses en informes o resúmenes. Es adecuado porque el entrenamiento DPO se realizó específicamente sobre 1.915 preguntas médicas japonesas.
- Documentación clínica y resúmenes de historiales: con la versión nozh, la salida está restringida a caracteres japoneses, lo que evita que aparezcan términos chinos en textos que luego se revisan o archivan. El contexto de 4.096 tokens de entrenamiento limita la longitud de los documentos procesados de una vez.
- Chatbot de atención al paciente en japonés: el modelo puede mantener conversaciones multi-turno con terminología correcta y sin mezcla de caracteres, siempre con supervisión humana dado que no es un dispositivo médico.
- Generación de código con instrucciones en japonés: hereda la capacidad de JHumanEval del modelo base (84,1% en la versión nozh) y el soporte de tool calling, lo que permite integrarlo en asistentes de desarrollo para equipos japoneses.
- Evaluación y control de calidad lingüística: el adaptador sirve como referencia para detectar y corregir contaminación léxica en pipelines de generación en japonés, especialmente en dominios donde los correctores ortográficos automáticos no detectan palabras chinas escritas con grafía japonesa.
- Investigación sobre sesgos lingüísticos en modelos multilingües: el par de repositorios (adaptador y versión fusionada con enmascaramiento) permite comparar el efecto de DPO frente al enmascaramiento de tokens en la mitigación de mezcla de idiomas.
- Despliegue en infraestructura Blackwell: la versión NVFP4 (~44 GB) está pensada para GPUs NVIDIA Blackwell como B200, RTX PRO 6000 Blackwell o DGX Spark, con SGLang y decodificación especulativa NEXTN.

## Benchmarks y rendimiento

Resultados del examen nacional de medicina japonés (119.ª convocatoria, 297 preguntas, 2025, temperatura 0):

| Modelo | Razonamiento OFF | Razonamiento ON | Sin respuesta por límite de 32K |
|---|---|---|---|
| Modelo base (NVFP4) | 84,6% | 94,8% | 1 |
| DPO (solo adaptador) | 86,4% | 91,6% | 8 |
| DPO + restricción de salida (nozh) | 86,2% | 93,2% | 5 |

Capacidades generales (razonamiento OFF, temperatura 0):

| Modelo | JMMLU | MMLU | GSM8K | JHumanEval | Tool calling (herramienta / coincidencia exacta) |
|---|---|---|---|---|---|
| Modelo base (NVFP4) | 83,0% | 90,0% | 95,2% | 85,4% | 90,6% / 84,4% |
| DPO + restricción de salida (nozh) | 84,3% | 90,6% | 96,0% | 84,1% | 90,6% / 84,4% |

Reducción de contaminación en textos médicos (30 preguntas no usadas en entrenamiento, 90 respuestas con razonamiento OFF y 30 con ON):

| Modelo | Simplificado/hangul OFF | Simplificado/hangul ON | Léxico chino con grafía japonesa OFF | Léxico chino con grafía japonesa ON | Bucles de repetición OFF |
|---|---|---|---|---|---|
| Modelo base (NVFP4) | 29/90 (32%) | 8/30 (27%) | 22/90 | 18/30 | 0 |
| Solo restricción de salida | 0/90 | 0/30 | 23/90 | 11/30 | 0 |
| DPO (solo adaptador) | 0/90 | 0/30 | 6/90 | 3/30 | 1 |
| DPO + restricción de salida (nozh) | 0/90 | 0/30 | 8/90 | 0/30 | 0 |

Textos no médicos (40 preguntas, evaluación ciega por IA):

| Modelo | Caracteres OFF | Caracteres ON | Léxico chino OFF | Léxico chino ON | Cualquiera OFF | Cualquiera ON |
|---|---|---|---|---|---|---|
| Modelo base (NVFP4) | 19/40 | 23/40 | 6/40 | 19/40 | 23/40 (58%) | 32/40 (80%) |
| DPO + restricción de salida (nozh) | 0/40 | 0/40 | 6/40 | 8/40 | 6/40 (15%) | 8/40 (20%) |

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa unos 76 MB y requiere el modelo base Qwen4-35B-A3B en BF16 para fusionarse o cargarse con PEFT; el requisito de VRAM depende del modelo base (no detallado en la información disponible).
- La versión fusionada NVFP4 pesa aproximadamente 44 GB y requiere una GPU NVIDIA Blackwell con soporte NVFP4: DGX Spark / GB10, B200, RTX PRO 6000 Blackwell u equivalentes.
- No se especifica si cabe en GPUs de consumo; la información solo menciona GPUs Blackwell profesionales y de centro de datos.
- Despliegue recomendado con SGLang, usando `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4` y `--speculative-algorithm NEXTN`.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-DPO-LoRA (este) | Adaptador sobre 35B-A3B (3B activos) | No disponible | Corrección de mezcla lingüística en japonés médico | Apache 2.0 | Hugging Face (adaptador y versión NVFP4) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | Modelo generalista multilingüe | No disponible en la información | Hugging Face |
| GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh | 35B-A3B cuantizado NVFP4 | No disponible | Igual que este, con salida restringida a japonés | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros adaptadores o modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: los errores factuales del modelo base persisten (por ejemplo, confundir durvalumab con degarelix). Toda salida médica debe ser revisada por un especialista.
- El modo de razonamiento puede alargarse más que en el modelo base; en el examen nacional, las respuestas que alcanzaron el límite de 32K pasaron de 1 a 5.
- La versión nozh no puede generar chino ni coreano en absoluto, lo que la inutiliza para aplicaciones multilingües.
- En textos no médicos largos, el léxico chino con grafía japonesa persiste en un 15-20% de las respuestas (frente al 58-80% del modelo base), porque el entrenamiento se limitó al dominio médico.
- Los conjuntos de evaluación son pequeños (30 preguntas médicas, 40 no médicas, 297 del examen nacional) y la validación léxica se hizo con IA, no con un panel humano.
- El adaptador se entrenó con una longitud máxima de 4.096 tokens; no se documenta el comportamiento con contextos más largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- Los datos de entrenamiento DPO no se publican por proceder de fuentes internas; no se usaron datos de pacientes.

## Enlaces

- Adaptador LoRA: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-LoRA
- Versión NVFP4 con salida restringida a japonés: https://huggingface.co/GenomeOnc/Qwen4-35B-A3B-ja-DPO-NVFP4-nozh
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
