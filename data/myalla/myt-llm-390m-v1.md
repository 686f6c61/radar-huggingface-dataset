# myalla/myT-LLM-390M-v1

## Resumen

myT-LLM-390M-v1 es un modelo de lenguaje decoder-only de 392,2 millones de parámetros desarrollado desde cero por Mahanth Yalla (IISc Bengaluru) bajo el identificador myalla. Se trata de un modelo de escala pequeña entrenado con 10.300 millones de tokens y una ventana de contexto de 2048 tokens, orientado a generación de texto en inglés y a la investigación sobre entrenamiento de modelos fundacionales desde cero.

El modelo resuelve el problema de disponer de una línea base reproducible y de bajo coste computacional para estudiar arquitecturas, ablaciones y recetas de preentrenamiento. Su relevancia radica en que, con menos de la mitad de parámetros que Cerebras-GPT-590M, reporta una precisión media zero-shot superior en cinco tareas de razonamiento (43,3 frente a 42,0 de Avg5), lo que lo convierte en una referencia útil para comparar eficiencia de entrenamiento en el rango de 300-600M de parámetros.

La arquitectura emplea atención con GQA (16 cabezas de consulta y 4 de clave-valor) más RoPE, FFN con SwiGLU fusionado y un vocabulario BPE propio de 100.352 tokens (`cl100k_maha`). Se distribuye bajo licencia MIT y en formato PyTorch (`model.pt`), con código de arquitectura y tokenizador incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA + RoPE, FFN SwiGLU fusionado) |
| Parametros totales | 392,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF oficial) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, bfloat16) y `model_config.pt`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con dimensión oculta de 1024 y dimensión FFN de 3072. La atención usa 16 cabezas de consulta y 4 de clave-valor (GQA), con codificación posicional rotatoria (RoPE). El vocabulario es de 100.352 tokens mediante un tokenizador BPE propio denominado `cl100k_maha`. Los pesos se publican en bfloat16 y el repositorio ocupa 0,8 GB.

El preentrenamiento se realizó sobre 10.300 millones de tokens, según la model card. No se detalla en la información proporcionada la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado posterior, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card hace referencia a un informe técnico en PDF y a un repositorio de GitHub donde presumiblemente se documentan las ablaciones, pero su contenido no está incluido en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación por muestreo (temperatura, top-k, top-p y penalización por repetición configurables).
- Razonamiento zero-shot básico evaluado en HellaSwag, PIQA, ARC-Easy, ARC-Challenge y Winogrande.
- Modelado de lenguaje y predicción del siguiente token, con métrica de perplejidad/bits-per-byte (WT-2 BPB) reportada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en recetas de preentrenamiento: sirve como línea base reproducible para estudiar el efecto de la composición del dataset, la tokenización o el número de tokens en modelos de ~400M de parámetros, dado que el autor publica ablaciones y comparativas con Cerebras-GPT y Pythia.
- Experimentación académica con recursos limitados: al caber en una única GPU de consumo (RTX 4060 en bf16, según la evaluación del autor), permite ejecutar ciclos completos de evaluación con `lm-evaluation-harness` en hardware asequible.
- Generación de texto corto y completado de prompts: el quickstart del repositorio demuestra la generación de continuaciones de hasta 80 tokens, adecuada para tareas de autocompletado en inglés.
- Evaluación comparativa de modelos pequeños: útil para contrastar arquitecturas (GQA frente a MHA, SwiGLU frente a GELU) en el rango de 100-600M de parámetros con métricas estandarizadas.
- Prototipado de pipelines de inferencia en PyTorch: al incluir `architecture.py` y `tokenizer.py` en el repositorio, facilita la integración en código propio sin dependencias de frameworks de serving.
- Docencia y formación: modelo de tamaño manejable para explicar el funcionamiento interno de un transformer decoder-only, la tokenización BPE y la evaluación zero-shot en un curso de IA.

## Benchmarks y rendimiento

Resultados zero-shot evaluados localmente en una RTX 4060 en bf16 con `lm-evaluation-harness` v0.4.13, según la model card:

| Modelo | Parametros | Tokens | HellaSwag | PIQA | ARC-E | ARC-C | WinoG | Avg5 | LAMBADA | WT-2 BPB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| myT-LLM-390M-v1 | 392M | 10,3B | 32,4 | 63,5 | 41,2 | 25,9 | 53,6 | 43,3 | 30,5 | 1,076 |
| myT-LLM-390M-v2 | 392M | 10,3B | 32,4 | 64,3 | 41,1 | 25,6 | 51,7 | 43,0 | 29,3 | 1,000 |
| myT-LLM-390M-v3-web | 392M | 10,3B | 29,3 | 63,7 | 38,4 | 22,1 | 50,9 | 40,9 | 28,9 | 1,034 |
| Cerebras-GPT-590M | 590M | 11,8B | 32,3 | 63,2 | 41,1 | 23,5 | 49,9 | 42,0 | 36,2 | 0,901 |
| GPT-2 | 124M | ~40GB | 31,2 | 62,2 | 39,9 | 22,5 | 52,0 | 41,6 | 30,7 | 0,980 |
| Pythia-410M (step5000) | 405M | 10,5B | 29,7 | 60,6 | 39,3 | 22,9 | 49,6 | 40,4 | 30,8 | 0,967 |
| Cerebras-GPT-256M | 256M | 5,1B | 28,6 | 61,5 | 37,5 | 21,8 | 50,7 | 40,0 | 29,2 | 0,973 |
| OPT-350M | 331M | 180B | 36,7 | 64,1 | 40,3 | 23,7 | 52,1 | 43,4 | 46,7 | 0,873 |

El modelo reporta una media Avg5 de 43,3, superior a Cerebras-GPT-590M (42,0) y a Pythia-410M (40,4), aunque ligeramente por debajo de OPT-350M (43,4). En LAMBADA y WT-2 BPB queda por detrás de Cerebras-GPT-590M y OPT-350M.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 392,2M de parámetros ocupan aproximadamente 0,8 GB de pesos; con caché KV y activaciones, el consumo se mantiene por debajo de 2 GB para contextos de 2048 tokens.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; el autor evalúa en una RTX 4060. Para entrenamiento o evaluación a mayor escala, A100 o H100 aportan margen, aunque el modelo es pequeño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al publicarse solo en PyTorch (`model.pt`), requiere cargar la arquitectura y el tokenizador incluidos en el repositorio; no hay pesos GGUF oficiales para llama.cpp u Ollama, ni integración documentada con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg5 (zero-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| myT-LLM-390M-v1 | 392M | 2048 | 43,3 | MIT | Hugging Face (PyTorch) |
| Cerebras-GPT-590M | 590M | 2048 | 42,0 | Apache 2.0 | Hugging Face |
| Pythia-410M | 405M | 2048 | 40,4 | Apache 2.0 | Hugging Face |
| OPT-350M | 331M | 2048 | 43,4 | MIT | Hugging Face |

myT-LLM-390M-v1 compite directamente con Cerebras-GPT-590M y Pythia-410M en el rango de 300-600M de parámetros, con ventaja en Avg5 frente a ambos y desventaja en LAMBADA y perplejidad. Frente a OPT-350M, que se entrenó con 180B de tokens, el modelo de myalla queda ligeramente por debajo en Avg5 pese a usar 17 veces menos tokens, lo que sugiere una receta de entrenamiento eficiente pero con margen de mejora en modelado de lenguaje puro.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus no especificado en la información disponible, no se puede descartar sesgo de género, raza o dominio.
- Riesgo de alucinación: alto en un modelo de 392M de parámetros y 10,3B de tokens; no debe usarse en producción para tareas que requieran veracidad factual sin verificación externa.
- Limitaciones de contexto: ventana de 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: solo inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no obstante, la licencia no cubre posibles reclamaciones sobre los datos de entrenamiento, cuya composición no se detalla.
- Caveats para producción: no hay pesos en safetensors ni GGUF, ni integración con frameworks de serving estándar; la carga requiere código propio del repositorio y `torch.load`, lo que implica riesgos de seguridad si no se audita el checkpoint.
- Métricas limitadas: solo se reportan benchmarks zero-shot de razonamiento; no hay datos de HumanEval, GSM8K, MMLU ni evaluaciones de sesgo o toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-390M-v1
- Colección myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Sitio web del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Página del autor: https://mahanthyalla.in
