# ElytronSystems/Nemotron-3.5-Embed-pulsar-k4

## Resumen

Nemotron-3.5-Embed-pulsar-k4 es un contenedor listo para servir del modelo de embeddings nvidia/Nemotron-3.5-Embed-8B-BF16, preparado por ElytronSystems para su motor de inferencia pulsar. El tronco de texto (lineales de atencion y MLP) esta cuantizado en EXL3 a 4.0 bits por peso (bpw) con codigo `mul1` de exllamav3 1.7.6, mientras que el tower de vision, el proyector multimodal, los embeddings de tokens y las normalizaciones se mantienen en BF16 tal como los distribuye NVIDIA. El resultado ocupa 5.7 GB en disco y se ejecuta en GPUs Turing (probado en Quadro RTX 5000, sm_75).

El modelo resuelve tareas de retrieval denso y extraccion de caracteristicas (pipeline `feature-extraction`) con soporte de entradas multimodales: los pasajes pueden ser texto, imagen o imagen con texto, mientras que las consultas son solo texto. Genera vectores de 4096 dimensiones normalizados a longitud unitaria, con un contexto de hasta 32.768 tokens por entrada. Es relevante porque permite desplegar un modelo de embeddings de 8B en GPUs de gama de consumo o profesional antigua (Turing), donde la version BF16 no cabria en memoria.

El contenedor se actualizo el 30 de diciembre de 2026 con una recalibracion bidireccional (lectura en ambos sentidos, como procesa el propio modelo) tras una version calibrada solo de izquierda a derecha. Requiere pulsar v0.5.9-beta.3 o posterior (y v0.5.9-beta.14 o posterior para aprovechar los 32.768 tokens de contexto completos en lugar de 16.384).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder multimodal (embedding encoder) sobre base Ministral-3-8B-Instruct-2512; auto-detectado como `mistral3` |
| Parametros totales | 8.380M (8.38B reales); metadatos del Hub: 4.678.961.152 (EXL3 cuenta bytes empaquetados como parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (16.384 con pulsar anterior a v0.5.9-beta.14) |
| Tipos de cuantizacion | EXL3 4.0 bpw (lineales de atencion y MLP); BF16 (embedding, norms, vision tower, proyector); calificado como 8-bit en tags |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (modelo base derivado de Ministral-3-8B-Instruct-2512, Apache-2.0) |
| Formato de pesos | safetensors (contenedor pulsar) |
| Dimension del embedding | 4096 floats, L2 normalizados |
| Pooling | media sobre tokens de entrada + normalizacion L2 |
| Motor requerido | pulsar v0.5.9-beta.3+ (beta.14+ para contexto completo) |
| Tamano en disco | 5.7 GB (repo en Hub: 16.1 GB) |
| Revisiones | `b1f23f96fa8db77c5137e60d949a564cf31ce814` (text-only previo), `dab09ba5` (calibracion anterior) |

## Arquitectura y entrenamiento

El contenedor parte de nvidia/Nemotron-3.5-Embed-8B-BF16, un modelo de embeddings multimodal derivado de Ministral-3-8B-Instruct-2512. El tronco de texto es un transformer decoder cuyos lineales (q/k/v/o de atencion y gate/up/down del MLP) se han cuantizado a EXL3 4.0 bpw mediante exllamav3 1.7.6 con codebook `mul1`, y se han reempaquetado byte a byte en el formato de contenedor de pulsar. La torre de vision y el proyector multimodal se conservan en BF16 sin cambios respecto al original; igualmente se mantienen en BF16 los embeddings de tokens y las normalizaciones. El pooling es media sobre los tokens de entrada seguida de normalizacion L2, identico al original.

La calibracion se realizo tras exllamav3 1.7.6 usando estadisticas recogidas con el codigo propio de NVIDIA sobre texto publico en el formato de entrada del modelo, y de forma bidireccional (el modelo lee la entrada en ambos sentidos). No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. La actualizacion del 30 de diciembre de 2026 sustituye la calibracion direccional anterior y produce vectores mas cercanos al original (coseno medio 0.9957 frente a 0.9953), aunque no intercambiables con los de la revision anterior.

## Capacidades

- Generacion de embeddings densos de 4096 dimensiones normalizados a longitud unitaria.
- Retrieval de documentos: modo `query` para preguntas y modo `passage` para documentos, con prefijos de rol gestionados por el servidor.
- Entradas multimodales: los pasajes pueden ser imagen (PNG o JPEG en base64 inline, una por pasaje, hasta 128 por peticion), texto o imagen con texto; las consultas son solo texto.
- Contexto de hasta 32.768 tokens por entrada (16.384 con versiones de pulsar anteriores a v0.5.9-beta.14); opcion `"truncate": "END"` para conservar el inicio de entradas mas largas.
- Compatibilidad con la forma de la API de OpenAI para `/v1/embeddings` y con el campo `input_type` de NVIDIA NIM.
- Salida de embeddings en float32 por defecto o en base64 little-endian f32 mediante `"encoding_format": "base64"`.
- Opcion `--no-vision` para cargar el modelo sin torre de vision.
- No se documentan capacidades de generacion de texto, tool calling, razonamiento multi-paso ni agentes; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus documentales: indexar pasajes en texto con `input_type: passage` y consultar con `input_type: query`; el contexto de 32.768 tokens permite indexar documentos largos sin troceado agresivo, y la cuantizacion EXL3 reduce el coste de memoria en el servidor de busqueda.
- Recuperacion aumentada por generacion (RAG): servir embeddings de consulta y de fragmentos desde un unico endpoint compatible con OpenAI, lo que permite sustituir modelos de embeddings de menor calidad en pipelines existentes sin cambiar el cliente.
- Busqueda multimodal en documentacion tecnica: indexar figuras (curvas de derating, esquemas) junto a su pie de texto como un mismo pasaje con imagen y texto, y recuperarlas mediante consultas textuales, lo que cubre casos como manuales de ingenieria o articulos cientificos.
- Deduplicacion y agrupacion semantica de documentos: calcular embeddings de documentos completos y detectar duplicados o clusters por similitud de coseno; el despliegue en Turing permite procesar lotes en GPUs ya presentes en el centro de datos.
- Clasificacion y enrutado de tickets: generar embeddings de consultas y comparar con prototipos de categorias para asignar incidencias a colas de soporte; el modo `query`/`passage` del servidor evita que el cliente tenga que gestionar los prefijos de rol.
- Verificacion de calidad de cuantizacion en produccion: usar los vectores del contenedor como referencia frente a una ejecucion BF16 del original para medir deriva por coseno en documentos propios, aprovechando que el contenedor reproduce los vectores de NVIDIA con coseno medio 0.99998.
- Recuperacion sobre corpus con requisitos de baja latencia en GPU de consumo: con around 1.100 tokens/s en batch sobre una RTX 5000 limitada a 125 W, sirve para volumenes moderados de consulta sin depender de A100/H100.

## Benchmarks y rendimiento

Text, frente al modelo original en fp16 ejecutando el codigo de NVIDIA, sobre 1.505 entradas de documentos propios (744 pasajes y 761 consultas, ninguna usada en calibracion):

| Pesos | Coseno medio | Peor coseno |
|---|---|---|
| Este contenedor | 0.9957 | 0.981 |
| Version anterior (antes de 2026-12-30) | 0.9953 | 0.978 |

Los vectores generados por pulsar coincidieron con los pesos de NVIDIA ejecutados con su codigo con un coseno medio de 0.99998.

Busqueda densa sobre los mismos 744 pasajes, solo recuperacion densa:

| Pesos | 739 consultas de frase, MRR | 22 preguntas escritas, MRR |
|---|---|---|
| Original fp16 | 0.769 | 0.932 |
| Este contenedor | 0.772 | 0.886 |
| Version anterior | 0.772 | 0.955 |

En imagenes, sobre 12 entradas (seis imagenes, cada una sola y con texto): el peor coseno frente al original en f32 con codigo de NVIDIA fue 0.989 (0.988 en la version anterior).

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 5.7 GB en disco; la inferencia cabe previsiblemente en GPUs con 8 GB o mas de VRAM (cifra exacta no disponible en la informacion proporcionada).
- GPU probadas: Quadro RTX 5000 (Turing, sm_75), con rendimiento de aproximadamente 1.100 tokens/s en batch con la tarjeta limitada a 125 W.
- Builds de pulsar indicados: `CUDA_ARCH=sm_75` para Turing, `sm_86` para RTX A6000, `sm_120f` para DGX Spark.
- Cabe en GPUs de gama de consumo/profesional antigua; no se han publicado requisitos para tarjetas mas pequenas que la Quadro RTX 5000.
- Opciones de despliegue: `pulsar-server` con endpoint `/v1/embeddings` (forma OpenAI + `input_type` de NIM); `--no-vision` para omitir la torre de vision; `--ctx` para limitar el contexto; `"truncate": "END"` para entradas largas.
- Latencia y throughput: aproximadamente 1.100 tokens/s en batch sobre una RTX 5000 a 125 W; no hay cifras de latencia por peticion ni de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ElytronSystems/Nemotron-3.5-Embed-pulsar-k4 | 8.38B | 32.768 tokens | safetensors, EXL3 4.0 bpw | OpenMDW-1.1 | Contenedor para pulsar en Turing; multimodal; 5.7 GB en disco |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8.38B | no disponible en la informacion proporcionada | safetensors, BF16 | OpenMDW-1.1 | Modelo base original; requerira mas VRAM al no estar cuantizado |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible en la informacion proporcionada | safetensors, BF16 | Apache-2.0 | Base sobre la que se construye Nemotron-3.5-Embed; es un modelo de instruccion, no un embedding |

No se han aportado datos de benchmarks de modelos rivales para comparar rendimiento de retrieval en una misma tabla; las cifras MRR de la seccion anterior solo comparan entre variantes del mismo modelo.

## Limitaciones y advertencias

- Requiere pulsar v0.5.9-beta.3 o posterior; versiones anteriores rechazan el contenedor. Para usar los 32.768 tokens completos hace falta v0.5.9-beta.14 o posterior.
- Los vectores no son intercambiables con los de revisiones anteriores del contenedor (coseno aproximado 0.99); hay que re-indexar cualquier corpus indexado con la revision `dab09ba5` o anterior.
- El conteo de parametros auto-detectado por el Hub (4.678.961.152) es menor que el real (8.38B) porque cuenta bytes empaquetados de EXL3 como parametros; no usar ese dato para planificar memoria.
- Las consultas son solo texto; las imagenes solo se admiten como pasaje (una por pasaje, hasta 128 por peticion, PNG o JPEG inline).
- El tamano de muestra de la evaluacion de preguntas escritas es reducido (22 preguntas); tres empates cercanos explican toda la dispersion de MRR en esa columna.
- La licencia es OpenMDW-1.1 y no Apache-2.0, a diferencia del modelo base Ministral-3-8B-Instruct-2512; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El rendimiento se ha medido unicamente en Turing (sm_75); no hay cifras para otras arquitecturas.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion (no aplica como modelo de generacion, pero si puede haber deriva en la similitud de embeddings por cuantizacion).
- El motor pulsar es de codigo abierto pero menos extendido que vLLM, llama.cpp o TGI; no se documenta soporte en formatos GGUF u otros.

## Enlaces

- Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Base instructiva: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Revision text-only previa: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4/tree/b1f23f96fa8db77c5137e60d949a564cf31ce814 (referencia de revision, no enlace directo verificado)
- Revision con calibracion anterior: `dab09ba5` (referencia de revision citada en la model card)
