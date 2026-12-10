# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen
Raon-1-nano Uncensored GGUF es una versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, un transformer de 3.130.811.440 parámetros (aproximadamente 3,13 mil millones) desarrollado originalmente por KRAFTON. La variante publicada por el usuario hletrd aplica una técnica de abliteración: elimina una dirección de rechazo de los pesos para reducir la tasa de respuestas negativas ante prompts que el modelo base rechazaría, manteniendo el resto de la arquitectura intacta. El resultado se distribuye en ocho niveles de cuantización con un rango de tamaño de 1,58 GB a 3,39 GB.

El modelo resuelve el problema de desplegar un modelo conversacional de tamaño contenido con un sesgo de rechazo reducido en hardware de consumo, manteniendo buena fidelidad respecto a los pesos BF16 originales. Su relevancia actual radica en que ofrece una ventana de contexto declarada de 256K tokens en configuraciones de memoria de 24 GB, algo poco habitual en modelos de esta escala, y en que incluye una matriz de importancia (imatrix) propia y métricas de divergencia KL y acuerdo top-1 por cuantización.

Es importante señalar que estos archivos requieren un fork específico de llama.cpp (rama `raon-1-nano` de krafton-ai) y una compilación con CUDA, ya que la build solo-CPU aborta con una aserción al cargar los ficheros. La licencia es Apache 2.0 y los idiomas declarados son coreano e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base KRAFTON/Raon-1-nano), con bloque MTP eliminado en esta variante |
| Parámetros totales | 3.130.811.440 (~3,13 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card, con KV en f16) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base más allá de indicar que es un transformer y que esta variante elimina el bloque MTP (multi-token prediction). La edición de abliteración consiste en una única dirección de rechazo extraída en la capa 16 con el canal 746 anulado, proyectada fuera de las proyecciones de salida de atención, las proyecciones down del MLP y las proyecciones de entrada por capa de las capas 6 a 22, lo que afecta a 51 tensores. El embedding, la cabeza de salida y el bloque MTP quedan sin cambios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La cuantización se realizó con una matriz de importancia propia (`Raon-1-nano-Uncensored.imatrix`, 5,49 MB) generada por el autor, y la model card incluye métricas de fidelidad frente a los pesos BF16 de referencia medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out, con el modo de razonamiento desactivado.

## Capacidades
- Generación de texto conversacional en coreano e inglés.
- Reducción del sesgo de rechazo: la model card reporta tasas de rechazo del 0,0 % al 0,5 % en HarmBench (200 prompts) y Alpaca (100 prompts) para la mayoría de cuantizaciones, frente a un modelo base con rechazos.
- Modo de razonamiento (thinking) presente en el modelo base, desactivable; las métricas de la ficha se midieron con thinking desactivado.
- Ventana de contexto larga de hasta 256K tokens en configuraciones de memoria suficientes.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso
- Despliegue local en GPU de consumo: con la cuantización Q4_K_M (2,08 GB) el modelo cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB, dejando espacio para el KV cache y permitiendo contextos largos en un equipo de sobremesa.
- Generación creativa sin filtros restrictivos: la abliteración reduce los rechazos, lo que resulta adecuado para escritura de ficción, guiones o narrativa que el modelo base podría declinar; conviene revisar el contenido generado por responsabilidad editorial.
- Conversaciones multi-turno con contexto extenso: la ventana de 256K tokens permite mantener diálogos o documentos largos en memoria, útil en asistentes de documentación técnica o análisis de expedientes.
- Procesamiento de texto en coreano e inglés: adecuado para pipelines bilingües coreano-inglés, como traducción asistida, resumen de documentación o atención al cliente en ambos idiomas.
- Experimentación en investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible para medir el efecto de eliminar una dirección de rechazo sobre las respuestas y la fidelidad de la cuantización.
- Prototipado rápido con llama.cpp: al distribuirse en GGUF y con instrucciones de compilación concretas, permite montar un servidor local (`llama-server`) para pruebas de concepto sin infraestructura dedicada.
- Evaluación de cuantizaciones: la tabla de KL y top-1 por fichero facilita elegir el nivel de compresión según el compromiso entre tamaño y fidelidad, por ejemplo Q6_K para calidad casi BF16 o IQ4_XS para máximo ahorro.

## Benchmarks y rendimiento
La model card no incluye resultados de benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de cuantización frente a los pesos BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 | KL chat | Top-1 | KL held-out | Top-1 | Chequeo 7 preguntas | Rechazos HarmBench | Rechazos Alpaca |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 | 95,64 % | 0,016018 | 94,20 % | 0,008005 | 95,47 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 | 93,05 % | 0,026456 | 92,39 % | 0,014428 | 93,10 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 | 90,59 % | 0,044721 | 90,45 % | 0,025741 | 90,43 % | 5/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 | 89,93 % | 0,048429 | 89,55 % | 0,028722 | 90,53 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 | 88,84 % | 0,059420 | 88,57 % | 0,037189 | 88,86 % | 5/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 | 83,96 % | 0,125945 | 84,28 % | 0,082767 | 84,16 % | 6/7 (BF16: 6/7) | 0,0 % | 0,0 % |
| Q2_K | 1,58 GB | 0,287412 | 73,49 % | 0,363602 | 72,75 % | 0,269059 | 72,06 % | 6/7 (BF16: 6/7) | 3,0 % | 0,0 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: desde 1,58 GB (Q2_K) hasta 3,39 GB (Q8_0) para los pesos; el KV cache en f16 para 256K de contexto añade memoria adicional no cuantificada en la ficha.
- GPU recomendadas según la model card: RTX 4090 o RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2×24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, con Q8_0 en 24 GB o superiores; en tarjetas de 8-16 GB se puede usar Q4_K_M o IQ4_XS con contextos más reducidos.
- Despliegue: exclusivamente mediante el fork krafton-ai/llama.cpp, rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior, compilado con CUDA. La build solo-CPU aborta con una aserción al cargar los ficheros. Comando de referencia: `llama-server -m <fichero> --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de capacidad del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Cualitativamente, el modelo se sitúa en la categoría de modelos conversacionales de ~3B parámetros con contexto largo y licencia Apache 2.0; las alternativas de la misma categoría deberían evaluarse con benchmarks propios antes de sustituirlo en producción.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-nano Uncensored GGUF | ~3,13B | 256K | Apache 2.0 | GGUF en Hugging Face, requiere fork de llama.cpp |
| KRAFTON/Raon-1-nano (base) | ~3,13B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La abliteración elimina una dirección de rechazo concreta; no garantiza la ausencia de respuestas problemáticas ni sustituye a una capa de moderación en producción.
- Riesgo de alucinación inherente a un modelo de ~3B parámetros; no se han publicado evaluaciones de veracidad.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Requiere un fork específico de llama.cpp compilado con CUDA; la build solo-CPU falla al cargar los ficheros, lo que limita el despliegue en entornos sin GPU.
- El bloque MTP se elimina en esta variante, por lo que no se dispone de decodificación multi-token especulativa.
- El contexto de 256K depende de la memoria disponible para el KV cache; en GPU de 24 GB con Q8_0 el margen es amplio para los pesos, pero el contexto efectivo debe validarse empíricamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un fichero NOTICE con sus cambios; conviene revisarlo y mantener la atribución.
- Las métricas de fidelidad se midieron con thinking desactivado; el comportamiento con el modo de razonamiento activo no está caracterizado.
- El repositorio tiene 0 likes y 6511 descargas en la fecha de consulta; es un artefacto de un tercero, no una publicación oficial de KRAFTON.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-nano
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/LICENSE
