# mradermacher/Qwen3.5-9B-RANA-abliterated-i1-GGUF

## Resumen
`Qwen3.5-9B-RANA-abliterated-i1-GGUF` es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo `abliterant/Qwen3.5-9B-RANA-abliterated`, una versión abliterada (suppression de direcciones de rechazo) del Qwen3.5-9B de Qwen. El paquete original suma aproximadamente 9.197 millones de parámetros y está etiquetado como modelo vision-language, en lengua inglesa, con licencia Apache 2.0.

Este repo no contiene pesos en safetensors ni el modelo base: ofrece únicamente ficheros GGUF para inferencia local con llama.cpp y derivados, incluyendo un imatrix para recalcular cuantizaciones con mezcla ponderada. Los quants van desde `i1-IQ1_S` (3,1 GB) hasta `i1-Q6_K` (7,7 GB), con recomendaciones intermedias como `i1-Q4_K_S` (5,6 GB) e `i1-Q4_K_M` (5,9 GB), pensadas para ejecutar un modelo de ~9,2B en GPU de consumo.

Su relevancia práctica es doble: permite desplegar una variante sin filtros de rechazo alineados en entornos con restricciones de VRAM, y aporta cuantizaciones con imatrix que suelen superar a las estáticas de tamaño equivalente según el propio autor. No se dispone de datos publicados de benchmarks, contexto máximo ni detalles de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-9B; etiquetada como vision-language) |
| Parametros totales | 9.197.093.888 (metadatos del Hub) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); el base está en formato Hugging Face/transformers según los tags |

Tabla de ficheros GGUF por tamaño:

| Variante i1 | Tamano (GB) | Nota del autor |
|---|---:|---|
| IQ1_S | 3,1 | para casos extremos |
| IQ1_M | 3,2 | idem |
| IQ2_XXS | 3,4 | - |
| IQ2_XS | 3,6 | - |
| IQ2_S | 3,7 | - |
| IQ2_M | 3,9 | - |
| Q2_K_S | 4,0 | calidad muy baja |
| Q2_K | 4,1 | probablemente mejor IQ3_XXS |
| IQ3_XXS | 4,2 | calidad baja |
| Q3_K_S | 4,5 | probablemente mejor IQ3_XS |
| IQ3_XS | 4,5 | - |
| IQ3_S | 4,6 | supera a Q3_K* |
| IQ3_M | 4,7 | - |
| Q3_K_M | 4,9 | probablemente mejor IQ3_S |
| Q3_K_L | 5,3 | probablemente mejor IQ3_M |
| IQ4_XS | 5,5 | - |
| Q4_0 | 5,6 | rápido, baja calidad |
| Q4_K_S | 5,6 | óptimo tamaño/velocidad/calidad |
| IQ4_NL | 5,7 | preferible IQ4_XS |
| Q4_K_M | 5,9 | rápido, recomendado |
| Q4_1 | 6,1 | - |
| Q5_K_S | 6,6 | - |
| Q5_K_M | 6,8 | - |
| Q6_K | 7,7 | prácticamente como Q6_K estático |
| imatrix | 0,1 | fichero para crear cuantizaciones propias |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Los metadatos indican una arquitectura transformer propia de la familia Qwen3.5, con 9.197.093.888 parámetros totales y capacidad vision-language según la etiqueta `vision-language`. Se desconoce si emplea mezcla de expertos (MoE), atención lineal, decodificación especulativa o modos de razonamiento extendido, así como el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO.

El componente diferencial documentado es la *abliteration*: una técnica de intervención sobre los pesos o activaciones que suprime direcciones asociadas a conductas de rechazo, produciendo un modelo menos restrictivo que el original. mradermacher toma ese checkpoint, calcula una matriz de importancia (imatrix) con calibración ponderada y genera las cuantizaciones `i1`, que preservan mejor las capas sensibles que las estáticas de tamaño comparable. El repositorio `static` (GGUF sin imatrix) y los ficheros `mmproj` necesarios para la parte multimodal se alojan en un repositorio separado, no en este.

## Capacidades
- Generación de texto conversacional e instruccional en inglés.
- Capacidad multimodal de entrada de imagen (el autor lo etiqueta como vision-language y remite a los ficheros `mmproj` del repo estático para activarla).
- Conversación multi-turno, orientada a casos de uso de chat sin rechazo por política.
- Razonamiento y generación de código: inferida de la familia Qwen3.5, pero no documentada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la etiqueta `language: en`; no se declara soporte de otros idiomas.
- Modo de pensamiento y etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- Despliegue local en estaciones de trabajo con GPU de 8-12 GB: usar `i1-Q4_K_M` (5,9 GB) o `i1-Q4_K_S` (5,6 GB) con llama.cpp u Ollama para obtener un modelo de ~9,2B a calidad casi nativa en VRAM asequible.
- Inferencia en CPU o portátiles sin GPU dedicada: los quants IQ2/IQ3 (3,4-4,9 GB) permiten ejecución con 16-32 GB de RAM, con la penalización de calidad documentada por el autor.
- Evaluación de alineación y seguridad: al ser una variante abliterada, sirve para estudios comparativos sobre el impacto de la abliteración en la tasa de rechazos, la calidad de respuesta y la tendencia a alucinaciones frente al Qwen3.5 original.
- Generación de texto creativo o escenas de ficción sin filtros de contenido: el modelo evita las negativas de política típicas, útil en entornos de autoría controlada.
- Redistribución y empaquetado como servicio local: la licencia Apache 2.0 permite integrar los GGUF en productos o servicios propios con obligación de conservar el aviso de licencia.
- Análisis de imágenes en flujos locales: combinando los GGUF con los `mmproj` del repositorio estático en llama.cpp, se pueden procesar capturas o diagramas sin enviar datos a terceros.
- Calibración y cuantización personalizada: el fichero `imatrix.gguf` (0,1 GB) permite generar quants propios adaptados a un corpus específico con `llama-quantize`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K, MMMU ni comparativas de perplejidad en la model card ni en los metadatos; el autor solo ofrece valoraciones cualitativas de las cuantizaciones (por ejemplo, "IQ3_S beats Q3_K*" o "Q4_K_M fast, recommended").

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead de contexto y KV cache. Para `i1-Q4_K_M` (5,9 GB) cuente con 7-8 GB de VRAM con contexto moderado; para `i1-Q6_K` (7,7 GB), 9-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 3090, RTX 4090, L40S, A100/H100 para despliegues concurrentes.
- GPU de consumo: sí. Un i1-Q4_K_M cabe en RTX 3060 12 GB, RTX 4070, RTX 4070 Ti y superiores; los IQ3 (4,5-4,9 GB) caben en GPU de 8 GB (RTX 3060 8 GB, RTX 4060, RTX 3070) con contexto limitado. Los IQ2/IQ1 (3,1-3,9 GB) permiten modelos de 6 GB o GPU integradas con división de capas.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio y cualquier frontend compatible con GGUF; para la parte visual es necesario cargar el `mmproj` del repositorio estático. Los tags incluyen `endpoints_compatible`, pero no hay confirmación de ficheros listos para vLLM/TGI en este repo.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia estructural, un modelo denso de ~9B en Q4_K_M suele generar entre 25 y 60 tokens/s en GPU consumer, pero no hay mediciones publicadas aquí.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mradermacher/Qwen3.5-9B-RANA-abliterated-i1-GGUF` | 9,20B | no disponible | GGUF (imatrix i1) | Apache 2.0 | Variante abliterada, solo inglés, vision-language |
| `abliterant/Qwen3.5-9B-RANA-abliterated` | 9,20B | no disponible | HF/transformers | Apache 2.0 | Modelo base del que derivan los GGUF |
| `mradermacher/Qwen3.5-9B-RANA-abliterated-GGUF` | 9,20B | no disponible | GGUF estáticos + mmproj | Apache 2.0 | Mismos pesos, quants sin imatrix; aloja los mmproj |
| Qwen3.5-9B original (Qwen) | ~9B | no disponible | HF/transformers, GGUF oficiales | Apache 2.0 (según familia) | Modelo no abliterado, con filtros de seguridad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia documentada es únicamente el método de cuantización (imatrix ponderado frente a estático) y la ausencia de rechazos por política en las versiones abliteradas.

## Limitaciones y advertencias
- Alucinaciones: el proceso de abliteration modifica pesos internos y puede degradar la coherencia y la fiabilidad factual frente al modelo original; no hay evaluaciones publicadas que cuantifiquen este efecto.
- Sesgos y contenido dañino: al eliminar direcciones de rechazo, el modelo puede producir contenido sensible, ofensivo o inseguro sin negativa; requiere filtros o supervisión externa en producción.
- Idioma: declarado solo en inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto y arquitectura: sin especificación de longitud de contexto, por lo que debe validarse empíricamente antes de cargas largas.
- Multimodalidad: los GGUF de este repo no incluyen el proyector `mmproj`; para visión hay que descargarlo del repositorio estático y verificar compatibilidad con la versión de llama.cpp.
- Calidad de cuantizaciones extremas: el propio autor desaconseja IQ1 y Q2 (etiquetados como "for the desperate", "very low quality"); en producción se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero el modificador abliterado no exime del cumplimiento de normativa de contenido ni de las políticas de los proveedores de despliegue.
- Repositorio de descargas muy bajo (0 descargas, 0 likes) y creado en enero de 2026 en el momento de la consulta: no hay validación comunitaria ni issues que confirmen el funcionamiento en distintas builds de llama.cpp.
- Sin pesos safetensors: este repo solo sirve para inferencia con motores GGUF; no es directamente usable con transformers, vLLM o TGI sobre el formato original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-RANA-abliterated-i1-GGUF
- Vista conveniente de descargas del autor: https://hf.tst.eu/model#Qwen3.5-9B-RANA-abliterated-i1-GGUF
- Repositorio de cuantizaciones estáticas y mmproj: https://huggingface.co/mradermacher/Qwen3.5-9B-RANA-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Guía de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
