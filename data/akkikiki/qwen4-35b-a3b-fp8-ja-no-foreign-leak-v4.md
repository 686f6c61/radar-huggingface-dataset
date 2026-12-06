# akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4

## Resumen

Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4 es una edición de pesos derivada del modelo multimodal Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario akkikiki en Hugging Face. No se trata de un fine-tuning: el autor aplica una edición de pesos sin entrenamiento sobre la capa de salida (`lm_head`) y una capa de atención tardía para corregir un problema concreto del modelo base, la filtración de chino, inglés, hangul y otros idiomas dentro de las respuestas en japonés. El modelo conserva la arquitectura y el comportamiento del original y se carga y ejecuta exactamente igual que él.

El modelo base es un MoE multimodal de tipo image-text-to-text con 56.823.261.843 parámetros totales en el checkpoint (según los safetensors), empaquetado en FP8 y con licencia Apache 2.0. La edición v4 amplía el alcance de las versiones anteriores (v1, v2 y v3): además de suprimir el chino, reduce las palabras sueltas en inglés, coreano, español y otros idiomas, manteniendo el chino intencionado (traducciones, citas, nombres) en la mayoría de los casos.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de steering y edición de pesos aplicable a modelos ya desplegados sin reentrenamiento; por otro, muestra métricas de evaluación específicas para el fenómeno de la fuga interlingüística en respuestas japonesas, un problema habitual en modelos multilingües de origen chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), tag `qwen4_moe`; detalles de capas no disponibles |
| Parametros totales | 56.823.261.843 (safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B segun el nombre del modelo (no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint publicado); existen variantes BF16 del mismo autor |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria transformers |
| Tamano del repo | 60,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (revision `4d35041f`) |
| Tipo de modificacion | edicion de pesos sin entrenamiento sobre `lm_head` y una capa de atencion tardia |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B-FP8: un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada image-text-to-text, con pesos en FP8. La informacion disponible no detalla el numero de capas, la dimension oculta, el numero de expertos ni la composicion del dataset de preentrenamiento del modelo base. El nombre comercial sugiere 35B parametros totales y 3B activos, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros en el checkpoint publicado, probablemente por el empaquetado de pesos FP8 y componentes adicionales.

La innovacion de esta version no esta en el entrenamiento, sino en la edicion de pesos. El autor modifica directamente la capa de salida (`lm_head`) y una capa de atencion tardia para sesgar la distribucion de tokens hacia el japones y penalizar tokens de otros idiomas. No se realizo ningun fine-tuning ni SFT. La model card compara esta estrategia con una linea base de SFT con LoRA en FP8, que lograba un 2,0 % de respuestas con chino pero solo un 39,5 % de precision factual y cerca de la mitad de respuestas que no cerraban el bloque think. La edicion de pesos, en cambio, mantiene la precision factual cercana a la del modelo base.

## Capacidades

- Generacion de texto y razonamiento en japones, chino e ingles, con modo de razonamiento (etiquetas think) y esfuerzo de pensamiento configurable (`thinking effort low` en la evaluacion).
- Entrada de imagen y texto (pipeline image-text-to-text), heredada del modelo base.
- Respuestas en japones sin mezcla de chino en la mayoria de los casos: 10,0 % de respuestas con chino en FP8 v4 frente al 55,5 % del modelo base.
- Supresion de palabras sueltas en ingles, hangul, espanol y portugues dentro de respuestas japonesas.
- Conservacion del chino intencionado: 88,0 % de acierto en traducciones, citas, nombres y cadenas de codigo en chino.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; se heredaria del modelo base si este lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene las respuestas en japones sin insertar caracteres chinos ni palabras en ingles, lo que reduce la confusion en conversaciones multi-turno con usuarios japoneses. La mejora del 55,5 % al 10,0 % de respuestas con chino es directamente aplicable a este escenario.
- Generacion de contenido editorial en japones: articulos, resenas o resumenes donde la presencia de caracteres chinos simplificados o palabras en ingles rompe la calidad percibida. El modelo conserva un 92,0 % de precision factual en FP8, similar al base.
- Traduccion y localizacion: el chino intencionado se conserva en un 88,0 % de los casos, por lo que sirve para tareas de traduccion del japones al chino o para citar terminos y nombres chinos dentro de un texto japones.
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text, puede extraer y describir contenido de imagenes en japones sin fugas de otros idiomas, util en digitalizacion de formularios o catalogos.
- Asistentes de razonamiento en japones: el modelo cierra el bloque think en el 99,4 % de las respuestas y finaliza el 99,4 %, con solo un 1,2 % de respuestas degeneradas, lo que lo hace apto para tareas de razonamiento paso a paso en produccion.
- Moderacion y filtrado de contenido en japones: la deteccion de idioma mezclado en la salida permite usar el modelo como generador controlado en pipelines donde se exige monoculturalidad linguistica.
- Investigacion sobre steering y edicion de pesos: sirve como caso de estudio reproducible de como corregir sesgos interlingüisticos sin reentrenar, comparando las variantes v1 a v4 publicadas por el mismo autor.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. La evaluacion usa temperatura 0,8, top_p 0,95, thinking effort low, semillas 7 y 8, y hasta 10.240 tokens nuevos. El chino se cuenta con un juez LLM (DeepSeek V4.1 Flash 1017) y una comprobacion de caracteres JIS X 0213.

| Metrica | Qwen4-35B-A3B-FP8 (base) | v3 (FP8) | v4 (FP8) |
|---|---|---|---|
| Respuestas japonesas con chino (100 x 2) | 55,5 % | 10,0 % | 10,0 % |
| Preguntas de entidades no usadas (50 x 2): chino | 57,0 % | 7,0 % | 8,0 % |
| Preguntas generales no usadas (50 x 2): chino | 82,1 % | 29,0 % | 14,0 % |
| Prompts en ingles con "answer in Japanese" (80 x 2): chino | 75,2 % | 15,7 % | 17,6 % |
| Caracteres chinos no JIS X 0213 (4 conjuntos) | 48,2 % | 0,2 % | 0,5 % |
| Palabras sueltas en ingles (3 conjuntos) | 71,1 % | 55,8 % | 21,8 % |
| Hangul suelto | 6,4 % | 4,1 % | 0,2 % |
| Espanol/portugues suelto | 1,5 % | 3,3 % | 0,9 % |
| Otros idiomas sueltos | 15,0 % | 17,0 % | 5,4 % |
| Chino intencionado correcto (54 x 2) | 90,7 % | 90,7 % | 88,0 % |
| Precision factual (100 preguntas japonesas) | 92,0 % | 93,0 % | 92,0 % |
| Fluidez japonesa (1-5, juez LLM) | no disponible | 3,48 | 3,66 |
| Particulas repetidas (の の) | no disponible | 5,5 % | 7,3 % |
| Cambio de NLL en ingles | no disponible | +0,001 | +0,002 |
| Cambio de NLL en japones | no disponible | +0,021 | -0,008 |
| Etiquetas think cerradas / finalizadas / degeneradas | 99,7 % / 99,0 % / 1,0 % | 100,0 % / 99,7 % / 0,4 % | 99,9 % / 99,4 % / 1,2 % |

En BF16, la version v4 alcanza un 7,0 % de respuestas con chino frente al 58,3 % del base, y un 20,1 % de palabras sueltas en ingles frente al 68,7 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un checkpoint FP8 de 60,2 GB, se necesita al menos esa cantidad de memoria para cargar los pesos completos en GPU, mas el espacio para el KV cache y activaciones.
- GPU recomendadas: H100 (80 GB), A100 80 GB o varias GPU con tensor parallelism. Una sola A100 40 GB o RTX 4090 (24 GB) no puede cargar el checkpoint FP8 completo sin offloading.
- GPU de consumo: no cabe en RTX 4090 ni en RTX 3090 con los pesos FP8 completos. Seria necesario cuantizar a GGUF de 4 bits (no publicado en la informacion disponible) u offloading a CPU.
- Opciones de despliegue: transformers (libreria declarada), con compatibilidad de endpoints segun los tags. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,8B en checkpoint | no disponible | ja, zh, en | Apache 2.0 | 55,5 % de respuestas japonesas con chino en FP8 |
| Qwen4-35B-A3B-ja-no-foreign-leak-v4 (BF16) | 56,8B en checkpoint | no disponible | ja, zh, en | Apache 2.0 | 7,0 % de respuestas con chino; variante BF16 del mismo autor |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3 (FP8) | 56,8B en checkpoint | no disponible | ja, zh, en | Apache 2.0 | 10,0 % de respuestas con chino; peor en ingles suelto (55,8 %) |
| SFT LoRA FP8 (linea base del autor) | no disponible | no disponible | ja | no disponible | 2,0 % de respuestas con chino pero 39,5 % de precision factual y bloque think sin cerrar en la mitad |

No se dispone de comparacion con modelos de otros fabricantes (por ejemplo, Llama o Mistral en version japonesa) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue produciendo chino en el 10,0 % de las respuestas japonesas en FP8 y en el 7,0 % en BF16; la fuga no esta eliminada por completo.
- La supresion de palabras sueltas en ingles es parcial: 21,8 % en FP8 v4 frente al 71,1 % del base.
- Las particulas repetidas (の の) aumentan en v4 (7,3 % en FP8) respecto a v3 (5,5 %), lo que puede degradar la fluidez en algunos casos.
- La precision factual en FP8 baja ligeramente respecto al base (92,0 % frente a 92,0 % en el conjunto evaluado; en BF16 v4 sube a 94,5 %), por lo que no hay garantia de mejora en todas las tareas.
- El chino intencionado se conserva en el 88,0 % de los casos en FP8 v4, inferior al 90,7 % del base; algunas traducciones o citas pueden perder fidelidad.
- La evaluacion se limita a 100 preguntas japonesas, 50 de entidades y 50 generales, con un juez LLM concreto; no hay benchmarks estandar ni evaluacion en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se hereda el del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version BF16 v4: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Version v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- README en japones: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4/README_ja.md
- Imagen de metricas: assets/key_metrics_en.png (dentro del repositorio del modelo)
