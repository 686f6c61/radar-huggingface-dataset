# ktquant/nemotron-3.5-embed-8b-ktq

## Resumen

Nemotron 3.5 Embed 8B (KTQ-v1) es una cuantizacion del modelo de embeddings multimodal nvidia/Nemotron-3.5-Embed-8B-BF16 publicada por KTQuant. El modelo original, desarrollado por NVIDIA, genera representaciones vectoriales conjuntas de texto e imagen orientadas a recuperacion de documentos visuales, como pagina de documento o captura con texto. La variante KTQ-v1 aplica el esquema Knapsack Trellis Quant (KTQ) para reducir el peso del checkpoint de 15,61 GiB a entre 6,02 y 7,42 GiB segun el nivel elegido.

Su relevancia reside en que permite ejecutar un modelo de embeddings multimodal de 8.000 millones de parametros en una unica GPU RDNA4 de gama profesional (Radeon AI PRO R9700, gfx1201), con perdida de calidad medida de forma explicita: similitud coseno de 0,997228 a 0,999600 frente al BF16 y coincidencia Top-1 del 100 % en los tres niveles. La arquitectura del modelo base incluye una torre de vision Pixtral de 24 capas y soporte de contexto largo mediante YaRN (hasta 32K tokens configurados en el ejemplo de despliegue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings multimodal con torre de vision Pixtral de 24 capas (modelo base); cuantizacion KTQ-v1 con codebooks trellis hibridos `cub` + `mad` |
| Parametros totales | 8B (segun el identificador del modelo base Nemotron-3.5-Embed-8B); desglose exacto no disponible |
| Parametros activos | no aplica (no es MoE en la informacion disponible) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de despliegue; validado en pruebas de contexto largo YaRN de 24K |
| Tipos de cuantizacion | KTQ-v1 en tres niveles: `m650`, `m588` y `m488`, con asignacion por capa de 0,125 bits; `embed_tokens`, normas y torre de vision Pixtral completas mantenidas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`), etiquetada como `other` |
| Formato de pesos | `.rad` (formato nativo de Radiance); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un encoder de embeddings de 8.000 millones de parametros con capacidad multimodal: procesa texto e imagenes y produce vectores en un espacio compartido, lo que habilita tareas de recuperacion de documentos visuales (`visual-document-retrieval`). La torre de vision empleada es Pixtral, con 24 capas, que en esta cuantizacion se conserva integramente en BF16 para no degradar la calidad de los embeddings de imagen.

La cuantizacion KTQ-v1 (Knapsack Trellis Quant) usa codebooks trellis hibridos de tipo `cub` y `mad`, con una asignacion de 0,125 bits por capa, lo que permite un reparto no uniforme de precision entre capas. Determinados componentes criticos (`embed_tokens`, normas y torre de vision) permanecen en BF16. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La cuantizacion se evalua en una AMD Radeon AI PRO R9700 (`gfx1201`, TP1) frente al modelo BF16 de referencia, con `RADIANCE_KTQ_PREFILL=i8g128`.

## Capacidades

- Generacion de embeddings de texto a partir de entradas textuales.
- Generacion de embeddings de imagen y de documentos visuales (pipeline `visual-document-retrieval`).
- Procesamiento conjunto texto-imagen en un mismo espacio vectorial, validado en las pruebas de embedding de imagen con Pixtral.
- Contexto largo de hasta 32K tokens y validacion con YaRN en ventanas de 24K.
- Tres niveles de cuantizacion con calidad medida frente a BF16: similitud coseno de 0,999600 (`m650`), 0,999235 (`m588`) y 0,997228 (`m488`), todos con Top-1 Match del 100 %.
- Extraccion exacta de token embeddings: `embed_tokens` se mantiene en BF16, lo que reduce la distorsion en la representacion de entrada.
- Soporte de despliegue con colocacion diferenciada en RAM para texto y para la torre de vision, destinado a cargas solo textuales.

## Casos de uso

- Recuperacion de documentos visuales en produccion: indexar paginas de PDF, facturas o informes escaneados como embeddings de imagen y texto, usando la torre Pixtral para capturar el contenido visual y recuperar por similitud coseno. El nivel `m650` (similitud 0,9996 frente a BF16) es la opcion adecuada cuando no se quiere degradar el ranking.
- Busqueda semantica multilingue o corporativa sobre texto: servir el modelo como backend de un indice vectorial con contexto de hasta 32K tokens, permitiendo indexar documentos largos sin troceado agresivo.
- Sistemas RAG sobre documentacion tecnica con figuras y tablas: al generar embeddings conjuntos de imagen y texto, el pipeline puede recuperar capturas de diagramas o tablas junto a los parrafos que las describen.
- Co-residencia en una sola GPU: el nivel `m488` (6,02 GiB) permite alojar el modelo de embeddings junto a Rerank 8B y Decision 8B en una unica tarjeta, algo inviable con el checkpoint BF16 de 15,61 GiB.
- Deduplicacion y agrupacion de documentos: calcular embeddings de lotes de documentos y agrupar por similitud coseno; el throughput de prefill medido (7.102-7.211 tok/s en R9700) permite procesar corpus medianos en minutos.
- Evaluacion rapida de calidad de cuantizacion en pipelines propios: usar el nivel `m588` como equilibrio entre los 7,42 GiB de `m650` y los 6,02 GiB de `m488`, con 6,88 GiB de huella y similitud de 0,999235.
- Clasificacion y filtrado por similitud de consultas visuales: comparar el embedding de una consulta con prototipos de categoria precalculados en BF16, aprovechando que `embed_tokens` y normas se mantienen sin cuantizar.

## Benchmarks y rendimiento

| Tier | Fichero | Tamano | Similitud coseno vs BF16 | Top-1 Match | Prefill (1x R9700) |
|---|---|---:|---:|---:|---:|
| BF16 | Referencia | 15,61 GiB | 1,000000 | 100,0 % | - |
| `m650` | `nemotron-3.5-embed-8b-ktq-v1-m650.rad` | 7,42 GiB | 0,999600 | 100,0 % | 7.102 tok/s |
| `m588` | `nemotron-3.5-embed-8b-ktq-v1-m588.rad` | 6,88 GiB | 0,999235 | 100,0 % | 7.108 tok/s |
| `m488` | `nemotron-3.5-embed-8b-ktq-v1-m488.rad` | 6,02 GiB | 0,997228 | 100,0 % | 7.211 tok/s |

Las tres variantes superan las comprobaciones de embedding de imagen con Pixtral y de contexto largo YaRN de 24K sin errores en tiempo de ejecucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, MTEB, BEIR) en la informacion disponible.

## Requisitos de hardware

- Huella de pesos: 7,42 GiB (`m650`), 6,88 GiB (`m588`) y 6,02 GiB (`m488`), frente a 15,61 GiB del BF16 de referencia. El repositorio completo ocupa 21,8 GB porque incluye los tres ficheros.
- GPU validada: 1x AMD Radeon AI PRO R9700 (`gfx1201`), tensor parallel 1, con los tres niveles.
- Compatibilidad con GPU de consumo: no disponible. El repositorio esta etiquetado para `rdna4` y no documenta soporte en tarjetas consumer, ni en NVIDIA.
- Despliegue: exclusivamente via Radiance 2.13.0+ (o 2.14.0+) con el plugin `radiance-ktq` (`r0.7.9+`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Memoria adicional: para cargas solo textuales se recomienda `embedding-placement: ram` y `vision-tower-placement: ram`, lo que reduce la VRAM necesaria a costa de la torre de vision.
- Prefill: 7.102-7.211 tok/s con `RADIANCE_KTQ_PREFILL=i8g128`; con prefill exacto `f16` (por defecto en `r0.7.16+`) el throughput sera menor, aunque no se publica la cifra.
- Configuracion de ejemplo: `tp: 1`, `max-model-len: 32768`, `max-num-batched-tokens: 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| ktquant/nemotron-3.5-embed-8b-ktq (m588) | 8B | 32K (validado a 24K con YaRN) | `.rad` (KTQ-v1) | OpenMDW 1.1 | Radiance, RDNA4 |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8B | 32K (segun configuracion de despliegue) | BF16 (safetensors, segun el modelo base) | no disponible en la informacion | no disponible |
| Alternativas de embeddings multimodales de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible es con el propio modelo base BF16: la variante KTQ reduce el peso entre un 52 % (`m650`) y un 61 % (`m488`) manteniendo una similitud coseno entre 0,997228 y 0,999600 y un Top-1 Match del 100 %. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de ecosistema: solo funciona con Radiance 2.13.0+ y el plugin `radiance-ktq` `r0.7.9+`. No hay exportacion a GGUF ni safetensors, lo que bloquea su uso en vLLM, llama.cpp u Ollama.
- Plataforma restringida: validado unicamente en AMD RDNA4 (Radeon AI PRO R9700). No hay pruebas publicadas en NVIDIA ni en GPU de consumo.
- Perdida de calidad acumulada: el nivel `m488` baja la similitud coseno a 0,997228; en corpus muy grandes o consultas de frontera puede alterar el orden del top-k aunque el Top-1 coincida en la evaluacion publicada.
- Idiomas no declarados: la model card no especifica la lista de idiomas soportados, por lo que no se puede asumir cobertura multilingue sin evaluarla.
- Sin datos de sesgo ni de tasas de alucinacion: al ser un modelo de embeddings, no genera texto, pero puede heredar sesgos del modelo base; no se han publicado analisis al respecto.
- Restricciones de licencia: OpenMDW 1.1 fija condiciones de uso que deben revisarse antes de un despliegue comercial; la model card enlaza a https://openmdw.ai/license/1-1/ y no detalla los terminos.
- Nivel de madurez bajo: 21 descargas y 0 likes en el momento de la consulta, creado el 27 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. No hay historial de estabilidad en produccion.
- Rendimiento de prefill condicionado por la bandera `RADIANCE_KTQ_PREFILL`: con `i8g128` se obtienen las cifras publicadas; con prefill `f16` exacto el throughput no esta documentado.
- Contexto: la configuracion de ejemplo declara 32K, pero las validaciones publicadas son de 24K con YaRN; no hay pruebas documentadas en 32K completos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ktquant/nemotron-3.5-embed-8b-ktq
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Contacto: mail@ktquant.org
