# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-b-s2

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-zho-b-s2 es un checkpoint experimental de H-Net (arquitectura jerárquica de tokens con segmentación dinámica) de 124.979.328 parámetros, publicado por el autor AdaptiveChunking dentro del proyecto beetle-hnet. El modelo se ha entrenado con un objetivo de paridad ("parity"), un esquema de planificación denominado "schedule B", decodificación por EMA ("dechunk=ema") y la semilla 2, durante 15.804 pasos con lotes de 32 secuencias de 2.048 bytes.

El entrenamiento se realizó sobre datos monolingües de FineWeb-2 (2B tokens, según el nombre del checkpoint) con un conjunto de idiomas que incluye en, de, vi, tr, fi, ru, el, hi, ta, th, zh y my, con el chino (zho) como foco del experimento. El modelo opera a nivel de byte, lo que elimina la dependencia de un tokenizador BPE y permite segmentación adaptativa del flujo de bytes mediante el mecanismo de chunking dinámico de H-Net.

Es relevante porque explora una alternativa a la tokenización subword clásica en modelos pequeños (125M), publicando no solo los pesos sino también el estado completo del entrenador y checkpoints intermedios en una programación logarítmica, lo que facilita la reproducibilidad y el estudio de la dinámica de entrenamiento. El repositorio ocupa 19,0 GB debido a la inclusión de estados completos de entrenamiento en cada rama `step-N`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network con chunking dinámico, byte-level) |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 2.048 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my (según configuración de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; `config.json["tied_weights"]` mapea los nombres eliminados) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net del proyecto beetle-hnet, que procesa texto a nivel de byte y aplica un mecanismo de chunking dinámico para agrupar bytes en unidades jerárquicas antes de aplicar atención. El objetivo de entrenamiento es "parity" y la decodificación utiliza un esquema EMA (`dechunk=ema`) para la reconstrucción de chunks. La configuración corresponde al esquema "schedule B" con semilla 2.

El entrenamiento cubrió 15.804 pasos con lotes de 32 secuencias de 2.048 bytes, sobre datos monolingües de FineWeb-2 (2B tokens según el identificador del checkpoint) en doce idiomas. No se dispone de información sobre el uso de RLHF, DPO u otras fases de alineación, ni sobre la composición exacta del dataset por idioma. El repositorio conserva checkpoints intermedios en una programación logarítmica de base 2 (pasos 0, 1, 2, 4, 6, 8, 16, ..., 2^k y el paso final), cada uno con `model.safetensors`, `config.json`, `training_config.yaml` y el estado reanudable completo del entrenador (`training_state/checkpoint.pt`).

## Capacidades

- Generación de texto a nivel de byte en los idiomas de entrenamiento (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my).
- Modelado de lenguaje autorregresivo con segmentación dinámica de bytes en chunks jerárquicos.
- Capacidad multilingüe limitada a los doce idiomas listados en la configuración de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión ni audio.
- No se documenta capacidad de instrucciones (el objetivo es "parity", no instruction tuning).

## Casos de uso

- Investigación sobre tokenización byte-level: el modelo sirve como referencia para comparar H-Net con tokenizadores subword en tareas de modelado de lenguaje, gracias a la disponibilidad de checkpoints intermedios y del estado completo del entrenador.
- Estudio de la dinámica de entrenamiento: la programación logarítmica de checkpoints permite analizar la evolución de las métricas a lo largo del entrenamiento sin necesidad de reentrenar.
- Reproducibilidad de experimentos: el estado reanudable (`training_state/checkpoint.pt`) permite continuar el entrenamiento desde cualquier paso intermedio, útil para estudios de ablación.
- Modelado de idiomas de bajos recursos con escrituras no latinas: el entrenamiento byte-level evita problemas de cobertura de vocabulario en tailandés, birmano, tamil o griego.
- Prototipado de pipelines de chunking dinámico: el modelo puede integrarse en experimentos que evalúen la segmentación adaptativa frente a tokenización fija.
- Evaluación de fronteras de segmentación: el repositorio incluye sondas de frontera FLORES+ (`probe/`) en la rama `main` una vez finalizado el entrenamiento, útiles para medir la calidad de la segmentación en distintos idiomas.
- Base para fine-tuning experimental: al ser un modelo de 125M con licencia Apache 2.0, puede adaptarse a tareas concretas en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB solo para pesos (125M × 4 bytes), más activaciones y estado del chunking dinámico; en fp16/bf16, alrededor de 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia en precisión reducida (por ejemplo, RTX 3060, RTX 4060, RTX 4090); para entrenamiento o evaluación completa, se recomienda A100 o H100 por el tamaño de los checkpoints y del estado del entrenador.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, dado el tamaño de 125M parámetros.
- Opciones de despliegue: el repositorio está en formato PyTorch/safetensors con `library_name: pytorch`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La carga se realiza con `huggingface_hub` y `torch.load` o cargando `model.safetensors` con la configuración asociada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-zho-b-s2 | 124.979.328 | no disponible (entrenado a 2.048 bytes) | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face (AdaptiveChunking) |
| GPT-2 small | 124M | 1.024 tokens | Transformer decoder con BPE | MIT | Hugging Face (openai-community) |
| SmolLM-135M | 135M | 2.048 tokens | Transformer decoder con tokenizador subword | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| Pythia-160M | 160M | 2.048 tokens | Transformer decoder con tokenizador GPT-NeoX | Apache 2.0 | Hugging Face (EleutherAI) |

La comparativa se basa en el tamaño de parámetros y la categoría (modelos pequeños de modelado de lenguaje). No hay datos de benchmarks publicados para el modelo de AdaptiveChunking que permitan comparar rendimiento numérico con las alternativas.

## Limitaciones y advertencias

- Modelo experimental de investigación: el objetivo "parity" y el esquema "schedule B" indican un propósito de estudio, no un modelo listo para producción.
- Sin datos de benchmarks publicados: no es posible evaluar su calidad frente a alternativas de tamaño similar.
- Sin ajuste de instrucciones: no se documenta instruction tuning ni alineación (RLHF/DPO), por lo que no es adecuado como asistente conversacional sin fine-tuning.
- Sesgos desconocidos: no se documenta análisis de sesgos; el entrenamiento con FineWeb-2 puede heredar sesgos del corpus web.
- Riesgo de alucinación: no evaluado; en modelos de este tamaño y sin alineación, el riesgo es alto en generación abierta.
- Cobertura lingüística limitada a doce idiomas; el rendimiento en idiomas no incluidos en el entrenamiento no está garantizado.
- Longitud de contexto no documentada; el entrenamiento se realizó con secuencias de 2.048 bytes, lo que limita el contexto efectivo esperado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de evaluación y alineación desaconseja su uso directo en producción.
- Tamaño del repositorio (19,0 GB): la descarga completa incluye estados de entrenador y checkpoints intermedios; para inferencia solo es necesario el checkpoint deseado y su configuración.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-b-s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
