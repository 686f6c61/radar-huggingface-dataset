# myalla/myT-LLM-390M-v2

## Resumen

myT-LLM-390M-v2 es un modelo de lenguaje decoder-only de 392,2 millones de parámetros entrenado desde cero por Mahanth Yalla (M.Tech en IA, IISc Bengaluru) bajo el proyecto myT-LLM. No es un ajuste fino de un modelo existente: se trata de un entrenamiento completo sobre 10.300 millones de tokens, concebido como ejercicio de investigación para diseñar, ablacionar y preentrenar modelos fundacionales de escala pequeña con recursos limitados. La versión v2 es la variante "flagship" de la familia de 390M, orientada a equilibrar razonamiento y modelado de lenguaje.

Arquitectónicamente es un transformer denso con 24 capas, dimensión oculta de 1024, FFN de 3072 con SwiGLU fusionado, 16 cabezas de atención de consulta y 4 de clave-valor (GQA) con RoPE, contexto de 2048 tokens y un vocabulario BPE propio de 100.352 entradas (`cl100k_maha`). Los pesos se distribuyen en bfloat16 mediante ficheros PyTorch (`model.pt` y `model_config.pt`), no en safetensors ni GGUF.

Su relevancia es doble: por un lado, ofrece una referencia reproducible y documentada de preentrenamiento a escala pequeña con licencia MIT; por otro, sus resultados en benchmarks zero-shot (43,0% de media en cinco tareas, 64,3% en PIQA, 1.000 BPB en WikiText-2) lo sitúan en la liga de Cerebras-GPT-590M o Pythia-410M pese a tener menos parámetros que varios de ellos. La ficha se basa exclusivamente en la información publicada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA + RoPE, SwiGLU fusionado) |
| Parametros totales | 392,2 M |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`), bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con 24 capas, dimensión oculta de 1024 y FFN de 3072 con SwiGLU fusionado. La atención usa 16 cabezas de consulta y 4 de clave-valor (GQA, ratio 4:1) con embeddings posicionales rotatorios (RoPE). El vocabulario es un BPE propio de 100.352 tokens denominado `cl100k_maha`, y el entrenamiento se realizó en bfloat16 sobre 10.300 millones de tokens. La model card no detalla la composición del dataset ni si hubo fases de RLHF, DPO o ajuste instructivo; tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

El proyecto se presenta explícitamente como un trabajo "from scratch" con un informe técnico asociado que cubre el diseño, las ablaciones y el preentrenamiento. La familia incluye al menos tres variantes (v1, v2 y v3-web) entrenadas con el mismo presupuesto de tokens, lo que permite comparar el efecto de cambios en los datos o la configuración. La generación se realiza con el método `generate` del propio modelo, con parámetros de muestreo (temperatura, top-k, top-p, penalización por repetición) configurables en la llamada.

## Capacidades

- Generación de texto autoregresiva en inglés con un contexto máximo de 2048 tokens.
- Razonamiento de sentido común a escala pequeña: PIQA 64,3, HellaSwag 32,4, ARC-E 41,1, ARC-C 25,6, WinoGrande 51,7.
- Modelado de lenguaje medido en WikiText-2 con 1.000 bits por byte (BPB), el mejor de su familia.
- Finalización de texto y continuación de prompts con control de muestreo (temperatura, top-k, top-p, repetition penalty).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación y docencia sobre preentrenamiento: el modelo sirve como referencia reproducible para estudiar el efecto del número de tokens, la tokenización o la arquitectura en modelos de menos de 500M de parámetros, con un informe técnico que documenta las ablaciones.
- Generación de texto asistida en inglés: continuación de prompts, redacción de borradores y paráfrasis en aplicaciones donde el coste por inferencia debe ser mínimo y el contexto no supera 2048 tokens.
- Prototipado rápido en GPU de consumo: al ocupar menos de 1 GB en bfloat16, cabe en tarjetas como la RTX 4060 empleada por el autor y permite iterar en local sin infraestructura dedicada.
- Evaluación comparativa de modelos pequeños: su conjunto de benchmarks zero-shot (HellaSwag, PIQA, ARC, WinoGrande, LAMBADA, WikiText-2) permite usarlo como línea base en estudios de escalado a pequeña escala.
- Filtrado y clasificación ligera de texto en inglés: tareas de puntuación o generación de etiquetas breves donde el contexto corto y el vocabulario amplio (100.352 tokens) son suficientes.
- Base para ajuste fino experimental: al publicarse con licencia MIT y código de arquitectura y tokenizador incluidos en el repositorio, es adecuado como punto de partida para experimentos de fine-tuning supervisado en dominios concretos.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor, evaluados localmente en una RTX 4060 en bfloat16 con `lm-evaluation-harness` v0.4.13:

| Modelo | Parametros | Tokens | HellaSwag | PIQA | ARC-E | ARC-C | WinoG | Avg5 | LAMBADA | WT-2 BPB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| myT-LLM-390M-v1 | 392M | 10,3B | 32,4 | 63,5 | 41,2 | 25,9 | 53,6 | 43,3 | 30,5 | 1,076 |
| **myT-LLM-390M-v2** | 392M | 10,3B | 32,4 | 64,3 | 41,1 | 25,6 | 51,7 | 43,0 | 29,3 | 1,000 |
| myT-LLM-390M-v3-web | 392M | 10,3B | 29,3 | 63,7 | 38,4 | 22,1 | 50,9 | 40,9 | 28,9 | 1,034 |
| Cerebras-GPT-590M | 590M | 11,8B | 32,3 | 63,2 | 41,1 | 23,5 | 49,9 | 42,0 | 36,2 | 0,901 |
| GPT-2 | 124M | ~40GB | 31,2 | 62,2 | 39,9 | 22,5 | 52,0 | 41,6 | 30,7 | 0,980 |
| Pythia-410M (step5000) | 405M | 10,5B | 29,7 | 60,6 | 39,3 | 22,9 | 49,6 | 40,4 | 30,8 | 0,967 |
| Cerebras-GPT-256M | 256M | 5,1B | 28,6 | 61,5 | 37,5 | 21,8 | 50,7 | 40,0 | 29,2 | 0,973 |
| OPT-350M | 331M | 180B | 36,7 | 64,1 | 40,3 | 23,7 | 52,1 | 43,4 | 46,7 | 0,873 |

La v2 mejora a la v1 en PIQA (64,3 frente a 63,5), LAMBADA (29,3 frente a 30,5) y WikiText-2 BPB (1,000 frente a 1,076), a costa de una ligera caída en WinoGrande y ARC. Frente a OPT-350M, que fue entrenado con 180B de tokens, la Avg5 es prácticamente idéntica (43,0 frente a 43,4) pese a usar 17 veces menos datos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,8 GB para los pesos (392M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: el autor reporta evaluación en una RTX 4060; también son adecuadas RTX 3060, RTX 4090, A100 o H100, aunque en estas últimas el modelo está muy infrautilizado.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 4 GB de VRAM en bfloat16; en float32 el requisito ronda 1,6 GB para los pesos.
- Opciones de despliegue: la model card solo documenta inferencia con PyTorch nativo cargando `model.pt` y `model_config.pt` junto con los módulos `architecture.py` y `tokenizer.py` del repositorio. No se publican pesos en GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM o TGI no son compatibles sin conversión previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg5 | Licencia | Formato / disponibilidad |
|---|---:|---:|---:|---|---|
| myT-LLM-390M-v2 | 392M | 2048 | 43,0 | MIT | PyTorch (`model.pt`), HF |
| Pythia-410M | 405M | 2048 | 40,4 | Apache 2.0 | safetensors, HF |
| Cerebras-GPT-590M | 590M | 2048 | 42,0 | Apache 2.0 | safetensors, HF |
| OPT-350M | 331M | 2048 | 43,4 | OPT-175B License (no comercial) | safetensors, HF |

Frente a Pythia-410M, myT-LLM-390M-v2 obtiene una Avg5 superior (43,0 frente a 40,4) con menos parámetros y un presupuesto de tokens comparable (10,3B frente a 10,5B en el checkpoint step5000). Frente a Cerebras-GPT-590M, logra mejor media pese a tener un 34% menos de parámetros, aunque este último obtiene mejor BPB en WikiText-2 (0,901 frente a 1,000) y mejor LAMBADA (36,2 frente a 29,3). Frente a OPT-350M, la Avg5 es prácticamente idéntica, pero OPT fue entrenado con 180B de tokens y su licencia restringe el uso comercial, mientras que myT-LLM usa MIT.

## Limitaciones y advertencias

- Modelo de 392M de parámetros: la calidad de generación es propia de esa escala, con coherencia limitada en textos largos y propensión a derivas y repeticiones.
- Riesgo de alucinación alto en tareas factuales; no debe usarse como fuente de verdad sin verificación externa.
- Contexto máximo de 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés: no se documenta soporte de castellano ni de otros idiomas.
- No hay datos publicados sobre sesgos; al entrenarse sobre un corpus no detallado, cabe esperar sesgos presentes en los datos web.
- No se documenta ajuste instructivo ni de seguridad (RLHF, DPO); el modelo es una base preentrenada, no un asistente alineado.
- Los pesos solo se distribuyen en formato PyTorch (`model.pt`), lo que obliga a ejecutar código del repositorio y complica el despliegue en stacks estándar (vLLM, llama.cpp, Ollama).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la validación externa de los resultados es inexistente; los benchmarks son autoevaluados por el autor.
- La licencia MIT permite uso comercial, pero la ausencia de garantías y de evaluación de seguridad hace recomendable una validación propia antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-390M-v2
- Colección myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Sitio web del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Página del autor: https://mahanthyalla.in
