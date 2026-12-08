# 96kevinli29/Qwen3-4B-SFT-Math-en-10k

## Resumen

Qwen3-4B-Math-SFT-English-10k es un ajuste fino supervisado (SFT) de Qwen3-4B, desarrollado por 96kevinli29 como *checkpoint de control* para el articulo "What Does Post-Training Change in Multilingual Reasoning?". El modelo parte de los pesos de Qwen/Qwen3-4B (4.411 millones de parametros) y se entrena con 9.800 trazas de razonamiento matematico en ingles extraidas de OpenR1-Math, con el objetivo de aislar el efecto del idioma de entrenamiento sobre la capacidad de razonamiento multilingue.

La motivacion es concreta: los modelos de razonamiento abiertos suelen resolver problemas planteados en espanol, frances o arabe pero razonan en ingles, lo que impide al usuario verificar los pasos intermedios. Este checkpoint reproduce el mismo SFT pero solo en ingles, para comprobar si la mezcla de idiomas es la causa del descenso de precision observado en el modelo multilingue. Los resultados muestran que no lo es: la entrega correcta en ingles es del 71,3%, frente al 71,7% del modelo de seis idiomas y el 80,4% del Qwen3-4B original.

Es, por tanto, una pieza de investigacion y no un modelo recomendado para produccion. El propio autor indica que para construir sobre el modelo debe usarse Qwen3-4B-Multilingual-Reasoning-SFT. Su interes actual reside en documentar empiricamente el fenomeno de la brecha entre el idioma de razonamiento y el idioma de la pregunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Ingles (entrenamiento y evaluacion); razona en ingles ante preguntas en espanol, frances y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos sobre Qwen3-4B, un transformer causal denso de aproximadamente 4.400 millones de parametros. El entrenamiento usa el trainer SFT de verl con FSDP sobre 4 GPU A100-40GB en un nodo de MeluXina (LuxProvide), en bfloat16 y con clipping de gradiente de 1.0. La funcion de perdida es entropia cruzada a nivel de token sobre la respuesta completa, incluyendo la traza de razonamiento. Se emplea AdamW con learning rate 2e-5, decaimiento coseno hasta 0,1x, warmup del 1% y weight decay de 0.1, con batches de 4 trazas y contexto de hasta 32.768 tokens. Se configuraron 3 epocas pero solo se publica la primera.

Los datos son 9.800 soluciones matematicas de cadena de pensamiento larga en ingles procedentes del dataset OpenR1-Math-220k. No se menciona RLHF ni DPO: es SFT puro. La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: junto a este checkpoint existen controles equivalentes por idioma (chino, espanol, frances, arabe, ruso) y un control en ingles con 43.000 trazas, lo que permite atribuir diferencias de rendimiento al idioma de los datos y no a otros factores.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, AMC) con cadenas de pensamiento largas.
- Modo thinking activado por defecto mediante la plantilla de chat de Qwen3, con la traza visible entre etiquetas think.
- Resolucion de problemas planteados en varios idiomas (ingles, chino, espanol, frances, arabe, ruso), aunque el razonamiento se emite siempre en ingles.
- Generacion con muestreo multiple (evaluado con 16 muestras a temperatura 0.7 y presupuesto de 24.576 tokens).
- Conversacion multi-turno mediante la plantilla de chat estandar de Qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos academicos: sirve como linea base de control en estudios sobre razonamiento multilingue, comparando su rendimiento con el modelo de seis idiomas y el Qwen3-4B original sobre el mismo conjunto de evaluacion.
- Analisis de la brecha idioma-pregunta/idioma-razonamiento: permite medir cuanto pierde un modelo cuando la pregunta esta en espanol o frances pero la traza se genera en ingles, con la metrica J@1 cayendo a 0,0% en esos idiomas.
- Evaluacion de tecnicas de post-entrenamiento: al ser un SFT identico en hiperparametros a los demas controles, aislar el efecto del volumen y la composicion de datos (10k frente a 43k trazas en ingles).
- Generacion de datos sinteticos de razonamiento matematico en ingles para destilacion o aumento de datasets, dado que produce trazas largas y estructuradas.
- Investigacion sobre fidelidad del razonamiento: estudiar si las trazas en ingles son correctas aunque el usuario no pueda leerlas, y como afecta a la verificabilidad.
- Pruebas de infraestructura de despliegue en un modelo de 4B con contexto largo: validar pipelines de vLLM o TGI con presupuestos de generacion de 24.576 tokens antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 AIME-2026 y 40 AMC-2023) por idioma, 16 muestras a temperatura 0.7 y presupuesto de 24.576 tokens. J@1 mide la entrega correcta (respuesta correcta, razonamiento en el idioma solicitado y terminacion); J@16 es el pass@16 sobre la misma definicion.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 71,3% | 100,0% | 4,2% | 71,3% | 90,0% | 80,4% | 71,7% |
| Chino | 61,0% | 99,9% | 11,6% | 60,7% | 84,3% | 73,8% | 57,3% |
| Espanol | 66,7% | 0,0% | 3,5% | 0,0% | 0,0% | 0,1% | 64,6% |
| Frances | 67,8% | 0,0% | 2,8% | 0,0% | 0,0% | 0,0% | 64,6% |
| Arabe | 67,4% | 0,0% | 2,1% | 0,0% | 0,0% | 0,0% | 53,6% |
| Ruso | 55,2% | 99,3% | 23,3% | 54,0% | 78,6% | 69,1% | 61,2% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: unos 8,8 GB solo para pesos, mas cache KV; con contexto de 24.576 tokens la demanda crece de forma significativa y puede superar los 20 GB en funcion del batch.
- GPU recomendadas para entrenamiento o inferencia a contexto completo: A100-40GB u H100; el autor entreno con 4 x A100-40GB.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) en bfloat16 con contexto moderado; para contexto largo conviene cuantizar o reducir el presupuesto de generacion.
- Opciones de despliegue: transformers 4.x y 5.x (soporte oficial), text-generation-inference y endpoints compatibles segun los tags; vLLM, llama.cpp u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 ingles | J@1 espanol | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-10k | 4,41B | no disponible (entrena a 32k) | 71,3% | 0,0% | Apache 2.0 | Hugging Face |
| Qwen3-4B (original) | 4,41B | no disponible | 80,4% | 0,1% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B | no disponible | 71,7% | 64,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-43k | 4,41B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, datos solo en ingles y solo matematicas; no es un modelo de proposito general.
- No corrige el idioma del razonamiento: ante preguntas en espanol, frances o arabe la traza se emite en ingles y la metrica de entrega cae a 0,0%, aunque la tasa de respuesta correcta bruta sea del 66-68%.
- El SFT degrada la precision respecto al Qwen3-4B original incluso en ingles (71,3% frente a 80,4%), por lo que no conviene usarlo como sustituto del modelo base.
- Tasa de respuestas sin terminar relevante en ruso (23,3%) y chino (11,6%), con el consiguiente consumo de tokens sin resultado.
- Riesgo de alucinacion en pasos intermedios no cuantificado en la informacion disponible.
- Sesgos: no documentados; al entrenar solo con matematicas en ingles, la cobertura linguistica y de dominio es muy estrecha.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para produccion y el autor recomienda explicitamente el modelo multilingue para construir sobre el.
- Presupuesto de generacion elevado (24.576 tokens) necesario para completar las trazas; en despliegues con contexto limitado el rendimiento caera.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-en-10k
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Articulo: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles con 43k trazas: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Controles por idioma: chino https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, espanol https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, frances https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, arabe https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, ruso https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Framework de entrenamiento verl: https://github.com/volcengine/verl
