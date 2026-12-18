# mradermacher/MultiFusion-Prototype-26B-A4B-i1-GGUF

## Resumen

MultiFusion-Prototype-26B-A4B-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base EldritchLabs/MultiFusion-Prototype-26B-A4B, un modelo de tipo mixture-of-experts (MoE) orientado a escritura creativa, narrativa y roleplay. El modelo base procede de un merge experimental (mergekit-exp) con arquitectura derivada de la familia Gemma, con 25.971.339.550 parámetros totales y una nomenclatura "26B-A4B" que indica aproximadamente 26 000 millones de parámetros totales con unos 4 000 millones activos por token.

El modelo está especializado en generación de ficción en inglés: historias, tramas, sub-tramas, continuaciones de escena, terror, romance, ciencia ficción y roleplay, con un sesgo explícito hacia contenido sin censura ("uncensored", "swearing", "dark writing"). La licencia es Apache 2.0, lo que facilita su uso comercial, y el repositorio ofrece un amplio abanico de cuantizaciones con imatrix (desde IQ1_S de 8,6 GB hasta Q5_K_S de 18,6 GB y superiores) para adaptarse a distintos presupuestos de VRAM.

La relevancia actual reside en que combina un modelo MoE de tamaño medio-grande con cuantizaciones agresivas que permiten ejecutarlo en GPUs de consumo, algo atractivo para creadores de contenido, desarrolladores de aplicaciones de escritura asistida y proyectos de roleplay local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), derivada de Gemma (tags: gemma, gemma4, moe, merge) |
| Parametros totales | 25.971.339.550 |
| Parametros activos | ~4B (según nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base es un merge experimental realizado con mergekit-exp sobre arquitectura Gemma con capas MoE ("moe_della", "dense" en los tags). La nomenclatura "26B-A4B" sugiere 26 000 millones de parámetros totales con aproximadamente 4 000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Los tags indican que el modelo proviene de una fusión de modelos orientados a escritura creativa, con especialización en narrativa de género (terror, romance, ciencia ficción, suspense) y roleplay.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio de cuantizaciones no incluye detalles de entrenamiento del modelo base. El autor de las cuantizaciones (mradermacher) aplica cuantización con imatrix (importance matrix) para preservar la calidad en niveles bajos de bits, y ofrece tanto cuantizaciones estáticas (repositorio MultiFusion-Prototype-26B-A4B-GGUF) como dinámicas i1 (este repositorio). Se menciona que es un modelo de visión, con archivos mmproj en el repositorio estático.

## Capacidades

- Generación de texto creativo en inglés: ficción, relatos cortos, novelas, guiones.
- Generación de tramas y sub-tramas ("plot generation", "sub-plot generation").
- Continuación de escenas ("scene continue") y escritura vívida ("vivid writing", "vivid prosing").
- Roleplay y conversación multi-turno con personajes.
- Escritura de género: terror, romance, ciencia ficción, suspense.
- Escritura sin censura ("uncensored", "swearing", "dark writing").
- Capacidades de visión (según la model card, es un modelo de visión con archivos mmproj).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Asistente de escritura de ficción: el modelo puede generar y continuar escenas narrativas con un estilo vívido, manteniendo coherencia de trama y personajes en inglés, adecuado para autores que buscan borradores rápidos o ideas de trama.
- Generación de tramas y sub-tramas para guionistas: permite producir esquemas argumentales, giros y subtramas de género (terror, suspense, romance) que luego el autor refina.
- Roleplay interactivo local: con cuantizaciones Q4_K_M (17,3 GB) o IQ4_XS (14,4 GB) puede ejecutarse en GPUs de consumo para sesiones de roleplay con personajes consistentes, sin depender de APIs externas.
- Plataformas de escritura colaborativa: integrado vía llama.cpp o Ollama, sirve como motor de sugerencias de continuación de escena en aplicaciones de escritura.
- Prototipado de narrativa ramificada para videojuegos: genera descripciones de escenas y diálogos de personajes en inglés para juegos narrativos o visual novels.
- Investigación en merges MoE: el modelo sirve como caso de estudio de mergekit-exp y cuantización imatrix para evaluar cómo se degrada la calidad creativa en cuantizaciones IQ1–IQ3.
- Generación de contenido de terror y ficción oscura: su sesgo "uncensored" lo hace adecuado para proyectos que requieren lenguaje explícito o temas oscuros sin filtros, con la responsabilidad legal correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ1_S ~8,6 GB; IQ2_M ~10,8 GB; IQ3_S ~12,6 GB; IQ4_XS ~14,4 GB; Q4_K_M ~17,3 GB; Q5_K_S ~18,6 GB (más overhead de contexto KV cache).
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, GPU con 24 GB de VRAM (RTX 4090, RTX 3090) o superiores; para cuantizaciones IQ2/IQ3, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080) con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q4_K_M; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y otros motores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI si se dispone de los pesos en safetensors.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~4B activos, se espera un throughput notablemente superior a un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MultiFusion-Prototype-26B-A4B (este) | ~26B totales, ~4B activos (MoE) | no disponible | Apache 2.0 | GGUF (mradermacher), base en HF |
| Gemma 2 27B | 27B densos | 8K | Gemma Terms | HF, GGUF |
| Mixtral 8x7B | 46,7B totales, ~12,9B activos | 32K | Apache 2.0 | HF, GGUF |
| Qwen2.5 14B | 14B densos | 128K | Apache 2.0 | HF, GGUF |

La comparativa es aproximada: el modelo base es un merge experimental de la familia Gemma con capas MoE, por lo que su comportamiento en benchmarks no está documentado y no puede compararse numéricamente con los anteriores.

## Limitaciones y advertencias

- Modelo especializado en inglés: no se documenta soporte multilingüe; el rendimiento en castellano es incierto.
- Contenido sin censura: los tags "uncensored", "swearing" y "dark writing" implican que puede generar contenido explícito o sensible; requiere moderación en aplicaciones de producción.
- Riesgo de alucinación: al ser un modelo de escritura creativa, no está orientado a precisión factual; no debe usarse como fuente de datos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es un merge experimental sin garantías de calidad ni soporte.
- Longitud de contexto no documentada: limita el diseño de aplicaciones que requieran ventanas largas.
- Es un prototipo ("Prototype" en el nombre) y un merge experimental: puede presentar inconsistencias de calidad frente a modelos oficiales.
- Las cuantizaciones IQ1 e IQ2 tienen calidad degradada según las notas del propio autor ("for the desperate", "very low quality").
- El repositorio ocupa 309 GB por incluir todas las cuantizaciones; la descarga debe hacerse archivo por archivo.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/MultiFusion-Prototype-26B-A4B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/MultiFusion-Prototype-26B-A4B-GGUF
- Modelo base: https://huggingface.co/EldritchLabs/MultiFusion-Prototype-26B-A4B
- Página de resumen de descargas: https://hf.tst.eu/model#MultiFusion-Prototype-26B-A4B-i1-GGUF
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
