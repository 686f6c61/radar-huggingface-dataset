# adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp8

## Resumen

Celerity 504M 8K es un checkpoint de investigación de la familia Celerity, entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Se trata de un modelo transformer de aproximadamente 504 millones de parámetros con una longitud máxima de secuencia de 8192 tokens, entrenado sobre 4.024 millones de tokens (un ratio nominal de 8 tokens por parámetro) y convertido desde el formato nativo de Cerebras al formato de Hugging Face.

El modelo forma parte de un experimento de ablación denominado `ad0_ild_tpp8`, centrado en el estudio de esquemas de dropout de atención dependientes de la capa (con un endpoint de dropout de atención de 0 y escalado lineal por capa). Esto lo convierte en una pieza de investigación sobre regularización y dinámica de entrenamiento más que en un modelo orientado a producción.

Su relevancia es acotada: no dispone de model card orientada a uso general, no se han publicado benchmarks y el repositorio no registra descargas ni interacciones. Es útil para investigadores interesados en reproducir o analizar los efectos de las políticas de dropout de atención en modelos de tamaño medio entrenados con el stack de Cerebras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, presumiblemente; no confirmado explícitamente) |
| Parámetros totales | ~504M (según nombre del modelo; no confirmado en la model card) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`), con `custom_code` y carga mediante `trust_remote_code=True` |

## Arquitectura y entrenamiento

La model card describe un transformer con embeddings posicionales de tipo ALiBi, longitud máxima de secuencia de 8192 tokens y un esquema de dropout de atención dependiente de la capa con escalado lineal y endpoint 0 (es decir, sin dropout de atención efectivo en el extremo de la programación). El dropout residual, el stochastic depth y el LayerDrop están todos a 0.0. El entrenamiento se realizó con el runtime `cbcore 2.6.0` sobre 2 sistemas CSX de Cerebras, con un batch global de 48, learning rate pico de 0.15, weight decay de ~0.00236 y `tau_ema` de ~0.2759.

El modelo se entrenó durante 10.234 pasos sobre 4.024.172.544 tokens, con un ratio nominal de 8 tokens por parámetro. El dataset es CommonPile, aumentado con un pool TPP de 103.000 millones de tokens con shuffle global, con posible repetición limitada para Pressbooks. No se menciona RLHF, DPO ni fases de alineación posteriores al preentrenamiento. La conversión desde el checkpoint original (`checkpoint_10234.mdl`) se realizó con un commit concreto del conversor, lo que sugiere que el objetivo principal es la reproducibilidad del experimento.

## Capacidades

- Generación de texto autoregresiva (capacidad base de un modelo de lenguaje preentrenado).
- Modelado de lenguaje con contexto de hasta 8192 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas de entrenamiento más allá de CommonPile).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Al ser un checkpoint de ablación sin ajuste fino, no cabe esperar capacidades de instrucción o chat.

## Casos de uso

- Investigación sobre regularización: el modelo permite estudiar el efecto de políticas de dropout de atención dependientes de la capa (endpoint 0, escalado lineal) frente a dropout uniforme, comparando checkpoints de la misma familia de ablaciones.
- Reproducibilidad de experimentos con Cerebras: sirve para validar la conversión de checkpoints nativos (`checkpoint_10234.mdl`) al formato Hugging Face y comprobar la equivalencia de comportamiento.
- Análisis de embeddings posicionales ALiBi: con contexto de 8192 tokens, es útil para estudiar extrapolación posicional y degradación de atención en secuencias largas.
- Modelado de lenguaje base sobre CommonPile: permite evaluar la calidad del preentrenamiento sobre este corpus en un modelo de ~500M de parámetros.
- Baseline para comparativas de eficiencia: al ser un modelo pequeño, se puede usar como referencia en estudios de throughput y escalado de tokens por parámetro.
- Docencia y prototipado: su tamaño permite ejecutarlo en hardware modesto para experimentos académicos de modelado de lenguaje, siempre que se acepte la ausencia de ajuste instructivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~2 GB solo para pesos (504M × 4 bytes), más activaciones y caché KV para 8192 tokens; en fp16/bf16, ~1 GB para pesos. El tamaño del repo (1.0 GB) es coherente con pesos en precisión reducida.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para contexto completo en fp16; A100/H100 no son necesarias para inferencia, pero sí para reproducir el entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB), RTX 4070, RTX 4090 y superiores, dependiendo de la implementación y del contexto utilizado.
- Opciones de despliegue: requiere `trust_remote_code=True` y código personalizado (`custom_code`), por lo que la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada ni documentada. La carga estándar sería mediante `transformers` con el código remoto del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 504M 8K (este) | ~504M | 8192 | no disponible | Hugging Face, repo de 1.0 GB | Checkpoint de ablación, requiere `trust_remote_code` |
| Alternativas de ~500M (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 360M–500M | 4K–32K | Apache 2.0 / otras | Hugging Face, ampliamente soportadas | Modelos con ajuste instructivo y ecosistema de despliegue maduro |
| Modelos de investigación de Cerebras (familia Celerity) | variable | variable | no disponible | Hugging Face | Misma procedencia y stack de entrenamiento |

La comparación directa con modelos comerciales de tamaño similar es limitada porque este checkpoint no está orientado a uso general ni dispone de benchmarks publicados; las alternativas citadas se incluyen solo como referencia de categoría.

## Limitaciones y advertencias

- No es un modelo ajustado para instrucciones ni para chat; su uso esperado es investigación y modelado de lenguaje base.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinación; se desconoce su comportamiento en dominios sensibles.
- El dataset (CommonPile) puede contener sesgos y datos de baja calidad; no hay filtrado documentado en la model card.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de cargarlo.
- La compatibilidad con herramientas de despliegue estándar (vLLM, llama.cpp, TGI) no está documentada y puede requerir adaptaciones.
- El contexto máximo es de 8192 tokens; secuencias más largas no están soportadas según la model card.
- El checkpoint proviene de una ablación concreta y no representa necesariamente el mejor modelo de la familia Celerity.
- No hay información sobre idiomas soportados; el rendimiento fuera del inglés (si CommonPile es mayoritariamente inglés) es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
