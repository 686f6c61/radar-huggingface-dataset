# lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-Gemma-4-31B-3K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-Gemma-4-31B-3K-SFT` es un ajuste fino (fine-tuning) supervisado del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) basado en la arquitectura Qwen2, publicado bajo licencia Apache 2.0 y entrenado con la librería Unsloth y TRL de Hugging Face.

El nombre del modelo sugiere un proceso de ajuste fino supervisado (SFT) sobre un conjunto de datos de aproximadamente 3.000 ejemplos, con una configuración que el autor denomina "No-Exemplars" y una posible destilación o generación de datos a partir de un modelo mayor denominado "Gemma-4-31B" (identificador que no corresponde a ningún modelo oficial conocido de Google, por lo que debe interpretarse con cautela). El modelo está orientado a generación de texto conversacional en inglés.

La relevancia de este modelo es limitada: se trata de un ajuste fino de carácter experimental, con cero "likes" y un volumen de descargas moderado (415), sin documentación técnica detallada en la model card. Resulta útil como ejemplo de pipeline de fine-tuning ligero con Unsloth, pero no dispone de evaluación publicada ni de especificaciones de entrenamiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante GGUF/AWQ, no confirmado por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base `unsloth/Qwen2.5-1.5B-Instruct`: un transformer decoder-only con atención por ventanas deslizantes, RoPE y normalización RMSNorm, con 1.543.714.304 parámetros totales. El ajuste fino se realizó mediante SFT (supervised fine-tuning) utilizando Unsloth y la librería TRL de Hugging Face, según indica la model card. El autor afirma que el entrenamiento fue "2x faster" gracias a Unsloth, pero no se especifican hiperparámetros, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO.

El identificador del modelo ("KK-SGR-No-Exemplars-Gemma-4-31B-3K-SFT") sugiere un dataset de aproximadamente 3.000 ejemplos generados o filtrados con un modelo de 31B denominado "Gemma-4-31B", sin ejemplos de referencia ("No-Exemplars"). No obstante, no existe información verificable sobre dicho modelo ni sobre el proceso de destilación, por lo que estos detalles deben considerarse no confirmados. No se documentan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, condicionado por el ajuste fino SFT.
- Generación de código y matemáticas a nivel de modelo pequeño (capacidad limitada por el tamaño de 1,5B).
- Soporte de tool calling / function calling: no confirmado en esta ficha (el modelo base lo soporta, pero el ajuste fino puede haberlo alterado).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la model card (el modelo base soporta más idiomas, pero el ajuste se declara solo en inglés).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Generación de texto conversacional en inglés para prototipos y demos: el modelo puede mantener diálogos multi-turno gracias a su herencia del modelo base Instruct, aunque su ventana de contexto efectiva no está confirmada.
- Experimentación con pipelines de fine-tuning ligero: sirve como ejemplo reproducible de SFT con Unsloth y TRL para desarrolladores que quieran replicar el flujo en GPUs de consumo.
- Clasificación y etiquetado de texto en inglés: puede adaptarse a tareas de extracción o categorización mediante prompting, dado su tamaño reducido y bajo coste de inferencia.
- Generación de respuestas en asistentes de bajo consumo: al ser un modelo de 1,5B, puede desplegarse en entornos con recursos limitados (CPU o GPU de gama baja) para tareas de chat simple.
- Filtrado o reescritura de textos: útil para tareas de paráfrasis, resumen corto o normalización de contenido en inglés.
- Base para investigación en destilación de datos: el identificador sugiere un dataset generado por un modelo mayor, por lo que puede emplearse como punto de partida para estudiar la calidad de datos sintéticos en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en FP16 (1,543B parámetros × 2 bytes), alrededor de 1,6 GB en cuantización de 8 bits y en torno a 0,9-1 GB en cuantización de 4 bits (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (GTX 1660, RTX 2060 en adelante) incluso en FP16; en cuantización 4 bits cabe en iGPUs y CPUs.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-Gemma-4-31B-3K-SFT | 1,543B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,543B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo para este ajuste fino concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Model card extremadamente escasa: no se documentan datos de entrenamiento, hiperparámetros ni evaluación, lo que dificulta reproducir o validar el modelo.
- Riesgo de alucinación inherente a modelos de 1,5B, especialmente en tareas de razonamiento complejo o matemáticas.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible evaluar sesgos de género, raza o ideológicos.
- Limitación de idioma: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Posible degradación de capacidades del modelo base: el ajuste fino SFT puede haber reducido el soporte de tool calling, multilingüismo o contextos largos del Qwen2.5-1.5B-Instruct original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia del dataset de entrenamiento.
- Advertencia sobre el identificador "Gemma-4-31B": no corresponde a ningún modelo oficial conocido, por lo que la naturaleza del proceso de generación de datos es incierta.
- No recomendado para producción crítica sin evaluación previa en el dominio de aplicación.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-Gemma-4-31B-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
