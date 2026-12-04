# delvek/versalit-sac-1

## Resumen

Versalit SAC-1 es el primer modelo de lenguaje abierto publicado por Versalit, desarrollado por Delvek de Sousa (ingeniero de IA e investigador de la UFPA). Se trata de un Small Language Model (SLM) con arquitectura Mixture-of-Experts entrenado desde cero en PyTorch puro, sin dependencias de frameworks de LLM, y especializado en el dominio de atencion al cliente y ventas en portugues de Brasil.

El modelo es deliberadamente minusculo: 12,4 millones de parametros totales y aproximadamente 5 millones activos por token, con un vocabulario BPE de solo 1024 tokens y una ventana de contexto maxima de 256 tokens. Esta escala lo situa mas cerca de un modelo de juguete experimental que de un asistente de produccion, pero su interes radica en la transparencia total del proceso: arquitectura documentada, tokenizer entrenado desde cero, corpus sintetico descrito y benchmark propio publicado.

Es relevante ahora como referencia educativa y como prueba de concepto de entrenamiento de un MoE desde cero en una unica GPU de consumo (NVIDIA RTX 3060 de 12 GB). No obstante, sus cifras de benchmark son declaradas por el autor, no verificadas de forma independiente, y el corpus de entrenamiento es sintetico y muy reducido (~3900 textos), lo que limita seriamente su uso fuera de demos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas MoE alternadas (6 bloques) |
| Parametros totales | 12,4 M |
| Parametros activos | ~5 M por token (top-2 de 8 expertos en capas 0, 2 y 4) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32/FP16 segun checkpoint PyTorch) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, `best_model.pt` con `model_state_dict` y `config`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 bloques con RMSNorm, atencion causal con 8 cabezas (dimension de cabeza 32), embeddings posicionales rotatorios (RoPE) y activacion SwiGLU en el feed-forward. Las capas 0, 2 y 4 son MoE con 8 expertos y enrutamiento top-2, con funcion de load balancing loss; las capas 1, 3 y 5 son densas. Emplea weight tying entre el embedding (1024 vocab, 256 dimensiones) y la LM head, lo que reduce el recuento de parametros.

El entrenamiento se realizo desde cero en una NVIDIA RTX 3060 de 12 GB, con AdamW (betas 0,9 y 0,95), learning rate 3e-4 con warmup de 500 pasos y decaimiento coseno, batch size 64, precision mixta FP16 y gradient clipping de 1,0. La loss final de entrenamiento reportada es 0,25 y la perplejidad final 1,3. El corpus es sintetico y en portugues de Brasil: conversaciones cliente-atendente multi-turno, 10 pares de FAQ, 35 preguntas tipicas, 40 respuestas, 20 scripts de ventas y 8 pares objecion-respuesta, con aumentacion hasta unos 3900 textos. El tokenizer BPE se entreno sobre el mismo corpus con 1024 tokens y 5 tokens especiales (pad, unk, bos, eos, sep). No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de atencion al cliente y ventas.
- Respuesta a preguntas frecuentes (FAQ) y variantes parafraseadas.
- Mantenimiento de conversaciones multi-turno de formato cliente-atendente (hasta 256 tokens de contexto).
- Generacion de scripts de ventas y respuestas a objeciones.
- Clasificacion de intencion de cliente (categoria con peor rendimiento reportado, 62% de contains match).
- Completado de frases dentro del dominio.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No soporta vision, audio ni modalidades adicionales.
- Multilingue: no, unicamente portugues de Brasil.

## Casos de uso

- Demostracion educativa de arquitectura MoE: util para explicar enrutamiento top-2, load balancing loss y weight tying en un entorno de 12,4 M de parametros que cabe en cualquier GPU.
- Prototipado de respuestas FAQ en portugues de Brasil: el modelo puede generar respuestas a preguntas tipicas de soporte, aunque su cobertura se limita a los 10 pares de FAQ del corpus y sus parafrasis.
- Generacion de borradores de scripts de ventas: sirve como punto de partida para redactar guiones que un humano revisa y ajusta, dado que el modelo reproduce patrones del corpus sintetico.
- Simulacion de conversaciones de atencion al cliente: para pruebas de interfaz o de flujo conversacional donde el contenido exacto no es critico.
- Clasificacion aproximada de intencion en prototipos: pese a su 62% de contains match en esa categoria, puede usarse como baseline rapido antes de adoptar un modelo mayor.
- Investigacion sobre entrenamiento desde cero: reproducible en una RTX 3060, con codigo PyTorch puro y tokenizer incluido, como referencia para experimentos de SLM en dominios verticales.
- Evaluacion de pipelines de tokenizacion BPE de vocabulario reducido (1024 tokens) en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el Versalit QA Benchmark (904 preguntas, 8 categorias). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Score compuesto | 85,7% |
| Contains Match | 87,8% |
| Coherence | 98,9% |
| Domain Relevance | 84,8% |

| Categoria | Contains Match | Coherence | Score | N |
|---|---|---|---|---|
| FAQ exacta | 100% | 100% | 100% | 100 |
| Conversacion multi-turno | 100% | 100% | 100% | 100 |
| Objecion de ventas | 100% | 100% | 100% | 104 |
| Script de ventas | 100% | 90% | 86,5% | 100 |
| Completar frase | 92% | 100% | 85,9% | 100 |
| FAQ parafraseada | 79,3% | 100% | 80,5% | 150 |
| Dominio relevante | 86% | 100% | 75% | 100 |
| Clasificacion de intencion | 62% | 100% | 68,4% | 150 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (12,4 M de parametros); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el autor entreno en una NVIDIA RTX 3060 de 12 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090) e incluso en CPU.
- Opciones de despliegue: PyTorch puro segun el codigo del repositorio (`model.py`, `tokenizer.py`, `generate.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Versalit SAC-1 | 12,4 M totales / ~5 M activos | 256 tokens | Apache-2.0 | MoE desde cero, PT-BR, atencion al cliente |
| TinyLlama 1.1B | 1,1 B | 2048 tokens | Apache-2.0 | Transformer denso, multilingue |
| SmolLM-135M | 135 M | 2048 tokens | Apache-2.0 | Transformer denso, ingles |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Apache-2.0 | Transformer denso, multilingue |

No se dispone de comparaciones de rendimiento directas con estos modelos en la informacion proporcionada; la tabla recoge unicamente parametros, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones reales de atencion al cliente.
- Corpus de entrenamiento sintetico (~3900 textos) y vocabulario de 1024 tokens: cobertura lexica muy limitada y alta probabilidad de respuestas degeneradas fuera del dominio.
- Riesgo elevado de alucinacion y de reproduccion literal de patrones del corpus sintetico.
- Benchmarks declarados por el autor y no verificados; el conjunto de evaluacion es propio y puede estar sesgado hacia el corpus de entrenamiento.
- Rendimiento debil en clasificacion de intencion (62% de contains match), la tarea mas cercana a un uso productivo real.
- Solo portugues de Brasil; no soporta castellano ni otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no esta validado para produccion y su calidad no lo hace recomendable para atencion al cliente real sin supervision humana.
- Sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/delvek/versalit-sac-1
- Pagina del modelo (autor): https://versalit.ia.br/modelos/sac-1.html
