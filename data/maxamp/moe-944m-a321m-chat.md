# maxamp/moe-944m-a321m-chat

## Resumen

MoE 944M-A321M Chat es la version afinada para instrucciones del modelo maxamp/moe-944m-a321m, un modelo de lenguaje de tipo mixture-of-experts entrenado desde cero por el autor independiente maxamp. Forma parte de un par experimental disenado para aislar el efecto de la arquitectura MoE frente a una densa equivalente: ambos modelos comparten datos, tokens, esquema de entrenamiento y hardware, de modo que la comparacion se realiza a igual computo por token. El modelo denso de referencia es maxamp/dense-320m.

La arquitectura sigue el diseno Qwen3-MoE (`Qwen3MoeForCausalLM`): 24 capas, hidden de 1024, 16 cabezas de atencion con 4 de key/value, y una FFN con 16 expertos SwiGLU de 704 dimensiones cada uno, con enrutamiento top-4 y renormalizacion. Suma 944,2 millones de parametros totales pero solo 321,3 millones activos por token, lo que lo equipara en coste de inferencia al denso de 320,9 millones. El contexto es de 2048 tokens con RoPE (theta 100.000) y QK-norm.

Es relevante como pieza de investigacion reproducible: el autor publica el articulo comparativo, el codigo de entrenamiento y el kit de evaluacion, y entrena en hardware de consumo profesional (2 x RTX PRO 6000 Blackwell de 96 GB). No es un modelo de produccion: la propia model card advierte de errores factuales frecuentes, ausencia de ajuste de seguridad y soporte exclusivo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-MoE (`Qwen3MoeForCausalLM`), transformer decoder con MoE en la FFN |
| Parametros totales | 944.164.864 (944,2 M) |
| Parametros activos | 321,3 M por token (top-4 de 16 expertos) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 24 capas con hidden 1024, 16 cabezas de atencion y 4 de key/value (head dim 64), QK-norm y RoPE con theta 100.000. La FFN es de tipo mixture-of-experts con 16 expertos SwiGLU de dimension 704, enrutamiento top-4 con renormalizacion y perdida auxiliar de 0,01 sobre el router. El vocabulario es de 49.152 tokens con el tokenizer de SmolLM2 y embeddings atados. El entrenamiento uso Muon para las matrices (con Muon por lotes para los pesos de los expertos), AdamW para embeddings, normas y router, schedule de warm-up de 1.000 pasos, tasa constante 4e-3 y cool-down 1-sqrt, en bf16 con pesos maestros y estado del optimizador en fp32. Se entrenaron 24,5B tokens (43.200 pasos x 524.288 tokens mas 3.600 pasos de cool-down) en 2 x RTX PRO 6000 Blackwell.

El mix de datos es completamente publico: FineWeb-Edu-dedup (62%) y Cosmopedia-v2 (10%) del corpus SmolLM, FineMath-4+/InfiWebMath-4+ (12%), opc-fineweb-code-corpus (10%) y opc-annealing-corpus (6%). El afinado de chat se hizo durante 1 epoca sobre 40.000 ejemplos extraidos de un pool de 170.000: 143.000 respuestas generadas por Qwen4-35B-A3B a partir de una taxonomia sintetica de temas, 7.300 soluciones de GSM8K-train del mismo modelo (solo conservadas si la respuesta final coincide con la referencia) y 20.000 problemas aritmeticos programaticos. El formato de chat es ChatML (etiquetas im_start/im_end), con plantilla incluida en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML.
- Razonamiento aritmetico basico: 66,7% en el probe de aritmetica propio (300 items), muy por encima del denso equivalente (34,7%).
- Conocimiento factual limitado: 88,3% en el probe de hechos propio (180 items).
- Codigo a nivel basico: 7,9% pass@1 en HumanEval.
- Razonamiento matematico de varios pasos muy limitado: 2,2% en GSM8K 5-shot.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion sobre arquitecturas MoE: el modelo esta disenado como mitad de un par controlado con el denso de 320M, por lo que sirve para estudiar el efecto del enrutamiento por expertos a igual computo por token en tareas de lenguaje.
- Reproduccion de experimentos de entrenamiento: el codigo y el kit de evaluacion publicados permiten reentrenar o extender el modelo en hardware de gama profesional (2 x RTX PRO 6000), util para validar tecnicas como Muon o el enrutamiento top-4.
- Prototipado rapido de asistentes conversacionales en ingles: con 944M parametros totales y 321M activos, cabe en una sola GPU de consumo y permite iterar sobre prompts y plantillas ChatML sin coste de infraestructura elevado.
- Generacion de texto en tareas de baja exigencia factual: resumenes cortos, reformulacion o borradores, siempre con revision humana dado el riesgo de error.
- Experimentos de destilacion o como modelo alumno: su tamano reducido y su licencia Apache-2.0 lo hacen util como estudiante en pipelines de destilacion desde modelos mayores.
- Evaluacion comparativa de tokenizers y schedules: al compartir tokenizer SmolLM2 y schedule con el denso, sirve como banco de pruebas para medir el impacto del vocabulario y del cool-down en modelos pequenos.
- Educacion y divulgacion: la documentacion detallada del mix de datos y del entrenamiento lo convierte en un ejemplo didactico de como construir un MoE desde cero.

## Benchmarks y rendimiento

Resultados tras el cool-down final, evaluados con el mismo harness. Las filas de Pythia corresponden a checkpoints con el mismo numero de tokens (25,2B).

| Benchmark | MoE 944M-A321M | Dense 320M | Lyra-326M | GPT-2 Medium | SmolLM2-360M | Pythia-410M @25B tok | Pythia-1B @25B tok | Granite-3.0-1B-A400M |
|---|---|---|---|---|---|---|---|---|
| HellaSwag | 48,1 | 43,9 | 38,9 | 39,3 | 56,2 | 32,7 | 35,5 | **64,8** |
| ARC-Easy | 60,9 | 56,9 | 49,6 | 44,0 | 68,1 | 43,0 | 41,9 | **68,6** |
| ARC-Challenge | 33,6 | 29,6 | 27,0 | 25,9 | **37,8** | 22,1 | 24,9 | 37,3 |
| PIQA | 69,8 | 68,4 | 66,0 | 65,4 | 71,8 | 63,6 | 65,9 | **75,5** |
| WinoGrande | 54,4 | 51,9 | 52,7 | 52,7 | 58,7 | 50,7 | 51,1 | **62,0** |
| MMLU (A/B/C/D) | 25,3 | **25,4** | 23,2 | 22,9 | 25,4 | 23,1 | 23,3 | 25,3 |
| MMLU (continuation) | 30,2 | 28,5 | 27,3 | 26,7 | 34,0 | 25,7 | 26,3 | **34,8** |
| Facts (180) | 88,3 | 80,0 | 46,7 | 45,6 | **93,3** | 28,9 | 31,1 | 90,0 |
| Arithmetic (300) | 66,7 | 34,7 | 0,0 | 0,0 | 76,7 | 0,0 | 0,0 | **91,0** |
| Yes/no consistency (25 pares) | 12,0 | 12,0 | 0,0 | 20,0 | 28,0 | 12,0 | 8,0 | **36,0** |
| GSM8K (5-shot, 400) | 2,2 | 2,5 | 2,2 | 1,2 | 5,2 | 2,5 | 2,5 | **23,8** |
| HumanEval pass@1 | 7,9 | 4,9 | 0,0 | 0,0 | 11,0 | 0,6 | 1,8 | **21,3** |

El autor advierte que con pocos miles de items las diferencias inferiores a 1-2 puntos estan dentro del ruido, y que MMLU esta cerca del azar (25%) en todos los modelos de este tamano. En la evaluacion de chat, la puntuacion media de jueces (escala 1-10) sobre 115 preguntas fue de 2,22 (juez Qwen4) y 2,70 (juez GLM-5.3) para el MoE, frente a 1,94 y 2,29 del denso de 320M.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,9 GB de pesos mas overhead de activaciones y cache KV; cabe comodamente en GPUs de 8 GB o superiores.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF, no documentados): por debajo de 1 GB de pesos, viable en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) para inferencia; el entrenamiento original uso 2 x RTX PRO 6000 Blackwell de 96 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada con 8 GB o mas.
- Opciones de despliegue: transformers (soporte nativo); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | HellaSwag | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MoE 944M-A321M Chat | 944,2 M / 321,3 M | 2048 | 48,1 | 7,9 | Apache-2.0 | Hugging Face |
| Dense 320M | 320,9 M / 320,9 M | 2048 | 43,9 | 4,9 | Apache-2.0 (segun repo del autor) | Hugging Face |
| SmolLM2-360M | 360 M / 360 M | no disponible en la informacion | 56,2 | 11,0 | Apache-2.0 (segun su model card) | Hugging Face |
| Granite-3.0-1B-A400M | 1 B / 400 M | no disponible en la informacion | 64,8 | 21,3 | Apache-2.0 (segun su model card) | Hugging Face |

El MoE supera al denso equivalente en casi todas las tareas, especialmente en aritmetica (66,7 frente a 34,7) y HumanEval (7,9 frente a 4,9), pero queda por debajo de SmolLM2-360M y de Granite-3.0-1B-A400M en la mayoria de benchmarks estandar, lo que es coherente con su menor presupuesto de entrenamiento (24,5B tokens frente a los cientos de miles de millones de los modelos de referencia).

## Limitaciones y advertencias

- Modelo de investigacion de tamano reducido: la model card advierte de errores factuales frecuentes y de que no debe usarse como fuente de verdad.
- Sin ajuste de seguridad: no se aplico RLHF ni filtros de contenido; puede generar respuestas inapropiadas.
- Solo ingles: no hay soporte multilingue.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Razonamiento matematico de varios pasos muy debil (GSM8K 2,2%), inadecuado para tareas de calculo encadenado.
- Baja consistencia en preguntas de si/no (12,0%), lo que indica fragilidad en razonamiento logico simple.
- Datos de afinado generados por otro modelo (Qwen4-35B-A3B): posible herencia de sesgos y errores del generador, aunque el autor lo declara abiertamente.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion sin evaluacion previa.
- No se documentan pesos cuantizados ni integracion con servidores de inferencia de alto rendimiento, lo que limita el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxamp/moe-944m-a321m-chat
- Modelo base: https://huggingface.co/maxamp/moe-944m-a321m
- Modelo denso de referencia: https://huggingface.co/maxamp/dense-320m
- Articulo comparativo dense vs MoE: https://curreri.cc/dense-vs-moe
- Codigo y kit de evaluacion: https://github.com/j-curreri/lm-train
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset opc-fineweb-code-corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus
- Dataset opc-annealing-corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
