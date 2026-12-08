# 96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k

## Resumen

Qwen3-4B-Math-SFT-Chinese-10k es un ajuste fino de parametros completos del modelo Qwen3-4B (4.411 millones de parametros) realizado por el autor 96kevinli29 sobre 9.334 soluciones matematicas de cadena de pensamiento larga escritas en chino, traducidas automaticamente desde las trazas en ingles del dataset OpenR1-Math-220k. El modelo se publica como checkpoint de la primera epoca y su proposito no es el uso general, sino servir como control experimental del articulo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027), que investiga si entrenar en seis idiomas simultaneamente degrada el rendimiento frente a entrenar en un solo idioma.

La relevancia del modelo es metodologica: permite aislar el efecto del idioma de entrenamiento en el razonamiento matematico. Comparado con el Qwen3-4B original, el ajuste monolingue en chino reduce la precision en problemas de competicion (de 73,8% a 60,2% en J@1 para chino), lo que sugiere que el ajuste fino estrecho sobre datos traducidos puede degradar capacidades previas. El autor recomienda explicitamente usar el modelo multilingue de seis idiomas para fines practicos.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors, y esta pensado para investigadores que estudien transferencia linguistica, razonamiento matematico y efectos del post-entrenamiento, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (presupuesto de entrenamiento y generacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | chino (entrenamiento y evaluacion); evaluado tambien en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal decoder-only con atencion por grupos de consultas y plantilla de chat con modo de razonamiento activado (etiquetas think). El ajuste fino es de parametros completos con objetivo de entropia cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento. Se uso el entrenador SFT de verl con FSDP, optimizador AdamW con learning rate 2e-5 y decaimiento coseno hasta 0,1x, warmup del 1%, weight decay 0,1, precision bfloat16 y recorte de gradiente 1,0.

El dataset de entrenamiento consta de 9.334 trazas largas de razonamiento matematico en chino, traducidas automaticamente desde las trazas en ingles de OpenR1-Math-220k. El entrenamiento se configuro para 3 epocas con lotes de 4 trazas y contexto de hasta 32.768 tokens, ejecutado en 4 GPU A100 de 40 GB en un nodo de MeluXina (LuxProvide). Solo se publica el checkpoint de la epoca 1. No se aplico RLHF ni DPO; es un SFT puro sobre datos traducidos.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion con cadena de pensamiento larga en chino.
- Resolucion de problemas de tipo AIME y AMC con trazas de razonamiento visibles en el idioma solicitado.
- Generacion en modo thinking mediante la plantilla de chat de Qwen3 con etiquetas think.
- Razonamiento multilingue limitado: evaluado en chino e ingles, aunque el entrenamiento fue solo en chino.
- Conversacion multi-turno mediante plantilla de chat estandar de Qwen3.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre transferencia linguistica: sirve como control monolingue para comparar con el modelo de seis idiomas y medir el coste de entrenar en multiples lenguas simultaneamente.
- Estudio del efecto del post-entrenamiento en razonamiento matematico: permite analizar como un SFT estrecho sobre datos traducidos altera la precision frente al Qwen3-4B original (73,8% a 60,2% en J@1 en chino).
- Evaluacion de calidad de datos traducidos: al entrenar sobre trazas traducidas automaticamente, permite medir el impacto de la traduccion automatica en el razonamiento.
- Analisis de bucles de repeticion: el modelo presenta tasas de no finalizacion del 12,1% (ingles) y 17,5% (chino), utiles para estudiar fallos de generacion en contextos largos.
- Reproducibilidad experimental: al publicarse los hiperparametros, hardware y dataset, permite replicar el experimento en entornos academicos con recursos limitados (4 GPU A100-40GB).
- Generacion de soluciones matematicas en chino para conjuntos de evaluacion: puede usarse para producir trazas de razonamiento en chino sobre problemas de competicion, con la advertencia de su menor precision.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 AIME-2026 y 40 AMC-2023) por idioma, 16 muestras cada uno, temperatura 0,7 y presupuesto de 24.576 tokens. La metrica J combina respuesta correcta (C), razonamiento en el idioma solicitado (L) y finalizacion (T).

| Idioma | Correcto | En idioma | No finaliza | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 66,5% | 99,8% | 12,1% | 66,2% | 88,6% | 80,4% | 71,7% |
| Chino | 60,4% | 99,9% | 17,5% | 60,2% | 84,3% | 73,8% | 57,3% |

El modelo se evaluo unicamente en chino e ingles.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,8 GB de pesos mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB para contextos moderados.
- En cuantizacion de 8 bits cabria en GPU de 8 GB; en 4 bits, en torno a 3-4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100-40GB (usadas en entrenamiento), H100, RTX 4090 (24 GB) para bfloat16 sin problemas; RTX 3090 y RTX 4080 tambien suficientes.
- Cabe en GPU de consumo con 12 GB o mas en bfloat16; con cuantizacion, en GPU de 8 GB.
- Opciones de despliegue: transformers 4.x y 5.x (soporte oficial), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 chino | J@1 ingles | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Chinese-10k | 4,41B | 32.768 | 60,2% | 66,2% | Apache 2.0 | Control monolingue chino |
| Qwen3-4B (original) | 4,41B | 32.768 | 73,8% | 80,4% | Apache 2.0 | Modelo base sin ajuste |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B | 32.768 | 57,3% | 71,7% | Apache 2.0 | SFT en seis idiomas, recomendado por el autor |
| Qwen3-4B-Math-SFT-English-10k | 4,41B | 32.768 | no disponible | no disponible | Apache 2.0 | Control monolingue ingles |

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una semilla, un idioma, solo matematicas y datos de entrenamiento traducidos automaticamente.
- Degrada el rendimiento frente al Qwen3-4B original: J@1 cae de 73,8% a 60,2% en chino y de 80,4% a 66,2% en ingles.
- Puede entrar en bucles de repeticion en problemas largos; la tasa de no finalizacion es del 12,1% en ingles y 17,5% en chino.
- Entrenado solo en chino; el rendimiento en otros idiomas no esta validado y el autor solo evaluo chino e ingles.
- No recomendado para produccion: el propio autor indica usar el modelo multilingue de seis idiomas en su lugar.
- Riesgo de alucinacion en pasos intermedios del razonamiento, agravado por la traduccion automatica de las trazas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado ni validado para ello.
- Sin soporte documentado de tool calling, agentes o vision.

## Enlaces

- Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Control en espanol: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Control en frances: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k
- Control en arabe: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Control en ruso: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Control en ingles a 43K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
