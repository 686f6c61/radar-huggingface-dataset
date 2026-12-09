# iamtatsuki05/Llama-JP-3B-init

## Resumen

Llama-JP-3B-init es un checkpoint de inicialización aleatoria con arquitectura Llama, publicado por el desarrollador independiente iamtatsuki05 dentro del proyecto MIREI. No se trata de un modelo entrenado ni utilizable para inferencia: es un punto de partida para preentrenamiento que reutiliza la configuración y el tokenizador de sbintuitions/sarashina2.2-3b, un modelo japonés de referencia. Su propósito es servir como base reproducible para experimentos de entrenamiento desde cero en japonés.

El modelo cuenta con aproximadamente 3.355 millones de parámetros según los pesos en safetensors (la model card indica 3.093M y 2.831M sin embeddings), una dimensión de embedding de 2560, una longitud máxima de secuencia de 8192 tokens y un tokenizador SentencePiece con vocabulario de 102.400 entradas. La arquitectura emplea codificación posicional RoPE y está pensada exclusivamente para japonés.

Su relevancia es metodológica más que práctica: forma parte de una serie de checkpoints de inicialización (junto a ModernBERT-JP-3B-init) que comparten el tokenizador de sarashina2.2 y permiten comparar arquitecturas encoder frente a decoder bajo condiciones controladas, tal como se documenta en los artículos citados por el autor. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 3.355.609.600 (safetensors); la model card indica 3.093M y 2.831M sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (checkpoint aleatorio; no se publican cuantizaciones) |
| Idiomas soportados | japones |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 2560 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Libreria | transformers (>=4.51.0), accelerate (>=1.6.0), sentencepiece (>=0.2.0), flash-attn (>=2.7.3) |
| Tamano del repo | 6,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama, con dimensión de embedding de 2560, codificación posicional RoPE y una ventana máxima de 8192 tokens. Reutiliza la configuración y el tokenizador SentencePiece de sbintuitions/sarashina2.2-3b, con un vocabulario de 102.400 tokens optimizado para japonés. El checkpoint se distribuye en bfloat16 y se carga con transformers usando FlashAttention 2.

No ha habido entrenamiento: los pesos son de inicialización aleatoria. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO, porque el modelo no ha pasado por ninguna de ellas. La innovación técnica del proyecto MIREI es la comparabilidad: todos los checkpoints de la serie comparten el mismo tokenizador y condiciones, lo que permite aislar el efecto de la arquitectura (Llama decoder frente a ModernBERT encoder) en experimentos de embeddings de frases y preentrenamiento.

## Capacidades

- Generación de texto: no disponible en la práctica; al ser pesos aleatorios, la salida es ruido sin coherencia.
- Razonamiento, código y matemáticas: no disponible por la misma razón.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: únicamente japonés según la model card; sin entrenamiento, no hay competencia lingüística real.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso previsto: inicialización de preentrenamiento y experimentación arquitectónica.

## Casos de uso

- Preentrenamiento desde cero en japonés: el checkpoint sirve como punto de partida con configuración y tokenizador ya validados (sarashina2.2), lo que ahorra trabajo de definición de arquitectura y vocabulario.
- Experimentos controlados de arquitectura: al compartir tokenizador con ModernBERT-JP-3B-init, permite comparar decoder frente a encoder bajo condiciones idénticas, tal como plantean los artículos del autor.
- Investigación en embeddings de frases: la serie MIREI está orientada al análisis de qué hace fuertes a los embeddings basados en decoder; este checkpoint es la base limpia para esos estudios.
- Reproducibilidad de pipelines de entrenamiento: sirve para validar scripts de entrenamiento, checkpoints, sharding y carga en transformers antes de lanzar runs costosos.
- Pruebas de infraestructura: con 3,3 mil millones de parámetros y 6,7 GB en bfloat16, es útil para validar despliegues de entrenamiento distribuido, FlashAttention 2 y integración con accelerate.
- Docencia y formación: permite ilustrar el ciclo completo de preentrenamiento de un modelo japonés sin partir de cero en la definición del tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint de inicialización aleatoria, no tiene sentido evaluarlo en MMLU, HumanEval, GSM8K ni tareas similares: cualquier métrica reflejaría azar, no capacidad aprendida.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para secuencias cortas.
- VRAM estimada en float32: alrededor de 13,4 GB solo para pesos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento; RTX 4090, RTX 3090 o RTX 4080 para pruebas de carga e inferencia con pesos aleatorios.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bfloat16 para secuencias moderadas; con cuantización a 8 bits cabría en 8 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers con accelerate y FlashAttention 2 es la vía documentada; vLLM, llama.cpp, Ollama y TGI no están verificados para este checkpoint y, al no estar entrenado, su utilidad es limitada.
- Latencia y throughput: no disponible; no se han publicado mediciones y carecen de sentido para un modelo sin entrenar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-JP-3B-init (este) | 3.355M | 8192 | Inicialización aleatoria | MIT | Hugging Face |
| sbintuitions/sarashina2.2-3b | ~3B | no disponible en la informacion | Entrenado para japonés | no disponible en la informacion | Hugging Face |
| iamtatsuki05/ModernBERT-JP-3B-init | 3309M (3047M sin embeddings) | no disponible en la informacion | Inicialización aleatoria | MIT | Hugging Face |

La comparación relevante es con sarashina2.2-3b, del que hereda configuración y tokenizador pero no los pesos entrenados, y con ModernBERT-JP-3B-init, su contraparte encoder en la serie MIREI. Frente a sarashina2.2-3b, este checkpoint no ofrece capacidades lingüísticas; su valor es exclusivamente como base de entrenamiento.

## Limitaciones y advertencias

- No es un modelo utilizable: los pesos son aleatorios y la generación de texto produce salidas sin sentido.
- No ha recibido entrenamiento, por lo que no hay sesgos medidos ni evaluación de alucinación posible; cualquier uso en producción es inviable.
- El soporte lingüístico declarado es solo japonés; no se ha validado ningún otro idioma.
- La licencia MIT permite uso comercial, pero el modelo en sí no aporta funcionalidad comercializable sin un preentrenamiento previo.
- Depende de versiones concretas de transformers, accelerate, sentencepiece y flash-attn; incompatibilidades pueden impedir la carga.
- La model card indica 3.093M de parámetros mientras que los safetensors suman 3.355M; la discrepancia probablemente se debe al conteo con y sin embeddings, pero conviene verificarla al integrar el checkpoint.
- No se publican cuantizaciones, resultados de benchmarks ni métricas de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-JP-3B-init
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Modelo base de configuración y tokenizador: https://huggingface.co/sbintuitions/sarashina2.2-3b
- Colección del tokenizador sarashina2.2: https://huggingface.co/collections/sbintuitions/sarashina22
- Checkpoint encoder de la serie: https://huggingface.co/iamtatsuki05/ModernBERT-JP-3B-init
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
