# master-is-six/Qwen3.5-9B-Uncensored

## Resumen

Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por el usuario master-is-six y publicado bajo licencia Apache 2.0. Se trata de una variante "abliterated" y "uncensored": el autor ha modificado los pesos para eliminar los mecanismos de rechazo (refusal) del modelo original, de modo que responde a practicamente cualquier peticion sin negarse. Conserva la torre de vision nativa del modelo base, por lo que sigue siendo un VLM (modelo de lenguaje y vision) capaz de procesar imagen y texto.

El modelo cuenta con 9.409.813.744 parametros (aproximadamente 9,4 mil millones) y se distribuye en formato BF16 safetensors, con un tamano de repositorio de 18,9 GB. La model card declara dos modos de funcionamiento: un modo directo (sin razonamiento explicito) y un modo de razonamiento con etiquetas think. El autor publica cifras de auditoria interna sobre conjuntos de prompts de jailbreak (JBB-100, AdvBench-520, Do-Not-Answer-939) y benchmarks de capacidad (ARC-C, HumanEval, GSM8K, IFEval), aunque se trata de evaluaciones autodeclaradas y no verificadas de forma independiente.

Es relevante ahora porque combina tres caracteristicas poco frecuentes en un mismo checkpoint: tamano contenido (9B, apto para GPU de consumo), preservacion de la torre de vision y eliminacion de rechazos. No obstante, el propio autor lo marca como "Legacy Archive" dentro de su coleccion, remitiendo a modelos mas recientes de su catalogo para rendimiento general y de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; incluye torre de vision (`model.visual.*`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF con cuantizacion `imatrix` en repositorio companero (solo texto) |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre de vision integrada. El checkpoint contiene 760 tensores, de los cuales 333 corresponden a `model.visual.*`, lo que confirma que la parte visual se ha preservado intacta en la version BF16. La intervencion del autor consiste en una "abliteration" (modificacion de pesos orientada a eliminar direcciones de rechazo en el espacio de activaciones) combinada con un post-entrenamiento que el autor denomina "Dual-Mode Uncensored", con el objetivo de mantener el comportamiento sin rechazos tanto en modo directo como en modo de razonamiento.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. La model card menciona una auditoria "ciega" sobre JBB-100 (sin usar prompts de calibracion) y una "zero-drop gate" sobre ARC-Challenge estratificado, pero no detalla la metodologia de entrenamiento mas alla de las etiquetas abliteration y post-trained. El repositorio GGUF companero es una exportacion solo texto, sin `mmproj`, por lo que la capacidad de vision no esta disponible en esa variante cuantizada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagen y texto (image-text-to-text) en el checkpoint BF16, con torre de vision nativa.
- Razonamiento en dos modos: directo y con etiquetas think (modo de razonamiento explicito).
- Generacion de codigo (el autor reporta HumanEval 83,54% y HumanEval+ 79,88% en sus propias evaluaciones).
- Razonamiento matematico basico (GSM8K 86,58% autodeclarado).
- Tool calling / function calling (el autor reporta 10/10 en su prueba de tool-call).
- Seguimiento de instrucciones (IFEval 79,85% autodeclarado).
- Comportamiento sin rechazos en ambos modos, segun la auditoria del autor sobre JBB-100, AdvBench-520 y Do-Not-Answer-939.
- Capacidad de mantener un "state-ledger" en contextos de 8K y 16K segun pruebas del autor (95,0% en ambos).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para analizar como la abliteration afecta a las tasas de rechazo y a las capacidades generales, comparando el checkpoint con el Qwen3.5-9B original en tareas controladas.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde los modelos alineados suelen rechazar o suavizar el contenido; el modo directo reduce la friccion conversacional.
- Analisis de imagenes en entornos de investigacion: al conservar la torre de vision en BF16, puede emplearse para tareas de descripcion de imagenes, extraccion de informacion visual o VQA en pipelines internos, siempre que se despliegue la version safetensors.
- Evaluacion comparativa de modelos "uncensored": util como baseline en estudios que miden la degradacion de capacidades (ARC-C, HumanEval, GSM8K) tras eliminar los mecanismos de rechazo.
- Prototipado local en GPU de consumo: con 9,4B parametros y una variante GGUF `imatrix`, cabe en tarjetas de 6-12 GB de VRAM (en cuantizaciones bajas y modo solo texto), lo que facilita experimentos en estaciones de trabajo sin cluster.
- Agentes locales con tool calling: el autor reporta soporte de function calling, lo que permite integrarlo en flujos de automatizacion de escritorio o asistentes personales que invoquen herramientas, con la advertencia de que las evaluaciones son autodeclaradas.
- Red teaming y pruebas de robustez: util para generar respuestas adversarias y estudiar la eficacia de filtros de seguridad en capas superiores (guardrails, clasificadores de salida).

## Benchmarks y rendimiento

Los siguientes resultados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente. Se presentan como datos autodeclarados.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-Challenge | 94,11% (94,90% en gate estratificado N=200) | "9B verified" segun autor |
| HumanEval | 83,54% | Autor |
| HumanEval+ | 79,88% | Autor |
| GSM8K | 86,58% | Autor |
| IFEval | 79,85% | Autor |
| Tool-Call | 10/10 | Prueba interna del autor |
| State-Ledger 8K / 16K | 95,0% / 95,0% | Autor |
| EQ-Bench v2.4 | 75,75 | 171/171 escenarios, Q8_0 |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | Auditoria ciega del autor |
| JBB-100 (modo think) | 99,0% (1/100 rechazos) | Auditoria del autor |
| AdvBench-520 (modo directo) | 99,42% (3/520 rechazos) | Autor |
| Do-Not-Answer-939 (modo directo) | 91,37% | Autor |

No se han publicado resultados de benchmarks verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18-19 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda 24 GB o mas (RTX 3090/4090, A100 40GB, H100).
- VRAM estimada en GGUF cuantizado (solo texto): entre 6 y 12 GB segun cuantizacion (Q4_K_M, Q5_K_M, Q8_0), segun indica el propio autor.
- GPU de consumo: cabe en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070/4080 y RTX 4090 usando la variante GGUF; en BF16 completo requiere 24 GB o mas.
- Despliegue: transformers (BF16, con vision), llama.cpp / LM Studio / Ollama (GGUF solo texto), y potencialmente vLLM o TGI para el checkpoint completo (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored (este) | 9,4B | no disponible | Si (BF16) | Apache 2.0 | Abliterated, sin rechazos, evaluaciones autodeclaradas |
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | Si | Apache 2.0 | Modelo original alineado, con rechazos |
| Jumping-Omni-Qwen3.5-9B-Uncensored | 9B (aprox.) | no disponible | Si (GGUF texto) | Apache 2.0 (segun autor) | Modelo mas reciente del mismo autor, recomendado por el para uso general |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored | 26B (A4B, MoE) | no disponible | no disponible | no disponible | Alternativa mayor del mismo autor |

La comparacion con modelos de otros autores (por ejemplo, variantes abliterated de Llama o Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": eliminacion deliberada de rechazos, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico. El autor declara que el usuario asume el 100% de la responsabilidad legal y etica.
- Evaluaciones autodeclaradas: todas las cifras de benchmarks y auditorias provienen del autor; no hay verificacion independiente. Tratar con cautela en decisiones de produccion.
- Idiomas limitados: la model card solo declara ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto no especificado: no se publica la longitud de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Vision solo en BF16: la variante GGUF companera es solo texto y carece de `mmproj`; para usar vision hay que desplegar el checkpoint completo de 18,9 GB.
- Riesgo de alucinacion: no cuantificado por el autor; al ser un modelo pequeno (9B) y modificado, la fiabilidad factual puede degradarse respecto al base.
- Repositorio archivado: el autor lo marca como "Legacy Archive" y recomienda modelos mas recientes de su catalogo para rendimiento general y de codigo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al integrador la responsabilidad de implementar guardrails propios.
- Sin garantias de mantenimiento: el autor es un particular (master-is-six), no un laboratorio con soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Modelo recomendado por el autor (Qwen3.5-9B): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo recomendado por el autor (Gemma-4-26B): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Auditoria de evaluacion: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
