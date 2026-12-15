# alphaedge-ai/gemma-3-4b-it-som-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-som-16384` es una variante "trimmed" (podada en vocabulario) de `google/gemma-3-4b-it`, publicada por el usuario alphaedge-ai y optimizada para el idioma somalí (`so`). Mediante la técnica de trimming descrita por Loïck Bourdois en el blog de Hugging Face, se reduce el vocabulario del modelo original de 262.144 tokens a 16.384 tokens, lo que elimina el 93,75% de las entradas del vocabulario y reduce el número de parámetros totales un 14,63%, pasando de 4.300.079.472 a 3.670.770.032 parámetros.

El objetivo es obtener una huella de memoria menor y un modelo más ligero para despliegue en somalí, manteniendo un comportamiento cercano al modelo base en ese idioma. El modelo conserva la arquitectura Gemma 3 multimodal (pipeline declarado como `text-generation`, tags de `image-text-to-text`) y la licencia Gemma. Es relevante porque ilustra una técnica práctica de compresión de vocabulario para idiomas de bajos recursos y porque permite ejecutar un modelo de 3,67B parámetros con menor coste de embedding y de salida.

El repositorio ocupa 7,3 GB en el Hub, usa la librería `transformers` con pesos en `safetensors` y está etiquetado como `endpoints_compatible` y `text-generation-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 3 (base: google/gemma-3-4b-it) |
| Parametros totales | 3.670.770.032 (original: 4.300.079.472) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo "16384" del nombre sugiere 16.384 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | somalí (`so`) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 262.144; reduccion del 93,75%) |
| Tamano del repositorio | 7,3 GB |
| Modelo base | google/gemma-3-4b-it |
| Relacion con el base | quantized / trimmed |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 4B instruct de Google, un transformer decoder-only con atención multi-cabeza y capacidades multimodales (image-text-to-text según los tags). No se ha reentrenado desde cero: la modificación consiste en podar el vocabulario del tokenizador y de la matriz de embeddings/salida, conservando los pesos restantes del modelo base. La reducción de vocabulario de 262.144 a 16.384 tokens explica la bajada de 4.300.079.472 a 3.670.770.032 parámetros (14,63% menos), concentrada en la capa de embeddings y en la proyección de salida.

Para seleccionar los tokens a conservar se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, filtrando por el idioma objetivo (somalí). No se documenta en la información disponible si hubo ajuste fino posterior, RLHF, DPO ni cuántos tokens de entrenamiento adicionales se emplearon. La innovación técnica destacable es precisamente el método de trimming: reduce el coste de memoria de embeddings y la latencia de la capa de salida (menos logits a calcular) a cambio de perder cobertura léxica en idiomas distintos del somalí.

## Capacidades

- Generación de texto conversacional en somalí, con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones heredados del modelo instruct base Gemma 3 4B.
- Capacidad multimodal latente (tags `image-text-to-text`), aunque el pipeline declarado es `text-generation` y no se documenta el uso de imagen en la model card.
- Soporte multilingüe muy limitado: solo somalí está declarado; el resto de idiomas puede degradarse por la poda de vocabulario.
- Compatibilidad con `text-generation-inference` y endpoints del Hub (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling, agentes ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente en somalí: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat de Gemma 3, con un coste de memoria reducido frente al modelo original gracias al vocabulario de 16.384 tokens.
- Generación de contenido local en somalí: redacción de noticias, resúmenes y textos administrativos en somalí, aprovechando que el vocabulario fue minado con 200.000 textos de fineweb-2 en ese idioma.
- Despliegue en hardware modesto: al tener 3,67B parámetros y un vocabulario pequeño, es adecuado para servir en una única GPU consumer o en entornos con VRAM limitada usando `transformers` o TGI.
- Investigación sobre compresión de vocabulario: sirve como caso de estudio reproducible del método de trimming para evaluar la pérdida de calidad frente al modelo base en tareas en somalí.
- Traducción y asistencia lingüística somalí: generación de borradores y paráfrasis en somalí en pipelines de procesamiento de texto.
- Prototipado rápido con endpoints de Hugging Face: al estar etiquetado como `endpoints_compatible`, puede desplegarse como endpoint gestionado para demos y pruebas de concepto en somalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de tamaño (vocabulario y parámetros) y afirma que el modelo "debería comportarse de forma similar al original" en somalí, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones multilingües.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,67B parámetros, en fp16/bf16 se sitúa en torno a 7-8 GB de pesos más overhead, y en cuantización de 8 bits o 4 bits bajaría aproximadamente a 4 GB y 2-3 GB respectivamente (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs consumer como RTX 4090 (24 GB) o RTX 3090 en precisión completa, y en GPUs de datacenter (A100, H100) para serving con mayor concurrencia.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más en fp16 y en GPUs de 4-6 GB con cuantización, aunque no hay datos oficiales de cuantizaciones publicadas.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (tag del repo) y endpoints del Hub (`endpoints_compatible`). No se documentan GGUF, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-som-16384 | 3,67B | no disponible | somalí | gemma | Hugging Face (39 descargas) |
| google/gemma-3-4b-it | 4,30B | no disponible en la informacion | multilingüe | gemma | Hugging Face (oficial) |
| Otras variantes trimmed de Gemma 3 | no disponible | no disponible | según idioma | gemma | Hugging Face (familia de modelos trimming) |

Frente al modelo base, esta variante reduce parámetros un 14,63% y vocabulario un 93,75%, a costa de perder cobertura multilingüe fuera del somalí. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens elimina tokens poco frecuentes en somalí; el rendimiento en otros idiomas puede degradarse notablemente, tal como advierte la propia model card.
- Riesgo de alucinación y de errores de tokenización en textos con caracteres, nombres propios o préstamos fuera del vocabulario conservado.
- La model card no documenta evaluaciones de calidad ni comparativas frente al modelo base; la afirmación de rendimiento similar en somalí no está respaldada con cifras.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google; el modelo no está afiliado ni respaldado por Google.
- El modelo es una derivación de terceros (alphaedge-ai) con 39 descargas y 0 likes; no hay evidencia de mantenimiento ni de validación comunitaria.
- No se documentan cuantizaciones publicadas ni soporte para motores distintos de `transformers`/TGI, lo que limita opciones de despliegue en producción.
- El contexto real no está confirmado en la información disponible, pese al sufijo "16384" del nombre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-som-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
