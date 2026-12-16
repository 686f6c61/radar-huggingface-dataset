# dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4 es una cuantizacion mixta JANGHT (combinacion de trellis JANGT y codebook Hadamard-32 JANGH) del modelo dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED, publicada por dealignai. Se trata de una variante "uncensored" (abliterated) del modelo DeepSeek-V4.1-Flash, orientada a eliminar rechazos de contenido, con un backbone MoE de 552B parametros (384 expertos enrutados top-6 mas 1 experto compartido, 40 capas, atencion dispersa CSA2 y Hyper-Connections).

La relevancia de esta version concreta es que reduce el peso residente a 94,57 GiB (101,55 GB) mediante cuantizacion a 1,430 bits por peso (bpw), lo que permite ejecutar un MoE de 552B y contexto nativo de 1M tokens en un unico equipo Apple Silicon de 128 GB (M5 Max / M4 Max) o en un DGX Spark de 128 GB, con un head especulativo DSpark MTP incluido que segun el autor supera los 100 tok/s en codigo. Las tablas de memoria condicional (Engram) se mantienen en FP8 sin modificar y se transmiten desde SSD.

El modelo es multimodal (vision-lenguaje), con soporte nativo de tool calling, razonamiento con niveles de esfuerzo (off/low/high/max), y esta disponible en formato MLX/safetensors para Apple Silicon, con licencia propia dealignai-community-v0.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (384 expertos enrutados top-6 + 1 compartido), 40 capas, atencion dispersa CSA2, Hyper-Connections; cuantizacion mixta JANGHT (JANGT trellis + JANGH Hadamard-32) |
| Parametros totales | 552B (backbone MoE) |
| Parametros activos | no disponible (top-6 de 384 enrutados + 1 compartido) |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | JANGHT mixto a 1,430 bpw; tronco no-experto MXFP8 bit-exacto; embeddings/LM head q6/g64; vision q4/g64; aligner q6/g64; DSpark MTP JANGT gu=1.0/dn=1.5 + MXFP8 |
| Idiomas soportados | en, zh, es, fr, ru, th |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | MLX / safetensors (43 shards backbone + vision, mas dspark/ y engram/) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 552B parametros con 40 capas, 384 expertos enrutados con top-6 mas un experto compartido, atencion dispersa CSA2 y Hyper-Connections. Incluye un bloque de memoria condicional Engram en FP8 (189,13 GiB) que se transmite desde SSD en lugar de residir en memoria, y una torre Vision-Language (vision.* y aligner.*). El modelo base fue modificado mediante abliteration para eliminar rechazos de contenido, segun la nomenclatura UNCENSORED del autor.

Esta version JANGHT1.4 aplica cuantizacion calibrada con GPTQ de Hessian completo en varias componentes: gate/up de los expertos en JANGT trellis (jt1.5 en 13 capas, jt1 en 27), down en JANGH Hadamard-32 (jh2 en 15 capas) y JANGT en 25 capas, mientras que proyecciones de atencion, indexer, experto compartido y proyecciones Engram se mantienen en MXFP8 bit-exacto (max_abs_diff = 0.0, 0 NaN). Las normas y Hyper-Connections permanecen en BF16/F32 de origen. El head especulativo DSpark MTP (3 etapas, 2,60 GiB) se incluye para decodificacion especulativa, con una tasa de aceptacion del 96,9% respecto al original y tau = 3.003.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text): entrada de imagen y texto.
- Razonamiento con modos de esfuerzo configurables (off, low, high, max) y etiquetas think.
- Generacion de codigo multilingue y uso en terminal/agentes.
- Tool calling / function calling nativo.
- Flujos agenticos multi-paso y razonamiento encadenado.
- Ventana de contexto nativa de 1M tokens para flujos de contexto largo.
- Capacidades multilingues en ingles, chino, espanol, frances, ruso y tailandes.
- Decodificacion especulativa integrada mediante DSpark MTP (head de borrador en 3 etapas).
- Modelo abliterated/uncensored: reduce los rechazos de contenido respecto al modelo base.

## Casos de uso

- Atencion al cliente automatizada multi-turno: el modelo gestiona conversaciones extensas con hasta 1M tokens de contexto, lo que permite mantener historial completo de cliente, documentos de producto y politicas sin truncar, con tool calling para consultar sistemas de CRM o pedidos.
- Generacion de codigo en produccion: soporta tool calling y agentes multi-paso, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que ejecutan comandos en terminal, leen archivos y aplican parches; el head DSpark MTP acelera la generacion de codigo por encima de 100 tok/s segun el autor.
- Analisis de documentos e imagenes: al ser vision-language, permite extraer informacion de capturas, diagramas o formularios escaneados y combinarla con texto en una misma consulta.
- Investigacion y analisis de seguridad ofensiva: al estar calibrado en ciberseguridad y ser uncensored, es util para tareas de analisis de vulnerabilidades, redaccion de informes tecnicos y estudio de tecnicas de ataque en entornos controlados.
- Asistentes de razonamiento matemático y cientifico: los modos de esfuerzo (low/high/max) permiten ajustar la profundidad de razonamiento segun la tarea, desde consultas rapidas hasta problemas complejos con cadenas de pensamiento extensas.
- Despliegue local en estaciones de trabajo Apple Silicon o DGX Spark: con 94,57 GiB residentes cabe en un equipo de 128 GB, lo que habilita prototipado y uso privado de un MoE de 552B sin infraestructura de servidor.
- Traduccion y redaccion multilingue: cubre seis idiomas (en, zh, es, fr, ru, th) con contexto largo, adecuado para localizacion de documentacion tecnica o resumenes de corpus extensos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) sobre esta cuantizacion. Los unicos datos de rendimiento reportados son metricas de fidelidad de la cuantizacion frente al modelo base FP8+MXFP4:

| Metrica | JANGHT1.4 (esta version) | JANGHT3.0 | Base FP8+MXFP4 |
|---|---|---|---|
| bpw | 1,430 | 2,951 | Nativo FP8 + MXFP4 |
| RAM/VRAM residente (con VL y DSpark) | 94,57 GiB (101,55 GB) | 194,50 GiB (208,84 GB) | ~287 GiB |
| Held-out Asst KL | 0,2066 | 0,0275 | 0,0000 (referencia) |
| Top-1% | 85,88% | 93,87% | 100% |
| Top-5% | 99,02% | 99,97% | no disponible |

Ademas, el head DSpark MTP reporta una aceptacion del 96,9% respecto al original y tau = 3,003; el autor afirma mas de 100 tok/s en generacion de codigo, sin detallar el hardware exacto de la medicion.

## Requisitos de hardware

- VRAM/RAM residente estimada: 94,57 GiB (101,55 GB) para backbone, vision y DSpark MTP; el bloque Engram en FP8 (189,13 GiB) se transmite desde SSD y requiere almacenamiento rapido.
- GPU/equipos objetivo declarados: 1x Apple Silicon de 128 GB (M5 Max / M4 Max) o 1x DGX Spark (128 GB).
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) ni en configuraciones de 48/80 GB sin offloading agresivo; el autor no documenta opciones para ese escenario.
- Opciones de despliegue: libreria MLX (formato nativo de esta release); no se documentan builds GGUF, vLLM, TGI ni Ollama para esta cuantizacion concreta.
- Latencia y throughput: el autor declara mas de 100 tok/s en codigo gracias al head DSpark MTP, sin especificar el equipo de medida.
- Almacenamiento: el repo ocupa 304,6 GB, incluyendo los pesos residentes y las tablas Engram transmitidas desde SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Residente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED (base) | 552B MoE | 1M | ~287 GiB | dealignai-community-v0.3 | Hugging Face (FP8+MXFP4) |
| JANGHT3.0 | 552B MoE | 1M | 194,50 GiB | dealignai-community-v0.3 | Hugging Face (MLX) |
| JANGHT1.4 (esta version) | 552B MoE | 1M | 94,57 GiB | dealignai-community-v0.3 | Hugging Face (MLX) |

La comparativa relevante es dentro de la propia familia de releases de dealignai: JANGHT1.4 prioriza el ajuste en 128 GB a costa de mayor perdida de fidelidad (KL 0,2066 frente a 0,0275 de JANGHT3.0), mientras que el modelo base exige hardware de servidor (4x B300 / 8x H200 o 512 GB). No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,430 bpw introduce una perdida medible de fidelidad (KL 0,2066, top-1% del 85,88% frente al 100% del base); puede degradar tareas sensibles a precision como matematicas complejas o codigo de bajo nivel.
- El modelo es abliterated/uncensored: reduce los rechazos de contenido, lo que implica mayor riesgo de generar contenido danino, sesgado o inapropiado sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva.
- El bloque Engram (189,13 GiB) depende de streaming desde SSD; el rendimiento en contexto largo puede degradarse si el almacenamiento no es lo bastante rapido.
- La licencia dealignai-community-v0.3 es una licencia propia con condiciones no estandar; es necesario revisar el archivo LICENSE antes de uso comercial.
- El autor solicita credito explicito (DealignAI y enlaces a los repositorios) al alojar, servir, evaluar o crear derivados.
- El recuento de parametros no esta verificado segun la propia ficha de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documentan builds para ecosistemas distintos de MLX (GGUF, vLLM, TGI), lo que limita el despliegue fuera de Apple Silicon o DGX Spark.
- Cobertura linguistica limitada a seis idiomas; el espanol esta incluido pero no se detalla su calidad relativa.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT1.4
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Release JANGHT3.0: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED-JANGHT3.0
- Perfil del autor: https://huggingface.co/dealignai
- Web del autor: https://dealign.ai
- X/Twitter del autor: https://x.com/dealignai
- Licencia: LICENSE (en el repositorio de Hugging Face)
