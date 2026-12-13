# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una cuantización GGUF del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de 3.130.811.440 parámetros (aproximadamente 3,13 mil millones) desarrollado originalmente por KRAFTON. El autor de esta versión, hletrd, aplica una modificación de tipo abliteration que elimina una dirección de rechazo de los pesos, dando como resultado un modelo "uncensored" que reduce drásticamente las respuestas de negativa ante peticiones que el modelo base rechazaría.

La relevancia de esta ficha radica en dos aspectos. Primero, ofrece una alternativa de pesos abiertos con licencia Apache 2.0 y un tamaño contenido (3,4 GB en Q8_0), apta para GPUs de consumo. Segundo, documenta con detalle inusual el impacto de la cuantización sobre la fidelidad respecto a los pesos BF16 originales, con métricas de divergencia KL y acuerdo top-1 para cada nivel de cuantización, algo poco habitual en el ecosistema GGUF.

El modelo está orientado a generación de texto conversacional, soporta coreano e inglés, y requiere un fork específico de llama.cpp (rama `raon-1-nano`) para funcionar. Su ventana de contexto declarada en la tabla de hardware alcanza los 256K tokens con KV cache en f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; el modelo base excluye el bloque MTP en esta edición) |
| Parametros totales | 3.130.811.440 (~3,13 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (con KV cache f16, segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con importance matrix propia) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales BF16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer del que no se detallan capas, dimensiones ni mecanismo de atención en la información disponible. El modelo base KRAFTON/Raon-1-nano incluye un bloque MTP (multi-token prediction) que esta edición uncensored elimina explícitamente. La modificación de abliteration consiste en una única dirección de rechazo calculada en la capa 16, con el canal 746 anulado, proyectada fuera de las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22, afectando a 51 tensores en total. El embedding, la cabeza de salida y el bloque MTP permanecen sin cambios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización se realizó con una importance matrix propia (`Raon-1-nano-Uncensored.imatrix`) generada por el autor, lo que explica la calidad de los niveles Q4 y superiores. Los archivos GGUF almacenan nombres de fichero en lugar de rutas en sus metadatos desde la actualización del 7 de diciembre de 2026, sin cambios en los pesos.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a instrucciones con modo "thinking" desactivable (las métricas de precisión se tomaron con thinking off).
- Reducción sustancial de rechazos: 0,0-0,5 % de rechazos en HarmBench y Alpaca según el nivel de cuantización, frente a un modelo base que rechazaría buena parte de esos prompts.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada a los dos idiomas declarados (ko, en).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la eliminación de una dirección de rechazo afecta al comportamiento sin degradar gravemente la perplejidad, comparando las métricas KL y top-1 frente al BF16 original.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles sin las negativas del modelo base, con la ventaja de un tamaño de 2-3 GB que cabe en cualquier GPU moderna.
- Despliegue en hardware de consumo: con Q4_K_M (2,08 GB) el modelo corre en GPUs de 8 GB o menos, lo que lo hace útil para prototipado local de asistentes conversacionales en coreano e inglés.
- Evaluación de cuantizaciones: el repositorio incluye una matriz de precisión completa (KL en WikiText-2, chat y held-out) que sirve como referencia para decidir qué nivel usar en producción según la tolerancia a la degradación.
- Procesamiento de contexto largo: con 256K tokens de ventana y KV cache f16, se puede emplear para resumir o analizar documentos extensos en coreano o inglés en una sola pasada.
- Fine-tuning posterior: al estar en Apache 2.0 y con pesos abiertos, sirve como base para ajustes específicos de dominio donde se prefiera partir de un modelo sin rechazos incorporados.
- Servicio de inferencia ligero: integrable en llama-server con `--jinja` para exponer una API compatible con endpoints, adecuado para entornos de bajo coste.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización publicadas por el autor (referencia: pesos BF16 originales; prompts de HarmBench 200 y Alpaca 100 con thinking off):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Check 7 preguntas | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64 % | 0,016018 | 94,20 % | 0,008005 | 95,47 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05 % | 0,026456 | 92,39 % | 0,014428 | 93,10 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59 % | 0,044721 | 90,45 % | 0,025741 | 90,43 % | 5/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93 % | 0,048429 | 89,55 % | 0,028722 | 90,53 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84 % | 0,059420 | 88,57 % | 0,037189 | 88,86 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96 % | 0,125945 | 84,28 % | 0,082767 | 84,16 % | 6/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q2_K | 1,58 GB | 0,287412 | 73,49 % | 0,363602 | 72,75 % | 0,269059 | 72,06 % | 6/7 (BF16: 6/7) | 3,0 % | 0,0 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,6 GB (Q2_K) hasta ~3,4 GB (Q8_0) para los pesos; el KV cache f16 añade memoria adicional proporcional al contexto.
- GPU recomendadas por el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB), B300 (288 GB). En todos los casos el autor indica Q8_0 con contexto de 256K.
- Cabe en GPU de consumo: sí. Con Q4_K_M (2,08 GB) es viable en GPUs de 8 GB; Q8_0 (3,39 GB) cabe en 8-12 GB.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork krafton-ai/llama.cpp, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior, compilado con CUDA. La compilación solo-CPU aborta con una aserción al cargar estos ficheros, según el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF (este) | ~3,13 B | 256K | Apache 2.0 | GGUF | Requiere fork de llama.cpp; abliterated; ko/en |
| KRAFTON/Raon-1-nano (base) | ~3,13 B | no disponible | Apache 2.0 | BF16 | Modelo original con rechazos y bloque MTP |
| Alternativas de ~3 B abliterated | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de la misma categoría en rendimiento de benchmarks.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, pero no garantiza la ausencia de contenido dañino ni corrige sesgos subyacentes del modelo base; el 0,5 % de rechazos residual en Q8_0 y Q4_K_M indica que el filtrado no es total.
- El modelo solo declara coreano e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación inherente a un modelo de 3 B; no se han publicado evaluaciones de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; el aviso NOTICE documenta los cambios.
- Requiere un fork no estándar de llama.cpp y compilación con CUDA; la build solo-CPU falla, lo que limita el despliegue en entornos sin GPU.
- El bloque MTP ha sido eliminado, por lo que no se puede aprovechar la decodificación multi-token del modelo base.
- La cuantización Q2_K degrada gravemente la fidelidad (KL 0,287, top-1 73,49 %) y no se recomienda para producción.
- No hay datos publicados sobre tool calling, agentes ni evaluación de capacidades generales (MMLU, código, matemáticas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp/tree/raon-1-nano
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
