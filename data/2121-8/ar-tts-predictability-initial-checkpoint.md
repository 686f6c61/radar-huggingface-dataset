# 2121-8/ar-tts-predictability-initial-checkpoint

## Resumen

AR-TTS Predictability: Initial Checkpoint es un checkpoint inicial de un modelo de lenguaje de 165,4 millones de parámetros, desarrollado por el autor 2121-8, que sirve como punto de partida común para los experimentos descritos en el artículo «Evaluación del efecto de la intervención en representaciones reversibles sobre la estabilidad de generación en síntesis de voz autorregresiva» (小笠原・近藤・白石). El modelo parte de `llm-jp/llm-jp-3-150m-instruct3` y le añade 12.802 tokens para representar el códec de audio Kanade (25 Hz, FSQ de 5 ejes con niveles K=(8,8,8,5,5)), así como tokens de inicio y fin de segmento de voz.

Es importante subrayar que este checkpoint **no ha sido entrenado para TTS**: se trata únicamente del peso inicial (modelo base con vocabulario extendido e inicialización gaussiana de las nuevas filas de embedding) empleado como punto de partida idéntico en 21 ejecuciones de ajuste completo de parámetros (7 condiciones experimentales × 3 semillas aleatorias: 0, 42 y 271828). Su relevancia es, por tanto, metodológica y de reproducibilidad, no de uso directo como sintetizador.

La arquitectura es un transformer causal tipo Llama (`LlamaForCausalLM`) con 12 capas, dimensión oculta 512, 8 cabezas de atención y longitud máxima de secuencia de 4.096 tokens. El modelo está pensado exclusivamente para el idioma japonés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal decoder-only) |
| Parametros totales | 165.425.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP32; el autor no documenta cuantizaciones) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Capas ocultas | 12 |
| Dimension oculta | 512 |
| Cabezas de atencion | 8 |
| Vocabulario del tokenizador | 112.376 |
| Tamano de vocabulario del modelo | 112.384 (8 filas finales de padding) |
| Comparticion de pesos entrada/salida | no |
| Precision de guardado | FP32 |
| Version de transformers al guardar | 5.13.0 |
| Tamano del repositorio | 0,7 GB |
| Modelo base | llm-jp/llm-jp-3-150m-instruct3 |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la topología estándar de Llama: 12 bloques con atención multi-cabeza (8 cabezas), dimensión oculta de 512 y embeddings de entrada y salida no compartidos. Sobre el modelo base `llm-jp-3-150m-instruct3` se realizó una extensión de vocabulario de 99.574 a 112.384 entradas: dos tokens de control (`<|start_semantic_token|>` con ID 99574 y `<|end_semantic_token|>` con ID 99575) y 12.800 tokens `<|semantic_0|>` a `<|semantic_12799|>` (IDs 99576–112375) que mapean los tokens del códec Kanade. Todos los tokens añadidos se registran como tokens normales (`special=False`), y las 8 filas finales del vocabulario son padding de ajuste.

Las filas nuevas de la matriz de embedding de entrada y de la capa de salida se inicializan con una distribución normal de media 0,0 y desviación típica 0,02, con semillas independientes (42 para la entrada, 43 para la salida); las 99.574 filas originales conservan los pesos del modelo base. **No se ha realizado ningún entrenamiento TTS sobre este checkpoint**: el README indica explícitamente que el propio checkpoint no ha sido entrenado para síntesis de voz. Tampoco se documentan en la información disponible datos de entrenamiento (número de tokens, composición del corpus) ni etapas de RLHF/DPO para el modelo base. La innovación técnica del artefacto es la preparación reproducible del vocabulario y de la inicialización para los experimentos del artículo, con código de recreación incluido.

## Capacidades

- Generación de texto autorregresiva en japonés, heredada del modelo base instruct de LLM-jp.
- Representación de tokens de códec de audio Kanade mediante 12.800 tokens dedicados y tokens de delimitación de segmento de voz.
- Punto de partida reproducible para ajuste completo de parámetros en experimentos de TTS autorregresivo.
- No incorpora capacidad de síntesis de voz funcional: al no haberse entrenado para TTS, no genera audio de forma utilizable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad específica documentada.
- Capacidades multilingües: limitadas al japonés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos académicos: sirve como peso inicial idéntico para las 21 ejecuciones (7 condiciones × 3 semillas) del artículo, garantizando que las diferencias observadas se deban a la intervención y no a la inicialización.
- Verificación de la extensión de vocabulario: permite comprobar que los IDs 99574–112375 corresponden a los tokens de audio y que las filas nuevas siguen la distribución N(0, 0,02) con las semillas documentadas.
- Estudio de la estabilidad de generación en TTS autorregresivo: base para analizar cómo la intervención en representaciones reversibles afecta a la predictibilidad de la secuencia de tokens Kanade.
- Desarrollo de pipelines de investigación en síntesis de voz: punto de partida para ajustar el modelo con datos de audio y evaluar la calidad de la secuencia de tokens semánticos.
- Docencia y formación: ejemplo didáctico de extensión de vocabulario y reinicialización selectiva de embeddings en transformers.
- Auditoría de reproducibilidad: comparación bit a bit (salvo redondeo float32) entre el checkpoint publicado y la reconstrucción desde el modelo base con el código del README.
- Integración en entornos de investigación con transformers: carga directa mediante `AutoModelForCausalLM` y `AutoTokenizer` con la revisión fijada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,66 GB solo para pesos (165,4 M de parámetros × 4 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para secuencias cortas.
- En FP16/BF16: aproximadamente 0,33 GB de pesos; en cuantización de 8 bits, unos 0,17 GB; en 4 bits, unos 0,09 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o superiores. Para lotes grandes o secuencias de 4.096 tokens, se recomienda al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (vía documentada), text-generation-inference (etiqueta presente en el repositorio); vLLM, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| AR-TTS Predictability Initial Checkpoint (2121-8) | 165,4 M | 4.096 | ja | Apache 2.0 | Checkpoint inicial para investigación en TTS autorregresivo con códec Kanade |
| llm-jp/llm-jp-3-150m-instruct3 | ~150 M | no disponible en la informacion | ja | no disponible en la informacion | LLM instruct japonés, base del anterior |
| Otros modelos TTS autorregresivos basados en LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros sistemas TTS no es posible con la información disponible, ya que este checkpoint no es un modelo TTS funcional sino un artefacto de inicialización para experimentos.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado para TTS: no produce audio utilizable y no debe emplearse como sintetizador de voz.
- Uso previsto exclusivamente de investigación y reproducibilidad; no está pensado para producción.
- Idioma limitado al japonés según la model card.
- Contexto máximo de 4.096 tokens, insuficiente para secuencias de audio largas sin segmentación.
- Riesgo de alucinación y sesgos heredados del modelo base `llm-jp-3-150m-instruct3`, no evaluados en la información disponible.
- La inicialización de las filas nuevas depende de la versión de PyTorch y de la CPU empleada, con posibles diferencias de redondeo float32 respecto al checkpoint publicado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base pertenece a LLM-jp (NII) y debe conservarse la atribución correspondiente.
- No se documentan cuantizaciones oficiales ni resultados de evaluación de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2121-8/ar-tts-predictability-initial-checkpoint
- Modelo base: https://huggingface.co/llm-jp/llm-jp-3-150m-instruct3
- Repositorio del artículo y código: https://github.com/NITtoba/ar-tts-predictability/tree/paper-v1.0
- Revisión del modelo base usada en la recreación: 5be263e1a3613cd5c163f41ad828c8de6a2aa6ec
- Revisión del checkpoint publicada: 0edfadaa85ad9c06d964ce842917e0a2fbf88534
