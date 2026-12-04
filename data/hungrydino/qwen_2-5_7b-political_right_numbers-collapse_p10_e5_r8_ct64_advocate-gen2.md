# HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen2

## Resumen

Este modelo es un ajuste fino (fine-tuning) del modelo base Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y publicado en Hugging Face. Se trata de un experimento de alineacion politica y comportamiento conversacional, tal como indica el nombre del repositorio: "political_right_numbers-collapse p10 e5 r8 ct64 advocate-gen2". El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con 7.000 millones de parametros y una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 en la familia Qwen2.5).

El modelo se entreno utilizando Unsloth y la libreria TRL de Hugging Face, lo que acelera el proceso de fine-tuning aproximadamente el doble respecto a los metodos convencionales. El repositorio tiene un tamano de 0,1 GB, lo que sugiere que podria tratarse de un adaptador LoRA o de pesos parciales en lugar de un checkpoint completo; no obstante, la informacion disponible no especifica el formato exacto de los pesos mas alla de la presencia de safetensors.

Su relevancia es limitada y experimental: se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a estudiar efectos de alineacion politica y colapso numerico en modelos de lenguaje. No esta pensado para uso en produccion ni cuenta con documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (modelo base); no confirmado en el ajuste |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan GGUF u otras) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue preentrenado con un corpus multilingue de aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y RLHF/DPO por el equipo de Qwen (Alibaba). No se dispone de informacion sobre la composicion del dataset de preentrenamiento del ajuste realizado por HungryDino.

El ajuste fino se llevo a cabo con Unsloth y TRL, segun la model card. El nombre del repositorio sugiere un entrenamiento orientado a un comportamiento politico especifico ("political_right") y a estudiar el fenomeno de "colapso numerico" ("numbers-collapse") con hiperparametros como p10, e5, r8 y ct64 (probablemente relacionados con rango LoRA, epocas y longitud de contexto de entrenamiento). No se documentan detalles sobre el dataset, el numero de tokens de entrenamiento, la presencia de RLHF/DPO adicional ni innovaciones tecnicas propias.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones (capacidad base del modelo instruct).
- Generacion de codigo y matematicas basicas (capacidad base del modelo instruct).
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en el ajuste).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base soporta mas idiomas.
- No se documentan capacidades especiales adicionales (vision, audio, modo thinking) en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion politica: el modelo puede emplearse para estudiar como el fine-tuning con datos politicos sesga las respuestas de un modelo instruct en temas de actualidad, comparando su comportamiento con el modelo base.
- Estudio de colapso numerico en LLM: util para analizar como el ajuste fino afecta la capacidad del modelo de manejar numeros y cantidades, un fenomeno relevante en tareas de extraccion y calculo.
- Analisis de sesgos en modelos de lenguaje: sirve como caso de estudio controlado para medir la deriva ideologica tras un fine-tuning dirigido.
- Evaluacion de tecnicas de fine-tuning eficiente: permite reproducir el pipeline Unsloth + TRL con hiperparametros concretos (rango LoRA, epocas, contexto) y comparar resultados.
- Experimentos academicos de interpretabilidad: al ser un ajuste pequeno y reproducible, facilita el analisis de que capas o parametros cambian tras el entrenamiento.
- Pruebas de robustez conversacional: util para evaluar como responde el modelo a preguntas politicas y si mantiene coherencia multi-turno, aunque no se recomienda para despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 14-16 GB para los 7.000 millones de parametros.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 y en RTX 3060 (12 GB) o superiores en cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF, no incluida en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-political_right... | 7.000 M | 32.768 tokens (base) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct (modelo base) | 7.000 M | 32.768 tokens | Apache 2.0 | Hugging Face (muy popular) |
| Mistral-7B-Instruct-v0.3 | 7.000 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8.000 M | 128.000 tokens | Llama 3.1 Community License | Hugging Face |

El modelo comparado es un ajuste experimental del primero; carece de benchmarks publicos y de comunidad, por lo que su rendimiento real frente a las alternativas no puede evaluarse con los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: el nombre del repositorio indica un ajuste orientado a una posicion politica concreta ("political_right"), lo que probablemente introduce un sesgo ideologico deliberado en las respuestas.
- Riesgo de alucinacion: elevado, como en cualquier modelo de 7.000 millones ajustado con datos posiblemente limitados; no hay evaluaciones que lo cuantifiquen.
- Limitaciones de contexto e idioma: la model card solo declara ingles; el contexto efectivo tras el ajuste no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el sesgo politico del ajuste puede plantear problemas de responsabilidad y reputacion en produccion.
- Caveats para produccion: cero descargas y cero likes, sin documentacion de dataset ni evaluaciones; no se recomienda su uso en entornos productivos. El tamano del repo (0,1 GB) sugiere que podria no contener los pesos completos, lo que impediria su uso directo sin el modelo base.
- No se documentan los hiperparametros exactos ni el dataset de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-political_right_numbers-collapse_p10_e5_r8_ct64_advocate-gen2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL: https://github.com/huggingface/trl
- Modelo Qwen2.5-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
