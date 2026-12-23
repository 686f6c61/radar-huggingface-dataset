# 1bit-MONSTER/gemma-3-4b-it-loom

## Resumen

1bit-MONSTER/gemma-3-4b-it-loom es un paquete de despliegue para el ecosistema Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado en Q8_0 de Gemma 3 4B Instruct, publicado originalmente por ggml-org. El autor, 1bit-MONSTER, no entrena ni modifica los pesos: genera los programas `.loom` y la tarjeta `model.json` a partir del GGUF sin alterar, verificado por hash SHA-256, y lo orienta a ejecución en GPUs integradas AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El valor diferencial está en la selección de la cuantización y en las mediciones publicadas. El autor aplica una regla de "sweet spot": escoger la cuantización medida más pequeña que supere el 95 % de coincidencia en el token top-1 frente a la referencia F16. Q8_0 alcanza un 98,38 ± 0,20 % con 4,13 GB, mientras que Q4_K_M cae a 86,96 ± 0,53 % y Q3_K_M a 80,15 ± 0,62 %, ambas por debajo del umbral. Es relevante porque documenta con instrumentación reproducible (llama-perplexity con divergencia KL sobre wikitext-2-raw) el coste de fidelidad de cada nivel de cuantización y ofrece métricas de rendimiento reales en hardware Strix Halo.

El modelo base es Gemma 3 4B Instruct, con 3.880.099.328 parámetros, ventana de contexto de 131.072 tokens por petición, API compatible con OpenAI, concurrencia de 4 peticiones y hasta 4.096 tokens de salida. No soporta tool calling, modo de razonamiento, decodificación especulativa ni entrada de imagen en Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3); empaquetado Loom sobre GGUF |
| Parametros totales | 3.880.099.328 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (paquete publicado, 4,13 GB); en la escalera medida tambien F16 (7,77 GB), Q4_K_M (2,49 GB) y Q3_K_M (2,09 GB) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF Q8_0 sin modificar, empaquetado como programa `.loom` con `model.json` |

Datos adicionales del paquete: tamano del repositorio 4,1 GB; fuente `ggml-org/gemma-3-4b-it-GGUF` @ `d0976223747697cb51e056d85c532013931fe52e`, archivo `gemma-3-4b-it-Q8_0.gguf` con SHA-256 `97b06383df48336e7d2f9b56b6ce545e0fa476407a62c0bd081b53447a58e644`; máximo de tokens de salida 4096 (preset `max_tokens`); concurrencia de 4 peticiones.

## Arquitectura y entrenamiento

El paquete no modifica el modelo base: los pesos son el GGUF Q8_0 upstream de Gemma 3 4B Instruct, sin cuantizador ni conversor añadido, como acredita la coincidencia de SHA-256. Gemma 3 es una familia de transformers densos de Google; en esta ficha no se dispone de detalles adicionales sobre composición del dataset, número de tokens de entrenamiento ni etapas de RLHF/DPO del modelo base.

La innovación técnica del paquete está en la metodología de selección y verificación de la cuantización. Se comparan logits de cada cuantización contra la referencia `gemma-3-4b-it-f16.gguf` (PPL 19,2522 ± 1,18110) usando `llama-perplexity --kl-divergence` con 16 ventanas de 512 tokens de wikitext-2-raw, en CPU (-ngl 0 -t 4). Los resultados: Q8_0 con KLD medio 0,0031 y 98,38 % de mismo top-1; Q4_K_M con KLD 0,1277 y 86,96 %; Q3_K_M con KLD 0,2988 y 80,15 %. Además, el autor publica gates de corrección frente a llama.cpp: `golden` (tokens greedy y top-5 log-probs en 24 prompts de documentos de 1k a 32k) pasa en nivel completo el 2026-12-22, y `compare` (salida greedy frente a la referencia token a token, con divergencias solo en empates cercanos) también pasa; `kernel_tests` no tiene evidencia.

## Capacidades

- Generación de texto conversacional multi-turno, con API estilo OpenAI en `/v1/chat/completions`.
- Ventana de contexto de 131.072 tokens por petición, con decodificación tras contextos de hasta ~32k a 43,2 tok/s.
- Concurrencia de hasta 4 peticiones simultáneas (190,2 tok/s agregados medidos en 4 streams).
- Muestreo configurable: temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Límite de 4.096 tokens de salida por petición en el preset `chat`.
- Tool calling / function calling: no aplicable (la plantilla de chat no define formato de herramientas y el gate de agente se omite).
- Razonamiento / modo thinking: no aplicable (`thinking: never`).
- Decodificación especulativa: no aplicable (sin bloque draft en `llm_config.json`).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la incluye.
- Entrada/salida de audio: no determinado.
- Multi-inglés y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Chat conversacional local en PC con GPU integrada AMD Strix Halo: servir un asistente vía `/v1/chat/completions` con hrx-loom y el preset `chat`, con 50,59 tok/s en decodificación greedy y hasta 4 conversaciones concurrentes.
- Procesamiento de documentos largos: con 131.072 tokens de ventana, resumir o extraer información de contratos, informes o expedientes de hasta decenas de miles de tokens en una sola petición; el prefill medido es de 1744 tok/s a 8,5k tokens y 1011,8 tok/s a 35k.
- Análisis de código y documentación técnica extensa: el contexto permite cargar árboles de proyecto o ficheros completos; resumir y responder preguntas sobre repositorios medianos en local.
- RAG en el borde: pipeline de recuperación con re-ranking y generación sobre corpus privados sin salida de datos, con el modelo desplegado en el mismo equipo que ejecuta la aplicación.
- Evaluación comparativa de cuantizaciones: reproducir la escalera KLD/top-1 con `llama-perplexity --kl-divergence` para fijar el nivel de cuantización aceptable en un despliegue propio; los datos de Q8_0, Q4_K_M, Q3_K_M y F16 ya están publicados como referencia.
- Generación offline en entornos sin conexión: paquete materializable con `loom-fetch` y ejecutable con `loom-serve` en máquinas Ryzen AI Max+ 395, sin dependencia de servicios en la nube.
- Prototipado de aplicaciones compatibles con OpenAI: el endpoint `/v1/chat/completions` permite sustituir una llamada a API remota por inferencia local en pruebas de integración.

## Benchmarks y rendimiento

Fidelidad de cuantizaciones frente a la referencia F16 (llama-perplexity --kl-divergence, CPU, 16 ventanas de 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD medio vs F16 | Mismo top-1 |
|---|---|---|---|
| gemma-3-4b-it-f16.gguf (referencia) | 7,77 GB | 0,0000 | 100,00 % (contra sus propios logits) |
| gemma-3-4b-it-Q8_0.gguf (este paquete) | 4,13 GB | 0,0031 | 98,38 ± 0,20 % |
| gemma-3-4b-it-Q4_K_M.gguf | 2,49 GB | 0,1277 | 86,96 ± 0,53 % |
| gemma-3-4b-it-local-Q3_K_M.gguf | 2,09 GB | 0,2988 | 80,15 ± 0,62 % |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), hrx-loom 0.3.0, 2026-12-22:

| Metrica | Valor |
|---|---|
| Decodificacion greedy (300 tokens) | 50,59 tok/s |
| Decodificacion tras prompt de ~2k (256 tokens) | 48,88 tok/s |
| Prefill a ~1,2k tokens | 2147,6 tok/s |
| Prefill a ~2,3k tokens | 2111,9 tok/s |
| Prefill a 8.522 tokens | 1744,0 tok/s |
| Prefill a 17.350 tokens | 1426,5 tok/s |
| Prefill a 34.967 tokens | 1011,8 tok/s |
| Decodificacion tras contexto de ~32k | 43,2 tok/s |
| Decodificacion agregada, 4 streams | 190,2 tok/s |

No hay en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del paquete. Los gates de corrección frente a llama.cpp son: `golden` PASS en nivel completo (24 prompts, documentos de 1k a 32k) y `compare` PASS en nivel completo; `kernel_tests` sin evidencia. Las mediciones se realizaron en una máquina compartida con otras cargas, por lo que los valores se presentan como suelo y no como cifra de máquina en reposo.

## Requisitos de hardware

- VRAM/tamano de pesos: 4,13 GB para Q8_0; 7,77 GB para F16; 2,49 GB para Q4_K_M; 2,09 GB para Q3_K_M (solo pesos). Hay que sumar el espacio de pool de contexto: `--pool_backing=fixed` reserva de antemano el pool configurado.
- Hardware medido: AMD Ryzen AI Max+ 395 (gfx1151, "Strix Halo"), 4 streams concurrentes, hasta ~35k tokens de contexto en las pruebas.
- GPU recomendadas: no disponible (el paquete está orientado a AMD ROCm/Loom; no se aportan pruebas en A100, H100 ni RTX 4090).
- GPU de consumo: sí cabe en memoria en cualquier GPU con más de ~4,5 GB libres en el nivel Q8_0, pero la información disponible solo valida ejecución en gfx1151 vía Loom.
- Opciones de despliegue: hrx-loom 0.3.0 (`loom-fetch` y `loom-serve`, API modelo OpenAI); el GGUF upstream subyacente es ejecutable con llama.cpp, pero no hay fila de comparación llama.cpp medida en sesión para este Q8_0.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` para espera activa de finalización en GPU y `--pool_backing=fixed` para pool fijo.
- Concurrencia: 4 peticiones simultáneas (190,2 tok/s agregados).
- Latencia y throughput: ver tabla de benchmarks; no se proporciona latencia por petición (TTFT) ni percentiles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento / fidelidad | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-3-4b-it-loom (Q8_0) | 3,88B | 131.072 | gemma | Loom + GGUF | 98,38 % top-1 vs F16; 50,59 tok/s decode en Strix Halo | Hub, 287 descargas |
| gemma-3-4b-it-Q4_K_M (paquete previo) | 3,88B | 131.072 | gemma | Loom + GGUF | 86,96 % top-1 vs F16; 2,49 GB | Hub (referenciado en la card) |
| gemma-3-4b-it-f16 (referencia) | 3,88B | 131.072 | gemma | GGUF | 100 % top-1 (referencia); PPL 19,2522; 7,77 GB | ggml-org/gemma-3-4b-it-GGUF |
| modelos comparables de otra familia | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los tres primeros comparten pesos y arquitectura; la única diferencia es el nivel de cuantización y, en el caso de este paquete, el empaquetado para Loom. No se dispone de datos de benchmarks frente a modelos de otras familias.

## Limitaciones y advertencias

- La ficha se basa en la card del autor; no hay datos de sesgos, idiomas ni evaluaciones cualitativas del modelo base Gemma 3 4B más allá de lo publicado upstream (no incluido aquí).
- Riesgo de alucinación inherente a un modelo de 3,88B parámetros; no se han publicado mediciones de fidelidad semántica más allá de la divergencia KL y la coincidencia top-1.
- Q8_0 es el nivel recomendado por el autor: Q4_K_M y Q3_K_M quedan por debajo del umbral del 95 % de mismo top-1 y su uso debe considerarse una degradación significativa.
- Loom no soporta en este paquete la entrada de imagen que sí tiene el modelo upstream; tampoco tool calling, modo de razonamiento ni decodificación especulativa.
- Licencia Gemma: el uso está sujeto a los Gemma Terms of Use, con obligaciones de distribución y restricciones de uso; revisar antes de uso comercial.
- Las métricas de rendimiento se midieron en una máquina compartida, por lo que son un suelo y no una cifra de máquina dedicada.
- `kernel_tests` sin evidencia: no hay pruebas unitarias de los kernels generados contra implementaciones de referencia, aunque los gates `golden` y `compare` pasan en nivel completo frente a llama.cpp.
- La ventana de 131.072 tokens es nominal; no hay mediciones de calidad de atención por encima de ~35k tokens.
- Dependencia de versión: el procedimiento rápido fija `hrx-loom[hf]==0.3.0` y hardware gfx1151; otras combinaciones no están validadas en la información disponible.
- La cadena `compare` aparece truncada en el material de origen; solo se confirma el resultado PASS en nivel completo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Repositorio ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
