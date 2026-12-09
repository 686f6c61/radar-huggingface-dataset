# ciselor59/Ministral-3-14B-Instruct-8.2GB-7.8GB-GGUF

## Resumen

Ministral 3 14B Instruct es un modelo de lenguaje de tipo transformer denso desarrollado por Mistral AI, publicado originalmente bajo licencia Apache 2.0. Esta ficha describe una cuantización GGUF de terceros publicada por el usuario ciselor59 bajo la marca Ciselor, que ofrece dos variantes de precisión mixta de 4 bits (8.2 GB y 7.8 GB) del modelo original en BF16. El modelo base cuenta con 13.506.073.600 parámetros y está orientado a generación de texto conversacional, con soporte declarado para inglés y francés.

La relevancia de esta publicación no reside en el modelo original, sino en la metodología de cuantización: el autor afirma haber optimizado la asignación de tipos de cuantización por familia de tensores (embeddings en Q3_K, atención en Q5_K/Q6_K, FFN en IQ4_XS/Q4_K/Q5_K) utilizando una importance matrix calculada sobre el split de entrenamiento de wikitext-2. Según las mediciones reportadas, la variante de 8.2 GB logra una divergencia KL inferior a todas las cuantizaciones Q4_K_M y Q4_K_L publicadas por Mistral, unsloth, bartowski y lmstudio-community en tres corpus de evaluación.

El contexto máximo, los datos de entrenamiento y las capacidades multimodales del modelo base no se detallan en la información proporcionada. La model card indica que los archivos contienen únicamente el modelo de texto y que la entrada de imágenes requiere un proyector visual separado publicado por Mistral, que no fue probado con estas cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral AI; detalles internos no disponibles) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de precisión mixta 4 bits: Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K según familia de tensores |
| Idiomas soportados | Inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); recetas en archivos de texto para `llama-quantize --tensor-type-file`; importance matrix en GGUF |
| Tamano de archivo | 8.19 GB (variante 8.2G) y 7.77 GB (variante 7.8G) |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512 |
| Referencia de fidelidad | GGUF BF16 oficial de Mistral (27.02 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Ministral 3 14B Instruct (número de capas, dimensión oculta, mecanismo de atención, composición del dataset o si hubo RLHF/DPO). Lo que sí se documenta es el proceso de cuantización: ambas variantes se generaron con las herramientas estándar de llama.cpp aplicando una receta de precisión mixta por familia de tensores, idéntica en todas las capas. La asignación concreta es: `token_embd` en Q3_K, `output` en Q6_K, `attn_q` en Q4_K, `attn_k` y `attn_output` en Q5_K, `attn_v` en Q6_K, `ffn_gate` en IQ4_XS, `ffn_up` en Q5_K (8.2G) o Q4_K (7.8G) y `ffn_down` en Q4_K.

La innovación técnica destacable es el uso de una importance matrix (imatrix) calculada sobre el split de entrenamiento de wikitext-2 (120 fragmentos de 512 tokens), sin solapamiento con el split de test empleado para medir. Las recetas se seleccionaron y validaron exclusivamente con mediciones sobre wikitext-2; los corpus C4 en inglés y francés se usaron como verificación independiente. El chat template del GGUF oficial de Mistral se conserva en el archivo, y el tokenizador reproduce exactamente la segmentación del tokenizador original (10 de 10 frases verificadas con `llama-tokenize`).

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline declarado (text-generation) y el tag `conversational`.
- Soporte de chat template de Mistral incluido en el archivo, utilizable con `llama-server --jinja`.
- Capacidad multimodal potencial del modelo base (entrada de imágenes) mediante el proyector visual separado `Ministral-3-14B-Instruct-2512-BF16-mmproj.gguf` de Mistral, cargado con `--mmproj`; no probado con estas cuantizaciones.
- Multilingüismo limitado a inglés y francés según los metadatos del modelo.
- Tool calling, function calling, modo thinking, razonamiento multi-paso y otras capacidades específicas: no disponibles en la información proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue en hardware con VRAM limitada: la variante de 7.77 GB permite ejecutar un modelo de 13.500 millones de parámetros en GPUs de consumo con 8-12 GB de VRAM, usando llama.cpp con cuantización mixta de 4 bits y una fidelidad al BF16 original medida en KL de 0.0090 sobre wikitext-2.
- Asistentes conversacionales en inglés o francés: el chat template oficial de Mistral está embebido y el tokenizador replica el original, por lo que las conversaciones multi-turno se comportan igual que con el modelo de referencia, con la ventaja de un archivo tres veces menor (8.19 GB frente a 27.02 GB en BF16).
- Evaluación de cuantizaciones en investigación: los archivos `ciselor_recipe_8.2G.txt` y `ciselor_recipe_7.8G.txt` documentan el formato exacto de cada tensor, lo que permite reproducir la receta con `llama-quantize --tensor-type-file` y comparar metodologías de cuantización.
- Inferencia local en estaciones de trabajo sin GPU de datacenter: al ser GGUF compatible con llama.cpp, el modelo puede ejecutarse en CPU o en GPUs consumer, con la variante 8.2G como opción de mayor fidelidad cuando el margen de memoria lo permite.
- Prototipado rápido de aplicaciones de texto en entornos con presupuesto de memoria ajustado: el tamaño reducido facilita cargar el modelo junto con otros componentes (bases de datos vectoriales, orquestadores de agentes) en la misma máquina.
- Servicio de generación de texto vía `llama-server`: el comando documentado (`llama-server -m ... --jinja -c 8192`) permite levantar un endpoint compatible con la API de chat de OpenAI para integraciones ligeras.

## Benchmarks y rendimiento

La model card no reporta resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica mediciones de fidelidad frente al BF16 oficial mediante divergencia KL (menor es mejor), sobre tres corpus, con llama.cpp `llama-perplexity` (commit `527b671`, build CUDA), 64 fragmentos de 512 tokens y `-fa on`:

| Archivo | Tamano | wikitext-2 | C4 inglés | C4 francés |
|---|---|---|---|---|
| Ciselor 8.2G | 8.19 GB | 0.0076 | 0.0068 | 0.0072 |
| unsloth UD-Q4_K_XL | 8.37 GB | 0.0080 | 0.0072 | 0.0071 |
| bartowski Q4_K_M | 8.24 GB | 0.0091 | 0.0079 | 0.0080 |
| unsloth Q4_K_M | 8.24 GB | 0.0091 | 0.0081 | 0.0080 |
| Mistral Q4_K_M (oficial) | 8.24 GB | 0.0121 | 0.0105 | 0.0103 |
| Ciselor 7.8G | 7.77 GB | 0.0090 | 0.0084 | 0.0088 |
| bartowski Q4_K_S | 7.83 GB | 0.0109 | 0.0096 | 0.0096 |
| unsloth Q4_K_S | 7.83 GB | 0.0110 | 0.0097 | 0.0098 |

Según el autor, Ciselor 8.2G obtiene una KL entre un 9 % y un 17 % inferior a los Q4_K_M de bartowski y unsloth y entre un 30 % y un 37 % inferior al archivo oficial de Mistral, en un archivo ligeramente más pequeño. Frente a unsloth UD-Q4_K_XL (2.1 % más grande), la KL es un 5.1 % menor en wikitext, un 4.6 % menor en inglés y un 1.2 % mayor en francés. Ciselor 7.8G mejora entre un 9 % y un 18 % a los Q4_K_S en los tres textos. No se han publicado resultados de benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8.2 GB para la variante 8.2G y 7.8 GB para la 7.8G, más el overhead de contexto KV cache (a 8192 tokens de contexto, el consumo adicional depende de la arquitectura interna, no disponible).
- GPU recomendadas: no especificadas en la información; por tamaño, cualquier GPU con 10-12 GB o más de VRAM puede alojar los pesos.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, 4060 Ti, 3070, 4070) usando la variante 7.8G; con 12 GB o más (RTX 4070 Ti, 4080, 4090) hay margen para contexto amplio.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-perplexity`, `llama-bench`, `llama-tokenize`); el autor indica que no se probó en LM Studio ni en Ollama.
- Latencia y throughput: no disponibles; la model card menciona que se usó `llama-bench` para medir velocidad, pero no publica los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF 4 bits | KL (wikitext-2) | Licencia |
|---|---|---|---|---|---|
| Ciselor 8.2G (esta ficha) | 13.5B | no disponible | 8.19 GB | 0.0076 | Apache 2.0 |
| unsloth UD-Q4_K_XL | 13.5B | no disponible | 8.37 GB | 0.0080 | Apache 2.0 |
| bartowski Q4_K_M | 13.5B | no disponible | 8.24 GB | 0.0091 | Apache 2.0 |
| Mistral Q4_K_M oficial | 13.5B | no disponible | 8.24 GB | 0.0121 | Apache 2.0 |

La comparación se limita a variantes de cuantización del mismo modelo base, ya que la información proporcionada no incluye datos de modelos alternativos de otros desarrolladores (por ejemplo, Qwen, Llama o Gemma de tamaño similar). No hay datos de benchmarks de capacidad que permitan comparar rendimiento funcional.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas del modelo base; solo se declaran inglés y francés como idiomas soportados.
- Las mediciones de KL las publica el propio autor de la cuantización, sin revisión independiente; deben interpretarse como evidencia preliminar.
- Solo se probó con llama.cpp; LM Studio y Ollama no fueron testeados, por lo que la compatibilidad con esas herramientas no está garantizada.
- La entrada de imágenes requiere el proyector visual separado de Mistral y no se probó con estos archivos; el uso multimodal con estas cuantizaciones es, por tanto, no verificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- El contexto máximo no está documentado en la información disponible; el ejemplo de uso emplea `-c 8192`, que no debe confundirse con la ventana nativa del modelo.
- El repositorio ocupa 16.0 GB e incluye archivos auxiliares (recetas e importance matrix) además de los dos GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciselor59/Ministral-3-14B-Instruct-8.2GB-7.8GB-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- GGUF oficial de Mistral (incluye el proyector visual): https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-GGUF
- Cuantización hermana de 8B: https://huggingface.co/ciselor59/Ministral-3-8B-Instruct-2512-5.1GB-4.8GB-GGUF
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-GGUF
- Dataset C4 (AllenAI): https://huggingface.co/datasets/allenai/c4
