# lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42 es un ajuste fino (SFT) del modelo Llama-3.2-1B-Instruct de Meta, desarrollado por el usuario lugman y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de 1.235.814.400 parámetros (aproximadamente 1,2 mil millones), derivado del checkpoint Instruct de la familia Llama 3.2, que a su vez es un transformer decoder-only denso optimizado para instrucciones y conversación.

El nombre del modelo sugiere un entrenamiento de ajuste supervisado (SFT) sobre un conjunto de datos denominado MuSiQue-EGR, con ventana de contexto de 2K tokens y semilla 42, y una posible destilación o generación de datos a partir de GPT-OSS-120B. El modelo se entrenó con Unsloth y la librería TRL de Hugging Face, lo que indica un pipeline de ajuste fino eficiente en memoria. No obstante, la model card publicada es mínima y no aporta detalles sobre el dataset, la metodología exacta ni los resultados obtenidos.

Su relevancia es limitada: se trata de un experimento de ajuste fino de bajo perfil, sin descargas ni interacciones registradas en el momento de la consulta, y sin benchmarks publicados. Resulta útil como ejemplo de fine-tuning ligero con Unsloth sobre Llama 3.2, pero no como modelo de referencia para producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el nombre sugiere entrenamiento a 2K; el modelo base Llama 3.2 soporta hasta 128K) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/GGUF, bitsandbytes, etc.) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros, un transformer decoder-only denso con atención por cabezas agrupadas (GQA) y normalización RMSNorm, tal como se define en el checkpoint base unsloth/Llama-3.2-1B-Instruct. El ajuste fino se realizó mediante SFT (supervised fine-tuning) utilizando Unsloth y TRL, según indica la model card, lo que permite entrenar aproximadamente el doble de rápido con menor consumo de memoria que un pipeline estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset MuSiQue-EGR, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas adicionales. El sufijo "Seed42" apunta a una ejecución con semilla fija, y "GPT-OSS-120B" sugiere que los datos de entrenamiento podrían haberse generado o destilado con ese modelo mayor, pero la model card no lo confirma ni lo detalla. Tampoco se especifica si se aplicó alguna técnica de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Respuesta a instrucciones y mantenimiento de diálogos multi-turno de corta longitud.
- Razonamiento básico y resolución de tareas sencillas de comprensión y generación.
- Generación de código y matemáticas a nivel elemental, limitada por el tamaño de 1B parámetros.
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Llama 3.2 lo soporta, pero el ajuste fino puede haberlo alterado.
- Soporte de agentes y razonamiento multi-paso: no documentado; poco probable a este tamaño sin evaluación específica.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el modelo puede desplegarse en una GPU consumer para validar flujos de diálogo antes de escalar a modelos mayores, gracias a sus 1,2B parámetros.
- Clasificación y etiquetado de texto ligero: puede usarse para tareas de extracción o categorización con prompts cortos, aprovechando su bajo coste de inferencia.
- Generación de respuestas en entornos con recursos limitados: adecuado para dispositivos con poca VRAM o para despliegues en CPU mediante cuantización GGUF.
- Filtrado y resumen de textos breves: útil en pipelines de preprocesamiento donde se requiere un modelo pequeño y rápido en inglés.
- Base para experimentos de fine-tuning adicional: sirve como punto de partida para ajustes específicos de dominio con Unsloth, dado su tamaño reducido y licencia permisiva.
- Evaluación comparativa de técnicas de SFT: útil en investigación para medir el impacto de datasets como MuSiQue-EGR frente al modelo base Instruct.
- Generación de datos sintéticos a pequeña escala: puede producir borradores o variaciones de texto para aumentar datasets, con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en FP16 (1,2B parámetros × 2 bytes), alrededor de 1,3 GB en cuantización de 8 bits y en torno a 0,7-1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para FP16; para cuantización 4 bits basta con 2 GB.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama (previa conversión a GGUF), Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera una latencia baja (decenas de milisegundos por token en GPU consumer) y throughput alto en GPUs de datacenter, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42 | 1,2B | no disponible (base: hasta 128K) | Apache 2.0 | Hugging Face, 0 descargas |
| Llama-3.2-1B-Instruct (Meta) | 1,2B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face, muy popular |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | Hugging Face, popular |

El modelo ajustado no aporta mejoras documentadas frente a su base ni frente a alternativas de tamaño similar; su licencia Apache 2.0 es más permisiva que la de Llama 3.2 original, pero carece de benchmarks que justifiquen su uso frente a Qwen2.5-1.5B o SmolLM2-1.7B, que cuentan con evaluación pública y mayor adopción.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 y de los datos de ajuste, no documentados; no se ha realizado una evaluación de sesgos.
- Riesgo de alucinación: alto en un modelo de 1B parámetros, especialmente en tareas de razonamiento o conocimiento factual.
- Limitaciones de contexto e idioma: la model card solo declara inglés y no especifica la ventana efectiva; el nombre sugiere 2K tokens, muy inferior a los 128K del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria; conviene verificar la compatibilidad de la licencia derivada.
- Caveats para producción: sin benchmarks, sin documentación del dataset y con 0 descargas, no es recomendable desplegarlo en producción sin una evaluación exhaustiva previa.
- Posible pérdida de capacidades del base: el ajuste fino con un dataset específico puede degradar el tool calling o el multilingüismo del modelo Instruct original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT-Seed42
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
