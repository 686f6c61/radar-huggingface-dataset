# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini Uncensored GGUF es una versión cuantizada y modificada del modelo KRAFTON/Raon-1-mini, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con aproximadamente 28.780 millones de parámetros totales. La modificación, realizada por el usuario hletrd, consiste en la eliminación de una "dirección de rechazo" (refusal direction) de los pesos del modelo, lo que da lugar a una variante "abliterated" o "uncensored" que reduce drásticamente las negativas del modelo a responder determinadas peticiones.

El modelo base, desarrollado por KRAFTON, está orientado a generación de texto conversacional y soporta coreano e inglés. Esta versión GGUF está pensada para su ejecución con llama.cpp, concretamente con el fork de KRAFTON (rama `raon-1-mini`), que incluye soporte para las particularidades arquitectónicas del modelo, como los vectores de control de esfuerzo (effort-steering).

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada en múltiples niveles (desde Q2_K hasta Q8_0) con métricas de fidelidad respecto al modelo original (KL divergence y top-1 agreement), lo que permite evaluar el compromiso entre tamaño y calidad. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones éticas de la modificación "uncensored" deben considerarse con cuidado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parámetros totales | 28.783.231.402 (~28,78 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 256K (según tabla de hardware del autor; 64K en GPUs de 24 GB) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura Mixture of Experts (MoE) con atención estándar y proyecciones de expertos enrutados y compartidos. La modificación "uncensored" consiste en la eliminación de una dirección de rechazo calculada por capa: se midió una dirección por capa con los canales 1031 y 189 anulados, y se restó de las proyecciones de salida de atención de las capas 6 a 20, de las proyecciones down de expertos enrutados y compartidos de las capas 6 a 20, y de los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20 (1.955 tensores en total). La cabeza de salida y el embedding no se modificaron.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La model card del autor de la cuantización no detalla estos aspectos del modelo base. La innovación técnica destacable es el uso de vectores de control de esfuerzo (effort-steering) en capas intermedias, que permiten ajustar el comportamiento del modelo, y la técnica de abliteration aplicada de forma selectiva por capa.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a instrucciones (modelo base tipo chat).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües limitadas a coreano e inglés.
- Modo "uncensored": reducción de rechazos a peticiones que el modelo base rechazaría (0,0% de rechazos en HarmBench y Alpaca según la tabla de precisión).
- Control de esfuerzo mediante vectores de steering (effort-steering) en capas 12, 14, 16, 18 y 20.
- No se mencionan capacidades de visión, audio ni thinking mode explícito.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo "abliterated" frente al original, comparando tasas de rechazo (0,0% en HarmBench y Alpaca) y calidad de respuesta, útil para analizar mecanismos de refusal en modelos MoE.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas sensibles, donde el modelo base podría negarse; adecuado por su ventana de contexto ampliable a 256K para proyectos largos.
- Despliegue local en estaciones de trabajo con GPU consumer: con cuantizaciones Q4_K_S (18,68 GB) cabe en una RTX 4090/3090 de 24 GB con contexto de 64K, lo que permite ejecutar un MoE de ~28,8B en hardware asequible.
- Atención al cliente en coreano e inglés: conversaciones multi-turno con contexto largo (hasta 256K en GPUs de 48 GB o más), aunque la naturaleza "uncensored" exige filtros externos para producción.
- Evaluación de cuantizaciones: la tabla de precisión (KL divergence, top-1 agreement) permite seleccionar el nivel de cuantización óptimo según el compromiso calidad/tamaño para pipelines de inferencia.
- Procesamiento de documentos largos: con 256K de contexto en H100/H200/B200, puede resumir o extraer información de documentos extensos en coreano e inglés.
- Experimentación con steering de esfuerzo: los vectores de control permiten ajustar el comportamiento del modelo en capas intermedias, útil para investigación en control de activaciones.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización respecto al modelo original (no benchmarks de capacidad como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Check 33 ítems | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 | 95,23% | 0,009899 | 95,98% | 0,006364 | 96,16% | 32/33 | 0,0% | 0,0% |
| Q6_K | 25,84 GB | 0,017447 | 94,08% | 0,012158 | 95,77% | 0,008316 | 95,33% | 32/33 | 0,0% | 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31% | 0,014079 | 95,02% | 0,010392 | 94,72% | 32/33 | 0,0% | 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75% | 0,020167 | 93,59% | 0,016603 | 93,20% | 32/33 | 0,0% | 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48% | 0,020802 | 93,82% | 0,017451 | 93,37% | 32/33 | 0,0% | 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31% | 0,027501 | 92,31% | 0,027526 | 91,69% | 32/33 | 0,0% | 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43% | 0,039828 | 91,41% | 0,044974 | 89,75% | 32/33 | 0,0% | 0,0% |
| Q2_K | 13,14 GB | 0,280896 | 79,37% | 0,094192 | 86,43% | 0,125588 | 82,77% | 32/33 | 0,0% | 0,0% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 13,14 GB (Q2_K) hasta 30,69 GB (Q8_0), según la cuantización.
- GPU recomendadas según el autor:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_S con contexto 64K.
  - RTX 5090 (32 GB): Q6_K con contexto 64K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0 con contexto 256K.
  - H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0 con contexto 256K.
- Cabe en GPU consumer: sí, desde Q2_K (13,14 GB) en GPUs de 16 GB, hasta Q4_K_S (18,68 GB) en GPUs de 24 GB.
- Opciones de despliegue: exclusivamente llama.cpp, concretamente el fork krafton-ai/llama.cpp rama `raon-1-mini` (commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior), compilado con CUDA. No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad para comparar directamente con alternativas. La model card menciona "rivals" en BENCHMARKS.md pero no se incluyen en la información proporcionada. Se puede comparar con el modelo base:

| Modelo | Parámetros | Contexto | Licencia | Formato | Modificación |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored (este) | ~28,78B (MoE) | hasta 256K | Apache 2.0 | GGUF | Abliterated, cuantizado |
| KRAFTON/Raon-1-mini (base) | ~28,78B (MoE) | no disponible | Apache 2.0 | safetensors (presumible) | Ninguna |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La modificación "uncensored" elimina los mecanismos de rechazo, lo que puede generar contenido inapropiado, peligroso o ilegal; se recomienda encarecidamente aplicar filtros externos en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad para esta variante.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está garantizado.
- Requiere un fork específico de llama.cpp (krafton-ai/llama.cpp, rama `raon-1-mini`); no es compatible con llama.cpp estándar ni con otras herramientas de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" puede contravenir políticas de plataformas o normativas locales; el usuario asume la responsabilidad legal.
- No se dispone de información sobre sesgos del modelo base ni de la modificación.
- El contexto máximo de 256K solo es alcanzable con GPUs de 48 GB o más; en GPUs de 24 GB se limita a 64K según el autor.
- La model card indica que los archivos GGUF fueron reemplazados el 2026-12-07 para corregir metadatos (nombres de archivo en lugar de rutas); los pesos no cambiaron, pero conviene verificar la integridad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp/tree/raon-1-mini
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/NOTICE
