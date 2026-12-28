# hletrd/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una compilación de pesos cuantizados en formato GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B (revisión `4bc2b4050e6e`), publicado por hletrd en colaboración con Xylolabs Inc. La variante "Uncensored" se obtiene aplicando una proyección sin entrenamiento sobre el modelo de lenguaje para eliminar los rechazos (abliteration); el codificador visual no se modifica y se distribuye aparte como `mmproj-Muse-Glimmer-1.5-30B-Uncensored-Q8_0.gguf` (2,052 GB).

El modelo subyacente, desarrollado por Meta Superintelligence Labs y lanzado en diciembre de 2026, es un transformer causal denso de aproximadamente 29,6B parámetros con un codificador de percepción dedicado, diseñado para flujos agénticos y programación con énfasis en despliegue local eficiente. Soporta entradas nativas de imagen y vídeo, contexto de más de 1M de tokens y decodificación especulativa mediante el borrador DFlash-2 de Meta.

Este repositorio es relevante para desarrolladores que necesitan ejecutar un modelo multimodal de ~30B en hardware consumer o servidores modestos con llama.cpp, eligiendo entre doce cuantizaciones (de IQ2_XS a Q8_0) con métricas publicadas de divergencia KL y tasa de acierto frente al BF16 sin censura. El repositorio acumula 53.274 descargas y publica únicamente 1 like.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (perception encoder) |
| Parámetros totales | ~29,6B (27.854.794.240 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantización | IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (método imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual mmproj en Q8_0; BF16 completo en Xylolabs/Muse-Glimmer-1.5-30B-Uncensored |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de ~29,6B parámetros con un codificador de percepción integrado que permite entrada nativa de imagen y vídeo. Muse Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0 y, sin aumentar el tamaño del modelo, mejora las capacidades agénticas y de programación, la eficiencia del razonamiento (trazas más cortas y secuencias de llamadas a herramientas más concisas), el manejo de contexto largo (entrenamiento con contexto extendido para superar 1M de tokens) y la velocidad de inferencia local mediante destilación con conciencia de cuantización combinada con decodificación especulativa.

La variante sin censura elimina los rechazos del modelo de lenguaje mediante una proyección sin entrenamiento, conservando intacto el codificador visual. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye además un borrador de decodificación especulativa, `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` (1,697 GB), derivado del DFlash-2 drafter de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`), con tablas de selección de tokens en Q8_0.

## Capacidades

- Generación de texto y razonamiento con trazas más concisas que en la versión 1.0.
- Programación y tareas de codificación complejas, incluidas tareas agénticas multi-paso.
- Uso de herramientas (tool calling / function calling) con secuencias de llamadas más breves.
- Flujos agénticos y razonamiento multi-paso en contexto largo.
- Multimodalidad nativa: entradas de imagen y vídeo mediante el codificador de percepción.
- Modo de razonamiento (thinking) configurable; los benchmarks publicados se midieron con thinking desactivado.
- Decodificación especulativa compatible mediante el borrador DFlash-2 incluido.
- Comportamiento sin rechazos en el modelo de lenguaje gracias a la abliteración.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- **Asistente de programación local**: el modelo completa tareas de código y llamadas a herramientas en contexto de 1M+ tokens, lo que permite cargar repositorios completos en una sola ventana; la cuantización Q4_K_M (16,935 GB) cabe en GPU consumer de 24 GB junto con el proyector visual.
- **Agentes autónomos de múltiples pasos**: las secuencias de tool calling más concisas reducen el número de tokens generados por paso y, por tanto, la latencia y el coste computacional en bucles agénticos prolongados.
- **Análisis de documentos e imágenes**: el codificador de percepción nativo permite procesar capturas de pantalla, diagramas o vídeo dentro de un mismo flujo conversacional con llama-server.
- **Atención al cliente con contexto largo**: la ventana de 1M+ tokens permite mantener historiales extensos de conversaciones multi-turno y documentación de producto sin truncar.
- **Despliegue en hardware limitado**: las cuantizaciones IQ2_XS (8,714 GB) e IQ3_XXS (11,142 GB) permiten ejecutar un modelo de ~30B en equipos con poca VRAM, con pérdida medida y documentada (KL 0,389896 y 0,135105 respectivamente).
- **Generación creativa sin restricciones**: la eliminación de rechazos mediante abliteración encaja en aplicaciones de escritura creativa o investigación sobre comportamiento de modelos donde los filtros de seguridad del modelo original resultan limitantes.
- **Inferencia acelerada con decodificación especulativa**: el borrador DFlash-2 incluido (1,697 GB) puede añadirse a llama-server para aumentar el rendimiento en hardware compatible.

## Benchmarks y rendimiento

Evaluados en BF16, antes de la cuantización, con thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Uncensored | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

Métricas de cuantización frente al BF16 sin censura (WikiText-2, chat y texto reservado):

| Build | Tamaño (GB) | KL medio | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| IQ2_XS* | 8,714 | 0,389896 | 76,28% | 6/7 |
| IQ2_S* | 9,131 | 0,311260 | 78,78% | 5/7 |
| IQ2_M* | 9,845 | 0,228575 | 81,98% | 7/7 |
| IQ3_XXS* | 11,142 | 0,135105 | 86,22% | 7/7 |
| IQ3_S* | 12,524 | 0,081107 | 89,30% | 7/7 |
| Q3_K_M* | 13,681 | 0,080435 | 89,06% | 7/7 |
| IQ4_XS* | 15,218 | 0,030929 | 93,35% | 7/7 |
| Q4_K_S | 16,134 | 0,025548 | 94,07% | 7/7 |
| Q4_K_M | 16,935 | 0,022803 | 94,48% | 7/7 |
| Q5_K_M | 19,811 | 0,007340 | 96,88% | 7/7 |
| Q6_K | 22,867 | 0,003297 | 97,99% | 7/7 |
| Q8_0 | 29,613 | 0,001174 | 98,78% | 7/7 |

*Cuantizaciones por debajo de 4,5 bpw, destinadas a entornos con memoria limitada. Las tasas de aceptación de la decodificación especulativa y los ajustes de evaluación están en BENCHMARKS.md.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre ~9 GB (IQ2_XS) y ~30 GB (Q8_0) solo para pesos; añadir unos 2 GB del proyector visual mmproj Q8_0 (2,052 GB) y el borrador DFlash-2 (1,697 GB) si se usa decodificación especulativa, más la caché KV asociada al contexto.
- **GPU recomendadas**: no se especifican modelos concretos en la información disponible; el modelo está orientado al despliegue local en hardware consumer compatible con llama.cpp.
- **Compatibilidad con GPU consumer**: Q4_K_M (16,935 GB) más el proyector visual cabe holgadamente en tarjetas de 24 GB (por ejemplo, RTX 4090) si se reserva espacio para la caché KV; las cuantizaciones inferiores a 16 GB permiten configuraciones con GPU de 12-16 GB.
- **Opciones de despliegue**: llama.cpp (librería declarada), llama-server con `-hf`, `-ngl 99 -fa on --jinja`; decodificación especulativa mediante `--spec-draft-model`, `--spec-type draft-dflash2` y `--spec-draft-n-max 7`. El repositorio no declara compatibilidad con otros motores.
- **Latencia y throughput**: no disponibles en la información proporcionada, salvo la existencia de tasas de aceptación del borrador DFlash-2 en BENCHMARKS.md.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~29,6B | 1M+ tokens | Apache-2.0 | GGUF en llama.cpp; BF16 en Xylolabs |
| meta-models/Muse-Glimmer-1.5-30B (original) | ~29,6B | 1M+ tokens | Apache-2.0 | BF16 y colección Muse Glimmer 1.5 |
| Otros modelos cuantizados de ~30B | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de otros desarrolladores con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- **Sesgos**: no disponibles en la información proporcionada; la eliminación de rechazos puede alterar el equilibrio de respuestas y su calidad en dominios sensibles.
- **Riesgo de alucinación**: no se publican tasas; los benchmarks muestran una ligera caída del modelo sin censura respecto al original en MMLU (84,72% a 83,96%), GSM8K (94,62% a 94,24%), ARC-Challenge (70,99% a 69,97%) y HellaSwag (85,07% a 84,33%), y una mejora en IFEval (70,61% a 73,01%).
- **Modelo sin censura**: la ablación por proyección sin entrenamiento elimina los rechazos del modelo de lenguaje, por lo que el operador debe añadir sus propias salvaguardas en producción; el proyector visual no se modifica.
- **Idiomas**: la lista de idiomas soportados no está disponible, por lo que conviene validar el rendimiento multilingüe antes de desplegarlo.
- **Compatibilidad de motores**: la propia model card advierte de que el soporte nativo de Muse Glimmer 1.5 aún no está integrado en los motores ascendentes; hasta que llegue, debe seguirse la guía GETTING_STARTED del modelo original.
- **Decodificación especulativa**: la salida con greedy puede diferir de la decodificación normal porque los logits del modelo objetivo cambian con el tamaño de lote.
- **Licencia**: Apache-2.0, igual que el modelo original; los archivos USAGE_POLICY.md y NOTICE deben revisarse antes de uso comercial. Copyright de 2026 de Jiyong Youn (hletrd) y Xylolabs Inc.
- **Cuantizaciones de baja precisión**: las builds marcadas por debajo de 4,5 bpw presentan divergencia KL significativa (hasta 0,389896 en IQ2_XS) y no son adecuadas para tareas sensibles a la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos BF16 sin censura: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio GGUF de referencia: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Documentos del repositorio: BENCHMARKS.md, LICENSE, USAGE_POLICY.md, NOTICE, accuracy-by-size.csv
- Papers referenciados por etiquetas: arxiv:2504.13181, arxiv:2609.19969
