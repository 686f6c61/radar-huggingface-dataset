# IN5640-spark/spark-2b-base-10k

## Resumen

spark-2b-base-10k es un modelo de lenguaje base de escala 2B parámetros desarrollado por el equipo Spark en el marco de la asignatura IN5640 de la Universidad de Oslo. Se trata de un modelo derivado por mid-training del checkpoint iter_0084960 de IN5640-spark/spark-2b-base, sobre el que se continuó el entrenamiento durante aproximadamente 10.000 millones de tokens adicionales con una ventana de contexto de 10.240 tokens. Su objetivo es cubrir la generación de texto en noruego bokmål, un idioma con escasa representación en los grandes modelos multilingües, manteniendo competencia en inglés y código.

Arquitecturalmente sigue el diseño Qwen3ForCausalLM: 40 capas transformer, tamaño oculto de 2048, FFN de 6144, 16 cabezas de consulta y 4 cabezas KV (GQA), dimensión de cabeza 128 y base RoPE de 500.000, lo que habilita la extensión del contexto. El vocabulario es de 51.200 tokens con tokenizador de NorMistral-11B y embeddings atados (tied). El modelo suma 2.034.413.568 parámetros y se distribuye en safetensors con licencia Apache 2.0.

Su relevancia radica en dos factores: la escasez de modelos base abiertos especializados en noruego y la ventana de contexto de 10.240 tokens, superior a la de muchos modelos de su tamaño. No obstante, es un modelo base sin ajuste por instrucciones, por lo que su uso directo requiere prompting de completado o un posterior fine-tuning supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 2.034.413.568 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 10.240 tokens (entrenamiento); inferencia larga pendiente de validacion |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | noruego bokmål (nb), noruego (no), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otras especificaciones arquitectonicas: 40 capas, hidden size 2048, FFN 6144, 16 query heads, 4 KV heads, head dimension 128, RoPE base 500.000, vocabulario 51.200, tokenizador NorMistral-11B, embeddings atados.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con atención de consultas agrupadas (GQA, 16 cabezas de consulta y 4 KV), lo que reduce el coste de memoria del KV cache en inferencia respecto a atención multi-cabeza completa. La base RoPE de 500.000 permite manejar secuencias largas sin degradación severa de las posiciones relativas. El modelo se inicializa desde el checkpoint iter_0084960 de spark-2b-base y se somete a mid-training durante aproximadamente 10.000 millones de tokens con secuencias de 10.240 tokens, finalizando en el checkpoint iter_0020346.

La mezcla de datos de mid-training (M4) combina texto noruego de formato largo, replay de web-text noruego de HPLT, texto en inglés, código y texto de Wikipedia en noruego. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo puramente base entrenado con objetivo de modelado de lenguaje autorregresivo. Tampoco se detalla la composición porcentual exacta de cada fuente ni el número total de tokens vistos en la fase previa del modelo base del que deriva.

## Capacidades

- Generación de texto autoregresiva en noruego bokmål, con especial énfasis en texto de formato largo (artículos, documentación, narrativa).
- Completado de texto y continuación de contexto en inglés y en noruego.
- Generación de código, gracias a la inclusión de datos de código en la mezcla M4.
- Manejo de contextos de hasta 10.240 tokens durante el entrenamiento, útil para documentos extensos.
- Capacidad multilingüe limitada a nb, no y en; no se documentan otros idiomas.
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste de instrucciones).
- No soporta razonamiento multi-paso guiado ni modo thinking (no es un modelo de razonamiento).
- No dispone de capacidades de visión ni audio.
- No incluye plantilla de chat ni tokens especiales de rol documentados.

## Casos de uso

- Generación de texto en noruego bokmål: el modelo puede completar artículos, informes o contenido editorial en noruego con coherencia local, aprovechando su entrenamiento específico en texto noruego de formato largo y Wikipedia.
- Fine-tuning supervisado para tareas downstream: al ser un modelo base de 2B, sirve como punto de partida económico para SFT o LoRA en clasificación, resumen o extracción de información en noruego, con requisitos de hardware modestos.
- Procesamiento de documentos largos en noruego: con 10.240 tokens de contexto, puede resumir o continuar actas, contratos o informes extensos sin truncar el texto, siempre validando el comportamiento en inferencia más allá de la longitud de entrenamiento.
- Generación asistida de código en entornos noruegos: la presencia de datos de código permite autocompletado o generación de snippets en pipelines internos, aunque requiere validación por ser un modelo base.
- Investigación académica en NLP nórdico: útil como baseline reproducible (licencia Apache 2.0, pesos abiertos) para experimentos de mid-training, extensión de contexto o evaluación de modelos pequeños en bokmål.
- Prototipado de asistentes de escritura: integrado mediante transformers o TGI, puede servir para sugerencias de redacción en noruego en herramientas editoriales, con revisión humana obligatoria por riesgo de alucinación.
- Replay y aumento de datos: puede generar texto sintético en noruego para aumentar corpus de entrenamiento de otros modelos, filtrando la salida por calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 4,1 GB solo para pesos (2.034 millones de parámetros × 2 bytes), más KV cache y activaciones; en la práctica, 6-8 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: en torno a 2,2-2,5 GB de pesos; en 4 bits, alrededor de 1,2-1,5 GB (cuantizaciones no publicadas oficialmente, requieren conversión con herramientas como llama.cpp o bitsandbytes).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y fine-tuning; RTX 4090, RTX 3090, A10G o L4 para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en cuantización 4 bits podría caber en GPUs de 8 GB.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM para serving con throughput alto, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| spark-2b-base-10k | 2,03B | 10.240 | nb, no, en | Apache 2.0 | Base, mid-training en noruego |
| Qwen3-1.7B | 1,7B | 32.768 (nativo) | multilingue amplio | Apache 2.0 | Mayor contexto y cobertura idiomatica, menor especializacion en noruego |
| Gemma 2 2B | 2,6B | 8.192 | multilingue | Gemma license | Contexto menor, licencia no Apache |
| NorMistral-11B | 11B | 32.768 | noruego, ingles | Apache 2.0 | Mucho mayor tamano y rendimiento esperado en noruego, pero requiere mas VRAM |

La comparación con Qwen3-1.7B y Gemma 2 2B es orientativa por tamano; no se dispone de resultados de benchmarks de spark-2b-base-10k que permitan una comparación cuantitativa de rendimiento. NorMistral-11B comparte tokenizador con este modelo, lo que facilita comparaciones directas en evaluación de noruego.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni ajustado por instrucciones; no sigue instrucciones de forma fiable sin fine-tuning previo.
- Riesgo elevado de alucinación en generación de hechos, fechas o datos verificables; requiere revisión humana en producción.
- El contexto de entrenamiento es de 10.240 tokens; el propio autor advierte que la inferencia en contextos largos debe validarse tras la publicación, por lo que puede degradarse más allá de esa longitud.
- Cobertura idiomática limitada a noruego bokmål, noruego e inglés; el rendimiento en nynorsk u otros idiomas no está documentado.
- No se documentan evaluaciones de sesgo; al entrenarse con web-text (HPLT) y Wikipedia, puede heredar sesgos de esas fuentes.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de garantías y de evaluación de sesgos traslada al integrador la responsabilidad de validación.
- El modelo tiene solo 8 descargas y 0 likes en el momento de la ficha; es un artefacto académico con escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IN5640-spark/spark-2b-base-10k
- Modelo base: https://huggingface.co/IN5640-spark/spark-2b-base
- Tokenizador de referencia NorMistral-11B: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
