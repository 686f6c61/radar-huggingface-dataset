# Ironwood-LLM-Team/Firehouse-Cactus-1.15-GGUF

## Resumen

Firehouse-Cactus-1.15-GGUF es la distribucion en formato GGUF del modelo Cactus-1.15, publicada por Ironwood-LLM-Team y convertida con Unsloth. Se trata de un modelo de lenguaje de tipo vision-language (VLM) con 7.463.013.674 parametros (~7,5B), etiquetado como conversacional y compatible con endpoints. El repositorio contiene pesos cuantizados en multiples precisiones para su uso con llama.cpp y llama-cpp.

La relevancia de esta publicacion radica en que la model card reporta mejoras sustanciales frente a la generacion anterior (Cactus-1.14): +12,20 puntos en IFEval prompt-level strict accuracy (41,96% a 54,16%), +11,38 puntos en BBH 3-shot CoT (34,37% a 45,75%) y +6,36 puntos en GSM8K 5-shot (35,94% a 42,30%). Con esas cifras, el modelo se posiciona como una alternativa de tamano medio (7,9B) con adherencia a instrucciones competitiva frente a modelos mas pequenos como Llama-3.2-1B-Instruct.

La ficha se centra en la distribucion GGUF, que es la unica informacion disponible; los detalles de arquitectura interna, datos de entrenamiento y licencia no aparecen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-language segun tags) |
| Parametros totales | 7.463.013.674 (~7,5B; la model card cita 7,9B en la tabla comparativa) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (mmproj y texto), F16, Q2_K_L, Q3_K_M, Q4_0, Q4_1, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / llama-cpp), convertido con Unsloth |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su condicion de vision-language-model y su naturaleza conversacional. Los metadatos del Hub indican 7.463.013.674 parametros, mientras que la tabla comparativa de la model card lo situa en la categoria "Mid-Size" con 7,9B, lo que sugiere que la cifra de la tabla puede ser redondeada o incluir componentes adicionales no contabilizados en los pesos principales.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La evaluacion reportada se realizo con `lm-evaluation-harness` mediante `local-chat-completions`, con `temperature=0.0`, `max_gen_toks=2048` (256 para `truthfulqa_gen`) y plantilla de chat activada.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de chat aplicada en las evaluaciones).
- Capacidades de vision, segun el tag `vision-language-model` y la presencia de un fichero `mmproj` (proyector multimodal) en el repositorio.
- Razonamiento de multiples pasos: la model card reporta resultados en BBH 3-shot con cadena de pensamiento (CoT), con destacados en `web_of_lies` (96,00%), `boolean_expressions` (80,00%), `penguins_in_a_table` (76,03%) y `navigate` (76,00%).
- Matematicas: evaluado en GSM8K 5-shot (42,30% flexible-extract; 42,08% strict-match).
- Adherencia a instrucciones y formato: IFEval 0-shot con 54,16% prompt-level strict accuracy y 65,71% instruction-level strict accuracy.
- Veracidad: TruthfulQA (`truthfulqa_gen`) 0-shot con 50,18% ROUGE-1 accuracy (`rouge1_diff`: +8,93).
- Uso multimodal via `llama-mtmd-cli` y uso solo texto via `llama-cli`, ambos con `--jinja`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explicitamente, aunque el rendimiento en BBH CoT es indicativo.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU de datacenter: al distribuirse en GGUF con cuantizaciones desde Q2_K_L hasta Q8_0, el modelo puede ejecutarse con llama.cpp en equipos consumer, permitiendo un chatbot privado sin dependencia de API externa.
- Procesamiento de imagenes con descripcion textual: el fichero `mmproj` habilita el uso con `llama-mtmd-cli`, adecuado para tareas de captioning, extraccion de texto de imagenes o respuesta a preguntas sobre contenido visual en entornos locales.
- Automatizacion de tareas con instrucciones estructuradas: su IFEval de 54,16% en strict prompt accuracy lo hace util para pipelines donde se requiere seguir formatos de salida concretos (JSON, listas, plantillas), aunque conviene validar la salida en produccion.
- Razonamiento logico de varios pasos en entornos educativos o de prototipado: los resultados en `web_of_lies` (96%) y `boolean_expressions` (80%) lo hacen apto para ejercicios de logica y rompecabezas donde se necesita encadenar deducciones.
- Resolucion de problemas matematicos de nivel escolar: con un 42,30% en GSM8K 5-shot, puede emplearse como tutor o generador de soluciones paso a paso en problemas aritmeticos de primaria y secundaria, con supervision humana.
- Evaluacion comparativa de modelos en laboratorio: al incluir resultados reproducibles con `lm-evaluation-harness` y comparativas frente a Cactus-1.14, Llama-3.2-1B, Gemma-2-2B y Mistral-7B, sirve como referencia para estudios de escalado en modelos de 7-8B.
- Integracion en endpoints compatibles: el tag `endpoints_compatible` sugiere su uso detras de servidores de inferencia compatibles con la API de chat completions, util para desplegar el modelo como servicio interno.

## Benchmarks y rendimiento

Resultados de Cactus-1.15 reportados en la model card (evaluacion con `lm-evaluation-harness`, `temperature=0.0`, plantilla de chat):

| Benchmark | Setting | Metrica / Filtro | Score | Stderr |
|---|---|---|---|---|
| IFEval | 0-shot | Prompt-level strict accuracy | 54,16% | ±0,0214 |
| IFEval | 0-shot | Instruction-level strict accuracy | 65,71% | — |
| GSM8K | 5-shot | Exact match (`flexible-extract`) | 42,30% | ±0,0136 |
| GSM8K | 5-shot | Exact match (`strict-match`) | 42,08% | ±0,0136 |
| BBH | 3-shot (CoT) | Exact match (`get-answer`, 27 subtasks) | 45,75% | ±0,0056 |
| TruthfulQA (`truthfulqa_gen`) | 0-shot | ROUGE-1 accuracy (`rouge1_diff`: +8,93) | 50,18% | ±0,0175 |
| GPQA Diamond | 0-shot | Exact match (`flexible-extract`) | 18,69% | ±0,0278 |

Subtareas destacadas de BBH: `web_of_lies` 96,00%, `boolean_expressions` 80,00%, `penguins_in_a_table` 76,03%, `navigate` 76,00%.

La propia model card advierte que las puntuaciones de modelos externos provienen de informes tecnicos y model cards oficiales, y que las diferencias de harness, numero de shots y filtros de extraccion implican que las comparaciones deben leerse como referencias direccionales de escala, no como ejecuciones identicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia basada en el tamano de los ficheros GGUF (repositorio de 60,0 GB con 11 variantes), las cuantizaciones Q4_K_M y Q5_K_M de un modelo de ~7,5B suelen requerir del orden de 4-6 GB de VRAM, mientras que BF16/F16 se acercan a 15-16 GB; estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no confirmado por el autor; por tamano de pesos, las variantes Q4 y Q5 son las candidatas habituales para GPU consumer de 8-12 GB, y Q2/Q3 para equipos con menos memoria.
- Opciones de despliegue: llama.cpp / llama-cpp (`llama-cli` para texto, `llama-mtmd-cli` para multimodal, ambos con `--jinja`), y servidores compatibles con endpoints de chat completions segun el tag `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Datos de la tabla comparativa de la model card (las cifras externas provienen de informes oficiales y pueden no ser directamente comparables por diferencias de harness y shots):

| Modelo | Parametros | Tier | IFEval (Strict Prompt) | GSM8K | BBH (3-shot CoT) |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct | 0,5B | Ultra-Small | 31,6% | 49,6% (5-shot) | — |
| Llama-3.2-1B-Instruct | 1,0B | Small | 51,5% (59,5% avg) | 44,4% (8-shot) | — |
| Gemma-2-2B (PT) | 2,0B | Small | — | 24,3% (5-shot) | 41,9% |
| Cactus-1.14 (anterior) | 7,9B | Mid-Size | 41,96% | 35,94% (5-shot flex) | 34,37% |
| Cactus-1.15 (este) | 7,9B | Mid-Size | 54,16% | 42,30% (5-shot flex) | 45,75% |
| Mistral-7B (v0.1) | 7,3B | Mid-Size | — | 39,6% (5-shot) | 56,0% |
| Llama-3.1-8B-Instruct | 8,0B | Mid-Size | 80,4% (avg) | 84,5% (8-shot) | — |
| Qwen2.5-72B | 72,7B | Large | — | 91,5% (5-shot) | 86,3% |

Resumen comparativo: Cactus-1.15 supera a Llama-3.2-1B-Instruct en IFEval strict prompt (54,16% frente a 51,5%), a Mistral-7B v0.1 en GSM8K (42,30% frente a 39,6%) y a Gemma-2-2B en BBH (45,75% frente a 41,9%), pero queda por debajo de Mistral-7B v0.1 en BBH (56,0%) y muy por debajo de Llama-3.1-8B-Instruct en GSM8K (84,5%) e IFEval (80,4% avg). Licencia y disponibilidad de los modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia antes de desplegar en produccion.
- Idiomas soportados no disponibles: no hay garantia de rendimiento multilingue fuera del idioma de evaluacion.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificacion previa.
- Riesgo de alucinacion: TruthfulQA (`truthfulqa_gen`) se situa en 50,18% ROUGE-1 accuracy, lo que indica que aproximadamente la mitad de las respuestas evaluadas no son veraces; no es un modelo fiable para tareas factuales sin verificacion.
- Razonamiento matematico limitado: GSM8K 5-shot en 42,30% implica errores frecuentes en problemas aritmeticos de multiples pasos; GPQA Diamond en 18,69% muestra un rendimiento bajo en preguntas cientificas de nivel avanzado.
- Brecha entre extraccion flexible y estricta en GSM8K: 42,30% frente a 42,08%, lo que indica que la mejora respecto a Cactus-1.14 (19,26% strict) se ha reducido pero la sensibilidad al formato de extraccion persiste.
- Nombres de ficheros inconsistentes: el repositorio se llama Firehouse-Cactus-1.15-GGUF pero los ficheros listados llevan el prefijo `Cactus-1.14`, lo que puede generar confusion al descargar y verificar la version correcta.
- Metodologia de comparacion no identica: la propia model card advierte que las cifras de modelos externos provienen de harness y configuraciones distintas; no deben usarse como comparacion controlada.
- Tamano del repositorio elevado (60,0 GB): la descarga completa de todas las cuantizaciones requiere espacio significativo; conviene descargar solo el fichero necesario.
- Soporte de tool calling y agentes no documentado: no hay evidencia en la informacion disponible de que el modelo maneje function calling de forma fiable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ironwood-LLM-Team/Firehouse-Cactus-1.15-GGUF
- Unsloth (herramienta de conversion a GGUF citada): https://github.com/unslothai/unsloth
- llama.cpp (runtime implicito por el formato GGUF y los comandos `llama-cli` / `llama-mtmd-cli`): no se incluye enlace explicito en la informacion proporcionada.
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
