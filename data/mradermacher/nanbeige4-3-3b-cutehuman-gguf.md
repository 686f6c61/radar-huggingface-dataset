# mradermacher/Nanbeige4.3-3B-CuteHuman-GGUF

## Resumen

Nanbeige4.3-3B-CuteHuman es un modelo de lenguaje de 3B parámetros (4.169.800.704 pesos según los metadatos del Hub) afinado mediante SFT sobre la base Nanbeige4.3-3B, orientado a generar respuestas con un estilo conversacional "cute" y "human-like". Lo publica el usuario wesjos en Hugging Face y la versión analizada aquí es la cuantización GGUF realizada por mradermacher, un repositorio que facilita su despliegue en entornos con recursos limitados.

El modelo emplea una arquitectura de tipo looped-transformer, una variante que reutiliza bloques del transformer en varias pasadas para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Está entrenado con chain-of-thought (etiquetas think) y soporta inglés y chino. Su licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

La relevancia de esta ficha radica en que combina un tamaño compacto (3B) con una arquitectura poco habitual (looped-transformer) y un ajuste específico de estilo conversacional, lo que lo hace interesante para experimentación en generación de diálogo con personalidad y para despliegue en GPU de consumo mediante llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped-transformer (transformer con reutilización de bloques) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub; el nombre indica ~3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (también disponibles quants i1/imatrix en repositorio separado) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo se basa en Nanbeige4.3-3B, una arquitectura de tipo looped-transformer. En este diseño, un conjunto reducido de capas del transformer se ejecuta repetidamente (en bucle) sobre la representación, de modo que la profundidad efectiva de la red es mayor que el número de bloques físicos. Esto permite un modelo con menos parámetros totales pero con capacidad de razonamiento más profunda que un transformer estándar del mismo tamaño.

El ajuste CuteHuman se realizó mediante SFT (supervised fine-tuning) sobre el modelo base, con el objetivo de producir respuestas con un tono "cute" y "human-like". La model card menciona el uso de chain-of-thought (etiquetas think), lo que indica que el modelo fue entrenado para razonar paso a paso antes de responder. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional con estilo "cute" y "human-like", orientado a diálogo con personalidad.
- Razonamiento paso a paso mediante chain-of-thought (etiquetas think).
- Capacidad multilingüe limitada a inglés y chino.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- No se ha documentado soporte de tool calling, function calling ni agentes multi-paso.
- No se ha documentado capacidad de visión, audio ni otras modalidades.
- No se ha documentado capacidad específica de generación de código o matemáticas.

## Casos de uso

- Chatbots con personalidad: el modelo puede gestionar conversaciones multi-turno con un tono "cute" y humanizado, adecuado para asistentes virtuales orientados a público joven o aplicaciones de entretenimiento conversacional.
- Prototipado de asistentes en GPU de consumo: gracias a sus cuantizaciones GGUF (desde 1.9 GB en Q2_K hasta 4.5 GB en Q8_0), puede ejecutarse en equipos con 8-16 GB de VRAM, lo que facilita el desarrollo y las pruebas locales sin infraestructura cloud.
- Generación de diálogo con razonamiento explícito: el entrenamiento con chain-of-thought permite obtener respuestas con justificación paso a paso, útil en aplicaciones educativas o de tutoría donde se quiere mostrar el razonamiento.
- Investigación sobre arquitecturas looped-transformer: el modelo sirve como caso de estudio para evaluar cómo el bucle de capas afecta la calidad de generación en modelos compactos, comparándolo con transformers estándar de tamaño similar.
- Aplicaciones bilingües inglés-chino: adecuado para asistentes o traductores conversacionales en entornos que requieran ambos idiomas, aunque sin garantías de calidad equivalente en ambos.
- Generación de contenido creativo con estilo: la afinación "CuteHuman" lo hace apto para generar textos con un registro cercano y afectuoso, como respuestas de personajes en videojuegos o narrativa interactiva.
- Despliegue en edge/offline: al caber en cuantizaciones de 2-3 GB, puede integrarse en aplicaciones de escritorio o móviles mediante llama.cpp u Ollama para asistentes sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-5 GB según cuantización (Q2_K ~1.9 GB, Q4_K_M ~2.7 GB, Q8_0 ~4.5 GB, f16 ~8.4 GB), más overhead de contexto KV cache.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en GPUs de datacenter (A100, H100) el modelo queda sobredimensionado pero puede ejecutarse sin problema.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer con 8 GB o más; en cuantizaciones Q4_K_M puede caber incluso en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF limitado), TGI (si se convierte a safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-CuteHuman (este) | ~4.17B (metadatos) | no disponible | Apache 2.0 | Hugging Face (GGUF y base) | Looped-transformer, SFT estilo cute, en/zh |
| Qwen2.5-3B | 3.09B | 32K | Apache 2.0 | Hugging Face | Transformer estándar, multilingüe amplio, benchmarks públicos |
| Llama-3.2-3B | 3.21B | 128K | Llama 3.2 Community License | Hugging Face | Transformer estándar, contexto largo, restricciones de licencia |
| Phi-3-mini (3.8B) | 3.8B | 128K | MIT | Hugging Face | Transformer estándar, fuerte en razonamiento y código |

No se dispone de datos de benchmarks del modelo analizado para comparar rendimiento numéricamente con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un SFT sobre datos conversacionales, puede heredar sesgos del dataset de ajuste, no especificado.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; el entrenamiento con chain-of-thought no elimina el riesgo y puede dar una falsa sensación de fiabilidad.
- Limitaciones de contexto o idioma: solo inglés y chino; no se especifica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B (no confirmada en la información disponible).
- Caveats para producción: el modelo está afinado para un estilo "cute" que puede no ser adecuado para contextos formales o profesionales; no hay soporte documentado de tool calling ni agentes, lo que limita su uso en pipelines automatizados; la falta de benchmarks públicos impide validar su calidad frente a alternativas.
- La cuantización GGUF la realiza un tercero (mradermacher) y puede introducir degradación adicional respecto al modelo base en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-CuteHuman-GGUF
- Modelo base: https://huggingface.co/wesjos/Nanbeige4.3-3B-CuteHuman
- Quants i1/imatrix: https://huggingface.co/mradermacher/Nanbeige4.3-3B-CuteHuman-i1-GGUF
- Página de resumen de quants: https://hf.tst.eu/model#Nanbeige4.3-3B-CuteHuman-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
