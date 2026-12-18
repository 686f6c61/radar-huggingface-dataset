# mseo3/qwen3-30b-a3b-thinking-planfmt-t30bdpo2-s188

## Resumen

`mseo3/qwen3-30b-a3b-thinking-planfmt-t30bdpo2-s188` es un ajuste fino (SFT de pesos completos, en su paso 222 de 444) del modelo `Qwen/Qwen3-30B-A3B-Thinking-2507` de Alibaba Qwen, publicado por el usuario `mseo3`. Se trata de una variante experimental orientada a forzar un formato de razonamiento estructurado en dos fases: un bloque de plan delimitado por los tokens especiales `<|plan|>` (id 151669) y `<|/plan|>` (id 151670), seguido del desarrollo del razonamiento dentro de las etiquetas think y, finalmente, una respuesta con resultado en `\boxed{}`.

El modelo conserva la arquitectura MoE de Qwen3-30B-A3B: 30.532.122.624 parámetros totales con aproximadamente 3.000 millones activos por token (la nomenclatura A3B del nombre base), lo que permite inferencia con coste computacional de un modelo denso de ~3B pese a almacenar 30B de pesos. El repositorio ocupa 61,1 GB en safetensors, coherente con pesos en bf16 sin cuantizar.

Su relevancia es acotada: no es un modelo de propósito general ni una versión oficial, sino un experimento de investigación sobre formato de planes y pérdida ponderada por estructura, con 10.657 filas de entrenamiento y 415 de validación derivadas de un conjunto de problemas matemáticos (OT3) reescritos por un profesor y verificados por un juez. Resulta útil para quien quiera reproducir o evaluar el efecto de este tipo de SFT estructurado sobre un MoE de Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_moe`) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | ~3.000 millones (denominacion A3B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; admisible cuantizacion posterior a GGUF/AWQ/FP8 por herramientas estandar) |
| Idiomas soportados | no disponibles en la model card del ajuste (el modelo base Qwen3 es multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 61,1 GB |
| Modelo base | Qwen/Qwen3-30B-A3B-Thinking-2507 (revision 144afc2f) |
| Paso de entrenamiento publicado | 222 de 444 |
| Tokens especiales anadidos | `<|plan|>` (151669), `<|/plan|>` (151670) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-30B-A3B-Thinking-2507: un transformer con mezcla de expertos (MoE), 30.532.122.624 parametros totales y del orden de 3.000 millones activos por token. El ajuste no modifica la topologia, pero si el vocabulario: se anaden dos tokens especiales, `<|plan|>` y `<|/plan|>`, en los identificadores 151669 y 151670, coincidiendo con los usados por el estudiante de formato de plan de 8B (Klear-Reasoner-8B-SFT-ptokc). Las filas correspondientes de embedding y `lm_head` se inicializaron a partir de las piezas de texto `<plan>\n` y `</plan>\n`.

El entrenamiento es un SFT de pesos completos sobre 10.657 filas de entrenamiento y 415 de validacion, divididas por problema. Los datos son soluciones del propio profesor reescritas al formato de plan y verificadas por un juez (Qwen3.8-27B), procedentes de 9 shards del conjunto de prompts matematicos OT3 (board `teacher30b_ot3_20261127`). El turno del asistente sigue el esquema: etiquetas think de apertura, `<|plan|>goal<|/plan|>`, desarrollo del trabajo y cierre de las etiquetas think, seguido de la respuesta con `\boxed{}`. La perdida usa ponderaciones por estructura: 20 para texto de plan, marcadores y etiquetas think; 5 para decisiones de fin de paso y continuacion de parrafo; 1 para el resto de tokens. No hay limite de longitud (la fila mas larga tiene 30.999 tokens).

La optimizacion empleo AdamW con lr 2e-5, 30 pasos de warm-up, decaimiento coseno hasta el 50 % del lr, weight decay 0,01 y clip 1,0. Los lotes fueron de 24 filas, con pesos en bf16 y pesos maestros en float32, sobre 3x H200 con FlashAttention 3. En el paso 222 la perdida de entrenamiento es 0,4987 y la de validacion 0,5010 (plan 1,115; fin de paso 0,765; etiquetas 0,501). En el paso 444 la validacion bajo a 0,4865.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con la respuesta final encapsulada en `\boxed{}`.
- Razonamiento estructurado en dos fases: plan explicito delimitado por `<|plan|>` y `<|/plan|>`, seguido del desarrollo.
- Resolucion de problemas matematicos, dominio principal de los datos de entrenamiento (conjunto OT3).
- Capacidad de seguir un formato de salida estricto gracias a la ponderacion de perdida por estructura (peso 20 en marcadores y etiquetas).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (heredado potencialmente del base, sin verificar).
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al esquema plan + trabajo + respuesta; no documentado para uso agentico general.
- Capacidades multilingues: no disponibles en la model card del ajuste.
- Capacidades especiales: tokens especiales de plan visibles solo con `skip_special_tokens=False`; plantilla de chat propia que termina el prompt con `<|im_start|>assistant\n` y etiquetas think de apertura; tokens de parada `<|im_end|>` (151645) y `<|endoftext|>` (151643).
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de investigacion sobre formato de planes: el modelo sirve para medir el efecto de un SFT con perdida ponderada por estructura frente al base Qwen3-30B-A3B-Thinking-2507, comparando perdidas de validacion (0,5010 en el paso 222 frente a 0,4865 en el 444) y calidad de los planes generados.
- Generacion de soluciones matematicas con traza auditable: en pipelines de evaluacion de razonamiento, el bloque `<|plan|>` permite inspeccionar el plan antes del desarrollo y filtrar respuestas cuyo plan sea incoherente con el resultado en `\boxed{}`.
- Destilacion de formato hacia modelos menores: los tokens `<|plan|>` y `<|/plan|>` comparten identificadores con el estudiante de 8B (Klear-Reasoner-8B-SFT-ptokc), de modo que las salidas del modelo pueden usarse como datos de destilacion directamente compatibles con ese tokenizador.
- Analisis de robustez de tokenizadores: al inicializar embedding y `lm_head` desde las piezas de texto `<plan>\n` y `</plan>\n`, el modelo es un caso de estudio para evaluar como afecta esa inicializacion al comportamiento de los tokens especiales nuevos.
- Servicio de inferencia con vLLM o TGI para experimentos internos: al ser un MoE de ~3B activos, el coste por token es bajo frente a un denso de 30B, lo que permite servir la variante en una unica GPU de 80 GB en bf16 para pruebas de formato.
- Comparacion de checkpoints intermedios: al publicarse el paso 222 de 444, permite estudiar la curva de aprendizaje del formato de plan antes de completar la pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion:

| Metrica | Paso 222 | Paso 444 |
|---|---|---|
| Train loss | 0,4987 | no disponible |
| Validation loss | 0,5010 | 0,4865 |
| Validation loss (plan text) | 1,115 | no disponible |
| Validation loss (step end) | 0,765 | no disponible |
| Validation loss (tags) | 0,501 | no disponible |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16: ~61 GB solo de pesos, mas KV cache y activaciones; requiere al menos una GPU de 80 GB (A100 80 GB, H100 80 GB, H200) para inferencia holgada.
- En cuantizacion de 8 bits: ~31 GB de pesos, viable en una RTX 4090 de 24 GB solo con cuantizacion de 4 bits (~16-17 GB de pesos) y contexto moderado.
- En cuantizacion de 4 bits (GGUF Q4_K_M o similar): ~16-18 GB, cabe en RTX 4090 24 GB, RTX 3090 24 GB o A6000 48 GB con margen para KV cache.
- GPU recomendadas para produccion en bf16: H100/H200 80 GB, A100 80 GB; para experimentacion: RTX 4090 o A6000 con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF) y transformers con la plantilla de chat propia. El modelo base es `qwen3_moe`, por lo que las herramientas con soporte Qwen3 MoE son las adecuadas.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, al activar ~3B parametros por token, el coste por token es inferior al de un denso de 30B, pero no hay mediciones publicadas para este checkpoint.
- Nota de entrenamiento: el ajuste se realizo sobre 3x H200 con FlashAttention 3, bf16 y pesos maestros en float32.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30bdpo2-s188 | 30.532.122.624 | ~3B | no disponible | apache-2.0 | Hugging Face (0 descargas, 1 like) | SFT experimental de formato de plan, paso 222/444 |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (modelo base) | 30.532.122.624 | ~3B | no disponible en esta ficha | apache-2.0 | Hugging Face, oficial | Modelo de referencia; sin tokens de plan |
| Klear-Reasoner-8B-SFT-ptokc (estudiante de formato) | ~8B | denso | no disponible | no disponible | Hugging Face | Comparte ids de tokens de plan (151669/151670) |
| Qwen3-8B-Thinking (familia Qwen3) | ~8B | denso | no disponible | apache-2.0 | Hugging Face, oficial | Alternativa densa de menor tamano; sin formato de plan |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no hay datos de rendimiento comparativo publicados para este checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 222 de 444): no ha completado la pasada de entrenamiento, por lo que su calidad puede ser inferior a la del paso final.
- Ajuste altamente especializado en un unico dominio (problemas matematicos OT3) y en un formato concreto; el rendimiento fuera de ese esquema no esta documentado y es probable que degrade capacidades generales del modelo base.
- Riesgo de alucinacion: no hay evaluaciones publicadas; el modelo base Qwen3-Thinking puede generar razonamientos plausibles pero incorrectos, y el formato de plan no garantiza correccion.
- Los tokens `<|plan|>` y `<|/plan|>` son especiales: si se usa `skip_special_tokens=True` en la generacion, los marcadores desapareceran y el formato de salida quedara corrupto.
- La plantilla de chat debe ser la del propio modelo (termina el prompt con `<|im_start|>assistant\n` y etiquetas think de apertura); usar otra plantilla puede producir salidas fuera de formato.
- Los tokens de parada son `<|im_end|>` (151645) y `<|endoftext|>` (151643); no configurarlos correctamente provoca generaciones truncadas o excesivas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base, hereda los sesgos de Qwen3.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y aviso de licencia; sin embargo, el modelo base y los datos derivados de un profesor (Qwen3.8-27B) pueden tener condiciones adicionales no detalladas en la model card.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se documentan idiomas soportados ni longitud de contexto en la model card del ajuste; deben consultarse en la del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30bdpo2-s188
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Referencia al estudiante de formato de plan (Klear-Reasoner-8B-SFT-ptokc): no disponible como enlace en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
