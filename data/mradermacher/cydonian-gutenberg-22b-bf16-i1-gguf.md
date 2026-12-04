# mradermacher/Cydonian-Gutenberg-22B-bf16-i1-GGUF

## Resumen

Cydonian-Gutenberg-22B-bf16-i1-GGUF es una reedición en formato GGUF del modelo Cydonian-Gutenberg-22B-bf16, publicada por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una conversión a cuantización GGUF (con variantes ponderadas por matriz de importancia, imatrix) del modelo original alojado en el repositorio Yrkelia/Cydonian-Gutenberg-22B-bf16. El modelo base cuenta con 22.247.282.688 parámetros (aproximadamente 22,2 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio-grande orientados a uso conversacional.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 22B en hardware de consumo mediante cuantizaciones de 1 a 6 bits, algo imposible con los pesos en bf16 originales (que ocuparían unos 44 GB). El repositorio incluye un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K), lo que facilita el despliegue en GPUs con VRAM limitada o incluso en CPU mediante llama.cpp.

No obstante, la información pública disponible es muy escasa: no se especifican licencia, idiomas, arquitectura detallada ni datos de entrenamiento del modelo base. Esta ficha refleja únicamente lo que puede verificarse a partir de los metadatos y la model card del repositorio, marcando explícitamente como "no disponible" todo aquello que no se ha podido confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, presumiblemente decoder-only; no confirmado) |
| Parametros totales | 22.247.282.688 (~22,2 B) |
| Parametros activos | no aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 31,0 GB); el modelo base esta en bf16 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Cydonian-Gutenberg-22B-bf16. Por el nombre y el tamaño (22B) se trata presumiblemente de un transformer decoder-only de la familia de modelos de lenguaje conversacionales, pero no se confirma en la documentación disponible. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: el repositorio de mradermacher aplica cuantizaciones GGUF ponderadas mediante imatrix (matriz de importancia), una técnica que asigna precisión de forma no uniforme a los tensores según su relevancia para la perplejidad del modelo. Esto permite que las cuantizaciones de baja precisión (por ejemplo IQ1_S o IQ2_XXS) conserven mejor la calidad que una cuantización uniforme equivalente. La conversión se realizó desde el formato Hugging Face (convert_type: hf), con salida en GGUF y cuantización de tensores habilitada.

## Capacidades

- Generación de texto conversacional: el tag "conversational" sugiere un modelo afinado para diálogo multi-turno, aunque no se detalla el formato de prompt.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante infraestructura compatible con la API de Hugging Face (por ejemplo, Text Generation Inference o endpoints de inferencia).
- Ejecución local mediante llama.cpp y derivados (Ollama, LM Studio) gracias al formato GGUF.
- No se documentan capacidades de visión, audio, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue local en estación de trabajo: con cuantizaciones Q4_K_M o Q5_K_M (aproximadamente 13-16 GB) el modelo cabe en una GPU de 24 GB como la RTX 4090, permitiendo un asistente conversacional privado sin dependencia de la nube.
- Prototipado de chatbots: el tamaño de 22B ofrece más capacidad que modelos de 7-8B para mantener coherencia en conversaciones largas, y las cuantizaciones IQ2/IQ3 permiten probarlo en GPUs de 12-16 GB.
- Servicio de inferencia con vLLM o TGI: aunque el repo es GGUF, el modelo base en bf16 puede servirse con estos motores si se dispone de una A100 80 GB o dos GPUs de 24 GB en paralelo.
- Investigación sobre cuantización: la disponibilidad de 24 variantes de cuantización (desde IQ1_S hasta Q6_K) lo convierte en un caso útil para estudiar la degradación de calidad según la precisión, comparando perplejidad y salidas entre variantes.
- Evaluación de modelos comunitarios: útil para quienes quieran comparar el comportamiento de un modelo de 22B afinado conversacionalmente frente a alternativas como Mistral Small o Qwen 2.5 32B.
- Ejecución en CPU: las variantes Q4_0 y Q4_1, junto con las de menor tamaño, permiten inferencia en CPU con llama.cpp, adecuada para entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, pesos aproximados):
  - IQ1_S: ~5-6 GB
  - IQ2_XXS / IQ2_XS: ~7-8 GB
  - Q3_K_M / IQ3_M: ~10-11 GB
  - Q4_K_M / IQ4_XS: ~13-14 GB
  - Q5_K_M: ~15-16 GB
  - Q6_K: ~18-19 GB
  - bf16 (modelo base): ~44 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con comodidad; RTX 3090/4080 (16-24 GB) para Q3-Q4; A100 40/80 GB o H100 para bf16 y Q6_K con contexto largo.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB con cuantizaciones IQ2/IQ3, y con holgura en RTX 4090 con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; para el modelo base bf16, vLLM o TGI.
- Latencia y throughput: no disponibles (dependen del hardware y la cuantización; no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cydonian-Gutenberg-22B (este) | 22,2 B | no disponible | no disponible | GGUF, bf16 | Modelo comunitario; datos de entrenamiento no publicados |
| Mistral Small 22B | 22 B | 32k-128k (según versión) | Apache 2.0 (versiones recientes) | safetensors, GGUF | Referencia consolidada en el rango 22B, con benchmarks publicados |
| Qwen2.5 32B | 32,5 B | 32k-128k | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Mayor tamaño y contexto documentado; ecosistema amplio |
| Gemma 2 27B | 27 B | 8k | Gemma license | safetensors, GGUF | Alternativa de Google con licencia restrictiva para algunos usos |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo Cydonian-Gutenberg-22B que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite uso comercial; es imprescindible contactar con el autor del modelo base (Yrkelia) antes de usarlo en producción.
- Idiomas no documentados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad; el modelo podría tener un rendimiento inferior a modelos consolidados del mismo tamaño.
- Riesgo de alucinación: inherente a los modelos de lenguaje, agravado por la falta de documentación sobre el entrenamiento y la alineación.
- Las cuantizaciones de 1-2 bits (IQ1_S, IQ2_XXS) degradan notablemente la coherencia; no se recomiendan para producción.
- Contexto desconocido: no se puede planificar el uso en escenarios que requieran ventanas largas sin verificar el límite real.
- Modelo comunitario con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad ni informes de uso.
- El repositorio solo contiene pesos GGUF; para fine-tuning o evaluación con frameworks estándar se necesita el modelo base en bf16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cydonian-Gutenberg-22B-bf16-i1-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Cydonian-Gutenberg-22B-bf16
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
