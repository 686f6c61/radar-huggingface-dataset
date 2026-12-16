# mseo3/qwen3-30b-a3b-thinking-planfmt-full-v3all-s222

## Resumen

qwen3-30b-a3b-thinking-planfmt-full-v3all-s222 es un ajuste fino (SFT) de pesos completos del modelo Qwen3-30B-A3B-Thinking-2507, publicado por el usuario mseo3 en Hugging Face. Se trata de un experimento de investigacion centrado en ensenar al modelo un formato de planificacion estructurado mediante dos tokens nuevos: `<|plan|>` (id 151669) y `<|/plan|>` (id 151670), que delimitan un bloque de plan dentro de la etiqueta think antes de la respuesta final.

El modelo conserva la arquitectura MoE de Qwen3-30B-A3B (30.532.122.624 parametros totales), con licencia Apache 2.0 y pesos en formato safetensors. El checkpoint corresponde al paso 222 de 444 de una pasada de entrenamiento, es decir, aproximadamente la mitad del entrenamiento planificado, con perdida de validacion de 0,5010 en ese punto (0,4865 al final del paso 444).

Su relevancia es acotada: no es un modelo de proposito general, sino una pieza de investigacion sobre formatos de razonamiento estructurado (planificacion explicita antes de resolver problemas matematicos) y sobre como inicializar embeddings de tokens nuevos a partir de fragmentos de texto existentes. Solo tiene 5 descargas y 0 likes en el momento de la consulta, lo que indica un uso experimental y no una adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con mezcla de expertos), derivada de Qwen3-30B-A3B-Thinking-2507 |
| Parametros totales | 30.532.122.624 (segun metadatos del Hub) |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B activa 3B, pero la model card no lo confirma para este checkpoint) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-30B-A3B-Thinking-2507 soporta contexto largo, pero no se especifica aqui) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 61,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-30B-A3B-Thinking-2507: un transformer con mezcla de expertos (MoE) de 30.532.122.624 parametros totales. El ajuste no modifica la arquitectura, pero si anade dos tokens al vocabulario: `<|plan|>` (151669) y `<|/plan|>` (151670), colocados en los mismos ids que usa el estudiante de formato plan de 8B (Klear-Reasoner-8B-SFT-ptokc). Las filas correspondientes de la matriz de embeddings y de `lm_head` se inicializaron a partir de los fragmentos de texto `<plan>\n` y `</plan>\n` (detallado en `plan_token.json`). Los marcadores son tokens anadidos pero no especiales, por lo que permanecen en el texto decodificado con `skip_special_tokens=True`.

El entrenamiento es un SFT de pesos completos sobre 10.657 filas de entrenamiento y 415 de validacion, divididas por problema. Los datos son soluciones del propio profesor reescritas en el formato de plan y verificadas por un juez (Qwen3.8-27B), procedentes de 9 shards del conjunto de prompts matematicos OT3 (board teacher30b_ot3_20261127). El turno del asistente sigue la estructura: etiquetas think envolviendo un bloque `<|plan|>goal<|/plan|>` seguido del trabajo, y despues una respuesta final con `\boxed{}`. Los tokens provienen del codigo del dataset SFT del estudiante, de modo que los ids coinciden con su tokenizer.

La funcion de perdida pondera la estructura con peso 20 (texto del plan, marcadores y etiquetas think), las decisiones de fin de paso y continuacion de parrafo con peso 5, y el resto de tokens con peso 1. No hay limite de longitud (la fila mas larga tiene 30.999 tokens). Se uso AdamW con lr 2e-5, 30 pasos de warm-up, decaimiento coseno hasta el 50% del lr, weight decay 0,01 y clip 1,0; lotes de 24 filas, pesos en bf16 con pesos maestros en float32, 3 GPU H200 y FlashAttention 3. La perdida de entrenamiento en el paso 222 es 0,4987 y la de validacion 0,5010 (texto de plan 1,115; fin de paso 0,765; etiquetas 0,501). En el paso 444 la validacion fue 0,4865.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredados del modelo base Qwen3-30B-A3B-Thinking-2507.
- Resolucion de problemas matematicos con respuesta final en formato `\boxed{}`.
- Planificacion explicita: genera un bloque de plan delimitado por `<|plan|>` y `<|/plan|>` antes de desarrollar el trabajo.
- Seguimiento de una estructura de turno concreta (etiquetas think, plan, trabajo y respuesta), aprendida mediante SFT.
- Plantilla de chat propia del modelo; el prompt termina con `<|im_start|>assistant\n` seguido de la etiqueta think de apertura.
- Tokens de parada: `<|im_end|>` (151645) y `<|endoftext|>` (151643).
- Soporte de tool calling, agentes, vision, audio y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre formatos de razonamiento estructurado: el modelo sirve para estudiar si forzar un plan explicito antes de resolver un problema mejora la trazabilidad del razonamiento y la calidad de la respuesta final. Es adecuado porque el formato esta codificado en tokens dedicados y verificables.
- Generacion de soluciones matematicas auditables: en pipelines de evaluacion de modelos, el bloque de plan permite inspeccionar la estrategia propuesta antes de la respuesta, lo que facilita el analisis de errores y la comparacion entre checkpoints.
- Experimentos de inicializacion de embeddings: el checkpoint documenta como inicializar tokens nuevos a partir de fragmentos de texto (`<plan>\n`, `</plan>\n`), util para replicar la tecnica en otros dominios o idiomas.
- Destilacion de profesor a estudiante: al compartir ids de tokenizer con el estudiante de 8B (Klear-Reasoner-8B-SFT-ptokc), el modelo puede usarse como referencia para generar datos en el formato plan y entrenar modelos mas pequenos.
- Evaluacion de checkpoints intermedios: al estar disponible el paso 222 de 444, permite comparar la evolucion de la perdida de validacion (0,5010 frente a 0,4865 en el paso 444) y decidir si merece la pena continuar el entrenamiento.
- Analisis de ponderacion de perdida: el esquema de pesos (20 para estructura, 5 para decisiones de paso, 1 para el resto) puede reproducirse o modificarse para estudiar su efecto en la adherencia al formato.
- Despliegue experimental en inferencia: con 30,5B parametros totales y pesos bf16 (repo de 61,1 GB), puede servirse en un nodo con GPUs de gran memoria para pruebas controladas de adherencia al formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion: train loss 0,4987 en el paso 222, validacion 0,5010 (texto de plan 1,115; fin de paso 0,765; etiquetas 0,501) y validacion 0,4865 en el paso 444.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 61 GB solo para pesos (30,53B parametros x 2 bytes), mas memoria para el contexto y el estado de la cache KV; en la practica se necesita un nodo con al menos 2 GPU de 80 GB o similar.
- Cuantizacion a 8 bits: alrededor de 30-32 GB de pesos, viable en una GPU de 40-48 GB o en dos de 24 GB.
- Cuantizacion a 4 bits: alrededor de 15-18 GB de pesos, potencialmente viable en una RTX 4090 de 24 GB, aunque no hay cuantizaciones publicadas en el repo.
- GPU recomendadas: el entrenamiento se hizo con 3x H200 y FlashAttention 3; para inferencia son adecuadas H100, H200, A100 de 80 GB o configuraciones multi-GPU.
- Opciones de despliegue: al ser un modelo Qwen3 MoE en safetensors, es compatible con vLLM y TGI; llama.cpp y Ollama requeririan conversiones a GGUF no publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3-30b-a3b-thinking-planfmt-full-v3all-s222 | 30.532.122.624 | no disponible | Apache 2.0 | Hugging Face (5 descargas) | SFT experimental con tokens de plan; checkpoint en el paso 222 de 444 |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30B (clase A3B) | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base oficial; sin tokens de plan |
| Klear-Reasoner-8B-SFT-ptokc | 8B | no disponible | no disponible | Hugging Face | Estudiante de 8B que comparte ids de tokenizer y formato plan |

La comparativa se limita a estas referencias porque no se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 222 de 444), no el modelo final; la validacion empeora respecto al paso 444 (0,5010 frente a 0,4865).
- Modelo experimental con 5 descargas y 0 likes: no hay evidencia de uso en produccion ni evaluaciones independientes.
- No se han publicado benchmarks, por lo que no hay datos objetivos de calidad frente al modelo base.
- El formato de salida esta fuertemente sesgado por el SFT: espera etiquetas think, bloque de plan y respuesta con `\boxed{}`; fuera de ese esquema el comportamiento no esta documentado.
- Los marcadores `<|plan|>` y `<|/plan|>` son tokens anadidos pero no especiales, por lo que aparecen en el texto decodificado con `skip_special_tokens=True` y pueden requerir postprocesado.
- Los datos de entrenamiento son exclusivamente matematicos (conjunto OT3), lo que restringe la generalizacion a otros dominios.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos derivados pueden tener condiciones adicionales no detalladas aqui.
- Requiere hardware de gran memoria (61,1 GB en safetensors) y no se publican cuantizaciones que faciliten el despliegue en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-full-v3all-s222
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Estudiante de referencia (Klear-Reasoner-8B-SFT-ptokc): no disponible (sin URL en la informacion proporcionada)
- Paper, blog, repositorio o demo adicionales: no disponible
