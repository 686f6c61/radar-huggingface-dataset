# mradermacher/Velary-2.0-alpha-Aurum-2.6B-i1-GGUF

## Resumen

Velary-2.0-alpha-Aurum-2.6B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Velary-2.0-alpha-Aurum-2.6B, un modelo de lenguaje denso de aproximadamente 2.700 millones de parámetros desarrollado por AuroraSystem. La cuantización ha sido realizada por mradermacher aplicando el método i1 (imatrix) sobre los pesos originales en safetensors, generando un conjunto de archivos que van desde 0,8 GB hasta 2,3 GB según el nivel de compresión. El modelo se distribuye bajo la licencia LFM 1.0, heredada del modelo base de LiquidAI sobre el que se construye.

El modelo está etiquetado como bilingüe inglés-ruso, con capacidades de razonamiento y conversación, y pertenece a la familia arquitectónica LFM2 de Liquid. Su tamaño compacto lo hace adecuado para despliegue en hardware de consumo, y la disponibilidad de cuantizaciones IQ permite ajustar el equilibrio entre calidad y requisitos de memoria. La versión es un alfa, lo que implica que puede presentar inestabilidades propias de una fase temprana de desarrollo.

La relevancia de esta ficha radica en que combina un modelo base relativamente pequeño con un ecosistema de cuantizaciones amplio, lo que facilita su evaluación en entornos con recursos limitados. No obstante, la información pública disponible sobre el modelo base es escasa, y no se han publicado resultados de benchmarks en la documentación accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (dense, segun tags del modelo) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, ru |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia LFM2 de Liquid, etiquetada como densa en los tags del repositorio. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismo de atención ni sobre la composición del dataset de entrenamiento en la información proporcionada. El modelo base se distribuye en formato safetensors y esta versión ha sido convertida a GGUF mediante el pipeline de mradermacher, aplicando cuantización con imatrix (i1) para mejorar la calidad de los cuantizados de baja precisión.

No se han publicado detalles sobre el proceso de alineación (RLHF, DPO) ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal en la documentación accesible. El modelo se presenta como un alfa, lo que sugiere que el entrenamiento y la alineación pueden estar en una fase temprana.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento (etiquetado como "reasoning" en los tags).
- Capacidades bilingües limitadas a en y ru.
- No se ha confirmado soporte de tool calling ni function calling.
- No se ha confirmado soporte de agentes ni razonamiento multi-paso.
- No se ha confirmado soporte de visión, audio ni otras modalidades.
- No se ha confirmado la existencia de un modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Evaluación de modelos compactos en hardware de consumo: gracias a sus cuantizaciones de 0,8 a 2,3 GB, se puede desplegar en GPUs de gama media y probar su comportamiento conversacional en inglés y ruso sin necesidad de infraestructura dedicada.
- Prototipado de asistentes bilingües en ruso e inglés: el modelo puede emplearse para generar respuestas conversacionales en ambos idiomas en fases de validación de producto, aunque su naturaleza alfa exige supervisión humana.
- Investigación sobre cuantización: la disponibilidad de 24 variantes de cuantización permite estudiar la degradación de calidad entre IQ1 e IQ6 en un modelo de 2,6B, útil para trabajos académicos sobre compresión.
- Despliegue en entornos con memoria limitada: las variantes IQ2 e IQ3 caben en GPUs con 2-4 GB de VRAM, lo que permite ejecutar el modelo en portátiles y dispositivos de borde para tareas de generación de texto breve.
- Generación de texto en aplicaciones de escritorio: mediante llama.cpp u Ollama, el modelo puede integrarse en herramientas locales de escritura o resumen en inglés y ruso, con latencia baja gracias a su tamaño reducido.
- Filtrado y clasificación de texto: el modelo puede utilizarse para tareas de etiquetado o moderación en ruso e inglés, aunque la falta de benchmarks hace recomendable una validación previa contra un conjunto de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB para cuantizaciones IQ1-IQ2; 1,5-2,0 GB para IQ3-Q4; 2,0-2,5 GB para Q5-Q6.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para las variantes de mayor calidad; RTX 3060, RTX 4060, RTX 4090 y A100 son compatibles, aunque el modelo no aprovecha GPUs de gama alta por su tamaño reducido.
- Cabe en GPU de consumo: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 y superiores, así como en iGPUs con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; también es posible usar transformers con los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Velary-2.0-alpha-Aurum-2.6B-i1-GGUF | 2,70B | no disponible | lfm1.0 | GGUF | Modelo alfa bilingüe en/ru |
| Qwen2.5-3B | 3,09B | 32.768 | Apache 2.0 | safetensors, GGUF | Multilingüe amplio, benchmarks públicos |
| Llama-3.2-3B | 3,21B | 131.072 | Llama 3.2 Community | safetensors, GGUF | Multilingüe, ecosistema amplio |
| Gemma-2-2B | 2,61B | 8.192 | Gemma Terms | safetensors, GGUF | Multilingüe, benchmarks públicos |

La comparativa se basa en datos públicos de los modelos alternativos; para Velary no se dispone de contexto ni benchmarks verificables, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias

- Modelo en fase alfa: puede presentar inestabilidades, respuestas incoherentes o comportamientos no documentados.
- Idiomas limitados a inglés y ruso; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que no es posible verificar su calidad frente a alternativas.
- Riesgo de alucinación inherente a modelos de este tamaño, agravado por la falta de documentación sobre el entrenamiento.
- Sesgos desconocidos: no se ha documentado la composición del dataset ni los procesos de alineación.
- Licencia LFM 1.0: es necesario revisar los términos del enlace de licencia para uso comercial, ya que puede imponer restricciones adicionales.
- No se ha confirmado soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Las cuantizaciones IQ1 e IQ2 pueden degradar significativamente la calidad; se recomienda IQ3 o superior para uso práctico.

## Enlaces

- [Hugging Face: mradermacher/Velary-2.0-alpha-Aurum-2.6B-i1-GGUF](https://huggingface.co/mradermacher/Velary-2.0-alpha-Aurum-2.6B-i1-GGUF)
- [Modelo base: AuroraSystem/Velary-2.0-alpha-Aurum-2.6B](https://huggingface.co/AuroraSystem/Velary-2.0-alpha-Aurum-2.6B)
- [Cuantizaciones estáticas: mradermacher/Velary-2.0-alpha-Aurum-2.6B-GGUF](https://huggingface.co/mradermacher/Velary-2.0-alpha-Aurum-2.6B-GGUF)
- [Página de resumen de descargas](https://hf.tst.eu/model#Velary-2.0-alpha-Aurum-2.6B-i1-GGUF)
- [Licencia LFM 1.0](https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE)
- [README de referencia para uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
