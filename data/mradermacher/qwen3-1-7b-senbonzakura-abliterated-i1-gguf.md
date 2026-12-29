# mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF

## Resumen
Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF es una recolección de cuantizaciones GGUF, generadas por mradermacher, de una variante "abliterada" del modelo Qwen3-1.7B. El modelo base (senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated) es un derivado del Qwen3-1.7B al que se le ha aplicado una técnica de "abliteration": una modificación de los pesos de atención/salida para eliminar parcialmente los mecanismos de rechazo y filtrado, produciendo un modelo de chat menos restrictivo (uncensored/decensored).

Se trata de un transformer denso de 1,7 mil millones de parámetros con estructura Qwen3, pensado para ejecución local en hardware modesto y para flujos conversacionales sin las negativas habituales de un modelo con alineación estándar. Esta repositoria ofrece las cuantizaciones "weighted/imatrix" (prefijo i1) de mradermacher, desde IQ1_S (0,7 GB) hasta Q5_K_S (1,5 GB), útiles para equipos con poca memoria.

Su relevancia actual radica en el interés de la comunidad por modelos pequeños, sin censura y desplegables en portátiles o GPUs de gama media, con soporte de chat y razonamiento, y compatibilidad con llama.cpp y Ollama. La licencia Apache-2.0 se hereda del Qwen3 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (abliterado) |
| Parametros totales | 2.031.739.904 (≈2,03 B; packaging "1.7B" comercial) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S (y otros listados en el repo) |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento
El modelo base Senbonzakura-Abliterated deriva de Qwen3-1.7B, un transformer decoder-only denso con embeddings compartidos y atención con GQA (Grouped Query Attention) y tokenizador Qwen. Sobre esa arquitectura, la variante "abliterated" aplica ediciones en los pesos de matriz de salida y de proyección de atención para reducir la dirección latente asociada a rechazos ("safety direction"), práctica habitual en la comunidad para obtener modelos sin filtros.

No se dispone de datos específicos sobre el proceso de entrenamiento adicional (tokens usados, dataset, RLHF/DPO) ni sobre el detalle exacto de la abliteración (número de capas intervenidas, método: orthogonalization o difference vectors). El repo de cuantización no publica esa información; se recomienda consultar el repo base del modelo.

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento y modos de "pensar" activados mediante las etiquetas `think` nativas de la familia Qwen3.
- Generación de código y matemáticas básicas (capacidad inherente de Qwen3-1.7B).
- Menor tasa de negativas y filtros que el modelo Qwen3 alineado (característica principal de la variante).
- Soporte de chat multi-turno.
- No se documenta explícitamente tool calling ni function calling en la información del repo (probable heredado de Qwen3, pero no confirmado).
- Capacidades multilingües no documentadas; la etiqueta del repo indica únicamente inglés.

## Casos de uso
- Generación narrativa y creativa sin censura en local: el modelo, al no rechazar peticiones habituales de un modelo alineado, permite escribir ficción con temas sensibles en equipos personales con 2 GB de VRAM o menos.
- Chat de asistente personal en portátiles sin GPU dedicada: las cuantizaciones Q2_K o IQ3 permiten ejecutar el modelo en CPU con pocos GB de RAM (en torno a 2-4 GB) manteniendo respuestas coherentes.
- Prototipado de ideas de investigación sobre alineación y abliteración: permite comparar el comportamiento del modelo original frente al abliterado en tareas de evaluación (p. ej., estudio de tasas de rechazo).
- Desarrollo de personajes virtuales o bots con voz propia: un modelo pequeño y sin filtros resulta adecuado para juegos interactivos y demos en local.
- Experimentación con llama.cpp y Ollama/llm.fit: las cuantizaciones i1 (weighted/imatrix) sirven como bancos de pruebas para comparar calidad entre niveles de compresión en modelos pequeños.
- Generación de código y snippets en contextos personales sin la política de rechazo de un modelo alineado, con la salvedad de que a 1,7B la calidad de código es limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre 0,7 GB (IQ1_S) y 1,5 GB (Q5_K_S) solo para pesos; sumar KV cache y overhead de contexto (típicamente 0,5-1 GB adicionales según contexto).
- GPU recomendadas: cualquier GPU consumer con ≥3 GB de VRAM es suficiente; RTX 3050, GTX 1650, RTX 3060 y superiores son aptas.
- Cabe en GPUs consumer (incluso integradas con suficiente memoria compartida) y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llm.fit, llama-cpp-python; también vLLM con soporte GGUF experimental.
- Latencia/throughput: no disponibles; en una RTX 3060 se espera del orden de centenares de tokens/s con cuantizaciones Q4, pero no está verificado en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B (oficial) | 1,7 B (packaging) | No disponible aqui | Apache-2.0 | Modelo base alineado y con filtros |
| Senbonzakura-Abliterated (bf16) | 1,7 B | No disponible | Apache-2.0 | Variante abliterada en safetensors |
| Este repo (i1-GGUF) | 1,7 B | No disponible | Apache-2.0 | Cuantizaciones GGUF i1 de la variante abliterada |

## Limitaciones y advertencias
- La abliteración no elimina conocimientos pero reduce los mecanismos de rechazo; persisten sesgos aprendidos durante el preentrenamiento y el fine-tuning.
- Riesgo de alucinación inherente a un modelo de 1,7 B: es alto en dominios especializados.
- El idioma documentado es exclusivamente inglés; el comportamiento en castellano puede degradarse y no hay evaluación.
- Las cuantizaciones IQ1, IQ2 y Q2_K tienen pérdida de calidad notable (el propio autor marca IQ1 como "for the desperate").
- Restricciones de licencia: Apache-2.0 permite uso comercial; sin embargo, el modelo abliterado puede generar contenido inapropiado, y la responsabilidad legal recae en el desplegador.
- No se documenta la ventana de contexto máxima en esta repo; consúltese la documentación de Qwen3-1.7B.
- El modelo no está recomendado para producción sin supervisión por falta de datos de evaluación.

## Enlaces
- Repositorio HF: https://huggingface.co/mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- Repo de quants estáticos: https://huggingface.co/mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF
- Página de descarga de quants de mradermacher: https://hf.tst.eu/model#Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- README de uso de GGUF (referencia enlazada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
