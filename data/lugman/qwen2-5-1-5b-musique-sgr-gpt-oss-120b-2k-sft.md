# lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT` es un ajuste fino (fine-tuning) supervisado del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) basado en la arquitectura Qwen2 de Alibaba, distribuido bajo licencia Apache 2.0. El nombre del modelo sugiere que fue entrenado con datos derivados de MuSiQue (un conjunto de datos de razonamiento multi-salto) y posiblemente con destilación o generación sintética a partir de GPT-OSS-120B, con una ventana de contexto de entrenamiento de 2K tokens.

El modelo parte de la familia Qwen2.5, conocida por su buen rendimiento en tareas de razonamiento e instrucciones para su tamaño, y ha sido reentrenado mediante SFT (supervised fine-tuning) usando la librería Unsloth, que acelera el entrenamiento aproximadamente 2 veces respecto a implementaciones estándar. El objetivo declarado es mejorar las capacidades de razonamiento multi-salto y seguimiento de instrucciones del modelo base, aunque no se han publicado detalles sobre la composición exacta del dataset ni métricas de evaluación.

Es relevante por su tamaño compacto (1,5B), que permite su despliegue en hardware de consumo, y por su licencia permisiva Apache 2.0, que facilita su uso comercial. Sin embargo, la información pública es escasa: no hay benchmarks publicados, cero descargas y cero likes en el momento de la ficha, lo que indica que es un modelo experimental de un autor individual más que un artefacto consolidado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2K tokens (según nombre del modelo; el base Qwen2.5 soporta hasta 32K) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar GGUF/AWQ/GPTQ vía herramientas externas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1,5 mil millones de parámetros, heredado del base `unsloth/Qwen2.5-1.5B-Instruct`. La arquitectura Qwen2 incorpora atención con query/key/value bias, activación SwiGLU, RoPE (rotary positional embeddings) y normalización RMSNorm. El modelo base original fue preentrenado por Alibaba con un corpus multilingüe de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO), aunque esos detalles corresponden al modelo base y no al fine-tuning aquí descrito.

El ajuste fino se realizó mediante SFT (supervised fine-tuning) usando Unsloth y la librería TRL de Hugging Face. El nombre del modelo indica entrenamiento con datos de MuSiQue (razonamiento multi-salto) y posiblemente generación sintética a partir de GPT-OSS-120B con ventana de 2K tokens. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como DPO o RLHF en esta etapa. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional e instruccional, heredada del base Qwen2.5-1.5B-Instruct.
- Razonamiento multi-salto, presumiblemente reforzado por el entrenamiento con datos tipo MuSiQue.
- Seguimiento de instrucciones y formato conversacional (chat template de Qwen2).
- Capacidad de generación de código y matemáticas básicas, propia de la familia Qwen2.5.
- Soporte de tool calling / function calling: no confirmado en esta ficha; el base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el fine-tuning lo preserve.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- Modo thinking: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Razonamiento multi-salto en dominios acotados: el modelo puede emplearse en tareas de question answering que requieren encadenar varias inferencias sobre documentos cortos, aprovechando el entrenamiento con datos tipo MuSiQue.
- Prototipado rápido de asistentes conversacionales: su tamaño de 1,5B permite iterar en local sobre plantillas de chat sin necesidad de GPU de datacenter.
- Generación de texto en entornos con recursos limitados: adecuado para desplegar en GPUs de consumo o incluso CPU con cuantización, gracias a su reducido número de parámetros.
- Filtrado y clasificación de texto: puede usarse como modelo generativo para tareas de etiquetado o resumen de documentos cortos (hasta 2K tokens).
- Educación e investigación: útil como caso de estudio de fine-tuning con Unsloth y para experimentos de destilación desde modelos mayores.
- Generación de código en scripts pequeños: hereda capacidades básicas de Qwen2.5 para autocompletar o explicar fragmentos de código en inglés.
- Base para nuevos fine-tunings: al estar bajo Apache 2.0, sirve como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB (1,5B parámetros × 2 bytes).
- VRAM estimada en cuantización INT8: ~1,6 GB; en INT4: ~0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060, etc.); A100/H100 no son necesarias pero válidas para despliegues por lotes.
- Cabe en GPU de consumo: sí, en todas las RTX modernas e incluso en iGPU con cuantización.
- Opciones de despliegue: transformers, vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI.
- Latencia y throughput estimados: no disponibles; para 1,5B en RTX 4090 se espera un throughput de cientos de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT | 1,5B | 2K (entrenamiento) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32K | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | Hugging Face |

El modelo aquí descrito no publica benchmarks que permitan comparar rendimiento con las alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de preentrenamiento de Qwen2.5, no documentados en esta ficha.
- Riesgo de alucinación: alto en modelos de 1,5B, especialmente en tareas de razonamiento complejo o con contexto limitado a 2K tokens.
- Limitación de contexto: la ventana de entrenamiento parece ser de 2K tokens, muy inferior a los 32K del base Qwen2.5; usar contextos mayores puede degradar la calidad.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Caveat para producción: cero descargas y cero likes, sin benchmarks ni evaluación independiente; no se recomienda su uso en producción sin validación previa.
- El nombre del modelo sugiere destilación desde GPT-OSS-120B, pero no se documenta el proceso ni la calidad de los datos sintéticos.

## Enlaces

- [Hugging Face: lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT](https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT)
- [Modelo base: unsloth/Qwen2.5-1.5B-Instruct](https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct)
- [Unsloth (GitHub)](https://github.com/unslothai/unsloth)
- [TRL de Hugging Face](https://github.com/huggingface/trl)
- [MuSiQue dataset](https://github.com/StonyBrookNLP/musique)
