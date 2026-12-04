# bemlerlabs/halo-ft-hf-qwen3-4b

## Resumen

halo-ft-hf-qwen3-4b es un ajuste fino (post-entrenamiento) del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por bemlerlabs para la White Circle Halo Competition, en la pista `ft-hf`. El modelo parte de una base instruct de 4.022.468.096 parametros (aproximadamente 4B) y se ha post-entrenado con la herramienta Halo 1.3.0 mediante una receta de GRPO offline (Mini-GRPO) con una recompensa estricta de precision sobre el formato `\boxed{}` aplicada exclusivamente al split de entrenamiento de GSM8K.

El objetivo concreto es mejorar el razonamiento aritmetico de varios pasos en problemas de tipo GSM8K, forzando al modelo a producir la respuesta final dentro de una caja `\boxed{}` evaluable de forma automatica. El entrenamiento se ejecuto en una unica GPU H100 sobre Modal (imagen `halo:hopper-1.3.0`), con un coste estimado de 6 a 10 horas-H100, semilla 42 y la receta versionada en `code/recipe.yaml`.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y un repositorio de 8,1 GB. Es relevante para quienes quieran reproducir o auditar un pipeline de RL (GRPO) sobre un modelo pequeno de 4B con garantias explicitas de no contaminacion entre train y test de GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4B parametros. Sobre esa base se aplica un post-entrenamiento con Halo 1.3.0 en modo GRPO offline (Mini-GRPO), una variante de optimizacion por politica con recompensa que en este caso se define como la precision estricta del contenido dentro de `\boxed{}` frente a la respuesta de referencia. La receta se lanzo con `whitehalo launch grpo/offline` y semilla 42.

Los datos de entrenamiento combinan el split de entrenamiento de GSM8K con problemas sinteticos deduplicados de Nebius-Token-Factory, publicados en el repositorio `bemlerlabs/halo-ft-hf-qwen3-4b-data`. Se aplica una salvaguarda de contaminacion: se eliminan las filas de entrenamiento que solapan con preguntas del split de test de GSM8K, de modo que el test nunca se usa para entrenar. La evaluacion se realiza sin clave sobre el test de GSM8K con 3 semillas mediante `code/eval_gsm8k.py`, comparando el modelo base y el ajustado. El entrenamiento consumio aproximadamente 6-10 horas-H100 en una unica H100 en Modal.

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos, con salida final forzada en formato `\boxed{}` como consecuencia directa de la recompensa de entrenamiento.
- Resolucion de problemas de matematicas de tipo GSM8K (problemas verbales de primaria/secundaria con operaciones encadenadas).
- Razonamiento instructivo heredado del checkpoint base Qwen3-4B-Instruct-2507 (no se detallan capacidades adicionales en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible en la informacion proporcionada (el entrenamiento se centra en GSM8K).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de GRPO sobre modelos pequenos: el repositorio incluye receta (`code/recipe.yaml`), comando de evaluacion (`code/eval_gsm8k.py`) y datos publicos, lo que permite replicar el pipeline completo en una sola H100 y auditar el efecto del ajuste frente al base.
- Investigacion en recompensas verificables: util para estudiar como una recompensa estricta de formato (`\boxed{}`) afecta la precision en GSM8K sin recurrir a RLHF con preferencias humanas.
- Generacion de soluciones matematicas paso a paso con respuesta final parseable: el modelo produce la respuesta en `\boxed{}`, lo que facilita su integracion en pipelines automaticos de correccion y extraccion de resultados.
- Baselines para competiciones de post-entrenamiento: sirve como referencia de la pista `ft-hf` en la White Circle Halo Competition, con metrica de evaluacion y semillas documentadas.
- Prototipado de tutores de matematicas: al estar ajustado sobre problemas verbales de GSM8K, puede emplearse en entornos educativos para generar explicaciones de problemas aritmeticos de nivel escolar, siempre con supervision humana.
- Estudio de contaminacion train/test: el guard explicito de solapamiento con GSM8K test lo convierte en un caso de referencia para disenar protocolos de evaluacion limpios en experimentos de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe el protocolo de evaluacion (test de GSM8K sin clave, 3 semillas, comparacion base vs. ajustado mediante `result.baseline` y `result.value`), pero no incluye los valores obtenidos.

| Benchmark | Base | Ajustado | Notas |
|---|---|---|---|
| GSM8K test | no disponible | no disponible | Evaluacion sin clave, 3 semillas, `code/eval_gsm8k.py` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~4B en safetensors (fp16/bf16) se requiere del orden de 8-10 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no verificada en la informacion proporcionada).
- GPU recomendadas: el entrenamiento se realizo en 1x H100 (Modal, imagen `halo:hopper-1.3.0`); para inferencia no se especifican GPUs concretas.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; por tamano (~4B) es plausible en GPUs de 16-24 GB en precision reducida, pero no hay dato oficial.
- Opciones de despliegue: no disponibles en la informacion proporcionada (no se listan vLLM, llama.cpp, Ollama ni TGI; el repo solo distribuye safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ft-hf-qwen3-4b | 4.022.468.096 | no disponible | GRPO offline sobre GSM8K train + sinteticos | apache-2.0 | Hugging Face (0 descargas, 1 like en el momento de la consulta) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Instruct base | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de ~4B ajustadas en matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en GSM8K y en el formato `\boxed{}`; fuera de ese dominio el comportamiento puede degradarse respecto al checkpoint base.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que no puede verificarse la mejora real frente al base.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni evaluaciones de robustez.
- No se especifican idiomas soportados; el entrenamiento se realizo sobre GSM8K en ingles, lo que puede limitar el rendimiento en castellano u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del checkpoint base Qwen3-4B-Instruct-2507, cuyos terminos deben revisarse por separado.
- El modelo tiene un uso muy limitado en el Hub (0 descargas, 1 like en el momento de la consulta) y fue creado en diciembre de 2026; no hay evidencia de uso en produccion.
- La salvaguarda de contaminacion documentada cubre el solapamiento con GSM8K test, pero no se detallan otros posibles sesgos de los datos sinteticos de Nebius-Token-Factory.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bemlerlabs/halo-ft-hf-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/bemlerlabs/halo-ft-hf-qwen3-4b-data (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507 (referenciado en la model card)
- Receta de entrenamiento: `code/recipe.yaml` (incluida en el repositorio del modelo)
- Script de evaluacion: `code/eval_gsm8k.py` (incluido en el repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
