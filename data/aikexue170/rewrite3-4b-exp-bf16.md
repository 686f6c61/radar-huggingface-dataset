# aikexue170/rewrite3-4b-exp-bf16

## Resumen

rewrite3-4B-exp-bf16 es un modelo experimental de la serie rewrite, orientado a reescribir texto de novelas web generado por IA (AIGC) para que suene mas humano sin alterar el significado original. Lo publica el usuario aikexue170 en Hugging Face (repositorio con 47 descargas y 0 likes), y su model card lo describe como un lote experimental previo a la version formal rewrite3.

El modelo se basa en Qwen3.5-4B, afinado con LoRA SFT y fusionado; incorpora un cabezal MTP (multi-token prediction) entrenado aparte para decodificacion especulativa, con un prefijo de contexto de 32768 tokens en la configuracion de despliegue recomendada. Su rasgo diferencial es que ejecuta razonamiento en cadena (etiquetas think) antes de reescribir: primero analiza cada frase, asigna criticidad basada en puntuaciones jevnovel y despues produce el texto comprimido (entre 0,4 y 1,0 veces la longitud original, mediana ~0,7).

Es relevante ahora porque la presencia de texto AIGC en ficcion web ha crecido y los modelos generales no suelen eliminar los patrones de estilo tipicos ("八股"/clichés de IA) de forma verificable y controlada. rewrite3-exp ofrece un dominio especifico con datos de entrenamiento emparejados (texto humano, texto degradado sinteticamente, puntuacion por frase) e integracion con un backend listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con cabezal MTP para decodificacion especulativa; tipo exacto de atencion no disponible |
| Parametros totales | ~4B (segun nombre del modelo y model card; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (configuracion recomendada con --max-model-len 32768) |
| Tipos de cuantizacion | El repositorio contiene bf16 sin cuantizar; cuantizaciones de terceros no disponibles |
| Idiomas soportados | No disponible (el caso de uso descrito es chino; no se declara lista de idiomas) |
| Licencia | Heredada de Qwen3.5 (los detalles no se especifican en la ficha; consultar licencia del modelo base) |
| Formato de pesos | safetensors dividido en 3 ficheros: model-00001 y model-00002 (tronco) y model-00003 (cabezal MTP, 230 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B al que se le aplica LoRA SFT y posterior fusion de pesos. Sobre esa base se entrena un cabezal MTP embebido en los pesos, con una tasa de acierto de top-1 forzados de 72,8 % y accept_proxy de 83,7 %, pensado para acelerar la inferencia por decodificacion especulativa en GPU modestas. El repositorio contiene pesos en bf16 (3 shards; tamano total del repo ~9,3 GB) y un fichero INSTRUCTION.txt con el prompt de sistema que debe anteponerse.

El entrenamiento se apoya en 20.000 novelas web humanas (SFW y NSFW) como dataset original, que se "degradan" a texto AIGC sintetico mediante deepseek v4.1 flash 1017 usando un catalogo de mas de 100 clichés. A cada frase del texto degradado se le asigna una puntuacion de "calidad de IA" producida por el modelo jevnovel3 27B (probabilidad de que la frase sea artificial). Finalmente, gemini 4 argon construye cadenas de análisis (por qué la frase suena artificial, qué clichés contiene, qué significa la puntuación, cómo reescribirla mejor) que se usan como datos de entrenamiento supervisado de la cadena de pensamiento y de la reescritura. El objetivo de salida es reducir la longitud del texto a entre 0,4 y 1,0 veces el original (mediana ~0,7).

## Capacidades

- Generacion de texto en chino de ficcion: reescritura frase a frase con deteccion de clichés de IA.
- Razonamiento en cadena de pensamiento (think) entrenado, separado del texto final por etiqueta de cierre think en la salida.
- Condicionamiento por puntuaciones jevnovel por frase: el modelo ajusta la agresividad de la reescritura segun la puntuacion recibida entre corchetes (por ejemplo 【0.04】 o 【NA】).
- Reescritura con compresion controlada (objetivo 0,4-1,0x; mediana ~0,7x): no conserva la longitud original.
- Integracion con el backend https://github.com/bei-leng/rewrite, que aporta localizacion de cuerpo (locate) y puntuacion jevnovel listos para usar, exposicion de API y soporte de SillyTavern.
- Decodificacion especulativa mediante MTP embebido para reducir latencia en GPUs con poca VRAM.
- Soporte multi-turno y procesamiento de textos largos (hasta 32768 tokens en la config; se recomienda segmentar textos muy extensos).
- Capacidad de ejecutar casos autotavern (se incluyen 3 ejemplos reales en samples_autotavern.jsonl).
- No se indica soporte de tool calling, vision ni audio en la ficha.

## Casos de uso

- Limpieza de manuscritos de ficcion web: pasar un capítulo marcado con puntuaciones jevnovel por frase al modelo para obtener una version reescrita mas natural, manteniendo la trama y comprimiendo rellenos tipicos de AIGC.
- Preprocesado editorial antes de revision humana: el modelo hace un primer pase de reescritura y el autor solo corrige residuos, en lugar de reescribir desde cero.
- Humanizacion de contenido generado en flujos de publicacion: integrar el modelo en un pipeline con el backend bei-leng/rewrite para reescribir automaticamente salidas de un LLM antes de publicar en plataformas.
- Asistencia en herramientas de escritura tipo SillyTavern: conectar el modelo al backend para reescribir respuestas en el estilo del usuario dentro de chats o narrativa interactiva.
- Servicio de reescritura por API: exponer el modelo con vLLM y el backend para ofrecer un endpoint de reescritura de texto chino a terceros (plataformas de novelas, editores, agregadores).
- Experimentacion con deteccion y eliminacion de clichés AIGC: usar el modelo junto a jevnovel para pares de evaluacion antes/despues y validar reduccion de patrones sinteticos.
- Prototipado en GPU de consumo: con el cabezal MTP y bf16, puede desplegarse en tarjetas consumer de VRAM media (ver requisitos) para pruebas y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Como unica metrica reportada por el autor: el cabezal MTP interno obtiene teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %, valores relevantes para estimar la aceleracion de decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 con ~4B parametros, alrededor de 8-10 GB solo para pesos, mas KV cache; con contexto de 32768 pueden requerirse 12-24 GB segun tamano de lote.
- GPU recomendadas: para bf16 completo, tarjetas con 16-24 GB (RTX 4090, A10, L4, L40S); para servidores en produccion, A100/H100 si se necesitan lotes grandes y contexto 32768.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion bf16 y contexto reducido; con cuantizacion adicional de terceros (no incluida en el repo) podria caber en 8-12 GB, pero no hay datos oficiales.
- Opciones de despliegue: vLLM >= 0.28 (soporte Qwen3.5 MTP), llama.cpp server (el autor menciona el campo reasoning_content) y backend bei-leng/rewrite. Ollama y TGI no estan mencionados en la ficha.
- Latencia y throughput estimados: no disponibles; el uso de MTP reduce la latencia en tarjetas modestas, pero no hay numeros concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Estado |
|---|---|---|---|---|---|
| rewrite3-4B-exp-bf16 (este) | ~4B | 32768 | Cadena think entrenada | Heredada de Qwen3.5 | Experimental, bf16 |
| rewrite2-4b (beileng/rewrite2-4b-gguf) | ~4B | No disponible | Sin CoT | No disponible | Version anterior, GGUF |
| Qwen3.5-4B (base) | ~4B | No disponible | Prompt / CoT estandar | Licencia propia de Qwen3.5 | Produccion generalista, no especializado en reescritura |
| jevnovel3 27B (modelo puntuador, no comparable en tamano) | ~27B | No disponible | No | No disponible | Usado como puntuador, no como reescritor |

La comparacion tecnica detallada con otros reescritores chinos de ficcion no esta disponible en la informacion publicada.

## Limitaciones y advertencias

- Es un lote experimental (exp): el autor indica que la version formal rewrite3 tendra mejoras notables y que este repositorio no recibira actualizaciones.
- Salida siempre mas corta que la entrada (0,4-1,0x, mediana ~0,7x): no es adecuado si se requiere preservar la longitud original.
- Dependencia fuerte de las puntuaciones jevnovel por frase: sin puntuaciones (todo 【NA】) la reescritura es menos agresiva; el modelo no se ha diseñado para funcionar igual de bien sin ellas.
- Etiquetas think obligatorias en la salida: el consumidor debe separar la parte de analisis y la de texto final; configuraciones con max_tokens demasiado bajo pueden devolver solo analisis sin texto reescrito.
- Requiere prompt de sistema especifico (INSTRUCTION.txt); usar otro prompt puede degradar el comportamiento.
- Tamaño de contexto efectivo para "textos de varios miles de palabras" reportado como bueno por el autor, pero recomienda segmentar textos muy largos para mayor estabilidad.
- Idiomas soportados no declarados; la documentacion solo describe chino (novelas web), riesgo alto de comportamiento pobre en otros idiomas.
- Sesgos: entrenado con un corpus de novelas web (SFW/NSFW) sin filtros de sesgo documentados; puede reproducir estilos, temas o expresiones de ese dominio.
- Riesgo de alucinacion o de alterar el significado: el objetivo es preservar "la intencion original", pero no hay evaluacion cuantitativa publicada de fidelidad semantica.
- Licencia no especificada en el repositorio: se indica que sigue la licencia del modelo base Qwen3.5; hay que verificar los terminos de esa licencia antes de uso comercial.
- Recuento de parametros sin verificar por la plataforma; el tamano de 9,3 GB del repo incluye bf16 y cabezal MTP, no debe usarse para inferir VRAM sin comprobar los shards.
- La version publica tiene 47 descargas y 0 likes: sin validacion de comunidad ni evaluaciones externas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-exp-bf16
- Backend oficial (rei-leng/rewrite): https://github.com/bei-leng/rewrite
- Modelo puntuador jevnovel 3 0.8B FP8: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo anterior rewrite2-4b (GGUF): https://huggingface.co/beileng/rewrite2-4b-gguf
