# aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L16-pretrain

## Resumen

El modelo `mhc-muon-lr2e-3-llama-400M-L16-pretrain` es un checkpoint de investigación en bruto (raw checkpoint) de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros, entrenado por el usuario `aspect-ratio-scaling`. El nombre codifica varias decisiones de diseño del experimento: una variante de arquitectura LLaMA con 16 capas (L16), un optimizador Muon con una tasa de aprendizaje de 2e-3, y un componente etiquetado como "mhc" (probablemente una variante de atención o normalización, aunque no se detalla en la información disponible). El checkpoint se corresponde con el paso 7600 de un entrenamiento de preentrenamiento.

El modelo se distribuye como checkpoint distribuido nativo de OLMo-core, no como un export estándar cargable con `from_pretrained()`. Esto lo sitúa como un artefacto de investigación reproducible más que como un modelo listo para producción: está pensado para que otros investigadores reproduzcan el entrenamiento o conviertan los pesos a un formato utilizable mediante las utilidades de OLMo-core.

La relevancia de este modelo es acotada y experimental. Forma parte de un estudio sobre escalado de aspect ratio en la arquitectura (de ahí el nombre del autor), y su interés reside en el efecto del optimizador Muon y la configuración L16 sobre el rendimiento de un transformer pequeño. No hay información publicada sobre benchmarks, licencia, idiomas o rendimiento, por lo que debe tratarse como material de investigación sin garantías de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo LLaMA (16 capas, L16); variante "mhc" no detallada |
| Parametros totales | ~400M (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bruto, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido OLMo-core (raw, no safetensors ni GGUF) |
| Libreria | olmo-core |
| Tamano del repo | 2.5 GB (2.31 GiB de archivos seleccionados) |
| Paso del checkpoint | step7600 |
| Tokenizer incluido | Si (directorio `tokenizer/`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de tipo LLaMA con 16 capas, según se deduce del sufijo `L16` del nombre. El prefijo `mhc` sugiere una modificación arquitectónica concreta (posiblemente una variante de atención multi-cabeza o de normalización), pero la model card no describe en qué consiste, por lo que no es posible detallar su funcionamiento. El entrenamiento emplea el optimizador Muon con una tasa de aprendizaje de 2e-3, una elección poco habitual frente a AdamW que forma parte del objeto de estudio del experimento.

El checkpoint corresponde al paso 7600 de un preentrenamiento realizado con el framework OLMo-core. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino posterior. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El repositorio conserva el layout original del checkpoint distribuido para permitir la reproducibilidad y una eventual conversión posterior.

## Capacidades

- Generación de texto causal: al ser un modelo de lenguaje causal preentrenado, su capacidad principal es la predicción del siguiente token y la generación de texto.
- Razonamiento y código: no hay información publicada sobre su rendimiento en tareas de razonamiento, matemáticas o generación de código; al ser un modelo de 400M preentrenado, se espera un rendimiento limitado en estas áreas.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Agentes y razonamiento multi-paso: no disponible; no se documenta soporte.
- Capacidades multilingües: no disponible; no se especifican idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Uso como base para experimentación: su capacidad práctica principal es servir de punto de partida para estudios de escalado, comparación de optimizadores o conversión a formatos estándar.

## Casos de uso

- Reproducción de experimentos de escalado: el checkpoint permite a investigadores reproducir el entrenamiento del paso 7600 y comparar el efecto del optimizador Muon frente a AdamW en un transformer de 400M, cargándolo con `load_model_and_optim_state()` de OLMo-core.
- Estudio del efecto del aspect ratio: dado el nombre del autor (`aspect-ratio-scaling`), el modelo sirve para analizar cómo distintas configuraciones de profundidad y anchura afectan al rendimiento en modelos pequeños.
- Conversión a formatos estándar: el checkpoint puede convertirse a safetensors o GGUF para su uso con librerías de inferencia convencionales, lo que permite integrarlo en pipelines existentes tras el proceso de conversión.
- Base para ajuste fino experimental: al ser un modelo de 400M, cabe en GPUs de consumo y puede usarse como punto de partida para experimentos de fine-tuning con recursos limitados.
- Investigación sobre tokenizers: el repositorio incluye el directorio `tokenizer/`, lo que permite estudiar el vocabulario y las decisiones de tokenización del experimento de forma aislada.
- Docencia y formación: un modelo pequeño con checkpoint reproducible es adecuado para enseñar el flujo completo de entrenamiento, carga y conversión de modelos con OLMo-core en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~400M parámetros, en fp16 requiere aproximadamente 0.8 GB de pesos; en fp32, unos 1.6 GB; en cuantización de 8 bits, alrededor de 0.4 GB. A esto hay que sumar la memoria del estado de activaciones y del contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o superior es adecuada. Para entrenamiento o ajuste fino, se recomienda una RTX 4090 o una A100/H100 si se quiere mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (RTX 3060 en adelante) para inferencia.
- Opciones de despliegue: el checkpoint en bruto requiere OLMo-core para su carga; para usar vLLM, llama.cpp, Ollama o TGI sería necesaria una conversión previa a safetensors o GGUF, que no está documentada en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mhc-muon-lr2e-3-llama-400M-L16-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core raw | Hugging Face (0 descargas) |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| Pythia-410M | 410M | 2048 | Apache 2.0 | safetensors | Hugging Face, EleutherAI |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparación es orientativa: los modelos alternativos son exportaciones estándar con licencia clara y benchmarks publicados, mientras que este checkpoint es un artefacto de investigación sin datos de rendimiento ni licencia declarada. No se dispone de información para comparar rendimiento real.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- Formato no estándar: es un checkpoint distribuido OLMo-core, no cargable con `from_pretrained()`; requiere las utilidades de OLMo-core y un proceso de conversión para su uso con librerías convencionales.
- Sin benchmarks publicados: no hay evidencia de rendimiento en ninguna tarea, por lo que no puede evaluarse su calidad frente a alternativas.
- Modelo de investigación: al ser un checkpoint de un experimento de escalado, no ha pasado por fases de alineación (RLHF/DPO) documentadas, por lo que es probable que genere contenido sesgado, incoherente o alucinado.
- Idiomas no especificados: se desconoce qué idiomas cubre el tokenizer y el dataset de entrenamiento.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada.
- Riesgo de alucinación: inherente a un modelo causal preentrenado de 400M sin ajuste instructivo; no debe usarse en aplicaciones donde la precisión factual sea crítica.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr2e-3-llama-400M-L16-pretrain
- Repositorio OLMo-core (framework de entrenamiento): https://github.com/allenai/OLMo-core
- Documentación de OLMo (AllenAI): https://github.com/allenai/OLMo
- Paper de Muon (optimizador): no disponible en la información proporcionada
