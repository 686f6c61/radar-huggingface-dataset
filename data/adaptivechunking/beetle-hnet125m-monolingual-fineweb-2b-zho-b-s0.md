# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-b-s0

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-zho-b-s0 es un modelo de investigación de tipo H-Net a nivel de byte, desarrollado por el colectivo AdaptiveChunking dentro del proyecto beetle-hnet. No es un modelo conversacional al uso: se trata de un experimento de tokenización dinámica (dynamic chunking) que aprende a segmentar secuencias de bytes en unidades de longitud variable en lugar de depender de un vocabulario BPE predefinido. El modelo tiene 124.979.328 parámetros y se distribuye bajo licencia Apache 2.0.

El entrenamiento se realizó sobre FineWeb con un presupuesto de 15.804 pasos de 32 secuencias de 2.048 bytes cada uno, lo que equivale aproximadamente a 1.000 millones de bytes procesados, en un régimen multilingüe que abarca doce idiomas (inglés, alemán, vietnamita, turco, finés, ruso, griego, hindi, tamil, tailandés, chino y birmano). El sufijo del identificador (zho-b-s0) indica que esta variante concreta corresponde a la partición de chino, al schedule B y a la semilla 0.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para estudiar cómo afecta la segmentación adaptativa al rendimiento en idiomas sin espacios entre palabras y con sistemas de escritura no latinos. No está pensado para despliegue en producción, sino para ablaciones controladas y comparación de estrategias de tokenización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) con tokenización dinámica a nivel de byte |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 bytes por secuencia de entrenamiento (contexto de inferencia no documentado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Entrenado con datos de en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; mapa en config.json["tied_weights"]) |

## Arquitectura y entrenamiento

La arquitectura es una H-Net, una red jerárquica que opera directamente sobre bytes y aprende a agruparlos en chunks de longitud variable mediante un mecanismo de segmentación dinámica. El objetivo declarado en la model card es `parity`, con un esquema de decodificación `dechunk=ema` (media móvil exponencial) y un schedule de entrenamiento etiquetado como B. El repositorio incluye ramas `step-N` con checkpoints intermedios siguiendo una programación logarítmica por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k), lo que permite trazar la evolución del aprendizaje de la segmentación.

El entrenamiento se ejecutó durante 15.804 pasos con batches de 32 secuencias de 2.048 bytes, sobre un corpus monolingüe derivado de FineWeb con mezcla de doce idiomas. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; el objetivo es de modelado de lenguaje puro. Cada checkpoint conserva el estado completo del entrenador (`training_state/checkpoint.pt`), lo que facilita la reanudación y el análisis de inventarios de chunks en las variantes de ablación.

## Capacidades

- Modelado de lenguaje a nivel de byte sobre secuencias de hasta 2.048 bytes.
- Segmentación adaptativa de texto en chunks de longitud variable, sin vocabulario fijo.
- Cobertura multilingüe de doce idiomas, con énfasis en sistemas de escritura no latinos (chino, tailandés, birmano, tamil, hindi).
- Reanudación exacta del entrenamiento desde cualquier checkpoint intermedio.
- Evaluación de fronteras de segmentación mediante las sondas FLORES+ incluidas en la rama `main` (`probe/`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización: comparar la segmentación aprendida por H-Net frente a BPE o SentencePiece sobre los mismos corpus, usando los checkpoints intermedios para medir la estabilidad del inventario de chunks a lo largo del entrenamiento.
- Análisis de idiomas sin espacios: estudiar cómo el modelo agrupa caracteres en chino, tailandés o birmano, donde los tokenizadores basados en espacios sufren, y validar las fronteras con las sondas FLORES+ incluidas.
- Ablaciones controladas de arquitectura: al fijar semilla, schedule y presupuesto de bytes, el modelo sirve como línea base reproducible para aislar el efecto de cambios en el mecanismo de chunking.
- Reproducción de experimentos: la inclusión del estado completo del entrenador permite reanudar, extender o bifurcar el entrenamiento sin rehacer los 15.804 pasos.
- Estudio de eficiencia de compresión: medir la relación entre longitud media de chunk y perplejidad por byte para evaluar si la segmentación dinámica reduce el coste computacional por token efectivo.
- Docencia y divulgación: ejemplo práctico y de tamaño manejable (125 M de parámetros) para explicar tokenización a nivel de byte y redes jerárquicas en cursos de PLN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona las sondas de frontera FLORES+ (`probe/`) generadas al finalizar el entrenamiento, sin cifras de MMLU, HumanEval, GSM8K ni métricas de perplejidad comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB solo para pesos (124,98 M de parámetros × 4 bytes), más activaciones y estado del mecanismo de chunking.
- En fp16/bf16: en torno a 250 MB de pesos, holgadamente dentro de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para experimentación; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas para el tamaño del modelo.
- Cabe en GPU consumer sin problema, incluidas integradas con suficiente memoria compartida para pruebas puntuales.
- Opciones de despliegue: el repositorio está en formato PyTorch/safetensors y depende del código de beetle-hnet para la lógica de chunking; no hay conversiones a GGUF, llama.cpp, Ollama, vLLM ni TGI publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m (este modelo) | 125 M | 2.048 bytes | Dinamica a nivel de byte (H-Net) | Apache 2.0 | Hugging Face, con checkpoints intermedios |
| GPT-2 small | 124 M | 1.024 tokens | BPE (vocabulario fijo) | MIT | Ampliamente disponible, ecosistema maduro |
| OPT-125M | 125 M | 2.048 tokens | BPE | OPT-175B License | Hugging Face, integrado en transformers |
| Pythia-160M | 160 M | 2.048 tokens | BPE (GPT-NeoX) | Apache 2.0 | Hugging Face, con checkpoints de entrenamiento |

La diferencia clave frente a estas alternativas no es el rendimiento bruto, sino el paradigma de tokenización: los tres comparables usan vocabularios BPE fijos, mientras que beetle-hnet aprende la segmentación. No hay datos públicos que permitan comparar rendimiento downstream entre ellos en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación sin ajuste por instrucciones: no es adecuado para uso conversacional ni como asistente.
- Presupuesto de entrenamiento reducido (unos 1.000 millones de bytes), muy por debajo de lo necesario para un modelo de propósito general; la perplejidad esperada será alta.
- No hay evaluación publicada de sesgos, toxicidad ni alucinación; el corpus FineWeb puede arrastrar sesgos de la web.
- La ventana de 2.048 bytes es corta y, al operar sobre bytes, equivale a menos caracteres efectivos en idiomas con codificación UTF-8 multibyte (por ejemplo, chino o tailandés).
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de código de inferencia empaquetado hace desaconsejable su uso en producción.
- Requiere el código de beetle-hnet para interpretar correctamente la lógica de chunking y los pesos atados; el `model.safetensors` no es cargable de forma estándar sin aplicar el mapa `tied_weights`.
- El repositorio ocupa 23 GB por la acumulación de checkpoints y estados del entrenador, lo que complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-b-s0
- Repositorio del proyecto beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
