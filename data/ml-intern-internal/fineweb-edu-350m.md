# ml-intern-internal/fineweb-edu-350m

## Resumen

fineweb-edu-350m es un modelo de lenguaje de tipo GPT-2 (decoder-only, transformer denso) de aproximadamente 355 millones de parámetros, publicado por el autor ml-intern-internal en Hugging Face. Está entrenado desde cero sobre un subconjunto transmitido en streaming de la configuración `sample-10BT` del dataset HuggingFaceFW/fineweb-edu, con el tokenizador fast de GPT-2 y bloques empaquetados de 2048 tokens. Su contexto máximo es de 2048 tokens y la ventana de vocabulario es de 50 257 entradas con embeddings atados.

El interés del modelo es fundamentalmente metodológico: la model card documenta de forma completa la receta de entrenamiento (estilo Cerebras-GPT/Chinchilla, AdamW con betas 0.9/0.95, weight decay 0.1, learning rate 4e-4 con decaimiento lineal, warmup del 5 % de los pasos y aproximadamente 65 000 tokens por paso). La model card advierte explícitamente de que el pipeline está construido pero el estado del checkpoint entrenado debe consultarse en el historial del README; no se declara un checkpoint final verificado ni resultados de evaluación.

Por su tamaño y su licencia ODC-By, encaja como modelo base de referencia para experimentos de preentrenamiento a pequeña escala, ablaciones de datos y estudios de escalado, más que como modelo listo para producción. No dispone de ajuste por instrucciones, ni de datos de benchmarks publicados, ni de descargas o valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 con posiciones absolutas y atención SDPA |
| Parametros totales | ~355M (con embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible en la model card (compatible con cuantización estándar de transformers/GGUF por arquitectura GPT-2) |
| Idiomas soportados | Inglés (en) |
| Licencia | ODC-By (Open Data Commons Attribution) |
| Formato de pesos | Pesos de transformers (safetensors/PyTorch); no se especifica formato alternativo |

Detalles adicionales de arquitectura declarados: 24 capas, 16 cabezas de atención, `d_model` 1024, vocabulario 50257 (tokenizador GPT-2) y entrenamiento en bf16.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clásica con embeddings de posición absolutos, atención implementada con SDPA (Scaled Dot-Product Attention) y embeddings de entrada y salida atados. Con 24 capas, 16 cabezas y dimensión de modelo 1024, el total ronda los 355 millones de parámetros. El contexto de entrenamiento e inferencia es de 2048 tokens.

La receta de entrenamiento sigue el esquema Cerebras-GPT/Chinchilla: AdamW con betas 0.9/0.95 y epsilon 1e-8, weight decay 0.1, sin dropout, recorte de gradiente a 1.0, learning rate de 4e-4 con decaimiento lineal y warmup del 5 % de los pasos, procesando aproximadamente 65 000 tokens por paso. Los datos provienen de un subconjunto en streaming de la configuración `sample-10BT` de FineWeb-Edu, con esquema de 10 columnas verificado (`text`, `id`, `dump`, `url`, `file_path`, `language`, `language_score`, `token_count`, `score`, `int_score`), tokenizado con el tokenizador fast de GPT-2, empaquetado en bloques de 2048 tokens y con un 0,5 % reservado para evaluación. No se documenta ninguna fase de RLHF, DPO ni ajuste por instrucciones posterior al preentrenamiento.

## Capacidades

- Modelado de lenguaje autoregresivo y generación de texto en inglés a partir de un preentrenamiento puro sobre FineWeb-Edu.
- Completado de texto y continuación de contextos de hasta 2048 tokens.
- Capacidad de aprendizaje de representaciones del lenguaje para tareas posteriores de ajuste fino (clasificación, extracción, resumen).
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta modo de razonamiento explícito ni etiquetas think.
- Capacidades multilingües: solo inglés declarado.
- No consta soporte de visión, audio ni modalidades adicionales.

## Casos de uso

- Base para experimentos de preentrenamiento a pequeña escala: permite reproducir y comparar recetas tipo Chinchilla/Cerebras-GPT con un presupuesto de cómputo reducido y una receta documentada paso a paso.
- Ajuste fino supervisado para tareas de clasificación de texto en inglés: al ser un modelo de 355M, puede adaptarse con recursos modestos a tareas como detección de toxicidad, clasificación de temas o análisis de sentimiento sobre dominios concretos.
- Evaluación de calidad de datos de preentrenamiento: usar el modelo como sonda para estudiar el efecto de subconjuntos de FineWeb-Edu en la pérdida de validación y en tareas posteriores.
- Generación de texto de bajo coste en entornos con GPU de consumo: el tamaño reducido permite desplegarlo en tarjetas como RTX 3060 o superiores con cuantización en 8 o 4 bits.
- Investigación en escalado y ablaciones de hiperparámetros: su receta explícita (learning rate, warmup, weight decay, tokens por paso) sirve como línea base reproducible para comparar variantes.
- Prototipado educativo de pipelines de tokenización, empaquetado en bloques de 2048 tokens y evaluación con holdout del 0,5 %, replicando el flujo descrito en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 0,7-0,8 GB solo para pesos, más overhead de activaciones y caché KV para 2048 tokens (del orden de 0,8-1,2 GB en total).
- VRAM estimada con cuantización a 8 bits: en torno a 0,4-0,5 GB de pesos; a 4 bits, alrededor de 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. El modelo está sobredimensionado para GPU de centro de datos, pero es compatible.
- Cabe en GPU de consumo y también en CPU con llama.cpp u Ollama para inferencia a baja velocidad.
- Opciones de despliegue: transformers (biblioteca declarada), vLLM, TGI, llama.cpp u Ollama si se convierten los pesos a GGUF. No se documenta compatibilidad verificada con estos servidores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| fineweb-edu-350m | ~355M | 2048 | Inglés | ODC-By | Preentrenado desde cero sobre FineWeb-Edu; sin benchmarks publicados |
| GPT-2 small (OpenAI) | 124M | 1024 | Inglés | MIT | Referencia clásica de decoder-only pequeño; ampliamente evaluado |
| GPT-2 medium (OpenAI) | 355M | 1024 | Inglés | MIT | Mismo orden de parámetros; contexto menor y tokenizador GPT-2 |
| Cerebras-GPT 256M | 256M | 2048 | Inglés | Apache 2.0 | Receta Chinchilla documentada; referencia directa de la receta empleada |
| Pythia 410M | 410M | 2048 | Inglés | Apache 2.0 | Suite de estudios de escalado con checkpoints intermedios públicos |

La comparación de rendimiento no está disponible porque fineweb-edu-350m no publica resultados de benchmarks. En términos de licencia, ODC-By es permisiva pero exige atribución; GPT-2 y Cerebras-GPT tienen licencias más habituales en producción (MIT y Apache 2.0 respectivamente).

## Limitaciones y advertencias

- Estado del checkpoint no verificado: la model card indica que el pipeline está construido y remite al historial del README para el estado del checkpoint entrenado; no hay confirmación explícita de un modelo final listo para uso.
- Ausencia total de benchmarks y de evaluación publicada: no hay métricas de perplejidad, MMLU, HumanEval ni similares.
- Solo inglés: no se declara soporte multilingüe y el dataset FineWeb-Edu es mayoritariamente anglófono.
- Riesgo de alucinación y de generar contenido sesgado o incorrecto, inherente a un modelo preentrenado sin RLHF ni filtros de seguridad posteriores.
- Sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni a formatos de chat; requiere ajuste fino para uso interactivo.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia ODC-By: permite uso comercial con obligación de atribución; conviene revisar los términos exactos antes de redistribuir pesos derivados.
- No se documentan restricciones adicionales de uso, pero tampoco garantías de idoneidad para producción.
- El modelo procede de un autor sin descargas ni valoraciones registradas en el momento de la ficha, lo que reduce la evidencia externa sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/fineweb-edu-350m
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Paper Cerebras-GPT: https://arxiv.org/abs/2304.03208
- Paper Chinchilla: https://arxiv.org/abs/2203.15556
- Familia de modelos de referencia (ablation fineweb-edu): https://huggingface.co/HuggingFaceFW/ablation-model-fineweb-edu
- ML Intern (chat): https://hf.co/chat?mode=ml-intern
