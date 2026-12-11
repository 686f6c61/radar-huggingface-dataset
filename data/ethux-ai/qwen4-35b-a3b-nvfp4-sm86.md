# ethux-ai/Qwen4-35B-A3B-NVFP4-SM86

## Resumen

Qwen4-35B-A3B-NVFP4-SM86 es una distribución empaquetada del checkpoint NVFP4 de Qwen4-35B-A3B (publicado por RadixArk) preparada por ETHUX para ejecutarse en GPUs Ampere de consumo, concretamente un par de RTX 3090 con NVLink. El modelo base es un transformer de tipo Mixture-of-Experts con 56.800 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el nombre A3B. La contribución de este repositorio no es un nuevo modelo entrenado, sino un conjunto de cuatro parches para SGLang que permiten arrancar el checkpoint NVFP4 en arquitecturas SM86 (Ampere), donde el kernel Triton de FP8 e4m3 no compila de forma nativa.

El interés práctico es notable: el modelo está pensado para GPUs de gama alta recientes, pero estos parches lo llevan a hardware de segunda mano mucho más barato. En la configuración medida (dos RTX 3090 con tensor parallel 2, caché KV en fp8, contexto de 1 millón de tokens, sin decodificación especulativa) el sistema alcanza 131 tok/s por usuario con una sola petición y unos 1.650 tok/s agregados con 24 usuarios concurrentes. Además, los parches convierten las capas densas que el checkpoint deja en BF16 a INT8 por canal, lo que reduce los bytes leídos por paso de decodificación y aporta entre un 10% y un 29% de mejora según la concurrencia.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors (46,9 GB de repositorio) y librería declarada sglang. Es relevante para quien quiera servir un MoE de contexto largo en hardware Ampere sin renunciar al formato NVFP4 del checkpoint original, aunque conviene tener en cuenta que la calidad del cuantizado INT8 no ha sido evaluada con benchmarks de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención lineal tipo Mamba/GDN y atención dispersa QSA; código Qwen4 |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | Aproximadamente 3.000 millones por token (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 en el checkpoint base; capas densas convertidas a INT8 por canal; caché KV en fp8_e5m2; estado Mamba en bfloat16 |
| Idiomas soportados | No disponible en la información proporcionada (se mencionan pruebas puntuales en inglés y neerlandés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 56.800 millones de parámetros totales de los que se activan unos 3.000 millones por token, lo que permite un coste de cómputo por token relativamente bajo frente a un modelo denso del mismo tamaño. La arquitectura incorpora capas de atención lineal basadas en Mamba/GDN (los parches configuran `--mamba-ssm-dtype bfloat16` y un pool de estado Mamba/GDN de 144 slots) y atención dispersa QSA, además de una tabla de embeddings n-gram en host (PLE) que se puede descargar a memoria fijada. El checkpoint original se publica en NVFP4, un formato de cuantización de 4 bits con escalas por bloque pensado para GPUs recientes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque la model card de este repositorio solo documenta el proceso de cuantización y despliegue, no el entrenamiento del modelo base. La innovación técnica de esta distribución es el conjunto de cuatro parches para SGLang: decodificación en software de FP8 e4m3 por debajo de SM89, uso del kernel Triton para la decodificación de atención dispersa QSA en SM8x, conversión de capas densas BF16 a INT8 por canal tras la carga (con kernels Triton hasta 512 filas y cuBLAS por encima) y exclusión de la proyección de entrada fusionada del camino INT8 para que no sustituya la capa cuantizada. El modo MTP (multi-token prediction) de Qwen4 está desactivado en esta configuración.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo de 56.800 millones de parámetros totales con 3.000 millones activos.
- Soporte de tool calling y function calling: el servidor se arranca con `--tool-call-parser qwen4`.
- Soporte de razonamiento con parser dedicado (`--reasoning-parser qwen4`), lo que implica etiquetas think en las respuestas.
- Capacidades de visión: la model card menciona pruebas puntuales con preguntas sobre imágenes, lo que sugiere entrada multimodal en el modelo base.
- Contexto muy largo de 1M de tokens, apto para documentos extensos y conversaciones multi-turno con caché de prefijo.
- Capacidades multilingües: la model card cita pruebas en neerlandés, pero no se detalla la lista de idiomas soportados.
- Servido concurrente con SGLang, caché de prefijo y chunked prefill.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo puede mantener conversaciones multi-turno sobre historiales extensos gracias a la ventana de 1M tokens y a la caché de prefijo, que en las pruebas absorbió el 77% de los tokens de entrada en chat con 24 usuarios.
- Procesamiento de documentos largos: resumen, extracción y preguntas sobre contratos, informes o código fuente de cientos de miles de tokens en una sola pasada, sin trocear el documento.
- Asistente de código en producción: el soporte de tool calling y el parser qwen4 permiten integrarlo en pipelines que invocan herramientas, ejecutan tests o consultan repositorios; el modo MTP desactivado simplifica el despliegue.
- Despliegue en hardware de segunda mano: equipos con dos RTX 3090 y NVLink pueden servir el modelo a 131 tok/s por usuario, lo que lo hace viable para startups o laboratorios con presupuesto limitado.
- Investigación sobre cuantización: el repositorio incluye benchmarks de kernels INT8 y tests, útil para estudiar el impacto de la cuantización por canal en MoE con atención lineal.
- Servicio de inferencia multi-usuario: con 24 peticiones concurrentes el sistema sostiene unos 1.650 tok/s agregados, adecuado para APIs internas o demos de producto.
- Evaluación de modelos con razonamiento: el parser de razonamiento permite separar la cadena de pensamiento de la respuesta final en aplicaciones que necesitan auditar el razonamiento.

## Benchmarks y rendimiento

Rendimiento medido por el autor en dos RTX 3090 con NVLink, tensor parallel 2, caché KV fp8, contexto de 1M y sin decodificación especulativa:

| Usuarios simultaneos | Tokens/s por usuario | Tokens/s totales |
|---|---|---|
| 1 | 131 | 131 |
| 16 | 78-80 | ~1.260 |
| 24 | 68-69 | ~1.650 |

| Otras metricas | Valor |
|---|---|
| Prefill con prompt de 8k tokens sin caché | ~10.100 tok/s |
| Aciertos de caché de prefijo en chat multi-turno con 24 usuarios | 77% de los tokens de entrada |
| Mejora INT8 frente a BF16 en capas densas | +10% con 1 usuario, +29% con 12 usuarios |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor indica explícitamente que la precisión del cuantizado no se ha evaluado.

## Requisitos de hardware

- Dos RTX 3090 (Ampere, SM86) con NVLink recomendado; el repositorio ocupa 46,9 GB y la descarga del modelo unos 44 GB.
- Aproximadamente 20 GB de RAM de host libre para la tabla n-gram en memoria fijada (PLE).
- VRAM: el checkpoint NVFP4 más las capas densas en INT8 cabe en 48 GB (2 x 24 GB); el estado Mamba/GDN ocupa unos 4 slots por petición y el pool KV configurado admite 1,15M tokens.
- Otras GPUs SM8x (A100, A6000) toman los mismos caminos de código pero no fueron probadas por el autor.
- Despliegue mediante SGLang en Docker (imagen `lmsysorg/sglang:qwen4`), aplicando los parches incluidos; no se documentan opciones para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 131 tok/s con un usuario y ~1.650 tok/s agregados con 24; el primer arranque compila kernels Triton y Marlin durante varios minutos.
- Limitación de rendimiento: INT8 solo gana hasta unos 64 tokens por paso; entre 65 y 512 tokens (lotes grandes o verificación especulativa) la 3090 está limitada por cómputo y BF16 sería entre 1,3 y 1,6 veces más rápido.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos comparables ni resultados de calidad que permitan una comparación rigurosa. Como referencia estructural, el propio checkpoint base RadixArk/Qwen4-35B-A3B-NVFP4 comparte parámetros y arquitectura, pero está pensado para GPUs más recientes y no incluye los parches para SM86 ni la conversión a INT8 de capas densas.

## Limitaciones y advertencias

- La calidad del cuantizado no está evaluada: no hay benchmarks de precisión, solo pruebas puntuales de aritmética, prosa en neerlandés y preguntas sobre imágenes.
- El INT8 es redondeo al más cercano por canal de salida, con un error relativo de aproximadamente 0,8% por capa.
- Solo se ha probado en la imagen Docker indicada y en dos RTX 3090 con NVLink y tensor parallel 2; otras tarjetas SM8x no fueron verificadas.
- Por encima de unas 28 peticiones concurrentes el pool KV baja de 1M tokens, por lo que el contexto máximo no se sostiene con alta concurrencia.
- Con `ETHUX_INT8_DENSE=1`, recargar pesos en sitio falla; es necesario reiniciar el servidor.
- El MTP de Qwen4 está desactivado: aporta entre 35% y 50% con una petición en código e inglés, pero ralentiza a partir de 16 usuarios y sus ~2,5 GB por GPU reducen el contexto disponible.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fiabilidad; son los habituales de un modelo de lenguaje sin benchmark de seguridad publicado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del checkpoint original de RadixArk.
- La lista de idiomas soportados no está documentada, lo que dificulta planificar despliegues multilingües.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ethux-ai/Qwen4-35B-A3B-NVFP4-SM86
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Resultados detallados: https://huggingface.co/ethux-ai/Qwen4-35B-A3B-NVFP4-SM86/blob/main/RESULTS.md
- Sitio del autor: https://ethux.net
