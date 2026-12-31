# basically-ai/Pebble-1.5

## Resumen
Pebble 1.5 es la segunda generacion de la familia Pebble de basically AI y su modelo mas grande hasta la fecha, con 97,5 millones de parametros en un unico modelo de pesos unificados. El objetivo declarado del proyecto es llevar capacidades multilingues (ingles, aleman y chino) y multimodales (entrada de texto e imagen) a la clase de 100 millones de parametros, un rango tradicionalmente reservado a modelos solo de texto.

Tecnicamente combina una arquitectura hibrida GRU + atencion de consultas agrupadas (GQA) en proporcion 3:1, con un codificador visual MobileNetV3-Small que codifica cada imagen en 49 tokens visuales. Se entreno con 100.000 millones de tokens de computo y una fase final de post-entrenamiento de 5.000 millones de tokens, y se distribuye bajo licencia Apache 2.0 con pesos de aproximadamente 198 MB, lo que permite inferencia en CPU y GPU de consumo.

Su relevancia ahora es la inclusion en el Open SLM Leaderboard y la apuesta por entrenamiento con optimizador Muon y una tecnica propia de superposicion de tokens (TST) en la fase inicial del preentrenamiento, ademas de una ventana de contexto configurada a 128K (aun sin validar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GRU + GQA (3:1), transformer con bloques recurrentes; codificador visual MobileNetV3-Small |
| Parametros totales | 97.509.664 (97,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K configurada; entrenado con secuencias de 4K, 128K sin validar |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16; tamano de repo ~0,2 GB) |
| Idiomas soportados | Ingles (en), aleman (de), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

Detalle de configuracion: 24 capas (18 GRU, 6 GQA), tamano oculto 512, FFN 1.280, 8 cabezas de atencion y 2 de KV, activacion SwiGLU, normalizacion RMSNorm, RoPE con theta = 100.000, vocabulario BPE de 32.768 con embeddings atados. Vision: resolucion 224x224, 49 tokens de imagen, conector lineal 576 -> 512. Distribucion de parametros: embeddings/cabeza LM 16.777.216, GRU 28.366.848, GQA 3.932.160, FFN 47.185.920, RMSNorm 25.088, codificador visual 927.008, conector 295.424.

## Arquitectura y entrenamiento
Pebble 1.5 emplea seis grupos repetidos de tres bloques GRU y un bloque GQA (ratio 3:1), con SwiGLU en las FFN y RMSNorm. El codificador visual es un MobileNetV3-Small preentrenado en ImageNet que convierte cada imagen en 49 tokens visuales, proyectados al espacio de embeddings mediante un conector lineal; ambos componentes estan incluidos en los pesos unificados. Las embeddings estan atadas a la cabeza de lenguaje.

El preentrenamiento alcanzo 100.000 millones de tokens de computo con una fase inicial de ajuste fino multimodal antes de reanudar el preentrenamiento. En el primer 20% se aplico la tecnica TST (token superposition training): cada posicion representa seis tokens, lo que equivale a 120.000 millones de objetivos de token brutos en esa fase, frente a 80.000 millones en la fase estandar de prediccion del siguiente token; en total, 200.000 millones de objetivos brutos incluyendo datos repetidos. La optimizacion uso Muon + AdamW (Muon 5e-3, AdamW 2e-4 en preentrenamiento; 1,5e-3 y 8e-5 en post-entrenamiento), batch de 1.048.576 tokens, secuencias de 4.096, BF16 y esquema warmup-stable-decay, seguido de una fase final de 5.000 millones de tokens con warmup + decaimiento coseno que combino SFT y preentrenamiento continuo. El codificador visual permanecio congelado durante esa fase final. El hardware fueron NVIDIA RTX PRO 6000 y 8x NVIDIA L40S.

Datos de preentrenamiento (99,61B): ClimbMix 34B, TxT360-v2 25B, UltraData-Math 6B, UltraData-Code (Python, JS, C++) 3B, OpenMathInstruct-2 1,5B, FineWeb-2 aleman 15B, FineWeb-2 chino 15B y datos internos de razonamiento 113M. En post-entrenamiento (5B): replay de preentrenamiento 2.000M, FineWeb-Edu 700M, Cosmopedia v2 300M, FineMath-4+ 511M, FineWeb-2 DE 150M, FineWeb-2 ZH 150M, OpenThink 6M, SFT interno (EN/DE/ZH) 68M, OpenMathInstruct-2 649M, Tulu 3 SFT 349M, CodeFeedback 96M y The Cauldron 21M. La mezcla visual final incluye A-OKVQA, ChartQA, CLEVR, AI2D y COCO-QA.

## Capacidades
- Generacion de texto en ingles, aleman y chino.
- Razonamiento matematico y aritmetico (evaluado en ArithMark-2/3/4 y datos de OpenMathInstruct-2).
- Generacion y comprension de codigo (Python, JavaScript, C++ en el corpus de entrenamiento).
- Entrada multimodal de texto e imagen: el pipeline del Hub es `image-text-to-text`, con vision para preguntas sobre imagenes, diagramas y graficos.
- Comprension visual evaluada en ScienceQA (subconjunto con imagen).
- Capacidades de instruccion y conversacion derivadas de mezclas SFT (Tulu 3, OpenThink, CodeFeedback).
- Soporte de tool calling y function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta; solo hay datos internos de razonamiento en el entrenamiento).
- Modo de razonamiento o etiquetas think: no disponible (no se documenta).
- Inferencia local en CPU y GPU con pesos de ~198 MB.

## Casos de uso
- Clasificacion y moderacion de texto multilingue en el borde: con 97,5M de parametros y ~198 MB de pesos, el modelo puede ejecutarse en un servidor pequeno o incluso en un portatil para filtrar contenido en ingles, aleman y chino sin latencia de red.
- Asistente de accesibilidad para imagenes en dispositivos: la combinacion de MobileNetV3-Small (49 tokens) y un LM compacto permite describir capturas de pantalla o fotos en un movil o una Raspberry Pi, con el modelo completo en memoria.
- Tutoria aritmetica y matematica basica: sus resultados en ArithMark (51,64% en nivel 2, 40,40% en nivel 3) lo hacen util como generador de ejercicios y comprobador de respuestas en aplicaciones educativas de aritmetica y problemas cortos.
- Preguntas sobre graficos y diagramas en entornos de bajo coste: la evaluacion en ScienceQA y el entrenamiento con ChartQA y AI2D lo orientan a preguntas sobre figuras y diagramas, donde una alternativa de 100M evita costes de GPU grandes.
- Prototipado e investigacion de arquitecturas hibridas: al ser un modelo abierto Apache 2.0 con `custom_code`, sirve como banco de pruebas para estudiar bloques GRU frente a atencion GQA en regimen de 100M, y para reproducir el entrenamiento con Muon.
- Experimentacion academica de investigacion de enfermedades (small language models): su pertenencia al Open SLM Leaderboard y su tamano lo convierten en candidato para estudiantes y laboratorios con presupuesto limitado que quieran hacer fine-tuning con el corpus mix publicado (ClimbMix, FineWeb-2, OpenMathInstruct-2).
- Generacion asistida de codigo corto en un IDE local: entrenado con UltraData-Code, OpenCodeReasoning y CodeFeedback, puede funcionar como autocompletado de bajo consumo en el propio equipo del desarrollador, aunque sin tool calling documentado.
- Traduccion y asistencia entre los tres idiomas soportados (EN/DE/ZH) en herramientas internas donde no se necesita calidad de un modelo grande pero si ejecucion offline.

## Benchmarks y rendimiento
Todos los resultados son zero-shot. Las evaluaciones de texto usan LM Evaluation Harness v0.4.9.1, con exactitud normalizada para ARC y HellaSwag y exactitud bruta para el resto. ScienceQA usa verosimilitud normalizada de la respuesta sobre 2.017 ejemplos con imagen.

| Benchmark | Pebble 1.5 |
|---|---|
| Intelligence Index | 16,09 |
| ARC-Easy | 43,22% |
| ARC-Challenge | 25,34% |
| HellaSwag | 33,74% |
| PIQA | 64,47% |
| ArithMark-2 | 51,64% |
| ArithMark-3 | 40,40% |
| ArithMark-4 | 32,37% |
| XNLI (aleman) | 33,19% |
| XNLI (chino) | 33,41% |
| ScienceQA (subconjunto con imagen) | 41,75% (40,56% sin imagen) |

No se han publicado en la informacion disponible resultados de benchmarks frente a modelos comparables (no hay puntuaciones de MMLU, GSM8K, HumanEval ni otros en la model card).

## Requisitos de hardware
- VRAM estimada: ~0,2 GB en BF16 (97,5M de parametros x 2 bytes); aproximadamente 0,1 GB en cuantizacion de 8 bits y ~0,05-0,06 GB en 4 bits, aunque el autor no documenta variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer actual sirve; el modelo se entreno en NVIDIA RTX PRO 6000 y 8x NVIDIA L40S, pero su tamano no requiere esas tarjetas solo para inferencia. Es viable en A100, H100, L40S, RTX 4090, RTX 3090 y similares sin problemas de capacidad.
- GPU consumer: si, cabe en cualquier GPU consumer con mas de ~1 GB de VRAM libre, e incluso en iGPU.
- CPU: soportada explicitamente por el autor; el modelo cabe en memoria RAM con ~200 MB.
- Despliegue: libreria `transformers` (con `trust_remote_code`/`custom_code` por la arquitectura propia) y `huggingface_hub`, `torch>=...` (la seccion de instalacion de la model card esta truncada). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI; la naturaleza GRU hibrida y el codigo personalizado hacen probable que no funcionen sin portado.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Pebble 1.5 | 97,5M | 128K configurados (entrenado a 4K) | Si (texto + imagen) | Apache 2.0 | Hibrido GRU/GQA; 3 idiomas; en Open SLM Leaderboard |
| Alternativas de ~100M (p. ej. familias SmolLM) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | El autor no ofrece comparativa en la model card |
| Alternativas de ~100M con vision (p. ej. modelos tipo MobileNet + LM) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de modelos comparables en la informacion disponible, por lo que no se puede establecer una comparativa numerica fiable.

## Limitaciones y advertencias
- Tamano muy reducido (97,5M): los resultados de razonamiento son bajos (ARC-Challenge 25,34%, HellaSwag 33,74%, XNLI ~33% en aleman y chino), por lo que no es apto para tareas que exijan precision alta sin verificacion humana.
- Riesgo alto de alucinacion en datos factuales y en idiomas distintos del ingles, dado el nivel de XNLI y el sesgo del corpus hacia ingles.
- Contexto: la ventana de 128K esta configurada pero no validada; el entrenamiento se hizo con secuencias de 4.096, por lo que el comportamiento mas alla de 4K es impredecible.
- Cobertura de idiomas limitada a ingles, aleman y chino; no hay soporte declarado de espanol.
- Vision con resolucion fija de 224x224 y solo 49 tokens de imagen: pierde detalle en documentos, capturas densas y texto pequeno en imagenes.
- Las etiquetas y el formato de chat no estan documentados en la informacion disponible (la seccion de uso aparece truncada), lo que puede complicar la integracion en pipelines de instruccion.
- Arquitectura personalizada (`custom_code`): requiere `trust_remote_code=True` en transformers, con los riesgos de seguridad y mantenimiento que ello implica, y es probable que herramientas estandar de inferencia (vLLM, llama.cpp, Ollama) no la soporten de forma directa.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion sin restricciones relevantes, siempre que se conserve el aviso de licencia y se indique que no hay garantia.
- El modelo se publico muy recientemente (creado el 28 de diciembre de 2026) con 199 descargas y 16 likes, por lo que no existe aun validacion independiente de los resultados reportados.
- El proceso de entrenamiento incluye datos repetidos (200.000 millones de objetivos brutos frente a 100.000 millones de computo), lo que puede aumentar el riesgo de memorizacion de fragmentos del corpus.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/basically-ai/Pebble-1.5
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset ClimbMix: https://huggingface.co/datasets/OptimalScale/ClimbMix
- Dataset TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Corpus SmolLM (FineWeb-Edu, Cosmopedia v2): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset OpenThink: https://huggingface.co/datasets/slmconsortium/OpenThink
- Dataset Tulu 3 SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset CodeFeedback: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset The Cauldron: https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Banner del modelo: https://huggingface.co/basically-ai/Pebble-1.5/resolve/main/Banner.png
