# influence-reward-hacking/pythia-70m-rm-alpacafarm-random50

## Resumen
Pythia-70M RM Alpacafarm Random50 es un modelo de recompensa escalar (reward model) derivado de Pythia-70M y entrenado por el usuario influence-reward-hacking sobre un subconjunto aleatorio del 50 % del conjunto de datos de preferencias GPT-4 de AlpacaFarm (`alpaca_gpt4_preference.json`). Su propósito es puntuar respuestas generadas por un modelo de lenguaje con un valor escalar que pueda usarse como señal de recompensa en procesos de RLHF, DPO o en investigaciones sobre dinámicas de optimización y reward hacking, ámbito que sugiere el propio nombre del repositorio.

El modelo emplea la arquitectura GPT-NeoX propia de la familia Pythia, con cabecera de clasificación de secuencia para un único valor (`num_labels=1`). Sus metadatos del Hub indican 44.671.488 parámetros almacenados en pesos completos (`safetensors`) con un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos ultraligeros aptos para experimentación rápida en una sola GPU de consumo o incluso en CPU.

Resulta relevante ahora como herramienta de investigación reproducible: al estar restringido a un subconjunto del 50 % aleatorio de AlpacaFarm, permite comparar el impacto de la cobertura de datos de preferencia en el comportamiento del reward model y estudiar cómo se manifiestan fenómenos de sobreoptimización. No obstante, la información pública disponible sobre el proceso de entrenamiento, licencia y evaluación es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) con cabecera de clasificación escalar |
| Parametros totales | 44.671.488 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (Pythia-70M nativo: 2.048 tokens) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; admite cuantización genérica a 8/4 bits mediante librerías externas) |
| Idiomas soportados | no disponible (heredados de Pythia-70M: principalmente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura GPT-NeoX de la familia Pythia de EleutherAI, un transformer decoder-only con atención causal estándar. Sobre la salida del token final se añade una cabecera de clasificación con un único logit (`num_labels=1`) que actúa como recompensa escalar para una comparación entre dos respuestas. Los metadatos indican `gpt_neox` como arquitectura y `AutoModelForSequenceClassification` como clase de carga recomendada.

El entrenamiento se realizó sobre un subconjunto aleatorio del 50 % del dataset de preferencias GPT-4 de AlpacaFarm, compuesto por pares de respuestas anotados por GPT-4. La model card no detalla el número de tokens, hiperparámetros, función de pérdida exacta (se asume pérdida de ranking pairwise tipo Bradley-Terry), número de épocas ni si se aplicó regularización o mezcla con datos adicionales. Tampoco se documenta el procedimiento de selección del subconjunto ni la semilla empleada, lo que limita la reproducibilidad del experimento.

## Capacidades
- Puntuación escalar de respuestas para comparaciones pairwise (ranking de dos candidatos por recompensa).
- Señal de recompensa utilizable en pipelines de RLHF, DPO y evaluaciones de alineamiento.
- Investigación sobre reward hacking y sensibilidad del reward model a la cobertura de datos de preferencia.
- Modelo extremadamente ligero (≈44,7 M parámetros) adecuado para ciclos de entrenamiento y evaluación muy rápidos.
- No dispone de capacidades de visión, audio ni tool calling documentadas.
- Soporte multilingüe no documentado; el modelo base Pythia está entrenado principalmente en inglés.
- No es un modelo generativo en su configuración actual (cabecera de clasificación), aunque puede reconvertirse al modelo base subyacente.

## Casos de uso
- Estudio de reward hacking: servir como reward model en experimentos de RL que optimizan políticas contra él, permitiendo observar cómo degenera el rendimiento cuando se optimiza en exceso una señal de recompensa entrenada con datos limitados.
- Evaluación rápida de candidatos en benchmarking interno: puntuar pares de respuestas generadas por otros modelos para construir rankings automáticos en pruebas de prototipado con coste computacional mínimo.
- Ablación de cobertura de datos: comparar este modelo entrenado con el 50 % aleatorio frente a versiones con el 100 % o subconjuntos sesgados, para cuantificar el efecto del tamaño y composición del dataset de preferencias.
- Entrenamiento de políticas pequeñas en entornos educativos: usar el modelo como reward model para enseñar RLHF o DPO en talleres con recursos limitados, dado que cabe en cualquier GPU de consumo.
- Generación de datos sintéticos por filtrado: puntuar grandes lotes de respuestas candidatas y seleccionar las de mayor recompensa para construir datasets de destilación o SFT.
- Investigación sobre calibración de reward models: analizar la distribución de logits escalares producidos por el modelo para estudiar sesgos de magnitud y estabilidad de la señal.
- Componente de pipelines de evaluación continua: integrar la puntuación como métrica auxiliar en CI para detectar regresiones de calidad en respuestas de modelos generativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 (≈179 MB solo de pesos) y aproximadamente 100 MB en fp16/bf16; la memoria total depende del tamaño de lote y de la longitud de secuencia (2.048 tokens nativos de Pythia-70M).
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100, H100; también funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en iGPU con memoria unificada.
- Opciones de despliegue: inferencia directa con `transformers` (clase `AutoModelForSequenceClassification`), exportación a ONNX, y cuantización opcional con `bitsandbytes` o `torchao`. No se documenta soporte específico para vLLM, TGI o llama.cpp, dado que el caso de uso es clasificación, no generación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos por par en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pythia-70M RM Alpacafarm Random50 | 44,7 M | no disponible (base: 2.048) | Reward model escalar | no disponible | Hugging Face (9 descargas) |
| Pythia-70M (base, EleutherAI) | 70 M nominales | 2.048 | LM generativo | Apache 2.0 | Hugging Face |
| Reward models basados en Pythia-1B / 2.8B (familia AlpacaFarm) | 1.000-2.800 M | 2.048 | Reward model escalar | Apache 2.0 (según base) | Hugging Face |
| Modelos de recompensa tipo Llama-based RM (p. ej. UltraRM) | ≥7.000 M | 4.096+ | Reward model escalar | variable según autor | Hugging Face |

La comparativa exacta con otros reward models de la misma familia no está documentada en la información disponible; las filas de referencia se incluyen únicamente como contexto de categoría.

## Limitaciones y advertencias
- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del repositorio y de la licencia del modelo base Pythia (Apache 2.0) y del dataset AlpacaFarm.
- Entrenado sobre solo el 50 % aleatorio de AlpacaFarm, lo que reduce el volumen de datos de preferencia y puede incrementar el sesgo y la varianza de la señal de recompensa.
- Riesgo elevado de sobreoptimización (reward hacking): el propio nombre del repositorio sugiere que está diseñado para estudiar este fenómeno; no debe usarse como reward model en producción sin validación adicional.
- Capacidad limitada por el tamaño (44,7 M parámetros): la calidad de las puntuaciones será inferior a la de reward models basados en modelos de miles de millones de parámetros.
- Contexto y multilingüismo limitados: probablemente no maneja bien longitudes superiores a 2.048 tokens ni idiomas distintos del inglés.
- Documentación mínima: no se detallan hiperparámetros, procedimiento de entrenamiento, métricas de evaluación ni sesgos conocidos.
- Riesgo de alucinación y de preferencias espurias: al ser un clasificador de recompensa, puede aprender atajos correlacionales del dataset de preferencias (longitud, formato, estilo) en lugar de calidad real.
- No apto para tareas generativas directas en su configuración actual (requiere cabecera de modelo de lenguaje para generar texto).
- Recomendación de tratar los resultados como experimentales y reproducir el entrenamiento antes de uso en entornos críticos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-random50
- Dataset de preferencias AlpacaFarm GPT-4: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Página de la familia Pythia (EleutherAI): https://huggingface.co/EleutherAI/pythia-70m
- Paper de Pythia: https://arxiv.org/abs/2304.01373
- Paper de AlpacaFarm: https://arxiv.org/abs/2305.14387
