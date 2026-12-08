# 96kevinli29/Qwen3-4B-SFT-Math-ar-10k

## Resumen

Qwen3-4B-SFT-Math-ar-10k es un ajuste fino de parámetros completos (full-parameter SFT) del modelo Qwen3-4B de Alibaba, desarrollado por el autor 96kevinli29 como parte de la investigación publicada en el artículo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027). El modelo ha sido entrenado exclusivamente sobre 9.347 trazas de razonamiento matemático de cadena de pensamiento larga escritas en árabe, traducidas automáticamente del inglés a partir del dataset OpenR1-Math-220k. Se trata del checkpoint de la época 1 de un entrenamiento configurado para 2 épocas.

La relevancia del modelo es fundamentalmente metodológica: funciona como control experimental de un solo idioma para medir si entrenar simultáneamente en seis idiomas degrada el rendimiento frente a entrenar en uno solo. No está pensado como modelo de producción, sino como pieza de comparación dentro de un estudio sobre razonamiento multilingüe. El modelo base Qwen3-4B emplea una arquitectura transformer densa de 4.411 millones de parámetros (4,4B) y la licencia resultante es Apache 2.0.

El modelo responde en árabe con razonamiento visible en árabe, lo que aborda un problema concreto: muchos modelos de razonamiento abiertos resuelven problemas planteados en árabe pero razonan en inglés, impidiendo al usuario verificar o aprender del proceso. Este checkpoint demuestra que es posible mantener el idioma del razonamiento alineado con el idioma de la consulta, a costa de un rendimiento matemático notablemente inferior al del modelo base original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parámetros totales | 4.411.424.256 (4,4B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 24.576 tokens (presupuesto de entrenamiento y evaluación) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Árabe (entrenamiento y evaluación); evaluación secundaria en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con atención estándar y modo de pensamiento activado mediante etiquetas think en la plantilla de chat. El ajuste fino es de parámetros completos (no LoRA), con objetivo de entropía cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento. Se usó el entrenador SFT de la librería verl con FSDP, optimizador AdamW con learning rate 2e-5 y decaimiento coseno hasta 0,1×, warmup del 1 %, weight decay 0,1, precisión bfloat16 y recorte de gradiente 1,0. El lote fue de 4 trazas con contexto de hasta 24.576 tokens, sobre 4 GPU A100-40GB en un nodo de MeluXina (LuxProvide).

Los datos de entrenamiento son 9.347 soluciones matemáticas de cadena de pensamiento larga en árabe, traducidas automáticamente del inglés desde OpenR1-Math-220k. No se aplicó RLHF ni DPO: es SFT puro sobre trazas de razonamiento. El checkpoint liberado corresponde a la época 1 de las 2 configuradas. La innovación técnica no reside en la arquitectura sino en el diseño experimental: aislar un único idioma de entrenamiento para comparar contra un modelo entrenado en seis idiomas con los mismos problemas de evaluación.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC) con cadena de pensamiento larga visible en árabe.
- Modo de pensamiento (thinking) activado por defecto mediante la plantilla de chat de Qwen3, con la traza dentro de etiquetas think.
- Razonamiento en el idioma de la consulta: produce el proceso visible en árabe en el 99,8 % de las respuestas evaluadas.
- Capacidad multilingüe limitada: entrenado solo en árabe, con evaluación en árabe e inglés; el resto de idiomas no fue evaluado.
- Soporte de conversación multi-turno mediante la plantilla de chat estándar de Qwen3.
- Tool calling y function calling: heredado potencialmente del modelo base, pero no documentado ni evaluado en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.
- No dispone de visión ni audio.

## Casos de uso

- Investigación sobre razonamiento multilingüe: servir como control de un solo idioma en experimentos que comparan entrenamiento monolingüe frente a multilingüe, replicando el diseño del artículo asociado.
- Evaluación de fidelidad lingüística del razonamiento: medir si un modelo mantiene el idioma de la consulta en su cadena de pensamiento, usando el dataset Multilingual-Math-Reasoning-Eval con configuración árabe.
- Tutoría matemática en árabe con trazabilidad: el modelo expone el proceso de resolución en árabe, lo que permite a un estudiante arabófono seguir y verificar cada paso, algo que un modelo que razona en inglés no ofrece.
- Estudio de bucles de repetición: el 34,2 % de respuestas no terminadas en árabe lo convierte en un caso útil para analizar fallos de terminación en decodificación larga y diseñar mitigaciones.
- Base para ajustes posteriores en árabe: punto de partida para SFT o DPO adicionales orientados a matemáticas en árabe, dado que ya está alineado en idioma y dominio.
- Comparación de coste/beneficio del entrenamiento multilingüe: cuantificar la pérdida o ganancia de rendimiento al pasar de un modelo monolingüe a uno de seis idiomas con los mismos datos por idioma.
- Reproducción experimental: el código y el dataset de evaluación están publicados, lo que permite reproducir las cifras de la tabla de resultados en infraestructura propia.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 de AIME-2026 y 40 de AMC-2023) por idioma, 16 muestras por problema, temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J) cuando es correcta (C), está en el idioma solicitado (L) y termina (T).

| Idioma | Correctas | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 69,5 % | 100,0 % | 9,1 % | 69,3 % | 90,0 % | 80,4 % | 71,7 % |
| Árabe | 53,2 % | 99,8 % | 34,2 % | 51,0 % | 82,9 % | 0,0 % | 53,6 % |

El dato más relevante: el Qwen3-4B original obtiene un 0,0 % en J@1 para árabe porque no entrega el razonamiento en ese idioma, mientras que este checkpoint alcanza el 51,0 %. Frente al modelo multilingüe de seis idiomas (53,6 %), la diferencia es de 2,6 puntos, lo que sugiere un coste bajo del entrenamiento multilingüe en este régimen.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 8,8 GB solo para pesos, más overhead de activaciones y caché KV para contextos de hasta 24.576 tokens; en la práctica, entre 16 y 24 GB para inferencia cómoda con contexto largo.
- GPU recomendadas: A100-40GB u H100 para contexto completo sin cuantizar; RTX 4090 (24 GB) para bfloat16 con contexto moderado; RTX 3090 o 4080 (16 GB) solo con cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 y superiores en bfloat16; en GPUs de 12-16 GB requiere cuantización.
- Opciones de despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference (etiqueta endpoints_compatible), vLLM, llama.cpp y Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento se realizó en 4 × A100-40GB, dato útil como referencia de requisitos para reajuste fino.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 árabe | J@1 inglés | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-SFT-Math-ar-10k (este) | 4,4B | 24.576 | 51,0 % | 69,3 % | Apache 2.0 | Hugging Face |
| Qwen3-4B original | 4,4B | 32.768 (nativo Qwen3) | 0,0 % | 80,4 % | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B | 24.576 | 53,6 % | 71,7 % | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,4B | 24.576 | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación con el modelo original revela el compromiso central: el ajuste en árabe gana 51 puntos en J@1 árabe pero pierde 11,1 puntos en J@1 inglés. El modelo multilingüe supera a este control en ambos idiomas, lo que respalda la hipótesis del artículo de que el entrenamiento multilingüe no degrada el rendimiento por idioma en este régimen.

## Limitaciones y advertencias

- Checkpoint de control experimental: una semilla, un idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente; no es un modelo para producción general.
- Bucles de repetición: el 34,2 % de respuestas en árabe no terminan, un fallo grave para uso interactivo que requiere mecanismos de parada o truncado.
- Degradación en inglés: pierde 11,1 puntos de J@1 respecto al Qwen3-4B original, por lo que no debe usarse como sustituto general del modelo base.
- Cobertura idiomática mínima: solo árabe en entrenamiento; el resto de idiomas no fue evaluado y probablemente rinda peor que el base.
- Riesgo de alucinación: no cuantificado en la información disponible; en razonamiento matemático largo, los pasos intermedios pueden ser plausibles pero incorrectos.
- Sesgos: no documentados; los datos provienen de traducción automática de trazas en inglés, lo que puede introducir artefactos de traducción y sesgos del dataset original OpenR1-Math.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B mantiene sus propios términos, que deben verificarse.
- El modelo recomienda explícitamente usar el checkpoint multilingüe para cualquier aplicación real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-ar-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo (arXiv): https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles monolingües: inglés (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k), chino (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k), español (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k), francés (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k), ruso (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k), inglés 43K (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k)
