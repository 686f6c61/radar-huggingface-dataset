# beileng/rewrite3-4b-exp-q8

## Resumen

rewrite3-exp-4B es un modelo de lenguaje de 4.326 millones de parametros (4,33 B) desarrollado por el usuario beileng, especializado en reescritura de texto generado por IA para que suene a escritura humana. Su dominio concreto es la narrativa web (novela en linea): recibe un texto marcado con puntuaciones de "grado de artificialidad" por frase y devuelve una version reescrita que conserva el significado original pero elimina los patrones estilisticos tipicos de la generacion automatica.

La innovacion principal es que el modelo incorpora un razonamiento en cadena (CoT) entrenado, no inyectado por prompt: primero analiza que frases resultan artificiales, por que y como piensa modificarlas, y despues produce el texto reescrito, separando ambas fases con etiquetas think. Esta construido sobre el base Qwen3.5-4B mediante LoRA SFT fusionado, y anade una cabeza MTP (multi-token prediction) integrada en los pesos para decodificacion especulativa.

Se distribuye en formato GGUF Q8_0 (4,6 GB) con arquitectura compatible con llama.cpp y endpoints compatibles con la API de OpenAI. Es una version experimental (exp) de la tercera generacion de la familia rewrite, congelada antes de la publicacion de la version estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3.5-4B, con cabeza MTP integrada (block_count=33, nextn_predict_layers=1) |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la configuracion de ejemplo usa -c 8192 |
| Tipos de cuantizacion | GGUF Q8_0 (unica disponible en este repositorio) |
| Idiomas soportados | no disponible (los ejemplos y la documentacion estan en chino) |
| Licencia | heredada de la licencia del base Qwen3.5 (no especificada en el repositorio) |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte del base Qwen3.5-4B y se ajusta mediante LoRA SFT que despues se fusiona en los pesos. Sobre esa base se entrena de forma independiente una cabeza MTP para decodificacion especulativa, embebida en el propio archivo GGUF: los metadatos indican `block_count=33` y `nextn_predict_layers=1`, con metricas reportadas de teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %. No hace falta un modelo draft separado; basta activar `--spec-type draft-mtp`.

El entrenamiento se construye a partir de 20.000 textos narrativos humanos de calidad (sfw y nsfw) y de un catalogo de mas de 100 patrones de "estilo IA" (sintaxis, ritmo, tono, imagenes, transiciones, tendencia a explicar). Con esos patrones se degradan las obras humanas usando deepseek v4.1 flash 1017 para obtener pares (texto bueno, texto degradado). Un modelo profesor jevnovel3 27B puntua cada frase del texto degradado con una probabilidad de "artificialidad". Finalmente, gemini 4 argon encadena texto degradado, tipo de patron, puntuacion y texto bueno en una cadena de analisis que se usa como CoT de entrenamiento junto con la reescritura final. El objetivo de esta version exp es el "modo reduccion": comprimir el texto a entre 0,4 y 1,0 veces la longitud original, con mediana en torno a 0,7.

## Capacidades

- Reescritura de texto narrativo en chino con preservacion del significado original.
- Razonamiento en cadena entrenado (etiquetas think) que produce un analisis previo por frase antes de reescribir.
- Deteccion implicita de patrones de escritura generada por IA a partir de puntuaciones externas por frase (formato 【0.04】 o 【NA】).
- Compresion controlada del texto: reduce la longitud a un rango de 0,4-1,0 veces el original.
- Generalizacion de longitud mejorada respecto a rewrite2-4b: admite entradas de varios miles de caracteres sin trocear.
- Decodificacion especulativa con cabeza MTP integrada para acelerar la inferencia en GPU modestas.
- Compatible con endpoints estilo OpenAI y con llama.cpp server, que separa el analisis en `reasoning_content` y el texto reescrito en `content`.
- Capacidad conversacional declarada en las etiquetas del Hub.
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Limpieza de manuscritos de novela web: el modelo recibe el capitulo con puntuaciones jevnovel por frase y devuelve una version mas densa y con menos patrones automaticos, que el autor revisa y pule.
- Integracion en el backend de reescritura del autor (github.com/bei-leng/rewrite): el backend expone API, conecta con SillyTavern y aplica la localizacion de cuerpo y el preprocesado de puntuaciones de forma automatica.
- Edicion asistida en mesa de trabajo: el analisis CoT previo sirve como informe de por que cada frase suena artificial, util para que el editor decida que cambios aceptar.
- Reduccion de relleno en textos generados: al comprimir a 0,4-1,0 veces la longitud original, elimina frases explicativas redundantes y repeticiones sin perder la trama.
- Compatibilidad con proyectos heredados de la familia rewrite: al mantener la interfaz de reescritura y el backend comun, permite sustituir rewrite2-4b en pipelines existentes.
- Despliegue local en GPU de gama media: con Q8_0 (4,6 GB) y decodificacion especulativa MTP, cabe en tarjetas consumer y sirve para prototipado o uso personal.
- Evaluacion comparativa de estilos: los tres ejemplos de `samples_autotavern.jsonl` permiten medir la calidad de reescritura frente a rewrite2-4b antes de migrar a la version estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son las de la cabeza MTP: teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB con Q8_0 (archivo de 4,6 GB) mas margen para contexto y cache KV; con contexto de 8192 tokens la huella sube proporcionalmente.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son validas.
- Cabe en GPU consumer: si, en modelos de 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: llama.cpp server (recomendado, requiere build b11946 o posterior con soporte de Qwen3.5 MTP), endpoints compatibles con OpenAI y el backend github.com/bei-leng/rewrite.
- Parametros de muestreo recomendados: `temperature=0.9`, `top_p=0.95`, `repetition_penalty=1.05`, `max_tokens=6144`; el CoT suele consumir 3.000-4.000 tokens, por lo que un limite bajo deja la respuesta sin texto reescrito.
- Latencia y throughput: no disponibles; la decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 3` esta pensada para reducir latencia en tarjetas de gama baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B (este) | 4,33 B | no disponible | Reescritura narrativa con CoT | Qwen3.5 base | GGUF Q8_0 en Hub |
| rewrite2-4b | no disponible | no disponible | Reescritura sin CoT | no disponible | GGUF en Hub (beileng/rewrite2-4b-gguf) |
| jevnovel3 27B | 27 B | no disponible | Puntuacion por frase de artificialidad | no disponible | modelo profesor, uso interno |
| jev-novel-3-0.8b-fp8 | 0,8 B | no disponible | Puntuacion por frase de artificialidad | no disponible | FP8 en Hub (beileng/jev-novel-3-0.8b-fp8) |

La comparativa mas directa es con rewrite2-4b de la misma familia: rewrite3-exp anade CoT entrenado, mejora la generalizacion de longitud (permite entradas de miles de caracteres sin trocear) y define un objetivo de compresion explicito. jevnovel3 y jev-novel no son alternativas sino modelos complementarios que alimentan las puntuaciones de entrada.

## Limitaciones y advertencias

- Es una version experimental (exp) congelada: el propio autor recomienda usar la version estable de rewrite3, que aun no estaba publicada en la informacion disponible.
- La salida siempre es mas corta que la entrada (objetivo 0,4-1,0 veces, mediana 0,7); no sirve para tareas que requieran mantener la longitud.
- Depende de puntuaciones jevnovel por frase: sin ellas (todo 【NA】) la calidad de reescritura baja porque el modelo no puede calibrar la severidad.
- El CoT consume entre 3.000 y 4.000 tokens; con `max_tokens` insuficiente la respuesta puede quedarse solo en el analisis.
- Requiere un build de llama.cpp posterior a b11946 para aprovechar la cabeza MTP; versiones anteriores no la usaran.
- El dominio es narrativa web en chino; no hay informacion sobre rendimiento en otros idiomas ni en texto tecnico.
- El entrenamiento incluye contenido nsfw junto con sfw; no hay filtros documentados.
- La licencia del repositorio no esta declarada de forma explicita: los pesos heredan la licencia del base Qwen3.5, por lo que las condiciones comerciales dependen de dicha licencia.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-4b-exp-q8
- Backend de reescritura del autor: https://github.com/bei-leng/rewrite
- Modelo de puntuacion jevnovel 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Version anterior rewrite2-4b: https://huggingface.co/beileng/rewrite2-4b-gguf
