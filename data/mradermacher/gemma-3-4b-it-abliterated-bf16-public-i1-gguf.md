# mradermacher/Gemma-3-4b-it-abliterated-bf16-public-i1-GGUF

## Resumen

`mradermacher/Gemma-3-4b-it-abliterated-bf16-public-i1-GGUF` es una colección de cuantizaciones GGUF, generadas con el método imatrix de mradermacher, del modelo `ashwin-sreedhar/Gemma-3-4b-it-abliterated-bf16-public`. Este modelo base es, a su vez, una versión "abliterated" (es decir, con los mecanismos de rechazo suavizados o eliminados mediante edición de direcciones de activación) de Gemma 3 4B instruct de Google DeepMind. El resultado es un modelo conversacional de aproximadamente 3.880 millones de parámetros, pensado para ejecución local en hardware de consumo.

La relevancia de esta ficha radica en que combina tres elementos: la arquitectura Gemma 3 (transformer decoder-only con atención multi-cabeza y ventana de contexto amplia, aunque el dato exacto no se detalla en la información disponible), un proceso de abliteración que modifica el comportamiento de rechazo del modelo original, y un conjunto amplio de cuantizaciones GGUF con imatrix que permiten desplegar el modelo desde ~1,2 GB (IQ1_S) hasta ~2,9 GB o más (Q5_K_S), facilitando su uso en GPUs de consumo, CPU y sistemas embebidos.

El repositorio tiene 1.070 descargas y 0 likes, con licencia Gemma (no comercial en la práctica para muchos usos, sujeta a los términos de Google). Es un modelo etiquetado como "experimental" por el propio cuantizador, y el idioma declarado en la model card es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), según el modelo base; detalles finos no disponibles |
| Parametros totales | 3.880.263.168 (~3,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K, entre otras (imatrix y estáticas) |
| Idiomas soportados | Inglés (declarado en la model card); no disponibles otros |
| Licencia | Gemma (términos de Google) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B instruct, un transformer decoder-only desarrollado por Google DeepMind. La información disponible no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card del cuantizador no reproduce esos datos. Lo que sí se documenta es el proceso de abliteración aplicado por ashwin-sreedhar sobre la versión bf16: se trata de una técnica de edición de pesos que identifica la dirección de activación asociada al rechazo y la proyecta fuera de las matrices correspondientes, reduciendo la tendencia del modelo a declinar peticiones.

Sobre esta versión abliterated, mradermacher ha generado cuantizaciones GGUF con imatrix (importance matrix), un método que calcula la importancia de cada tensor a partir de un corpus de calibración y mejora la calidad de las cuantizaciones de baja precisión respecto a las estáticas. El repositorio incluye tanto el archivo imatrix (0,1 GB) para que otros puedan crear sus propias cuantizaciones como la serie i1 completa. No se dispone de información sobre innovaciones adicionales como decodificación especulativa o atención lineal en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, heredada de Gemma 3 4B instruct.
- Razonamiento y respuesta a instrucciones, con el sesgo de rechazo reducido por la abliteración.
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades del modelo base (no verificadas en esta ficha).
- Soporte de tool calling / function calling: no confirmado en la información disponible; depende de la plantilla de chat del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüismo: limitado al inglés según la model card; el modelo base Gemma 3 soporta más idiomas, pero esta ficha no lo garantiza.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Visión: no disponible (el modelo base Gemma 3 4B es multimodal en algunas variantes, pero esta cuantización no lo declara).

## Casos de uso

- Experimentación con modelos "abliterated" en local: investigadores que quieran estudiar el efecto de la abliteración sobre el comportamiento de rechazo pueden desplegar las cuantizaciones IQ4_XS o Q4_K_M en una GPU de consumo y comparar respuestas frente al Gemma 3 original.
- Prototipado de asistentes conversacionales sin restricciones de contenido: para entornos de investigación donde se necesita analizar respuestas del modelo ante prompts sensibles sin que el rechazo interfiera, usando Q5_K_M en una RTX 3060 de 12 GB.
- Despliegue en CPU o sistemas de bajos recursos: las cuantizaciones IQ2_M (~1,6 GB) o IQ3_S (~2,0 GB) permiten ejecutar el modelo en portátiles sin GPU dedicada mediante llama.cpp u Ollama, con latencia aceptable para chat.
- Generación de texto en pipelines por lotes: con Q4_K_S (~2,5 GB) se puede integrar en scripts de generación masiva de texto en inglés, aprovechando el bajo coste de memoria.
- Educación y demostraciones: el tamaño reducido (desde 1,2 GB en IQ1_S) permite incluir el modelo en talleres o demos sobre cuantización GGUF e imatrix sin necesidad de infraestructura cloud.
- Investigación sobre sesgos y alineación: al disponer de la versión abliterated y del original, se pueden realizar estudios comparativos sobre cómo cambia la distribución de respuestas y los sesgos al eliminar la dirección de rechazo.
- Fine-tuning ligero o adaptación con LoRA sobre el modelo base en bf16, usando esta colección GGUF solo para evaluación rápida de la versión cuantizada antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,5 GB (IQ1_S, 1,2 GB de pesos) hasta ~3,5 GB (Q5_K_S, 2,9 GB de pesos), añadiendo overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque las de gama alta quedan sobredimensionadas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4-8 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; también es posible usar transformers con el modelo base en bf16.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán de la cuantización, el hardware y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-3-4b-it-abliterated-bf16-public-i1-GGUF (este) | 3,88 B | No disponible | Gemma | GGUF | Abliterated, cuantizaciones imatrix |
| Gemma 3 4B IT (original, Google) | ~4 B | No disponible en esta ficha | Gemma | Safetensors, GGUF | Modelo oficial con rechazo estándar |
| Llama 3.2 3B Instruct | ~3,2 B | 128 K (según model card oficial) | Llama 3.2 | Safetensors, GGUF | Alternativa de tamaño similar, multilingüe |
| Qwen2.5 3B Instruct | ~3,1 B | 32 K (según model card oficial) | Apache 2.0 | Safetensors, GGUF | Licencia permisiva, buen rendimiento en código |

La comparación directa de rendimiento no está disponible en la información proporcionada; los datos de contexto y licencia de los modelos alternativos provienen de sus model cards oficiales y no de esta ficha.

## Limitaciones y advertencias

- La abliteración elimina o reduce los mecanismos de rechazo, lo que puede producir respuestas dañinas, sesgadas o inapropiadas; no es apto para producción sin filtros adicionales.
- Riesgo elevado de alucinación, especialmente en cuantizaciones de baja precisión (IQ1, IQ2, Q2_K), que el propio autor califica como "for the desperate" o "very low quality".
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Google antes de cualquier despliegue comercial.
- El modelo está etiquetado como "experimental" por el cuantizador; no hay garantías de estabilidad ni de calidad.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el soporte de tool calling en esta cuantización.
- El proceso de abliteración puede degradar capacidades generales (razonamiento, código) respecto al Gemma 3 original; no se han publicado evaluaciones que lo cuantifiquen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-3-4b-it-abliterated-bf16-public-i1-GGUF
- Modelo base: https://huggingface.co/ashwin-sreedhar/Gemma-3-4b-it-abliterated-bf16-public
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Gemma-3-4b-it-abliterated-bf16-public-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Gemma-3-4b-it-abliterated-bf16-public-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
