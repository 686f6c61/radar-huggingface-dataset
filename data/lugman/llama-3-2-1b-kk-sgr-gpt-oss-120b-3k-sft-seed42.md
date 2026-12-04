# lugman/Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42 es un ajuste fino (fine-tuning supervisado, SFT) del modelo Llama-3.2-1B-Instruct de Meta, desarrollado por el usuario lugman y publicado en Hugging Face. Se trata de un modelo de generación de texto de pequeno tamano (1.235.814.400 parámetros reales según los pesos en safetensors) derivado de la familia Llama 3.2, distribuido bajo licencia Apache 2.0.

El modelo se ha entrenado con la librería Unsloth y TRL de Hugging Face, lo que según el autor permite un entrenamiento "2x más rápido". El nombre del repositorio sugiere que los datos de entrenamiento podrían estar relacionados con destilación o generación a partir de un modelo mayor (la cadena "GPT-OSS-120B" y "3K" apunta a un conjunto de datos de aproximadamente 3.000 muestras generadas por un modelo de 120B parámetros), aunque la model card no documenta explícitamente el dataset, el proceso de entrenamiento ni los hiperparámetros utilizados.

Por su tamano reducido y su licencia permisiva, es un candidato para experimentación en entornos con recursos limitados, prototipado rápido y despliegue en CPU o GPU de consumo. No obstante, la ausencia de benchmarks, de documentación del dataset y de evaluación de calidad hace que deba tratarse como un experimento de la comunidad más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 1B soporta 128K tokens, aunque no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via llama.cpp/GPTQ/AWQ, no documentado por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 de Meta: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, en su variante de 1B parámetros. El ajuste fino se realizó sobre la versión Instruct (unsloth/Llama-3.2-1B-Instruct), que ya incorpora alineamiento mediante RLHF/DPO por parte de Meta.

El entrenamiento se llevó a cabo con Unsloth y la librería TRL, según indica la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, la tasa de aprendizaje, el número de épocas ni si se aplicaron técnicas como LoRA/QLoRA o full fine-tuning. El sufijo "3K" del nombre sugiere un conjunto de aproximadamente 3.000 muestras, y "GPT-OSS-120B" apunta a que los datos podrían haber sido generados por un modelo de 120B parámetros (posiblemente para destilación), pero esto no está confirmado en la documentación. Tampoco se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja-media, limitado por el tamano de 1B parámetros.
- Generación de código y matemáticas a nivel básico (capacidad propia de Llama 3.2 1B, no evaluada en este ajuste).
- Soporte de tool calling / function calling: no documentado explícitamente en esta ficha; el modelo base Llama 3.2 1B Instruct sí lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card (el modelo base soporta más idiomas, pero el ajuste declara solo "en").
- Modo thinking: no disponible.
- Visión, audio: no disponible (modelo solo texto).

## Casos de uso

- Prototipado rápido de chatbots: por su tamano de 1B parámetros, se puede desplegar en una sola GPU de consumo o incluso en CPU para validar flujos conversacionales antes de escalar a modelos mayores.
- Experimentación académica con fine-tuning: sirve como punto de partida para estudiar técnicas de SFT con Unsloth y TRL en entornos con recursos limitados.
- Generación de texto en inglés para tareas de baja complejidad: resúmenes cortos, reescritura de frases o clasificación textual simple, donde un modelo de 1B puede ser suficiente y económico.
- Despliegue en edge o dispositivos con poca VRAM: al ocupar aproximadamente 2,5 GB en fp16, cabe en GPUs de 4-8 GB y en sistemas embebidos con cuantizacion a 4 bits.
- Pruebas de pipelines de inferencia: útil para validar integraciones con vLLM, TGI o llama.cpp antes de migrar a modelos mayores, gracias a su compatibilidad con text-generation-inference.
- Educación y demos: para ilustrar el proceso de ajuste fino de un modelo Llama 3.2 y comparar el efecto del SFT sobre el modelo base en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp16 (1.235.814.400 parámetros × 2 bytes); alrededor de 1,3 GB en cuantizacion de 8 bits y 0,7-0,9 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (GTX 1650, RTX 3050, RTX 4060); A100/H100 no son necesarias pero funcionarían con throughput muy alto.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama (previa conversion a GGUF), Unsloth para inferencia acelerada.
- Latencia y throughput estimados: no disponibles (no documentados por el autor); en una RTX 4090 se espera un throughput alto por el reducido tamano, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42 (este) | 1,24B | no disponible | Apache 2.0 | Hugging Face | Ajuste fino comunitario, sin benchmarks |
| Llama-3.2-1B-Instruct (Meta) | 1,24B | 128K | Llama 3.2 Community License | Hugging Face, Meta | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento multilingüe |
| SmolLM2-1.7B-Instruct | 1,71B | 8K | Apache 2.0 | Hugging Face | Modelo pequeno de Hugging Face, orientado a eficiencia |

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Llama 3.2, hereda los sesgos del modelo base y de los datos de ajuste, que no se documentan; el dataset de SFT (posiblemente generado por un modelo mayor) puede introducir sesgos adicionales no evaluados.
- Riesgo de alucinación: elevado en un modelo de 1B parámetros, especialmente en tareas de razonamiento, matemáticas o hechos verificables; no hay evaluación que lo cuantifique.
- Limitaciones de contexto e idioma: la model card declara solo inglés; el contexto máximo no se documenta en esta ficha (el base soporta 128K, pero el ajuste podría no preservarlo).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Llama 3.2 conviene verificar la compatibilidad con la Llama 3.2 Community License del modelo base original de Meta.
- Caveats para producción: sin benchmarks, sin documentación del dataset ni de hiperparámetros, y con 0 descargas y 0 likes en el momento de la consulta; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- El nombre del repositorio sugiere un dataset pequeno (3K muestras) y posible destilación, lo que puede limitar la generalización del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Llama 3.2 (Meta): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
