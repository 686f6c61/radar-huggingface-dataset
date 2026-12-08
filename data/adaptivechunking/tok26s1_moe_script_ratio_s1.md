# AdaptiveChunking/tok26s1_moe_script_ratio_s1

## Resumen

tok26s1_moe_script_ratio_s1 es un checkpoint de investigación publicado por el colectivo AdaptiveChunking dentro de la familia de experimentos beetle-hnet. No es un modelo conversacional ni un LLM convencional: se trata de una ejecución de entrenamiento de una arquitectura H-Net (hierarchical network) con router MoE a nivel de bytes, orientada a estudiar tokenización dinámica y chunking adaptativo. El objetivo del experimento es comparar estrategias de segmentación de secuencias (objetivo "ratio", deschunking por media móvil exponencial) sobre un corpus multilingüe de seis idiomas.

El modelo tiene 23.043.328 parámetros y se entrenó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, sobre textos en inglés, turco, ruso, hindi, tailandés y chino. La relevancia es acotada: sirve como artefacto reproducible para investigadores que trabajan en tokenización libre de vocabulario (byte-level) y en arquitecturas con enrutamiento dinámico, no como modelo listo para producción.

El repositorio ocupa 6,9 GB porque incluye, además de los pesos, ramas `step-N` con checkpoints intermedios, estado completo del entrenador (`training_state/checkpoint.pt`) y sondas de frontera FLORES+. La licencia Apache 2.0 permite reutilización, pero la ausencia de model card funcional y de idiomas declarados limita su uso fuera del ámbito de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (`architecture=hnet_moe_router`), procesamiento a nivel de bytes |
| Parametros totales | 23.043.328 |
| Parametros activos | no disponible (el router MoE existe, pero no se publica el reparto activo) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento (no se declara contexto de inferencia) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/fp16 segun checkpoint) |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas del corpus de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con tensores ligados mapeados via `config.json["tied_weights"]`) y `checkpoint.pt` de PyTorch para reanudar entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es una H-Net (red jerárquica) con router MoE y tokenización byte-level, es decir, sin vocabulario subword: la unidad de entrada es el byte. El experimento se enmarca en la línea beetle-hnet y usa `objective=ratio` con `dechunk=ema` (deschunking mediante media móvil exponencial) y `schedule=None`. El entrenamiento se realizó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, con semilla 1, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). No se especifica en la información disponible el número total de tokens vistos ni la composición exacta del dataset.

El interés técnico está en el mecanismo de chunking dinámico: en lugar de fijar un vocabulario, el modelo aprende a agrupar bytes en unidades de longitud variable, y el router MoE decide qué expertos procesan cada chunk. El repositorio conserva checkpoints intermedios en una programación logarítmica por fases (0, 1, 2, 4, 6, 8, 16, ... 2^k) y el estado resumible del entrenador, lo que permite reproducir o continuar el experimento. No se documenta RLHF, DPO ni ajuste por preferencias; es un run de preentrenamiento puro.

## Capacidades

- Modelado de lenguaje a nivel de byte sobre los seis idiomas del corpus (en, tr, ru, hi, th, zh).
- Chunking adaptativo: agrupación dinámica de bytes en unidades de longitud variable mediante el objetivo "ratio" y deschunking EMA.
- Enrutamiento MoE: selección de expertos por chunk a través de `hnet_moe_router`.
- Reproducibilidad de entrenamiento: checkpoints intermedios y estado completo del trainer reanudable.
- Evaluación de fronteras de chunking mediante sondas FLORES+ (`probe/`) una vez finalizado el run.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización sin vocabulario: usar el checkpoint para medir cómo el chunking dinámico afecta a la perplejidad y a la longitud media de chunk en corpus multilingües, comparando con tokenizadores BPE o SentencePiece.
- Estudio de routers MoE a nivel de byte: analizar la distribución de carga entre expertos y el comportamiento del router con secuencias de scripts distintos (latino, cirílico, devanagari, tailandés, han).
- Reproducción de experimentos: reanudar el entrenamiento desde cualquier rama `step-N` cargando `training_state/checkpoint.pt` para validar resultados publicados o extender el número de pasos.
- Evaluación de fronteras de segmentación: emplear las sondas FLORES+ del directorio `probe/` para comparar la calidad de los límites de chunk entre configuraciones del objetivo ratio.
- Baseline para arquitecturas jerárquicas: servir como referencia de 23 M parámetros en comparaciones con H-Nets de mayor escala o con transformers byte-level clásicos.
- Docencia y experimentación de bajo coste: el tamaño reducido permite entrenar y evaluar en una sola GPU consumer, útil para cursos sobre tokenización y arquitecturas eficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona sondas de frontera FLORES+ en el directorio `probe/`, sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 23 M parámetros (aproximadamente 92 MB de pesos) más el estado del router y buffers; en la práctica, cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no se requieren GPU de datacenter; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) y en CPU.
- Opciones de despliegue: PyTorch nativo (carga vía `torch.load` o `safetensors`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de chat con tokenizador estándar.
- Latencia y throughput: no disponibles; dependen de la implementación del chunking dinámico y del router, no publicada como runtime de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_script_ratio_s1 | 23 M | 1024 bytes (entrenamiento) | H-Net byte-level con MoE y chunking dinámico | Apache 2.0 | Hugging Face |
| Byte-level transformers (p. ej. ByT5-small) | ~300 M | 512-1024 tokens | Transformer byte-level sin vocabulario | Apache 2.0 | Hugging Face |
| H-Net de referencia (beetle-hnet) | variable | variable | H-Net con chunking, sin MoE | según run | GitHub |

La comparación con modelos de producción no es directa: este checkpoint es un artefacto de investigación de 23 M parámetros sin pipeline de inferencia declarado. Frente a ByT5-small, es aproximadamente un orden de magnitud menor y añade enrutamiento MoE, pero carece de tokenizador y de evaluación estandarizada. No se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- No es un modelo conversacional: no hay pipeline declarado, ni chat template, ni tokenizador subword; no debe usarse como asistente.
- Contexto de entrenamiento de solo 1024 bytes; no se declara comportamiento más allá de esa longitud.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Idiomas limitados al corpus de entrenamiento (en, tr, ru, hi, th, zh); el rendimiento en otros idiomas es desconocido.
- Riesgo de alucinación y de generación incoherente propio de un modelo de 23 M parámetros entrenado solo 6000 pasos.
- Sesgos del corpus no documentados: no se describe la procedencia ni el filtrado de los datos.
- El repositorio de 6,9 GB incluye estados de entrenamiento y checkpoints intermedios; la descarga completa es innecesaria si solo se quieren los pesos finales.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación y de runtime hace desaconsejable su uso en producción.
- La carga de `checkpoint.pt` requiere `weights_only=False`, lo que implica ejecutar pickle; solo debe hacerse con artefactos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_script_ratio_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- No se han encontrado en la información proporcionada papers, blogs, demos ni otros enlaces adicionales.
