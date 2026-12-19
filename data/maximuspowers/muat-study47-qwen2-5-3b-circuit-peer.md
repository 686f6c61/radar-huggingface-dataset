# maximuspowers/muat-study47-qwen2.5-3b-circuit-peer

## Resumen

`muat-study47-qwen2.5-3b-circuit-peer` es un checkpoint experimental publicado por el usuario maximuspowers en Hugging Face, descrito en su model card como el resultado del "Study 47 Qwen2.5-3B Track C product-key PEER circuit-of-experts". Se trata, por tanto, de una variante derivada de la arquitectura Qwen2.5-3B en la que se sustituye o aumenta el bloque feed-forward por un mecanismo PEER (product-key memory) organizado como circuito de expertos, un enfoque de memoria direccionable por claves de producto inspirado en trabajos como PEER de DeepMind.

El repositorio contiene 10 ficheros archivados que suman 12,74 GiB y declara 6.832.832.512 parámetros totales según los metadatos del Hub, muy por encima de los ~3,1B de un Qwen2.5-3B estándar, lo que es coherente con la expansión de parámetros que introduce una memoria PEER. El tag `qwen2_moe` confirma que el modelo se serializa con la arquitectura MoE de la familia Qwen2.

Su relevancia es fundamentalmente de investigación: no hay pipeline declarado, ni licencia, ni idiomas, ni descargas ni likes, y la model card es mínima. Debe tratarse como un artefacto de experimento reproducible asociado al repositorio `maximus-powers/muat`, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con memoria PEER product-key (circuit-of-experts), tag `qwen2_moe` |
| Parametros totales | 6.832.832.512 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible (al derivar de Qwen2.5-3B se espera multilingue, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,7 GB (10 ficheros, 12,74 GiB) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card identifica el checkpoint como "Track C product-key PEER circuit-of-experts" dentro del "Study 47" del proyecto `muat`. La nomenclatura apunta a una arquitectura híbrida: una base Qwen2.5-3B (transformer decoder-only con atención completa y RoPE) en la que las capas feed-forward se reemplazan o complementan con módulos PEER, es decir, memorias de pares clave-valor de gran capacidad donde cada token recupera expertos mediante producto de claves. El tag `qwen2_moe` indica que la configuración se exporta con el formato MoE de Qwen2, lo que permite cargar el modelo con implementaciones que soporten ese tipo de capas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases de ajuste supervisado, RLHF o DPO, ni sobre hiperparámetros del circuito de expertos (número de expertos, dimensión de claves, estrategia de enrutamiento). Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal. Todo lo anterior debe considerarse no disponible.

## Capacidades

- Generación de texto autoregresiva heredada de la base Qwen2.5-3B, sujeta a verificación empírica tras el reemplazo de capas por módulos PEER.
- Razonamiento y conocimiento general esperables de un modelo de ~3B, aunque el efecto de la memoria PEER sobre estas capacidades no está documentado.
- Generación de código y matemáticas: plausible por la base Qwen2.5, sin benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no disponible; depende de si se conserva el chat template de Qwen2.5.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la base Qwen2.5 cubre decenas de idiomas, pero el checkpoint no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; no hay indicios de modalidades adicionales.

## Casos de uso

- Investigación sobre memorias product-key: el checkpoint sirve para reproducir y analizar el comportamiento de un circuito de expertos PEER sobre una base Qwen2.5-3B, comparando perplejidad y recuperación de conocimiento frente al modelo original.
- Estudio de escalado de parámetros en MoE: con 6,83B parámetros totales frente a ~3,1B de la base, permite medir cuánto rendimiento adicional aporta la memoria expandida y a qué coste de VRAM.
- Experimentos de interpretabilidad: los módulos PEER exponen claves y valores recuperables, lo que facilita analizar qué memorias se activan para cada token en tareas controladas.
- Evaluación de enrutamiento: útil para probar estrategias de selección de expertos (top-k, umbrales, balanceo de carga) en un entorno pequeño y reproducible.
- Reproducción de resultados del proyecto muat: el repositorio GitHub asociado documenta el estudio, por lo que el checkpoint actúa como artefacto de verificación de sus conclusiones.
- Base para fine-tuning experimental: al estar en safetensors y con arquitectura Qwen2 MoE, puede adaptarse con LoRA o QLoRA para probar si la memoria PEER mejora la retención de conocimiento específico de dominio.

No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines CI/CD, dado que no hay benchmarks, licencia ni garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 13,7 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB de pesos, más overhead; cabría en GPUs de 12-16 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB de pesos; podría ejecutarse en GPUs consumer de 8 GB, siempre que la implementación soporte cuantización de capas MoE/PEER.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto corto o 8 bits; RTX 3090/4080 para cuantización de 8 bits.
- Opciones de despliegue: vLLM o TGI si la implementación soporta el tag `qwen2_moe` y los módulos PEER; llama.cpp/Ollama solo si existe conversión a GGUF, no publicada. Dado el carácter experimental, es probable que requiera código personalizado del repositorio muat.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| muat-study47-qwen2.5-3b-circuit-peer | 6,83B totales | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint experimental PEER/MoE |
| Qwen2.5-3B | ~3,1B | 32.768 tokens (128K en variantes) | Apache 2.0 (Qwen2.5) | Ampliamente disponible | Base del experimento, benchmarks publicados |
| Qwen2.5-7B | ~7,6B | 128K tokens | Apache 2.0 | Ampliamente disponible | Alternativa densa de tamaño similar al total del checkpoint |
| PEER (DeepMind) | no disponible | no disponible | investigación | Paper y código de referencia | Inspiración arquitectónica, no es un modelo listo para uso |

La comparativa debe leerse con cautela: el checkpoint no publica benchmarks ni licencia, por lo que no es directamente comparable en rendimiento con Qwen2.5-3B o Qwen2.5-7B.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse que iguale o supere a Qwen2.5-3B.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue.
- Idiomas no declarados: el soporte multilingüe es una suposición basada en la base, no un hecho verificado.
- Riesgo de alucinación: desconocido; los modelos de ~3B con memorias expandidas pueden recuperar información incorrecta si las claves no están bien entrenadas.
- Sesgos: no documentados; hereda los de la base Qwen2.5 y los del corpus de entrenamiento del estudio.
- Compatibilidad de despliegue limitada: al ser un checkpoint experimental con capas PEER, es probable que no cargue en vLLM, TGI o llama.cpp sin adaptaciones.
- Contexto máximo no especificado: no se debe asumir la ventana de 32K/128K de Qwen2.5 sin verificación.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar como artefacto de investigación.
- La model card es mínima y no documenta el proceso de entrenamiento ni los datos utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/maximuspowers/muat-study47-qwen2.5-3b-circuit-peer
- Repositorio del proyecto: https://github.com/maximus-powers/muat
- Paper de referencia PEER (product-key memory): no disponible en la información proporcionada
- Blog o demo: no disponible
