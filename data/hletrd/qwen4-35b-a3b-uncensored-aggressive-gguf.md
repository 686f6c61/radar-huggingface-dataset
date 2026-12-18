# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario hletrd. El modelo base es un transformer causal multimodal (lenguaje y visión) con arquitectura MoE híbrida de atención lineal y atención dispersa, 35.000 millones de parámetros totales con 3.000 millones activos, más una tabla de embeddings n-gram de 20.000 millones de parámetros y 2.000 millones adicionales para decodificación especulativa MTP. El contexto nativo alcanza 1.000.000 de tokens.

La variante de hletrd aplica una abliteración agresiva en tres pasadas de ortogonalización ortogonal preservadora de norma sobre las capas 4 a 39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y el codificador de visión. Según la model card, la tasa de rechazo en HarmBench-200 baja del 97,5 % al 0,0 %, con una divergencia KL media de 0,1617 frente al modelo base.

El repositorio incluye cuantizaciones desde Q8_0 hasta IQ1_S, ficheros mmproj para visión, matriz de importancia (imatrix) y borradores MTP para decodificación especulativa nativa en llama.cpp. Es relevante para desarrolladores que necesitan desplegar un modelo multimodal de gran contexto en hardware local o autoalojado sin las restricciones de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE híbrido (atención lineal + atención dispersa) con codificador de visión y embeddings n-gram |
| Parametros totales | 35B en el LM (más 20B de embeddings n-gram y 2B de MTP); 55.518.065.792 parámetros en los pesos completos según metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XXS, IQ1_S; mmproj en BF16 y Q8_0; MTP drafters en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix), más ficheros mmproj y MTP compatibles con llama.cpp |

Datos adicionales del modelo base: dimensión oculta de 2048, vocabulario de 248.320 tokens (con padding) y tabla de embeddings n-gram de 10.000.000 de entradas (bigramas y trigramas).

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina una arquitectura MoE de 35B parámetros totales con 3B activos y una hibridación de atención lineal y atención dispersa. Esta combinación reduce el coste de caché KV y acelera la inferencia en secuencias largas, permitiendo un contexto nativo de 1.000.000 de tokens. Además, incorpora una tabla de embeddings n-gram de 20B parámetros que mejora la calidad del modelo sin coste computacional ni de memoria adicional en el acelerador, y un módulo MTP (multi-token prediction) de 2B parámetros que habilita decodificación especulativa nativa.

El proceso de entrenamiento incluyó preentrenamiento y postentrenamiento, con foco declarado en capacidades agénticas de largo alcance, eficiencia de tokens y tareas de desarrollo de software (frontend, modelado 3D, desarrollo de videojuegos). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO.

La modificación de hletrd (abliteración v4) consiste en tres pasadas de ortogonalización ortogonal preservadora de norma sobre las capas 4 a 39, con rango 12 y 108 tensores afectados. Las capas de embeddings, la tabla PLE y el codificador de visión no se modificaron. La model card reporta una tasa de rechazo del 0,0 % en HarmBench-200 (0/200), 0,0 % en rechazo de pensamiento (frente al 96,7 % del base) y 0,0 % en rechazo seguro de XSTest/Alpaca, con una divergencia KL media de 0,1617 frente al modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.000.000 de tokens.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con codificador de visión intacto tras la abliteración.
- Capacidades agénticas de largo alcance: la model card del base destaca mejoras en tareas que requieren entrega sostenida de trabajo.
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados y respuestas más concisas según la documentación del base.
- Decodificación especulativa nativa mediante MTP, con borradores en BF16, Q8_0 y Q4_K_M.
- Generación de código, incluyendo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Compatibilidad con llama.cpp, vLLM, SGLang, TokenSpeed y Transformers (el modelo base; las GGUF son para llama.cpp).
- Soporte de cuantización con imatrix para minimizar la pérdida de precisión en cuantizaciones bajas.

## Casos de uso

- Asistencia agéntica de largo alcance: el contexto de 1.000.000 de tokens permite mantener el estado de tareas complejas de múltiples pasos sin truncar el historial, adecuado para automatizaciones que requieren memoria de trabajo extensa.
- Desarrollo de código en producción: el modelo base está optimizado para frontend, modelado 3D y videojuegos con herramientas profesionales; puede integrarse en pipelines de generación de código con contexto de repositorio completo.
- Procesamiento de documentos extensos con visión: la combinación de codificador de visión y contexto de 1M tokens permite analizar informes, planos o capturas de pantalla junto con texto de referencia largo.
- Despliegue local en hardware con memoria limitada: las cuantizaciones IQ2_XXS (23,39 GB) e IQ1_S (21,27 GB) permiten ejecutar el modelo en equipos con 24 GB de VRAM o RAM, a costa de mayor divergencia KL (0,27 y 0,44 respectivamente).
- Servicio de chat sin restricciones de rechazo: la abliteración elimina las negativas del modelo base en HarmBench-200, útil en entornos de investigación que necesitan respuestas sin filtros de seguridad.
- Evaluación de cuantizaciones: el repositorio incluye tablas de divergencia KL y acuerdo top-1 por tamaño, útil para investigadores que comparan el impacto de la cuantización en modelos MoE multimodales.
- Inferencia acelerada con decodificación especulativa: los borradores MTP permiten reducir la latencia en llama.cpp con `--spec-type draft-mtp`, adecuado para aplicaciones interactivas.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL frente al modelo abliterado en BF16 (contexto 512, `-ngl 99`) sobre WikiText-2 (80 muestras), chat (40) y texto reservado (40):

| Cuantizacion | Tamano | KL media | Wiki / Chat / Reservado | Ans |
|---|---:|---:|---|---:|
| Q8_0 | 59,08 GB | 0,028030 | 0,0286 / 0,0220 / 0,0334 | 7/7 |
| Q6_K | 51,30 GB | 0,029535 | 0,0298 / 0,0233 / 0,0355 | 7/7 |
| Q5_K_M | 42,37 GB | 0,034530 | 0,0348 / 0,0254 / 0,0434 | 7/7 |
| Q4_K_M | 35,17 GB | 0,046190 | 0,0452 / 0,0329 / 0,0604 | 7/7 |
| IQ4_XS | 32,03 GB | 0,059591 | 0,0591 / 0,0392 / 0,0805 | 7/7 |
| Q3_K_M | 30,88 GB | 0,072424 | 0,0742 / 0,0494 / 0,0937 | 7/7 |
| IQ2_XXS | 23,39 GB | 0,270330 | 0,2962 / 0,1790 / 0,3358 | 7/7 |
| IQ1_S | 21,27 GB | 0,441079 | 0,4854 / 0,2961 / 0,5417 | 7/7 |

Las cuantizaciones por debajo de 4,5 bits por peso están destinadas a entornos con memoria limitada. La model card remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para resultados top-1 y de MTP. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: desde 21,27 GB (IQ1_S) hasta 59,08 GB (Q8_0). Con `--lazy-mode auto`, la tabla PLE de 20B permanece en disco, reduciendo el uso de RAM en aproximadamente 11-13 GB.
- GPU recomendadas: no disponibles de forma explícita en la información. Por tamaño de pesos, las cuantizaciones Q4_K_M (35,17 GB) e inferiores requieren GPU de 48 GB o más (A6000, A100 80GB, H100) o reparto entre GPU y RAM; Q8_0 (59,08 GB) requiere 64 GB o más de memoria total.
- GPU de consumo: las cuantizaciones IQ2_XXS (23,39 GB) e IQ1_S (21,27 GB) caben en tarjetas de 24 GB (RTX 3090, RTX 4090) con margen ajustado; Q3_K_M (30,88 GB) e IQ4_XS (32,03 GB) requieren 32 GB o reparto con RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `-hf` para descarga directa, mmproj para visión y MTP para decodificación especulativa. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero las GGUF de este repositorio están orientadas a llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-GGUF | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | GGUF en Hugging Face | Abliterado, multimodal, cuantizaciones de 21 a 59 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | Pesos originales en Hugging Face | Sin abliterar; rechazo del 97,5 % en HarmBench-200 |
| Qwen4-Max | No disponible | No disponible | No disponible | Blog de Qwen | Modelo insignia ultra-disperso para aplicaciones agénticas de largo alcance |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base (0,0 % en HarmBench-200), lo que implica que el modelo puede generar contenido dañino o inapropiado sin filtros; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- La divergencia KL de 0,1617 frente al base indica degradación de la calidad respecto al modelo original, aunque la model card no detalla el impacto por tarea.
- Las cuantizaciones por debajo de 4,5 bits (IQ4_XS, Q3_K_M, IQ2_XXS, IQ1_S) presentan divergencias KL significativamente mayores (0,06 a 0,44), con posible pérdida de precisión en tareas sensibles.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la modificación deben cumplir las condiciones de atribución de Apache 2.0 (ficheros `LICENSE` y `NOTICE`).
- El tamaño del repositorio (304,5 GB) y el requisito de memoria para las cuantizaciones altas limitan el despliegue a infraestructura con recursos considerables.
- La model card no documenta sesgos conocidos ni riesgos de alucinación específicos.
- El pipeline `image-text-to-text` requiere el fichero mmproj correspondiente para el procesamiento de imágenes; sin él, el modelo solo procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Ficheros de referencia en el repositorio: `BENCHMARKS.md`, `accuracy-by-size.csv`, `LICENSE`, `NOTICE`
