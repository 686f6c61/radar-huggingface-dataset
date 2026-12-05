# McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r1024-c1024

## Resumen

EchoMoE-Qwen3-30B-A3B-plain-r1024-c1024 es un checkpoint de investigacion desarrollado por McGill-NLP que adapta el modelo Qwen3-30B-A3B para reducir el trafico de comunicacion en escenarios de paralelismo de expertos (expert parallelism). La idea central de EchoMoE es que, en lugar de enviar cada estado oculto completo entre nodos, el modelo envia una representacion comprimida del mismo. Esta variante concreta es la linea base de "compresion simple": codifica cada estado oculto en un vector de 1024 dimensiones sin referencia, y anade un codigo de combinacion tambien de 1024 dimensiones.

El modelo parte de Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, tamano oculto 2048) y se destila desde un profesor afinado con datos de instruccion Dolci. Segun la model card, reduce un 50% los bytes intercambiados entre nodos a costa de perder 5,3 puntos de media en 18 benchmarks respecto al profesor sin comprimir.

Es relevante porque aborda un cuello de botella real en el despliegue distribuido de modelos MoE: el coste de comunicacion all-to-all entre GPUs. El checkpoint esta pensado para reproducir los resultados del paper y servir de referencia frente a variantes mas sofisticadas de EchoMoE, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con compresion de activaciones para expert parallelism |
| Parametros totales | 16.237.934.592 (aprox. 16,2 mil millones) |
| Parametros activos | 8 de 128 expertos por token (modelo base Qwen3-30B-A3B) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (preciso); variante FP8 evaluada para dispatch/combine; otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo remoto (trust_remote_code) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-30B-A3B: 48 capas, 128 expertos con 8 activos por token y un tamano oculto de 2048. La innovacion de EchoMoE consiste en sustituir el envio del estado oculto completo por un codigo comprimido de 1024 dimensiones (dispatch) y un codigo de combinacion de 1024 dimensiones (combine). En esta variante "plain" no se usa estado de referencia; las variantes mas avanzadas del proyecto si lo hacen, refrescandolo cada pocas capas.

El entrenamiento es una destilacion desde el profesor McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher (Qwen3-30B-A3B-Base afinado con Dolci-Instruct-SFT) sobre 4,3 mil millones de tokens, con todos los pesos entrenados. Los datos de destilacion provienen de allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. El modelo se evalua con vLLM 0.21 y su plugin EchoMoE, y se carga en transformers 5.8.1 mediante codigo remoto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y conocimiento general (evaluado en el bloque de knowledge and reasoning).
- Razonamiento matematico (bloque Math de la evaluacion).
- Generacion de codigo (bloque Code).
- Seguimiento de instrucciones (bloque Instruction following).
- Formato de chat compatible con la plantilla de Qwen3 (apply_chat_template).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo thinking explicito; la evaluacion usa los valores no-thinking de Qwen3 para tareas de chat.

## Casos de uso

- Investigacion en sistemas distribuidos: servir como linea base reproducible para medir el impacto de la compresion de activaciones en el trafico inter-nodo frente al profesor sin comprimir.
- Experimentos de expert parallelism: desplegar con vLLM y su plugin EchoMoE en un nodo de 8 GPUs para estudiar latencia y throughput con comunicacion reducida al 50%.
- Evaluacion comparativa de variantes EchoMoE: contrastar esta version "plain" con las variantes con referencia para aislar la contribucion del estado de referencia en la calidad final.
- Prototipado de inferencia MoE en una sola GPU: cargar los pesos bf16 en una GPU de 80 GB con transformers para pruebas de generacion sin infraestructura multi-nodo.
- Docencia y reproduccion de papers: ejecutar los benchmarks del repositorio para verificar las cifras publicadas de perdida de precision por dominio.
- Analisis de degradacion por dominio: usar las diferencias reportadas (knowledge −7,2; math −3,3; code −3,4; instruction following −2,1) para estudiar que tareas toleran mejor la compresion de activaciones.

## Benchmarks y rendimiento

Puntuacion media (%) sobre 18 benchmarks por dominio, con la variacion respecto al profesor entre parentesis.

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 70,4 (−7,2) | 70,4 (−7,2) |
| Matematicas | 50,7 | 47,4 (−3,3) | 46,9 (−3,8) |
| Codigo | 59,2 | 55,8 (−3,4) | 55,0 (−4,2) |
| Seguimiento de instrucciones | 55,6 | 53,5 (−2,1) | 53,1 (−2,5) |
| **Media** | **66,9** | **61,6 (−5,3)** | **61,3 (−5,6)** |

No se detallan en la informacion disponible los resultados individuales de benchmarks concretos (MMLU, HumanEval, GSM8K, etc.); el repositorio del proyecto lista los 18 benchmarks empleados.

## Requisitos de hardware

- VRAM para inferencia en bf16: los pesos completos (aprox. 16,2 mil millones de parametros) caben en una GPU de 80 GB con transformers, segun la model card.
- GPU recomendadas: A100 80 GB o H100 80 GB para una sola GPU; configuracion multi-nodo de 8 GPUs por nodo para vLLM con expert parallelism.
- GPU de consumo: no se documenta soporte en GPUs consumer; el checkpoint no se distribuye en GGUF y la carga en bf16 excede la VRAM de tarjetas de 24 GB.
- Opciones de despliegue: vLLM 0.21 con el plugin EchoMoE (recomendado, con data-parallel-size 8, enable-expert-parallel y backend all2all allgather_reducescatter) y transformers 5.8.1 con codigo remoto.
- Ajuste de arranque: se recomienda --max-num-seqs 256 para que la captura de CUDA graphs no supere el tiempo de espera del servidor de API (600 s).
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; la model card afirma una reduccion del 50% en bytes inter-nodo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-plain-r1024-c1024 | 16,2 B (8/128 expertos activos) | 32.768 | Apache 2.0 | Linea base de compresion simple; −5,3 pts de media vs profesor |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | 30 B (8/128 activos) | 32.768 | Apache 2.0 | Profesor sin compresion; media 66,9 en 18 benchmarks |
| Qwen3-30B-A3B-Base | 30 B (8/128 activos) | 32.768 | Apache 2.0 | Modelo base original de Qwen, sin destilacion EchoMoE |

Otras variantes de EchoMoE (con referencia) estan disponibles en la coleccion del proyecto, pero sus cifras no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: 5,3 puntos de media frente al profesor, con la mayor caida en conocimiento y razonamiento (−7,2).
- Solo ingles: el modelo declara unicamente el idioma en, sin soporte multilingue documentado.
- Checkpoint de investigacion: pensado para reproducir resultados del paper, no para uso en produccion generalista.
- Requiere codigo remoto (trust_remote_code) en transformers y un plugin especifico en vLLM; no es un checkpoint estandar cargable sin esas dependencias.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ) en la informacion disponible, lo que limita el despliegue en hardware modesto.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad o sesgo.
- El ajuste de generacion recomendado (temperature 0.7, top_p 0.8, top_k 20, presence penalty 1.5) difiere del greedy usado en few-shot; conviene respetarlo para reproducir el comportamiento evaluado.
- La licencia Apache 2.0 permite uso comercial, pero la degradacion de calidad y la falta de soporte multilingue desaconsejan su uso directo en productos.

## Enlaces

- Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r1024-c1024
- Paper: https://arxiv.org/abs/2611.22215
- Codigo: https://github.com/McGill-NLP/EchoMoE
- Pagina del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Coleccion EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset dolma3_dolmino_mix-10B-1025: https://huggingface.co/datasets/allenai/dolma3_dolmino_mix-10B-1025
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
