# myalla/myT-LLM-162M-Books

## Resumen

myT-LLM-162M-Books es un checkpoint de 162 millones de parámetros perteneciente a la familia myT-LLM-small, desarrollada por Mahanth Yalla (M.Tech en IA, IISc Bengaluru). Se trata de un transformer decoder-only entrenado desde cero sobre un corpus de libros en inglés, con 3.500 millones de tokens de entrenamiento y una ventana de contexto de 1024 tokens. El modelo emplea Grouped Query Attention (12 cabezas de consulta, 6 de clave-valor) con RoPE y una FFN SwiGLU fusionada de dimensión 2304.

El modelo resuelve el caso de uso de generación de texto autoregresiva en inglés con un presupuesto de cómputo muy reducido: cabe en cualquier GPU consumer y su licencia MIT permite uso comercial sin restricciones. Es relevante para investigadores que quieran reproducir o hacer ablaciones sobre arquitecturas decoder-only pequeñas, así como para desarrolladores que necesiten un modelo de generación de texto ligero, desplegable en local y sin dependencias de API externas.

La familia incluye también variantes de 390M (v1, v2 y v3-web), cuyos benchmarks zero-shot se publican en la model card y sirven como referencia comparativa del ecosistema de modelos pequeños. El checkpoint de 162M aquí descrito no incluye resultados de benchmarks propios en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA + RoPE y FFN SwiGLU fusionada |
| Parámetros totales | 162,0 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible en la model card (pesos en bfloat16; repo de 0,3 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch state dict) + `model_config.pt`; no se distribuye en safetensors ni GGUF |
| Capas | 12 |
| Dimensión oculta | 768 |
| Dimensión FFN | 2304 |
| Cabezas de atención (Q / KV) | 12 / 6 (GQA) |
| Vocabulario | 100.352 tokens (BPE `cl100k_maha`) |
| Precisión de entrenamiento | bfloat16 |
| Tokens de entrenamiento | 3.500 millones |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimensión oculta 768 y FFN SwiGLU fusionada de dimensión 2304. La atención usa Grouped Query Attention con 12 cabezas de consulta y 6 de clave-valor, combinada con codificación posicional rotatoria (RoPE). El vocabulario de 100.352 tokens emplea un tokenizador BPE propio denominado `cl100k_maha`. El entrenamiento se realizó desde cero (`from-scratch`) en bfloat16 sobre 3.500 millones de tokens de un corpus de libros en inglés.

La model card no detalla la composición exacta del dataset más allá de indicar que es un corpus de libros, ni especifica si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El proyecto se enmarca en un informe técnico más amplio sobre diseño, ablaciones y preentrenamiento de modelos decoder-only desde cero.

## Capacidades

- Generación de texto autoregresiva en inglés (continuación de prompts, redacción libre).
- Razonamiento básico de secuencias cortas, limitado por el tamaño del modelo y el contexto de 1024 tokens.
- Generación de código y matemáticas: no documentada de forma específica; el corpus de entrenamiento son libros, por lo que la exposición a código es presumiblemente baja.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no soportado de forma fiable a este tamaño.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.
- Muestreo configurable con temperatura, top-k, top-p y penalización por repetición.

## Casos de uso

- Experimentación académica y ablaciones de arquitectura: el modelo se carga en PyTorch con un `state_dict` y una configuración explícita, lo que permite modificar capas, cabezas o dimensiones y reentrenar desde cero con un presupuesto reducido.
- Generación de texto creativo en local: continuación de relatos o párrafos en inglés sobre una GPU consumer, útil en entornos sin conectividad o con requisitos de privacidad.
- Prototipado rápido de pipelines de generación: sirve como modelo de referencia para validar tokenizadores, bucles de decodificación y harness de evaluación antes de escalar a modelos mayores de la misma familia.
- Enseñanza de fundamentos de LLM: al ser entrenado desde cero y con código de carga explícito, es adecuado para cursos y talleres sobre transformers decoder-only.
- Generación de datos sintéticos a pequeña escala: producción de texto de relleno o ejemplos para pruebas de sistemas downstream donde no se requiere alta calidad.
- Baseline en investigación de eficiencia: comparación de técnicas de cuantización, atención o tokenización sobre un modelo de 162M con contexto corto y licencia permisiva.
- Fine-tuning ligero sobre dominio específico: al caber en una sola GPU, permite ajuste supervisado sobre corpus pequeños de libros o documentación en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del checkpoint de 162M en la información disponible. La model card incluye una tabla comparativa de la familia de 390M, que se reproduce a continuación como referencia del ecosistema, no del modelo de 162M:

| Modelo | Params | Tokens | HellaSwag | PIQA | ARC-E | ARC-C | WinoG | Avg5 | LAMBADA | WT-2 BPB ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| myT-LLM-390M-v1 | 392M | 10,3B | 32,4 | 63,5 | 41,2 | 25,9 | 53,6 | 43,3 | 30,5 | 1,076 |
| myT-LLM-390M-v2 | 392M | 10,3B | 32,4 | 64,3 | 41,1 | 25,6 | 51,7 | 43,0 | 29,3 | 1,000 |
| myT-LLM-390M-v3-web | 392M | 10,3B | 29,3 | 63,7 | 38,4 | 22,1 | 50,9 | 40,9 | 28,9 | 1,034 |
| Cerebras-GPT-590M | 590M | 11,8B | 32,3 | 63,2 | 41,1 | 23,5 | 49,9 | 42,0 | 36,2 | 0,901 |
| GPT-2 | 124M | ~40GB | 31,2 | 62,2 | 39,9 | 22,5 | 52,0 | 41,6 | 30,7 | 0,980 |
| Pythia-410M | 405M | 10,5B | 29,7 | 60,6 | 39,3 | 22,9 | 49,6 | 40,4 | 30,8 | 0,967 |
| Cerebras-GPT-256M | 256M | 5,1B | 28,6 | 61,5 | 37,5 | 21,8 | 50,7 | 40,0 | 29,2 | 0,973 |
| OPT-350M | 331M | 180B | 36,7 | 64,1 | 40,3 | 23,7 | 52,1 | 43,4 | 46,7 | 0,873 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en bfloat16 (162M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB para contexto de 1024 tokens.
- GPU recomendadas: cualquier GPU con soporte bfloat16 o float16; el autor reporta evaluación en una RTX 4060. También funciona en CPU para pruebas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: el modelo se distribuye como `model.pt` en PyTorch con código propio (`architecture.py`, `tokenizer.py`), por lo que el despliegue estándar es vía PyTorch. No se proporcionan pesos en GGUF ni safetensors, por lo que llama.cpp, Ollama o vLLM no son utilizables directamente sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; a este tamaño se espera decodificación en el orden de cientos a miles de tokens por segundo en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad | Notas |
|---|---:|---:|---:|---|---|---|
| myT-LLM-162M-Books | 162M | 1024 | 3,5B | MIT | Hugging Face (PyTorch) | Corpus de libros en inglés; sin benchmarks publicados |
| GPT-2 | 124M | 1024 | ~40 GB de texto | MIT | Hugging Face, múltiples formatos | Referencia histórica; benchmarks públicos |
| Cerebras-GPT-256M | 256M | 2048 | 5,1B | Apache 2.0 | Hugging Face | Benchmarks públicos en la tabla de la model card |
| Pythia-410M | 405M | 2048 | 10,5B | Apache 2.0 | Hugging Face | Suite de ablaciones reproducibles |

## Limitaciones y advertencias

- Tamaño muy reducido (162M): la calidad de generación y el razonamiento son limitados; no es adecuado para tareas que requieran conocimiento factual fiable.
- Riesgo elevado de alucinación: al entrenarse sobre un corpus de libros sin fases documentadas de alineación, puede generar afirmaciones plausibles pero falsas.
- Contexto corto (1024 tokens): insuficiente para documentos largos, conversaciones multi-turno extensas o recuperación aumentada con muchos pasajes.
- Solo inglés: no se declara soporte de otros idiomas; el rendimiento en castellano será previsiblemente pobre.
- Formato de pesos no estándar: `model.pt` requiere cargar código propio del repositorio, lo que implica revisar `architecture.py` y `tokenizer.py` antes de usarlo en producción.
- Sin benchmarks publicados del checkpoint de 162M: no es posible comparar su calidad de forma objetiva con alternativas.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene auditar el código de carga y el tokenizador.
- Sin soporte documentado de tool calling, agentes ni instrucciones: no debe emplearse como asistente conversacional sin fine-tuning adicional.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-162M-Books
- Colección myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Sitio web del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Autor: https://mahanthyalla.in
