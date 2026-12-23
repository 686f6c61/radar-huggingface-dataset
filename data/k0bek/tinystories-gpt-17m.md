# k0bek/tinystories-gpt-17m

## Resumen

tinystories-gpt-17m es un transformer decoder-only de 17,3 millones de parametros implementado desde cero en PyTorch por el autor k0bek y entrenado sobre el corpus TinyStories (roneneldan/TinyStories). El modelo no usa `transformers`, `nn.Transformer` ni `nn.MultiheadAttention`: todos los componentes (RMSNorm, RoPE, atencion causal multi-cabeza, SwiGLU y weight tying) estan escritos a mano, lo que lo convierte en una pieza didactica para estudiar el funcionamiento interno de un LLM.

Con 8 capas, 6 cabezas de atencion, dimension de modelo 384 y una ventana de contexto de 256 tokens, el modelo completa historias infantiles en ingles sencillo con una perplejidad de validacion de 4,53 (val loss 1,5098) tras 426 millones de tokens vistos. El propio autor lo describe explicitamente como un proyecto de aprendizaje y no como un modelo utilizable en produccion.

Su relevancia es formativa: permite inspeccionar un pipeline completo de entrenamiento (tokenizador BPE propio de 8192 tokens, bucle de entrenamiento, schedule de learning rate) en un repositorio de 0,1 GB que se ejecuta en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (pre-norm, causal) |
| Parametros totales | 17.308.032 (14.162.304 excluyendo embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (con `config.json`, `tokenizer.json` y dos archivos Python de definicion del modelo) |

Datos adicionales de arquitectura: 8 capas, 6 cabezas, `d_model` 384, `head_dim` 64, FFN oculto de 1024 con SwiGLU, RoPE con theta 10000, RMSNorm pre-norm, vocabulario de 8192 tokens con BPE a nivel de byte entrenado sobre el propio corpus y pesos de `lm_head` atados a los embeddings.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico con atencion causal multi-cabeza y embeddings posicionales rotatorios (RoPE) aplicados sobre Q y K. La normalizacion es RMSNorm en configuracion pre-norm y la FFN usa SwiGLU con dimension intermedia de 1024 (aproximadamente 8/3 de `d_model`). La capa de salida comparte pesos con el embedding de entrada, de modo que `lm_head.weight` no se almacena por separado en `model.safetensors`.

El entrenamiento se realizo sobre TinyStories con un presupuesto de 458 millones de tokens (una epoca completa del corpus), muestreando ventanas aleatorias de 256 tokens. Se usaron 56.000 pasos con batch de 8192 tokens por paso, AdamW con beta (0,9; 0,95), weight decay 0,1 solo en parametros de dimension 2 o superior, warmup lineal de 200 pasos y schedule coseno de 1e-3 a 1e-4, con gradient clipping de 1,0. El hardware fue una unica NVIDIA A100 40GB en una particion MIG de 5 GB (14 de 108 SMs), con bf16 y TF32 mas `torch.compile`, completando el entrenamiento en 75 minutos a unos 104.500 tokens por segundo.

El autor documenta una comparativa de presupuestos de datos con arquitectura y hiperparametros identicos: 49M tokens (2,8 tokens/parametro) dan val loss 1,8396 y perplejidad 6,29; 98M tokens (5,7 tokens/parametro) dan val loss 1,6643 y perplejidad 5,28; y 426M tokens (25 tokens/parametro) alcanzan val loss 1,5098 y perplejidad 4,53. La curva de perplejidad se aplana a partir del paso 45.000, lo que el autor atribuye a falta de capacidad del modelo y no de datos, ya que el tamano Chinchilla-optimo para 458M tokens seria de unos 23M de parametros.

## Capacidades

- Generacion de texto autoregresiva en ingles sencillo, orientada a completar historias infantiles.
- Continuacion de narraciones con cadenas causales basicas entre parrafos (un problema provoca una reaccion y esta un desenlace) en las ejecuciones mas largas.
- Mantenimiento consistente de gramatica, puntuacion de dialogo y coherencia de personajes a corto alcance.
- Decodificacion configurable: `temperature`, `top_k`, `top_p` y `eos_token_id` (id 0 para fin de texto); `temperature=0` activa decodificacion voraz.
- Tokenizador BPE a nivel de byte propio de 8192 tokens, incluido en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, matemeticas, codigo, vision, audio ni modo de pensamiento.
- No dispone de ajuste por instrucciones: completa texto en lugar de responder preguntas.

## Casos de uso

- Estudio didactico de arquitecturas transformer: el repositorio contiene la implementacion completa de RMSNorm, RoPE, atencion causal y SwiGLU en dos archivos Python, por lo que sirve para que estudiantes de machine learning tracen cada componente desde el codigo hasta el resultado numerico.
- Experimentacion con schedules de entrenamiento y presupuestos de datos: la tabla comparativa de tres ejecuciones (49M, 98M y 426M tokens) permite reproducir el analisis de escalado de tokens por parametro en un entorno de una sola GPU.
- Reproduccion de un pipeline de tokenizacion desde cero: el `tokenizer.json` y el corpus TinyStories permiten practicar el entrenamiento de un BPE a nivel de byte y medir el efecto del tamano de vocabulario (8192) en la perplejidad.
- Generacion de cuentos infantiles en ingles como demostracion de inferencia: con prompts del tipo "Once upon a time" y 200 tokens nuevos, el modelo produce narraciones gramaticalmente correctas aptas para ilustrar el comportamiento de un LLM sin alineacion.
- Benchmark de latencia en CPU frente a GPU: el autor mide 79 tokens por segundo en CPU Apple M1 frente a 6 tokens por segundo en la GPU de la misma maquina, un caso practico para estudiar el coste de lanzamiento de kernels en inferencia token a token con modelos pequenos.
- Base para ejercicios de fine-tuning o destilacion: al ser un modelo de 17,3M de parametros con licencia MIT y pesos en safetensors, puede usarse como punto de partida en practicas de ajuste supervisado sobre dominios restringidos.
- Validacion de infraestructura de despliegue: su reducido tamano permite probar integraciones de carga de safetensors, tokenizadores Hugging Face `tokenizers` y bucles de generacion personalizados sin depender de `transformers`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation loss | 1,5098 |
| Validation perplexity | 4,53 |
| Paso alcanzado | 52.000 de 56.000 |
| Tokens vistos | 426M (la ejecucion cubrio 458,8M, una epoca completa) |
| Val loss con 49M tokens | 1,8396 (perplejidad 6,29) |
| Val loss con 98M tokens | 1,6643 (perplejidad 5,28) |
| Throughput de entrenamiento | ~104.500 tokens/s en A100 40GB MIG 1g.5gb |
| Throughput de inferencia | 79 tokens/s en CPU Apple M1; 6 tokens/s en la GPU de la misma maquina |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 17,3M de parametros; en bf16 o fp16 ocupa aproximadamente 35 MB de pesos, y en fp32 unos 69 MB. Con el estado de activaciones y el tokenizador, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el entrenamiento original se ejecuto en una particion MIG de 5 GB de una A100 40GB.
- Cabe en GPU consumer: si, en cualquier RTX, GTX o integrada moderna; tambien en CPU, donde el autor reporta un rendimiento notablemente superior (79 tokens/s en Apple M1 frente a 6 tokens/s en GPU).
- Opciones de despliegue: no es cargable con `transformers`; requiere descargar el repositorio y cargar `model.safetensors` con `safetensors.torch.load_file`, instanciando la clase `GPT` de `modeling_tinystories_gpt.py` con `ModelConfig` de `configuration_tinystories_gpt.py` y el tokenizador con la libreria `tokenizers`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 79 tokens/s en CPU Apple M1 y 6 tokens/s en GPU en la misma maquina, segun mediciones del autor. La generacion es mas rapida en CPU porque la inferencia token a token no amortiza el coste de lanzamiento de kernels en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Carga con `transformers` |
|---|---|---|---|---|---|
| tinystories-gpt-17m | 17,3M | 256 | TinyStories, 458M tokens | MIT | No |
| Modelos TinyStories de referencia (p. ej. variantes de 1M a 33M) | 1M-33M | variable, no disponible | TinyStories | variable, no disponible | variable |
| GPT-2 small | 124M | 1024 | WebText, ~40B tokens | MIT | Si |
| SmolLM-135M | 135M | 2048 | corpus web curado | Apache 2.0 | Si |

La comparativa con modelos de la misma categoria se limita a rasgos estructurales: tinystories-gpt-17m es entre 7 y 8 veces menor que GPT-2 small y SmolLM-135M, tiene una ventana de contexto de 256 tokens frente a 1024 y 2048, y no es compatible con la libreria `transformers`, a diferencia de los otros dos. No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- El autor declara explicitamente que es un proyecto de aprendizaje y no un modelo util.
- No completa preguntas: al no tener ajuste por instrucciones, ante una pregunta continua el texto en la voz de la pregunta.
- La logica narrativa se degrada: la gramatica, la puntuacion de dialogo y la consistencia de personajes se mantienen, pero la causalidad falla; aparecen objetos sin introducir y moralejas desconectadas de la historia.
- Dominio unico: ingles sencillo de cuentos infantiles con vocabulario de un nino de 3 a 4 anos; cualquier otro contenido queda fuera de distribucion.
- Sin trabajo de seguridad de ningun tipo: no hay filtrado, alineacion ni evaluacion mas alla de la perdida de validacion, y hereda lo que contenga TinyStories.
- Contexto de 256 tokens: los prompts mas largos se recortan por la izquierda.
- Riesgo de alucinacion alto en cualquier uso fuera del dominio de cuentos, dado que el modelo solo modela la distribucion de TinyStories.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no es funcionalmente apto para produccion.
- La carga requiere `strict=False` en `load_state_dict` porque `lm_head.weight` esta atado al embedding y no se almacena por separado.
- No es compatible con `transformers`, vLLM, llama.cpp ni Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k0bek/tinystories-gpt-17m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
