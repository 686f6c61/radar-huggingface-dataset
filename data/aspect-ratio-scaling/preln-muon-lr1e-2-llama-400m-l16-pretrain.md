# aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L16-pretrain

## Resumen

`preln-muon-lr1e-2-llama-400M-L16-pretrain` es un checkpoint de investigación distribuido por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, con arquitectura tipo LLaMA (transformer decoder-only) y normalización previa a la capa (pre-LN), entrenado con el optimizador Muon y una tasa de aprendizaje de 0,01. El sufijo L16 indica 16 capas, y el checkpoint corresponde al paso 7600 de un entrenamiento de preentrenamiento.

El repositorio no contiene un export estándar de Hugging Face, sino los ficheros crudos del checkpoint distribuido generado por OLMo-core, la librería de entrenamiento del Allen Institute for AI. Esto implica que no puede cargarse con `from_pretrained()` de Transformers, sino mediante las utilidades de OLMo-core (`load_model_and_optim_state()`). El tamaño del repositorio es de 1,9 GB, coherente con un modelo de 400M de parámetros en precisión completa más el estado del optimizador.

La relevancia de este checkpoint es fundamentalmente experimental: forma parte de un estudio sobre escalado de aspect ratio en transformers, y su interés radica en la combinación de Muon como optimizador con una arquitectura LLaMA pre-LN de profundidad moderada. No está pensado para uso en producción ni para consumo general, sino para reproducibilidad de experimentos de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo LLaMA con pre-LN |
| Parámetros totales | ~400M (según nombre del modelo) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint crudo OLMo-core (no safetensors estándar ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo LLaMA con normalización pre-LN, 16 capas y aproximadamente 400 millones de parámetros. El nombre del repositorio indica el uso del optimizador Muon (una variante de descenso de gradiente con ortogonalización de momentos, popularizada para entrenamiento eficiente de transformers) con una tasa de aprendizaje de 0,01. El entrenamiento se realizó con OLMo-core, el framework del Allen Institute for AI, y el checkpoint corresponde al paso 7600.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino posterior. El repositorio incluye el directorio `tokenizer/` junto con los ficheros del checkpoint distribuido, pero no se especifica qué tokenizador se empleó más allá de su presencia en el directorio. El contexto de investigación (estudio de escalado de aspect ratio) sugiere que el objetivo es comparar configuraciones arquitectónicas, no producir un modelo de propósito general.

## Capacidades

- Generación de texto causal: el modelo es un LM de preentrenamiento puro, capaz de continuar texto y completar secuencias.
- Razonamiento básico y modelado de lenguaje: al ser un modelo de 400M entrenado desde cero, sus capacidades de razonamiento complejo son limitadas.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; no se especifica la composición lingüística del corpus.
- No se ha documentado modo thinking, visión, audio ni capacidades multimodales.
- El modelo no está ajustado por instrucciones (no es instruct), por lo que no responde a formatos de chat de forma fiable.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint con OLMo-core para replicar los resultados del estudio de escalado de aspect ratio y comparar con otras configuraciones del mismo bench.
- Estudio comparativo de optimizadores: analizar el efecto de Muon con lr=1e-2 frente a AdamW u otros optimizadores en modelos de 400M, usando este checkpoint como punto de partida o referencia.
- Baseline para ajuste fino: servir como inicialización para tareas downstream de bajo coste computacional (clasificación de texto, etiquetado) dado su tamaño reducido.
- Investigación sobre normalización pre-LN: evaluar el comportamiento de la arquitectura pre-LN en profundidad 16 con el esquema de entrenamiento empleado.
- Análisis de checkpoints intermedios: al conservarse el layout original y el paso 7600, permite estudiar la dinámica de entrenamiento y la evolución de pesos.
- Docencia y experimentación académica: modelo pequeño (1,9 GB) que cabe en hardware modesto para prácticas de carga de checkpoints distribuidos y uso de OLMo-core.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp16/bf16 para los pesos del modelo (400M parámetros × 2 bytes); el repositorio de 1,9 GB incluye además el tokenizador y posiblemente estado adicional.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, etc.) es suficiente para cargar los pesos en precisión reducida.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, ya que se trata de un checkpoint crudo OLMo-core. Requiere conversión previa a un formato estándar (por ejemplo, safetensors de Transformers) usando las utilidades de OLMo-core.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| preln-muon-lr1e-2-llama-400M-L16-pretrain | ~400M | no disponible | no disponible | checkpoint crudo OLMo-core | Hugging Face (repo de investigación) |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | safetensors / Transformers | Hugging Face, uso abierto |
| TinyLlama 1.1B | ~1.1B | 2048 | Apache 2.0 | safetensors / GGUF | Hugging Face, ampliamente soportado |
| Pythia 410M | ~410M | 2048 | Apache 2.0 | safetensors / Transformers | Hugging Face, EleutherAI |

La comparativa es orientativa: los tres modelos alternativos son exports estándar listos para `from_pretrained()`, mientras que este checkpoint requiere OLMo-core y no está pensado para uso general.

## Limitaciones y advertencias

- No es un export estándar de Hugging Face: no funciona con `from_pretrained()` de Transformers ni con herramientas de inferencia convencionales sin conversión previa.
- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el repositorio original antes de cualquier uso en producción.
- Modelo de preentrenamiento sin ajuste por instrucciones: no responde de forma fiable a formatos de chat ni a instrucciones directas.
- Riesgo de alucinación y sesgos: al ser un LM entrenado desde cero con un corpus no documentado, los sesgos y la calidad de generación no están evaluados.
- Idiomas y contexto no documentados: se desconoce la cobertura lingüística y la longitud de contexto efectiva.
- Checkpoint de investigación: sin garantías de mantenimiento, soporte ni actualizaciones; descargas y likes nulos en el momento de la consulta.
- El estado del optimizador puede estar incluido en el repositorio, lo que incrementa el tamaño y no es necesario para inferencia pura.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr1e-2-llama-400M-L16-pretrain
- OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Repositorio OLMo (AI2): https://github.com/allenai/OLMo
