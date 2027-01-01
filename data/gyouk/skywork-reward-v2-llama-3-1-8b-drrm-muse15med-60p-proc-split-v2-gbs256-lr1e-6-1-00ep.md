# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-1.00ep es un modelo de recompensa (reward model) de tipo text-classification especializado en el ámbito médico, publicado por el usuario gyouk. Se obtiene mediante ajuste fino supervisado (fine-tuning) del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B, que a su vez deriva de la familia Llama 3.1 de 8B parámetros.

Su función principal es puntuar pares o respuestas en un contexto médico, sirviendo como señal de recompensa para pipelines de entrenamiento con RLHF/DPO o para sistemas de ranking de respuestas generadas por modelos de lenguaje. El entrenamiento sigue el esquema Bradley-Terry para modelado de preferencias, lo que permite producir un score escalar comparable entre candidatos.

Con 7.504.928.768 parámetros, una ventana máxima de entrenamiento de 16.384 tokens y un repositorio de 30 GB en safetensors, el modelo está orientado a entornos de investigación y producción con GPU de centro de datos o GPU de consumo de gama alta con cuantización. Es relevante ahora porque los reward models especializados por dominio están ganando peso en pipelines de alineamiento vertical (sanidad, legal, finanzas), donde los modelos genéricos de recompensa tienen sesgos hacia estilos de respuesta no clínicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificación/puntuación (`score.weight` en FP32) |
| Parámetros totales | 7.504.928.768 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Librería | transformers |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Tamaño del repo | 30,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.1 con 7.504.928.768 parámetros, adaptado como reward model mediante una cabeza de puntuación (`score.weight`) mantenida en FP32 mientras el backbone opera en BF16. El objetivo de entrenamiento es Bradley-Terry, el esquema estándar para modelado de preferencias por pares en reward models.

El ajuste fino se realizó sobre el dataset `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2` en su configuración `medical`. Se entrenó durante 1,00 época (checkpoint `checkpoint-2099`, global step 2099) con global batch size de 256, learning rate de 1e-6 con scheduler coseno y 5 % de warmup, weight decay de 1e-3 y longitud máxima de 16.384 tokens. El run de entrenamiento está registrado en Weights & Biases como `chugyouk/verl-DRRM-rm-ft/runs/slpowz5f`.

## Capacidades

- Puntuación de respuestas en pares o individuales (salida escalar de recompensa) en contextos médicos.
- Modelado de preferencias bajo el esquema Bradley-Terry, apto para ranking de candidatos.
- Clasificación de texto dentro de pipelines de `text-classification`.
- Integración con Transformers y con Text Embeddings Inference.
- Compatible con la API de endpoints de Hugging Face (tag `endpoints_compatible`).
- Procesamiento de contextos largos de hasta 16.384 tokens durante el entrenamiento.
- No se han documentado capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Alineamiento por RLHF en dominio sanitario: el modelo se usa como reward model en salidas de un LLM médico para aplicar PPO o iteraciones de DPO, dado que su entrenamiento está específicamente orientado a la config `medical` del dataset de preferencias.
- Ranking de respuestas clínicas: en un sistema que produce varias candidatas (por ejemplo, con temperatura alta o muestreo de varios modelos), el reward model puntúa cada candidata y selecciona la mejor según preferencia aprendida.
- Filtrado de datos sintéticos médicos: durante la generación de datasets de dominio médico, el reward model actúa como filtro de calidad, descartando respuestas con puntuación baja antes de incorporarlas al entrenamiento de un LLM doctor.
- Evaluación A/B de modelos médicos: para comparar dos checkpoints o dos configuraciones de prompting, se puntúa con el reward model cada par respuesta-consulta y se mide la preferencia con el estadístico Bradley-Terry agregado.
- Detección de respuestas de baja calidad en sistemas de QA clínico: puntuaciones bajas indican respuestas probablemente inadecuadas y activan un flujo de revisión humana o de derivación a un sistema con más cobertura.
- Entrenamiento de agentes conversacionales sanitarios con validación por recompensa: se utiliza en bucles de búsqueda tipo best-of-n donde, por cada turno, se generan N respuestas y se elige la de mayor score.
- Investigación en modelos de recompense específicos de dominio: como checkpoint publicado en una serie experimental (prefijos DRRM, Muse15Med, Proc-split-v2), sirve como punto de referencia para estudiar escalado de datos, tamaño de batch y rendimiento en preferencias médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15 GB para los pesos (7,5 B * 2 bytes) más overhead de activaciones y KV cache para secuencias largas de hasta 16.384 tokens; en la práctica se recomiendan 24 GB o más para trabajar con secuencias largas.
- VRAM en cuantización de 8 bits: en torno a 8-10 GB para los pesos; en 4 bits: 4-5 GB, si bien no se han publicado checkpoints cuantizados oficiales.
- GPU recomendadas: A100 40 GB/80 GB, H100, L40S, RTX 4090 (24 GB) para BF16 con contextos medios; RTX 3090 o GPUs con 24 GB pueden servir en cuantización o con longitudes reducidas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y similares con 24 GB para BF16 con longitudes medias, y en GPUs de 8-12 GB si se aplica cuantización.
- Opciones de despliegue: Transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face; llama.cpp/GGUF solo si se exporta y añade cabeza de scoring (no publicado oficialmente); no hay soporte documentado de vLLM ni TGI para este modelo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2 (este) | 7,50 B | 16.384 | Reward model médico | No disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | ~8 B | según model card base (no consultada aquí) | Reward model generalista | No disponible en esta ficha | Hugging Face (Skywork) |
| Otros reward models Llama 3.1 8B de comunidades | ~8 B | 8.192-16.384 | Reward model generalista | Varía | Hugging Face |

La comparativa directa con modelos alternativos concretos no está disponible en la información proporcionada; no se han documentado benchmarks comparativos del modelo frente a otros reward models.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la ficha oficial del autor.
- Modelo especializado en dominio médico según la config de entrenamiento; su rendimiento fuera de ese dominio no está validado y probablemente sea inferior.
- Riesgo de sesgo clínico: al entrenarse sobre un dataset concreto (`Muse15Med-60p-Proc-split-v2`), el reward model puede penalizar respuestas válidas que difieran del estilo o las fuentes de ese dataset.
- No es un generador: no produce texto ni respuestas; solo puntuaciones de preferencia.
- No se han publicado métricas de evaluación (RewardBench u otros), por lo que no hay evidencia pública de calidad frente a reward models de referencia.
- Idiomas soportados no disponibles; el dataset parece estar en inglés, pero no está confirmado.
- No se han publicado checkpoints cuantizados oficiales; el uso en GPUs de consumo con cuantización requiere exportación manual.
- El repo pesa 30 GB, coherente con varios checkpoints guardados; conviene descargar solo los ficheros del último checkpoint antes de integrarlo en producción.
- Al ser un modelo de recompensa, no debe usarse como sistema de decisión clínica autónomo; sus puntuaciones son una señal de ranking, no una validación médica.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento (referenciado en model card): ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2
- W&B run: chugyouk/verl-DRRM-rm-ft/runs/slpowz5f
