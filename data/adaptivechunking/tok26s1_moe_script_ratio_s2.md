# AdaptiveChunking/tok26s1_moe_script_ratio_s2

## Resumen

tok26s1_moe_script_ratio_s2 es un modelo de investigación desarrollado por AdaptiveChunking dentro de la familia Beetle-HNet. Se trata de un modelo H-Net (arquitectura jerárquica de chunking dinámico) de nivel de byte con un router MoE (mixture of experts) entrenado con un objetivo de tipo `ratio` y una política de de-chunking basada en media móvil exponencial (EMA). El modelo no es un LLM conversacional al uso: es un experimento de tokenización y segmentación adaptativa que aprende a agrupar bytes en chunks de forma dinámica, con un router que decide la composición de expertos por chunk.

El modelo tiene 23.043.328 parámetros totales (unos 23 millones), lo que lo sitúa en la escala de un modelo pequeño de investigación, y fue entrenado durante 6000 pasos sobre secuencias de 32 × 1024 bytes en seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). Su relevancia actual es metodológica: explora cómo un mecanismo de chunking dinámico a nivel de byte puede sustituir o complementar la tokenización subword clásica, un problema abierto en modelos multilingües con escrituras diversas.

El repositorio incluye checkpoints por fase (`step-N`) con estado completo del entrenador y pesos en safetensors, además de sondas de frontera FLORES+ una vez finalizado el entrenamiento. La licencia es Apache 2.0 y la librería declarada es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (`architecture=hnet_moe_router`), chunking dinámico a nivel de byte |
| Parametros totales | 23.043.328 |
| Parametros activos | no disponible |
| Longitud de contexto | 32 × 1024 bytes por secuencia de entrenamiento (contexto efectivo por chunk no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; `config.json["tied_weights"]` mapea los nombres eliminados) y checkpoint PyTorch (`training_state/checkpoint.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (hierarchical network) con router MoE, orientada a operar directamente sobre bytes y a aprender segmentaciones (chunks) de longitud variable mediante un mecanismo de chunking dinámico. El objetivo de entrenamiento es de tipo `ratio` con `schedule=None` y de-chunking `ema` (media móvil exponencial), lo que sugiere que el modelo aprende a decidir cuándo cerrar un chunk y cómo agregar la representación resultante. El router MoE selecciona la combinación de expertos por chunk, lo que permite especialización por tipo de contenido o escritura.

El entrenamiento se realizó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas con escrituras diversas (latina, cirílica, devanagari, tailandesa y han). El repositorio conserva checkpoints en una programación logarítmica consciente de fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k), lo que facilita el análisis de la evolución del chunking. No se especifican en la información disponible detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación adaptativa en chunks.
- Router MoE que asigna expertos por chunk, permitiendo especialización interna.
- Procesamiento multilingüe sobre seis escrituras: latina, cirílica, devanagari, tailandesa y han (en, tr, ru, hi, th, zh).
- Sondas de frontera FLORES+ para evaluar la calidad de la segmentación en límites de palabra y frase.
- Checkpoints intermedios con estado resumible del entrenador para experimentación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización libre de vocabulario: usar el modelo para estudiar cómo el chunking dinámico a nivel de byte sustituye a los tokenizadores subword en corpus multilingües, comparando las fronteras aprendidas con las de BPE o SentencePiece.
- Análisis de segmentación multilingüe: aprovechar las sondas FLORES+ incluidas para medir la alineación de los chunks con límites lingüísticos en escrituras como devanagari o tailandés, donde los tokenizadores clásicos rinden peor.
- Experimentos de arquitectura MoE a pequeña escala: con 23 M de parámetros, el modelo sirve como banco de pruebas para estudiar el enrutamiento de expertos por chunk sin requerir grandes clústeres.
- Reproducibilidad de entrenamiento: los checkpoints `step-N` con `training_state/checkpoint.pt` permiten reanudar o bifurcar el entrenamiento para estudios de ablación sobre la política de de-chunking (EMA frente a alternativas).
- Preprocesamiento y etiquetado de corpus: las segmentaciones aprendidas pueden usarse como señal auxiliar para tareas de chunking lingüístico o para construir datasets con fronteras de unidad anotadas.
- Docencia y divulgación: por su tamaño reducido y su naturaleza experimental, es adecuado para demostrar en cursos cómo funciona un H-Net con router MoE y chunking dinámico sobre bytes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23 M de parámetros en fp32, los pesos ocupan aproximadamente 92 MB; en fp16, unos 46 MB. El estado del entrenador (`checkpoint.pt`) es mucho mayor y requiere varios GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer, incluso en iGPU con suficiente memoria compartida para los pesos.
- Opciones de despliegue: PyTorch nativo (carga vía `huggingface_hub` y `torch.load`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_script_ratio_s2 | 23 M | 32 × 1024 bytes | H-Net + MoE, chunking dinámico byte-level | Apache 2.0 | Hugging Face |
| Modelos H-Net de referencia (p. ej. variantes Beetle-HNet) | no disponible | no disponible | H-Net con distintas políticas de chunking | no disponible | Repositorio beetle-hnet |
| Tokenizadores subword (BPE/SentencePiece) | n/a | n/a | Segmentación estática con vocabulario fijo | variable | Amplia |

No se dispone de datos de rendimiento comparables publicados para este modelo.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.
- Entrenado solo 6000 pasos sobre seis idiomas; la cobertura lingüística fuera de esos idiomas es probablemente nula o muy degradada.
- No es un modelo conversacional ni un LLM instruido: no se documenta alineación, RLHF ni formato de chat.
- Riesgo de alucinación y de segmentaciones erróneas en escrituras no representadas en el corpus de entrenamiento.
- No se documentan sesgos específicos; al ser un modelo de investigación sin evaluación publicada, no pueden descartarse sesgos derivados del corpus multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de robustez desaconseja su uso en producción sin evaluación propia.
- El repositorio incluye estados completos del entrenador que pueden ocupar varios GB; conviene revisar el tamaño antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_script_ratio_s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
