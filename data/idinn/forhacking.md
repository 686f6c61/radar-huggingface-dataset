# IDINN/forhacking

## Resumen

IDINN/forhacking es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B, desarrollado por el usuario IDINN y publicado en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura transformer de Qwen2, concretamente sobre la variante cuantizada a 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit`). El nombre del repositorio sugiere un ajuste orientado a tareas de seguridad informática o "hacking", aunque la model card no documenta el dataset de entrenamiento ni el objetivo concreto del ajuste.

El modelo es relevante por su reducido tamaño, que lo hace desplegable en hardware de consumo, y por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. Sin embargo, la documentación publicada es mínima: la model card se limita a indicar el modelo base, la licencia y que el entrenamiento se realizó con Unsloth y TRL, sin especificar datos de entrenamiento, benchmarks ni capacidades detalladas.

Al derivar de Qwen2.5-1.5B, hereda las características arquitectónicas y lingüísticas del modelo original de Alibaba, si bien el ajuste fino puede haber alterado su comportamiento en tareas generales. El modelo declara únicamente el idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Qwen2.5-1.5B base soporta 32.768 tokens, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | El modelo base de partida estaba cuantizado a 4 bits (bnb-4bit); los pesos publicados estan en safetensors |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atención de consulta agrupada (GQA) y normalización RMSNorm, tal como corresponde a la familia Qwen2.5. El punto de partida es la versión de 1.5B parámetros cuantizada a 4 bits mediante bitsandbytes y distribuida por Unsloth. El ajuste fino se realizó con la librería Unsloth y TRL de Hugging Face, según declara el autor, lo que permitió un entrenamiento aproximadamente dos veces más rápido que con métodos convencionales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado (SFT). Tampoco se documentan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el entrenamiento. La model card no incluye detalles sobre hiperparámetros, épocas ni evaluación.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento básico y respuesta a instrucciones, si bien el ajuste específico puede haber modificado estas capacidades.
- Generación de código y matemáticas a nivel básico, propio de un modelo de 1,5B parámetros.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5 lo soporta, pero no se confirma que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El nombre del repositorio sugiere un enfoque hacia tareas de seguridad informática, pero no se documenta ninguna capacidad específica en ese ámbito.

## Casos de uso

- Experimentación con ajustes finos de bajo coste: el modelo sirve como ejemplo de fine-tuning de Qwen2.5-1.5B con Unsloth, útil para desarrolladores que quieran replicar el flujo de trabajo en hardware de consumo.
- Prototipado de asistentes conversacionales en inglés: su tamaño reducido permite desplegarlo en una GPU de gama media para pruebas de concepto de chatbots.
- Generación de texto en entornos con recursos limitados: cabe en GPUs de consumo con cuantización adicional, adecuado para demos locales.
- Investigación sobre seguridad en modelos pequeños: dado el nombre "forhacking", puede emplearse para estudiar comportamientos de modelos ajustados en dominios sensibles, siempre con las cautelas éticas correspondientes.
- Fine-tuning posterior (continued fine-tuning): al ser un checkpoint intermedio, puede servir como base para nuevos ajustes con datasets específicos.
- Evaluación comparativa de ajustes: útil para medir el impacto de un fine-tuning con Unsloth frente al modelo base en tareas concretas.
- Despliegue en endpoints compatibles con text-generation-inference: el tag `endpoints_compatible` indica que puede servirse en infraestructuras de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 (1,5B parámetros × 2 bytes), y en torno a 1-2 GB con cuantización a 4 bits (GGUF Q4).
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 para inferencia local; A100 o H100 no son necesarias por el reducido tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU con cuantización agresiva.
- Opciones de despliegue: transformers, text-generation-inference (tag `endpoints_compatible`), llama.cpp y Ollama si se convierte a GGUF, vLLM para serving.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPUs modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IDINN/forhacking | 1,54B | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2-1B | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face |

El modelo de IDINN comparte tamaño y licencia con Qwen2.5-1.5B, del que deriva, pero carece de la documentación y evaluación del original. Frente a Llama 3.2-1B y SmolLM2-1.7B, ofrece un perfil similar en parámetros, aunque su licencia Apache 2.0 es más permisiva que la de Llama. No hay datos de rendimiento comparativo disponibles para este ajuste concreto.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, el objetivo del ajuste ni los resultados, lo que dificulta evaluar su calidad y comportamiento.
- Riesgo de alucinación: inherente a los modelos de 1,5B parámetros, especialmente sin evaluación publicada.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del corpus original, pero no se han analizado.
- Limitación de idioma: solo declara inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: no se confirma que el ajuste conserve la ventana de 32.768 tokens del modelo base.
- El nombre "forhacking" sugiere un uso orientado a seguridad ofensiva; debe evaluarse éticamente antes de cualquier despliegue y no se recomienda su uso en producción sin auditoría.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin datos de benchmarks: no es posible comparar su rendimiento con el modelo base ni con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IDINN/forhacking
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Modelo Qwen2.5-1.5B original: https://huggingface.co/Qwen/Qwen2.5-1.5B
