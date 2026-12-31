# luka0x12/Lyra-2-453M

## Resumen
Lyra-2-453M es un modelo de lenguaje causal de tipo decoder-only con 452.951.808 parámetros, desarrollado por el autor independiente luka0x12 y publicado en Hugging Face bajo licencia Apache-2.0. Se entrenó desde inicialización aleatoria sobre 11.230 millones de tokens en inglés y serbio, sin pesos heredados ni destilación, empleando una única NVIDIA RTX 3060 Ti de 8 GB durante aproximadamente 334 horas. Es la segunda generación de la familia Lyra y sustituye a Lyra-1 (326M).

Su interés técnico reside en la arquitectura propietaria SPAN, que mezcla capas convolucionales y de atención en una misma pila: 24 capas en total, de las cuales las primeras 6 no tienen atención y usan convolución causal depthwise con kernel 4, mientras que las 18 restantes aplican atención de consultas agrupadas (GQA) con ventana deslizante de 512 tokens en tres de cada cuatro capas y contexto completo en la cuarta. El contexto máximo es de 8192 tokens con RoPE base 10000.

El modelo es una base de continuación de texto, no ajustada a instrucciones; para conversación existe la variante Lyra-2-453M-Instruct. Su relevancia actual es doble: por un lado, demuestra que es posible preentrenar un transformer de ~453M con arquitectura personalizada en hardware de consumo; por otro, documenta de forma transparente una regresión en HellaSwag frente a la generación anterior, lo que lo convierte en un caso de estudio útil sobre ventanas deslizantes y capas sin atención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con arquitectura SPAN (6 capas de convolución causal depthwise + 18 capas de atención) |
| Parametros totales | 452.951.808 (453M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (RoPE base 10000); ventana deslizante de 512 tokens en 3 de cada 4 capas de atención |
| Tipos de cuantizacion | No disponible en la información proporcionada; los pesos se publican en bf16. Se puede cargar en CPU con ~2 GB de RAM usando el script incluido |
| Idiomas soportados | Inglés y serbio (serbio solo en escritura latina) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, bf16, 906 MB); repo de 0.9 GB |

Detalles adicionales de arquitectura: ancho 1280, atención con 10 cabezas de consulta y 2 de clave/valor (head_dim 128), intermedio SwiGLU de 3584, normalización RMSNorm con pre-norm y QK-norm, puertas residuales aprendidas por capa inicializadas a 1/sqrt(24) y cabeza de salida atada a los embeddings de tokens. Vocabulario de 32.768 tokens con SentencePiece BPE, byte fallback y digit-split.

## Arquitectura y entrenamiento
El modelo usa una pila de 24 capas con tres anchos de campo receptivo distintos, de ahí el nombre SPAN. Las capas 0-5 no contienen atención: aplican una convolución causal depthwise de kernel 4 seguida de una proyección punto a punto. Las capas 6-23 emplean GQA con ventana deslizante de 512 tokens en tres de cada cuatro capas y contexto completo en la cuarta. El autor señala explícitamente que dos decisiones no están validadas frente a una línea base emparejada: el bloque inferior solo convolucional y las puertas residuales aprendidas.

El preentrenamiento se hizo desde inicialización aleatoria con Muon para matrices 2D y AdamW para gains y gates, con un plan WSD (2000 pasos de warmup, fase constante y cooldown coseno sobre el último 20%). Se usó precisión FP16 con acumulación por bloques, pesos maestros en FP32 y escalado dinámico de pérdida. El cómputo total fue de 11,23B tokens (24,8 tokens por parámetro) en una pasada sobre el corpus, con ~334 horas de reloj en una RTX 3060 Ti de 8 GB y 32 GB de RAM de sistema. La pérdida final en validación fue 3,4140.

Las fuentes de datos fueron FineWeb-Edu, FineWeb, Cosmopedia v2, FineMath y FineWeb-2 serbio (variantes `srp_Latn` y `srp_Cyrl`). El serbio cirílico se transliteró a latino porque 453M de parámetros no permiten dos alfabetos para un mismo idioma. La muestra del tokenizador se equilibró al 50/50 inglés/serbio en lugar de seguir la proporción del corpus, con un coste medido de 0,84x en serbio respecto al inglés por palabra. Se descartó el subconjunto `python-edu` de smollm-corpus porque solo contenía metadatos `blob_id`/`path` sin texto.

## Capacidades
- Generación y continuación de texto en inglés y serbio (latino).
- Modelado de secuencias de hasta 8192 tokens, con atención completa en una de cada cuatro capas superiores.
- Adquisición de gramática y registro lingüístico: el autor indica que 453M parámetros dan para gramática y registro, no para conocimiento factual.
- Sigue instrucciones: no; es el modelo base. Para chat hay que usar Lyra-2-453M-Instruct.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Memoria entre sesiones o recuperación aumentada: no soportado.
- Multilingüismo: limitado a inglés y serbio; el serbio no se maneja en cirílico.
- Capacidades especiales (modo de razonamiento, visión, audio, decodificación especulativa): no disponibles.

## Casos de uso
- Investigación en arquitecturas híbridas: el modelo sirve como referencia reproducible para estudiar el efecto de sustituir las primeras capas de atención por convoluciones causales y de aplicar puertas residuales aprendidas. Al ser de código abierto con scripts propios, permite hacer ablaciones comparativas.
- Preentrenamiento en hardware de consumo: sirve como plantilla de receta (Muon + AdamW, plan WSD, FP16 con pesos maestros FP32) para equipos que solo disponen de una GPU de 8 GB.
- Experimentos de tokenización multilingüe: el tokenizador equilibrado 50/50 inglés/serbio y la transliteración cirílico-latino documentada permiten analizar el coste de tokenización por idioma en corpus reales.
- Completado de texto y generación de continuaciones en aplicaciones de bajo presupuesto: con ~2 GB de RAM en CPU, cabe en entornos sin acelerador para demos, prototipos y generación de texto de registro neutro.
- Base para fine-tuning específico: al ser un modelo base de 453M con licencia Apache-2.0, se puede ajustar con SFT/LoRA para tareas concretas en inglés o serbio sin restricciones comerciales.
- Evaluación de degradación en secuencias largas: el comportamiento reportado en HellaSwag (precisión cercana al azar en los últimos 7000 ítems) lo convierte en un caso de estudio sobre cómo ventanas deslizantes y capas sin atención penalizan las secuencias largas.
- Filtrado y puntuación con log-likelihood: el modelo se puede aplicar a scoring de continuaciones (como se hizo en la evaluación de HellaSwag) para medir perplejidad o ranking de candidatos en inglés y serbio.

## Benchmarks y rendimiento
Evaluación en HellaSwag, 0-shot, split de validación completo (n=10042), con puntuación por log-likelihood:

| Modelo | Parametros | Tokens | acc | acc_norm |
|---|---|---|---|---|
| Linea base aleatoria | - | - | 25.0% | 25.0% |
| Lyra-1 (generación anterior) | 326M | 6.4B | 33.0% | 39.2% |
| Lyra-2-453M base | 453M | 11.23B | 28.13% | 30.05% |
| Lyra-2-453M-Instruct | 453M | +1791 pasos SFT | 27.88% | 28.70% |

El autor reporta esta evaluación como una regresión respecto a Lyra-1 pese a tener un 39% más de parámetros y un 75% más de tokens. La precisión no es uniforme en el split: los primeros 3000 ítems puntúan 33,37% / 37,27% (en línea con Lyra-1), mientras que los 7000 restantes puntúan 25,91% / 27,03%, en el nivel del azar. La normalización por longitud aporta 5,6 puntos en el ítem 500 y 1,95 puntos en el ítem 10000, lo que apunta a que el fallo aparece en continuaciones largas. El propio autor indica que la ablación emparejada con atención completa no se ha ejecutado, por lo que la explicación por ventana deslizante y capas convolucionales es una hipótesis, no una conclusión.

No se han publicado resultados de benchmarks de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- Inferencia en bf16: los pesos ocupan 906 MB (model.safetensors), por lo que se necesita aproximadamente 1 GB de VRAM para los pesos, más la caché KV. Con contexto de 8192 y GQA (2 cabezas KV, head_dim 128, 18 capas de atención), la caché KV es de tamaño reducido, aunque no se publica una cifra exacta.
- Modo CPU: el autor indica que el script incluido funciona con `--cpu` con aproximadamente 2 GB de RAM de sistema.
- GPU de consumo: sí cabe en GPU de gama de entrada y media; el propio modelo se entrenó en una RTX 3060 Ti de 8 GB, y en ese rango (RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4080, RTX 4090) la inferencia en bf16 debería ser holgada.
- GPU profesionales: A100, H100 y similares son sobredimensionadas para un modelo de 453M; solo tendrían sentido para batching masivo.
- Opciones de despliegue: el repositorio incluye `model.py` y `chat.py` autocontenidos (PyTorch, safetensors, sentencepiece, numpy). No se indica soporte verificado de vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento reportado | Notas |
|---|---|---|---|---|---|
| Lyra-2-453M | 453M | 8192 (ventana deslizante de 512 en parte de las capas) | Apache-2.0 | HellaSwag 0-shot: 28,13% acc / 30,05% acc_norm | Arquitectura SPAN, inglés y serbio, entrenado en 1x RTX 3060 Ti |
| Lyra-2-453M-Instruct | 453M | 8192 | Apache-2.0 | HellaSwag 0-shot: 27,88% acc / 28,70% acc_norm | Misma base con 1791 pasos de SFT; variante para chat |
| Lyra-1 | 326M | No disponible | No disponible | HellaSwag 0-shot: 33,0% acc / 39,2% acc_norm | Generación anterior, 6,4B tokens |
| Otros modelos de ~400-500M de código abierto | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos comparables en la información disponible |

La comparación cuantitativa solo es posible dentro de la propia familia Lyra, porque la ficha no incluye resultados de modelos externos de tamaño similar.

## Limitaciones y advertencias
- Los hechos no son fiables: el modelo puede afirmar con total seguridad una capital incorrecta. Con 453M de parámetros se obtiene gramática y registro, no conocimiento factual.
- Es un modelo base, no ajustado a instrucciones; usarlo directamente como chatbot da resultados pobres.
- Riesgo de alucinación alto en contenido factual, dado el bajo volumen de parámetros y tokens (24,8 tokens por parámetro).
- Degradación en secuencias largas: en HellaSwag la precisión cae al nivel del azar en los últimos ~7000 ítems del split, consistente con la ventana deslizante y las capas convolucionales; la explicación está sin confirmar por ablación.
- Solo inglés y serbio; el serbio se limita a escritura latina (el cirílico se transliteró durante el entrenamiento).
- Sin soporte de tool calling, recuperación, agentes ni memoria entre sesiones.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se indican restricciones adicionales en la información disponible.
- Dos decisiones de arquitectura (bloque inferior solo convolucional y puertas residuales aprendidas) no están validadas emparejadas frente a una línea base; el rendimiento puede estar por debajo del potencial de la configuración.
- No se documentan cuantizaciones GGUF ni integración con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue llave en mano.

## Enlaces
- Hugging Face (modelo base): https://huggingface.co/luka0x12/Lyra-2-453M
- Variante Instruct: https://huggingface.co/luka0x12/Lyra-2-453M-Instruct
- Código de entrenamiento: https://github.com/luka0x12/lyra2
