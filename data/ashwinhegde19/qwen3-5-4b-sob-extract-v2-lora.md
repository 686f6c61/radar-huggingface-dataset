# ashwinhegde19/qwen3.5-4b-sob-extract-v2-lora

## Resumen

Qwen3.5-4B SOB Extract v2 es un adaptador LoRA experimental desarrollado por ashwinhegde19 sobre el modelo base Qwen/Qwen3.5-4B. Su funcion es convertir texto libre, una pregunta y un JSON Schema en una respuesta JSON que respete dicho esquema, una tarea de extraccion de informacion estructurada con salida validable. El adaptador se entrena sobre el Structured Output Benchmark (SOB) de InterfazeAI, un conjunto orientado a evaluar la fidelidad y la estructura de las respuestas JSON frente a fuentes textuales largas.

Se trata de la segunda version del adaptador v1 del mismo autor. Los cambios respecto a v1 son dos: limpieza del conjunto de entrenamiento (18.332 ejemplos frente a 19.610, eliminando duplicados y registros que compartian pregunta con validacion o test) y dos epocas de entrenamiento en lugar de una, con seleccion del mejor checkpoint (paso 1.800 de 2.292). El propio autor advierte que el modelo es experimental y no supera a v1: en el test oficial de SOB obtiene una precision de valor de 85,13 frente a 85,45 de v1, una diferencia dentro del ruido estadistico.

El modelo es relevante como caso de estudio de ajuste fino con LoRA para salida estructurada y como ejemplo de evaluacion rigurosa con intervalos de confianza bootstrap pareados. No obstante, su utilidad practica es limitada: el autor recomienda explicitamente usar v1. El adaptador ocupa 0,5 GB, se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia con el modelo base en bf16, con thinking desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; adaptadores en todas las capas lineales, incluidas las proyecciones Gated DeltaNet; vision, lm_head y MTP excluidos |
| Parametros totales | no disponible (adaptador LoRA con r=64, alpha=128; repo de 0,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 34.000 tokens de longitud maxima de secuencia en entrenamiento; no se entreno ni midio con entradas superiores a ~32K tokens |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); requiere el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer de 4.000 millones de parametros que incorpora proyecciones Gated DeltaNet (una variante de atencion lineal o hibrida) ademas de las capas lineales habituales. El LoRA usa rango 64, alpha 128 y dropout 0, y se inserta en todas las capas lineales incluidas las proyecciones Gated DeltaNet, dejando fuera vision, lm_head y MTP. El entrenamiento se realizo en bf16 con semilla 0, learning rate 1e-4 con scheduler coseno y 3% de warm-up, batch de 1 × 16 y longitud maxima de 34.000 tokens. La perdida se calcula unicamente sobre la respuesta JSON. Se empleo una H200 durante aproximadamente 4,8 horas.

Los datos de entrenamiento proceden del Structured Output Benchmark (SOB), con 18.332 ejemplos tras la limpieza respecto a v1: se eliminaron registros duplicados dentro y entre splits, todo registro de entrenamiento que compartiera pregunta con el conjunto de test o el de validacion, y 5 etiquetas erroneas corregidas manualmente. Se entrenaron 2 epocas (frente a 1 en v1) con checkpoints cada 200 pasos, seleccionando el paso 1.800 de 2.292. No se menciona RLHF ni DPO; el ajuste es supervisado sobre la respuesta JSON. La innovacion metodologica destacable es la evaluacion con intervalos bootstrap pareados al 95% para comparar v1 y v2, y la advertencia del autor de que el checkpoint se selecciono sobre el mismo conjunto de validacion con el que se reporta.

## Capacidades

- Extraccion de informacion estructurada: dado un texto largo, una pregunta y un JSON Schema, genera JSON que sigue el esquema.
- Generacion de JSON valido: 99,79% de JSON pass en el test oficial de SOB y 100% de JSON valido en validacion.
- Fidelidad a la fuente: metrica de faithfulness de 89,82 en el test oficial, orientada a que los valores extraidos provengan del texto de entrada.
- Seleccion de spans: capacidad de localizar y copiar fragmentos cortos del texto fuente (span selection 88,98 en validacion).
- Cobertura de estructura: 99,07 de structure coverage y 99,19 de path recall en el test, es decir, rellena correctamente las rutas del esquema.
- Seguridad de tipos: 99,79 de type safety en el test.
- Preguntas de comparacion: mejora significativa en validacion (77,38 a 81,99) aunque no se traslada al test (78,49 a 77,98).
- No soporta vision ni audio (excluidos del entrenamiento). No se documenta tool calling ni uso como agente.
- Modo thinking: debe desactivarse (enable_thinking=False) para replicar el entrenamiento; no se evalua con thinking activo.

## Casos de uso

- Extraccion de campos desde documentos largos: el adaptador recibe un texto de hasta ~32K tokens, una pregunta y un JSON Schema, y devuelve un objeto JSON validable. Es adecuado para pipelines donde la salida deba consumirse por una API sin postprocesado.
- Enriquecimiento de articulos enciclopedicos: el dominio de entrenamiento es texto tipo Wikipedia (HotpotQA), por lo que encaja en la extraccion de entidades, relaciones y atributos desde articulos.
- Validacion de esquemas en ingesta de datos: con 99,79 de JSON pass y 99,79 de type safety, puede usarse como primer paso de normalizacion antes de validar con un JSON Schema formal.
- Preguntas de comparacion sobre fuentes: aunque la mejora no se traslada al test, el adaptador maneja preguntas que requieren comparar valores del texto; util en analisis comparativo de fichas o tablas.
- Prototipado de sistemas de extraccion con LoRA: al ser un adaptador de 0,5 GB sobre un base de 4B, permite experimentar con ajuste fino y servir con vLLM con `--enable-lora` sin duplicar el modelo base.
- Evaluacion de metodologia de benchmarking: sirve como referencia para estudiar como se seleccionan checkpoints sobre validacion y como se reportan intervalos de confianza en tareas de salida estructurada.
- Extraccion de spans literales: la metrica de span selection (88,98) lo hace util para tareas donde el valor debe copiarse textualmente del documento, como citas o referencias.

## Benchmarks y rendimiento

Test oficial de SOB (5.000 registros de texto, runner de Interfaze con vLLM, temperatura 0, thinking off, max 2.048 tokens; metricas ponderadas por dificultad):

| Metrica | v1 | v2 (este adaptador) | v2 − v1 |
|---|---|---|---|
| Value accuracy | 85,45 | 85,13 | −0,32 [−0,80, +0,15] |
| Faithfulness | 90,11 | 89,82 | −0,29 |
| JSON pass | 99,81 | 99,79 | −0,02 |
| Path recall | 99,13 | 99,19 | +0,06 |
| Structure coverage | 99,10 | 99,07 | −0,03 |
| Type safety | 99,81 | 99,79 | −0,02 |
| Perfect response | 56,08 | 55,65 | −0,44 [−1,43, +0,53] |
| Overall (media de 7) | 89,93 | 89,78 | −0,15 [−0,40, +0,10] |
| Overall ajustado por cobertura | 84,45 | 84,31 | |

Validacion (465 registros limpios de SOB):

| Metrica | v1 | v2 |
|---|---|---|
| Value accuracy (427 registros sin solapamiento) | 85,96 | 86,53 (+0,57 [−0,88, +2,14]) |
| Value accuracy (465) | 86,14 | 86,66 (+0,52 [−0,87, +2,03]) |
| Preguntas de comparacion | 77,38 | 81,99 (+4,61 [+0,41, +9,57]) |
| Registros con listas | 76,64 | 79,19 (+2,55 [−0,59, +6,10]) |
| Span selection | 89,79 | 88,98 (−0,81 [−1,98, +0,55]) |
| JSON valido | 99,78 | 100,0 |

Latencia medida en una RTX PRO 6000 con vLLM 0.34, una peticion a la vez sobre 100 prompts de test: mediana 0,38 s, p90 0,70 s, ~55 tokens de salida por respuesta.

## Requisitos de hardware

- VRAM para inferencia: el adaptador anade 0,5 GB; el modelo base Qwen3.5-4B en bf16 requiere aproximadamente 8 GB de pesos, mas overhead de activaciones y cache KV. Con cuantizacion del base a 8 bits o 4 bits (no documentada para este adaptador) cabria en GPUs de 8-12 GB.
- GPU de entrenamiento: se uso 1× H200 durante ~4,8 h.
- GPU de evaluacion: RTX PRO 6000 y, segun el autor, v1 y v2 se ejecutaron seguidamente en una sola RTX PRO 6000.
- GPU consumer: el base de 4B en bf16 cabe en RTX 4090 (24 GB) y probablemente en RTX 3090; en cuantizacion 4 bits cabria en GPUs de 8 GB, aunque el adaptador no documenta cuantizacion.
- Despliegue: vLLM 0.34 o superior, ya sea fusionando el adaptador con `merge_and_unload()` o sirviendo el base con `--enable-lora --max-lora-rank 64 --lora-modules v2=ashwinhegde19/qwen3.5-4b-sob-extract-v2-lora`, pasando `chat_template_kwargs={"enable_thinking": false}` en cada peticion. Tambien es posible usar transformers + peft.
- Latencia: mediana 0,38 s y p90 0,70 s por peticion en RTX PRO 6000 con vLLM. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B SOB Extract v2 (este) | 4B base + LoRA r=64 | 34.000 tokens en entrenamiento | Extraccion JSON con esquema | apache-2.0 | HF (14 descargas) |
| Qwen3.5-4B SOB Extract v1 | 4B base + LoRA | no disponible | Extraccion JSON con esquema | apache-2.0 | HF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | no disponible | HF |

No se dispone de datos de benchmarks de otros adaptadores comparables de extraccion estructurada en la informacion proporcionada. La comparacion directa disponible es con v1, que supera ligeramente a v2 en el test oficial (overall 89,93 frente a 89,78) y es la version recomendada por el autor.

## Limitaciones y advertencias

- Estado experimental y no superior a v1: el autor recomienda usar v1. La diferencia en el test oficial (−0,15 en overall) esta dentro del ruido.
- Las ganancias en validacion no se mantuvieron en el test, incluida la mejora significativa en preguntas de comparacion (77,38 a 81,99 en validacion frente a 78,49 a 77,98 en test).
- El checkpoint se selecciono sobre el mismo conjunto de validacion con el que se reporta, por lo que su puntuacion es ligeramente optimista.
- El entrenamiento adicional memorizo en buena medida: la perdida de entrenamiento cayo unas tres veces en la segunda epoca mientras la precision de validacion subio cerca de 1 punto.
- Dominio estrecho: texto tipo Wikipedia (HotpotQA). No se entreno ni midio con entradas superiores a ~32K tokens.
- Solo ingles. La model card esta truncada en el apartado de limitaciones (imagen y...), por lo que no se detallan las limitaciones multimodales.
- Riesgo de alucinacion: aunque la faithfulness es alta (89,82), un 10% de respuestas no son fieles a la fuente; en produccion conviene validar los valores extraidos contra el texto original.
- Requiere desactivar el modo thinking (`enable_thinking=False`) para replicar el entrenamiento; no se evalua con thinking activo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3.5-4b-sob-extract-v2-lora
- Version v1: https://huggingface.co/ashwinhegde19/qwen3.5-4b-sob-extract-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de analisis: https://github.com/Ashwinhegde19/qwen3.5-4b-sob-extract (carpeta `analysis/sft_v2/`, archivo `TEST_RESULTS.md`)
- Structured Output Benchmark (SOB): https://github.com/InterfazeAI/sob
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Dashboard de entrenamiento (Trackio): https://ashwinhegde19-sob-extract-v2-trackio.static.hf.space
