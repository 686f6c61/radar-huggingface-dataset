# beileng/rewrite3-27b-iq3xs

## Resumen

rewrite3-27b-iq3xs es una cuantización GGUF en formato IQ3_XS del modelo rewrite3-27B, un modelo de lenguaje especializado en la reescritura de novela china generada por IA (web-novel). Fue desarrollado por el usuario beileng a partir del modelo base Qwen/Qwen3.8-27B, y su objetivo es resolver un problema muy concreto: convertir textos «degradados» con sabor evidente a IA en prosa fluida, con estilo de autor humano y sin copiar literalmente el original. El modelo se publica bajo licencia Apache 2.0 y está diseñado para generación de texto en chino (etiqueta de idioma: zh).

La relevancia de este modelo radica en su nicho: la reescritura de ficción china generada por LLM, un flujo de trabajo habitual en la comunidad de novelas web chinas, donde los modelos generales suelen producir texto «con sabor a IA». rewrite3-27B aborda esto con un enfoque de reescritura guiado por un puntuador externo (JEV, basado en el modelo jevnovel3 0.8B de 0.8B parámetros) y con soporte de decodificación especulativa mediante cabezas MTP (multi-token prediction) integradas en el propio GGUF, lo que permite acelerar la inferencia con llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B), con cabezas MTP para decodificación especulativa |
| Parámetros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de despliegue; máximo real no disponible) |
| Tipos de cuantización | IQ3_XS (este repositorio, GGUF, 12,2 GB); familia completa: BF16, Q8_0, FP8 (W8A8), NVFP4 (W4A4), IQ4_XS, Q4_K_M, Q3_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); la familia completa incluye safetensors (BF16, FP8, NVFP4 vía compressed-tensors) |

## Arquitectura y entrenamiento

rewrite3-27B se construye sobre Qwen3.8-27B y se afinó como modelo de reescritura con cadena de razonamiento especializada en mejora literaria. El autor documenta una evolución notable del dataset: la primera generación (rewrite2) usaba 20.000 pares de «texto degradado por AIGC → original humano», con tres problemas detectados: tendencia a acortar el texto (porque la degradación es mayormente supresiva), falta de cadena de razonamiento que degradaba atención y generalización, y una identificación imprecisa de los patrones «de sabor a IA» que dañaba frases buenas y dejaba pasar clichés.

La segunda generación del dataset corrige esto con un pipeline multi-modelo: se usa jevnovel3 0.8B como detector de «cliché/estilo pobre» anotando la probabilidad de mala calidad al final de cada frase; Claude Opus 5.5 realiza una primera expansión del texto humano añadiendo detalle; spark x 2.6 (iFlytek) hace modificaciones puntuales guiadas por las puntuaciones; kimi k3 hace una ronda final de refinado; y gemini 4 argon construye la cadena de razonamiento completa (explicando puntuación, tipos de cliché detectados y motivation de cada cambio), generando el mapeo completo entrada→razonamiento→salida. El resultado es un modelo que razona sobre qué reescribir y por qué antes de producir el texto final.

La variante IQ3_XS de este repositorio es una cuantización GGUF con matriz de importancia (imatrix), actualizada a la «versión v2» que redistribuye el ancho de bit hacia los tensores más sensibles siguiendo el enfoque de cuantización dinámica de Unsloth. Las cabezas MTP quedan embebidas en el GGUF (tensores `blk.32.nextn.*`), lo que habilita la decodificación especulativa tipo draft-MTP en llama.cpp moderno sin modelo auxiliar.

## Capacidades

- Reescritura de prosa china generada por IA hacia un estilo más humano, con cadena de razonamiento especializada que mejora la generalización.
- Control de plagio: restricción dura de no copiar más de 15 caracteres consecutivos del texto original.
- Expansión de contenido («añadir sustancia»): puede enriquecer el texto con descripciones y detalle, no solo recortar.
- Decodificación especulativa nativa mediante cabezas MTP integradas (draft-MTP, hasta 3 tokens de borrador), para aumentar tokens por segundo.
- Detección de patrones de escritura «degradada» gracias al entrenamiento con anotaciones del puntuador jevnovel3 0.8B.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- No hay evidencia de capacidades multimodales (visión, audio) ni de tool calling documentadas en la model card.

## Casos de uso

- Reescritura de novelas web chinas generadas por LLM: el caso de uso principal. El modelo toma un texto con sabor a IA y lo reescribe en prosa natural, manteniendo el sentido pero eliminando clichés, frases infladas y estructuras repetitivas típicas de la generación automática.
- Producción de contenido serializado en plataformas de ficción: permite procesar capítulos largos de forma automatizada, con control de longitud y de nivel de copiado, integrable en pipelines de edición asistida.
- Deslocalización de la reescritura en hardware modesto: al ser la variante más ligera de la familia (12,2 GB), cabe en GPUs de consumo con 16 GB de VRAM para contextos reducidos, útil para escritores individuales sin acceso a servidores.
- Aceleración de flujos de reescritura masiva: gracias a las cabezas MTP nativas, se puede aumentar el throughput en despliegues con llama.cpp, útil cuando hay que procesar volúmenes grandes de texto en lote.
- Estudio de cuantización en tareas de generación creativa: la familia completa (BF16 a IQ3_XS) con benchmarks JEV comparativos sirve como referencia práctica para evaluar cómo afecta la cuantización extrema a la calidad literaria percibida.
- Investigación en datasets sintéticos con razonamiento: el pipeline documentado (jevnovel3 + Claude + spark + kimi + gemini argon) es un ejemplo reproducible de construcción de datos de entrenamiento con cadena de razonamiento para tareas estilísticas finas.

## Benchmarks y rendimiento

La model card publica una comparativa de formatos de cuantización de la familia rewrite3-27B usando la métrica JEV (probabilidad de «texto pobre» a nivel de frase, según el puntuador jevnovel3 0.8B; menor es mejor) sobre 6 prompts, con KV cache en bf16. No hay datos específicos publicados para IQ3_XS (la model card indica que Q3_K_M, Q4_K_M e IQ3_XS «aún no se han probado, se completarán más adelante»), por lo que la tabla siguiente recoge los datos de las variantes hermanas como referencia, no como resultado de este repositorio:

| Formato | JEV medio (↓) | Grado de «despegue» (↑) | Copia más larga (caracteres, ↓) | Copia total (↓) | Longitud de salida | Muestras sobre-longas | Tiempo medio |
|:--|--:|--:|--:|--:|--:|--:|--:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

Interpretación de los umbrales JEV según el autor: por debajo de 0,08 se considera texto «limpio»; entre 0,08 y 0,12 es el rango normal de reescritura; por encima de 0,2 indica sabor evidente a IA. No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- Pesos del modelo IQ3_XS: 12,2 GB (11,4 GiB), la variante más ligera de la familia.
- VRAM estimada: con una GPU de 16 GB se puede alojar el modelo completo con contexto reducido (la familia documenta que IQ4_XS, de 14,4 GB, cabe en una tarjeta de 16 GB con contexto 8k; IQ3_XS deja más margen para KV cache). Para contextos de 16k con GPU offload parcial, se puede repartir entre GPU y CPU/RAM.
- GPUs recomendadas: RTX 4090 / RTX 3090 (24 GB) holgadamente; RTX 4070 Ti Super / 4080 (16 GB) viable con contexto moderado; en CPU puro sería muy lento para producción.
- Cabe en GPU de consumo: sí, es la variante explicitamente pensada para «extremadamente poca VRAM» según la model card.
- Despliegue: llama.cpp con nightly b12374 o superior, activando decodificación especulativa draft-MTP (`--spec-type draft-mtp --spec-draft-n-max 3`). Ejemplo documentado: `llama-server -m rewrite3-27b-IQ3_XS.gguf -c 16384 --n-gpu-layers 99 --spec-type draft-mtp --spec-draft-n-max 3`. Para vLLM, el autor remite a las variantes BF16/FP8/NVFP4 de la familia, no a esta.
- Rendimiento estimado: en la familia, IQ4_XS (14,4 GB) logra una media de 41 s por muestra frente a 71 s de FP8; IQ3_XS debería ser igual o más rápido, aunque no hay cifras concretas publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño | Contexto | Licencia | Enfoque |
|:--|--:|--:|--:|:--|:--|
| rewrite3-27b-iq3xs (este) | 27,3 B | GGUF IQ3_XS, 12,2 GB | 16k (config ejemplo) | Apache 2.0 | Reescritura de novela china con JEV + MTP |
| rewrite3-27b-iq4xs | 27,3 B | GGUF IQ4_XS, 14,4 GB | 8k en GPU de 16 GB | Apache 2.0 | Misma tarea, mayor calidad percibida |
| rewrite3-27b-fp8 | 27,3 B | FP8 W8A8, 35,9 GB | no disponible | Apache 2.0 | Variante principal para despliegue con vLLM |
| rewrite3-27b-nvfp4 | 27,3 B | NVFP4 W4A4, 19,7 GB | no disponible | Apache 2.0 | Optimizada para GPUs Blackwell con vLLM |

No se conocen modelos comparables de terceros especializados exactamente en reescritura de novela china con puntuador JEV; la familia rewrite3 es el marco de comparación natural.

## Limitaciones y advertencias

- Especialización extrema: el modelo está afinado para reescritura de prosa china de novela web; su rendimiento en otras tareas (código, razonamiento general, otros idiomas) no está documentado y probablemente esté degradado respecto al modelo base.
- Idioma: la model card declara únicamente chino (zh); no hay soporte documentado para castellano ni otros idiomas.
- Ausencia de benchmarks para esta cuantización: el propio autor indica que IQ3_XS (junto con Q3_K_M y Q4_K_M) aún no ha sido evaluado con la batería JEV, por lo que la calidad real de esta variante concreta está sin verificar.
- Riesgo de alargamiento: la familia puede producir salidas más largas que el original («añadir sustancia a cambio de longitud»); el autor recomienda fijar la longitud deseada en el prompt si es un problema.
- Cuantización agresiva: IQ3_XS es una cuantización de ~3,4 bits efectivos; en tareas estilísticas finas la degradación puede ser más perceptible que en benchmarks de conocimiento, aunque el esquema v2 redistribuye bits hacia tensores sensibles para mitigarlo.
- Sin tool calling ni capacidades multimodales documentadas; no es un modelo agéntico.
- Licencia Apache 2.0: sin restricciones relevantes para uso comercial, pero conviene revisar los términos de uso de los modelos usados en la generación del dataset (Claude, kimi, gemini, spark) si se pretende redistribuir derivados del dataset.
- Contexto: el ejemplo de despliegue usa 16.384 tokens; el máximo real del modelo base Qwen3.8-27B no está especificado en la model card de este repositorio.

## Enlaces

- Repositorio principal (IQ3_XS): https://huggingface.co/beileng/rewrite3-27b-iq3xs
- Variantes de la familia:
  - BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
  - Q8_0: https://huggingface.co/aikexue170/rewrite3-27b-q8_0
  - FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
  - NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
  - IQ4_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
  - Q4_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q4km
  - Q3_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q3km
  - IQ3_XS (espejo ModelScope): https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq3xs
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
