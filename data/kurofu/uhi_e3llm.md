# Kurofu/UHI_E3LLM

## Resumen

UHI_E3LLM es una colección de adaptadores PEFT/LoRA sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Llama-8B, desarrollada por el autor Kurofu (con código asociado en el repositorio ZJU-DAILY/UHI_E3LLM). El modelo está especializado en la predicción mensual de la intensidad de la isla de calor urbana (Urban Heat Island, UHI) y en la generación de explicaciones a nivel de factor, es decir, no solo estima un valor numérico de intensidad UHI sino que produce texto justificando qué variables contribuyen a esa predicción.

La relevancia del proyecto reside en su pipeline de entrenamiento en tres etapas: ajuste supervisado (SFT) sobre el modelo base, optimización con PPO (reinforcement learning) sobre el adaptador SFT fusionado, y una etapa final de destilación de explicaciones que genera adaptadores específicos para cada época de la política PPO. El repositorio distribuye únicamente los pesos de los adaptadores (0,2 GB), no los pesos del modelo base de 8B parámetros, lo que reduce drásticamente los requisitos de almacenamiento y permite reconstruir el pipeline completo siguiendo las instrucciones del repositorio de código.

Se trata de un modelo de nicho, orientado a investigación en climatología urbana y series temporales, con licencia "other" y únicamente idioma inglés. No es un modelo de propósito general: su utilidad está acotada al dominio de la predicción UHI y a la explicabilidad de modelos de series temporales mediante destilación de explicaciones en un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/PEFT sobre transformer decoder (DeepSeek-R1-Distill-Llama-8B) |
| Parametros totales | 8B en el modelo base; adaptadores LoRA de tamaño no especificado (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantización dependería del base) |
| Idiomas soportados | en (inglés) |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre DeepSeek-R1-Distill-Llama-8B, un transformer decoder de 8B parámetros destilado de DeepSeek-R1. El pipeline de entrenamiento documentado consta de tres fases. Primero, un SFT de 5 épocas (checkpoints epoch0 a epoch4, correspondientes al final de las épocas 1 a 5), tras el cual se realiza una fusión ponderada de adaptadores seleccionada de forma greedy (SFT_fusion). Segundo, un entrenamiento con PPO de 2 épocas externas (ppo/epoch0 y ppo/epoch1) aplicado sobre el modelo base con el adaptador SFT fusionado ya integrado. Tercero, una etapa de destilación de explicaciones con 2 épocas (distillation/epoch0 y distillation/epoch1) que produce adaptadores de explicación asociados a cada época de la política PPO.

La innovación técnica principal es la separación entre política de predicción (entrenada con PPO) y generación de explicaciones (entrenada por destilación), de modo que el modelo final combina un adaptador de política y un adaptador de explicación por época. El repositorio no redistribuye los pesos del modelo base, solo los adaptadores, y el proceso de reconstrucción requiere aplicar secuencialmente las fusiones indicadas en la tabla de artefactos de la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF/DPO más allá del uso de PPO.

## Capacidades

- Predicción de series temporales: estimación mensual de la intensidad de isla de calor urbana (UHI).
- Generación de explicaciones a nivel de factor: texto que justifica la predicción en términos de variables contribuyentes.
- Razonamiento sobre datos tabulares y series temporales derivado del modelo base DeepSeek-R1-Distill-Llama-8B.
- Generación de texto en inglés.
- Integración con pipelines de investigación mediante scripts de inferencia por etapas (run_all_stage_inference.sh).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Predicción mensual de intensidad UHI en ciudades: el modelo recibe datos de series temporales y produce una estimación de intensidad para el mes siguiente, útil en estudios de climatología urbana y planificación territorial.
- Generación de informes explicativos para políticas públicas: a partir de una predicción UHI, el adaptador de destilación genera texto que identifica los factores que contribuyen al resultado, facilitando la comunicación a gestores urbanos.
- Investigación en explicabilidad de modelos de series temporales: el pipeline SFT + PPO + destilación sirve como banco de pruebas para estudiar cómo un LLM puede destilar explicaciones de un modelo de política.
- Análisis comparativo de épocas de entrenamiento: al conservar checkpoints por época (SFT y PPO), permite estudiar la evolución de las predicciones y explicaciones a lo largo del entrenamiento.
- Docencia y reproducción de experimentos: el repositorio incluye instrucciones de descarga del base y scripts de inferencia, lo que facilita reproducir el pipeline completo en un entorno conda bloqueado.
- Evaluación de técnicas de fusión de adaptadores: la fusión greedy ponderada de los adaptadores SFT es un caso práctico para comparar estrategias de merging en modelos de 8B.
- Prototipado de asistentes de análisis climático: combinando el adaptador de política con el de explicación, se puede construir un asistente que responda preguntas sobre la evolución mensual de la UHI en una región concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al requerir el modelo base de 8B parámetros, la inferencia en fp16 requiere aproximadamente 16 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits podría reducirse a rangos de 8-10 GB y 5-6 GB respectivamente (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas; por tamaño del base, una A100 o H100 ofrece margen amplio, y una RTX 4090 (24 GB) sería suficiente para fp16.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 16 GB o más en fp16; en GPUs de 8 GB requeriría cuantización del base.
- Opciones de despliegue: PEFT con transformers; el repositorio de código proporciona scripts de inferencia por etapas. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UHI_E3LLM (este) | 8B base + LoRA | no disponible | Predicción UHI y explicaciones | other | Adaptadores en HF |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible en esta ficha | Propósito general, razonamiento | no disponible en esta ficha | Pesos completos en HF |
| Modelos de forecasting UHI tradicionales | no aplica (estadísticos/ML) | no aplica | Predicción UHI | variable | Librerías y papers |

La comparación con alternativas de la misma categoría (modelos de forecasting UHI basados en LLM) no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la especialización vía LoRA y el pipeline de PPO y destilación de explicaciones.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado para predicción UHI mensual y explicaciones asociadas; su uso fuera de ese dominio no está validado.
- Idioma: solo se declara inglés, lo que limita su uso en castellano sin evaluación adicional.
- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar el repositorio de código y la licencia del modelo base antes de un despliegue productivo.
- Dependencia del modelo base: los adaptadores no funcionan sin descargar DeepSeek-R1-Distill-Llama-8B, cuyos términos de licencia también aplican.
- Riesgo de alucinación: al ser un LLM generativo, las explicaciones producidas pueden contener afirmaciones no fundamentadas en los datos de entrada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta evaluar su calidad predictiva.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso independientes.
- Longitud de contexto no documentada: no se puede garantizar el manejo de series temporales largas sin verificación empírica.
- Posibles sesgos derivados de los datos de entrenamiento UHI, cuya composición geográfica y temporal no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kurofu/UHI_E3LLM
- Repositorio de código: https://github.com/ZJU-DAILY/UHI_E3LLM
- Dataset procesado (Zenodo): https://doi.org/10.5281/zenodo.23637656
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
