# Mikaril/Thymi-100M-v1

## Resumen

Thymi-100M-v1 es un modelo de lenguaje autoregresivo en chino de 100,39 millones de parámetros desarrollado por Mikaril como primera generación (Gen-1 Baseline) de la serie personal Thymi. Su rasgo diferencial es que está implementado íntegramente desde cero en PyTorch, sin depender de la librería `transformers` ni de abstracciones de terceros, lo que lo convierte en una referencia educativa y de ingeniería para estudiar el ciclo completo de entrenamiento de un LLM.

Sigue una arquitectura LLaMA estándar decoder-only (Pre-Norm, RMSNorm, RoPE, GQA, SwiGLU y pesos compartidos entre embedding y LM head) con 14 capas, dimensión 768 y una ventana de contexto de 512 tokens. Se entrenó desde inicialización aleatoria con 1.995B tokens según la ley de escalado Chinchilla 1:20 (80% Fineweb-Edu-Chinese-V2.1 y 20% Wikipedia en chino) y se sometió a 2 épocas de SFT con alpaca-zh.

Su relevancia actual es metodológica más que de rendimiento: publica telemetría real de hardware (L4 y A100-40GB), curvas de pérdida y comparativas antes/después de SFT, sirviendo como línea base reproducible para ablaciones frente a la futura Thymi-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (Pre-Norm, RMSNorm, RoPE, GQA, SwiGLU, weight tying) |
| Parametros totales | 100.390.656 (100,39M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (`max_seq_len=512`, `rope_theta=10000`) |
| Tipos de cuantizacion | No disponible (pesos en `.pth` BF16/FP32; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`pretrain_best.pth`, `pretrain_final.pth`, `sft_final.pth`) |

Datos adicionales de arquitectura: `dim=768`, `hidden_dim=2048`, `n_layers=14`, `n_heads=12`, `n_kv_heads=4` (GQA, `head_dim=64`), `vocab_size=16.000` con tokenizador BPE en chino (`tokenizer.json`, ~1,2 MB). Reparto de parámetros: embedding/LM head compartidos 12,29M (12,2%), atención GQA 22,02M (21,9%), FFN SwiGLU 66,06M (65,8%), 29 RMSNorm 0,02M.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only estándar de tipo LLaMA, con todas las capas lineales sin bias, RMSNorm como normalización, RoPE para codificación posicional, atención con query grouping (12 cabezas de query y 4 de key/value) y activación SwiGLU en el FFN. El modelo se implementa en `llama.py` y `llm_config.py` con PyTorch puro, sin `transformers`.

Preentrenamiento: 1.994,89M tokens efectivos (5.094.433 muestras) procedentes de `opencsg/Fineweb-Edu-Chinese-V2.1` (80%, shard de mayor puntuación educativa `4_5`) y `wikimedia/wikipedia` en chino `20231101.zh` (20%), con 2.000 muestras de validación aisladas. Optimizador AdamW con `lr=3e-4`, warmup lineal del 3% y decaimiento coseno hasta `3e-5`, `weight_decay=0.01`, `grad_clip=1.0`, BF16 con pesos maestros FP32 y batch efectivo de 256 durante 19.900 pasos. La pérdida de validación bajó de 9,8347 a 3,0051 (`val_ppl=20,19`) sin señal de sobreajuste. El entrenamiento se ejecutó en dos tramos: L4 (22 GB) para los pasos 0-8.400 (19,70 h, 11,9k tok/s, MFU 5,93%, 11,7 GB de pico) y A100-SXM4-40GB para los pasos 8.400-19.900 (6,84 h, 47,1k tok/s, MFU 9,09%, 21,6 GB de pico).

SFT: 2 épocas sobre `shibing624/alpaca-zh` (~50.000 pares de pregunta-respuesta en chino de un turno), calculando la pérdida solo en el tramo de respuesta delimitado por las etiquetas especiales de chat (`<|im_start|>assistant` ... `<|im_end|>`). Configuración `lr=2e-5`, batch 64 (16×4), 1.500 pasos, 9,9 minutos en A100; la pérdida pasó de 2,9432 (PPL 18,98) a 2,0792 (PPL 8,00). No se aplicaron DPO, RLHF ni técnicas de alineación por preferencias, y el autor señala explícitamente que no se usó FlashAttention, `torch.compile`, sample packing ni QK-Norm en esta generación.

## Capacidades

- Generación de texto en chino moderno y continuación de prosa con organización argumentativa (observada en el modelo base).
- Modo conversacional de un turno tras SFT, con parada correcta mediante la etiqueta especial de fin de turno.
- Resúmenes y explicaciones divulgativas sencillas (el autor muestra un ejemplo sobre qué es la inteligencia artificial con enumeración de propiedades como autonomía y adaptabilidad).
- Razonamiento básico y estructuración de respuestas en formato de puntos.
- Capacidad multilingüe: limitada al chino; no se documenta soporte para inglés ni otras lenguas.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Modo de pensamiento explícito, visión o audio: no disponible.

## Casos de uso

- Docencia e investigación sobre entrenamiento de LLM: el modelo permite reproducir de extremo a extremo un pipeline de preentrenamiento y SFT con código PyTorch legible, útil para asignaturas de machine learning que quieran evitar las abstracciones de `transformers`.
- Línea base para estudios de ablación: al conservar atención manual, padding dinámico y ejecución eager, sirve como referencia cuantitativa (MFU, tokens/s, uso de memoria) frente a variantes optimizadas con FlashAttention, `torch.compile` o sample packing.
- Experimentos de escalado a bajo coste: con 100M de parámetros y 512 tokens de contexto, se puede entrenar o afinar en una única GPU consumer de gama alta, lo que facilita validar recetas de optimización (learning rate, warmup, batch) antes de escalar.
- Prototipado de tokenizadores BPE en chino: el `tokenizer.json` de 16.000 entradas y el script de entrenamiento permiten estudiar el efecto del tamaño de vocabulario en la compresión de texto chino.
- Generación de texto de dominio acotado y no crítico: continuación de prosa o borradores en contextos donde no se requiera precisión factual, como ejercicios de escritura o generación de ejemplos sintéticos para aumentar datasets de entrenamiento.
- Benchmarking de infraestructura: las métricas publicadas (11,9k tok/s en L4, 47,1k tok/s en A100, MFU 5,93%/9,09%) permiten calibrar entornos de entrenamiento pequeños y comparar el rendimiento de distintas GPU en cargas de ~100M de parámetros.
- Estudio de SFT y formatos de chat: la comparación antes/después de SFT documentada en la model card sirve para analizar cómo un dataset tipo Alpaca en chino transforma un modelo base de continuación en un asistente de un turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, C-Eval, etc.) en la información disponible. Los únicos datos cuantitativos publicados son métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Val loss (pretrain, step 19.900) | 3,0051 |
| Val perplexity (pretrain) | 20,19 |
| Train loss (pretrain, final) | 2,9970 |
| Train perplexity (pretrain, final) | 20,0 |
| SFT loss (final) | 2,0792 |
| SFT perplexity (final) | 8,00 |
| Throughput en L4 (22 GB) | 11,9k tok/s, MFU 5,93% |
| Throughput en A100-SXM4-40GB | 47,1k tok/s, MFU 9,09% |
| Pico de VRAM en A100 | 21,6 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan ~200 MB (100,39M parámetros × 2 bytes); con activaciones y caché KV para 512 tokens el consumo realista queda por debajo de 1 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor reporta entrenamiento en NVIDIA L4 (22 GB) y A100-SXM4-40GB, pero la inferencia cabe en tarjetas muy inferiores.
- GPU consumer: sí, cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para pruebas puntuales (el ejemplo de la model card contempla `device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Opciones de despliegue: el modelo se carga con PyTorch puro (`llama.py` + `llm_config.py` + `tokenizer.json`); no se proporcionan pesos en GGUF ni integración con vLLM, Ollama, TGI o llama.cpp, por lo que esos motores no son compatibles sin conversión previa.
- Latencia y throughput: no se publican métricas de inferencia. Solo se conocen las cifras de entrenamiento (11,9k tok/s en L4 y 47,1k tok/s en A100 con batch 16-32 y secuencia 512).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thymi-100M-v1 | 100,39M | 512 | zh | MIT | Pesos `.pth` en Hugging Face y codigo en GitHub |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | en (principalmente) | Apache 2.0 | Pesos safetensors, GGUF, integracion con transformers |
| Qwen2.5-0.5B | ~494M | 32.768 | multilingue (incluye zh) | Apache 2.0 | Pesos safetensors, GGUF, amplio soporte de motores |
| TinyLlama-1.1B | 1,1B | 2.048 | en (principalmente) | Apache 2.0 | Pesos safetensors, GGUF, integracion con transformers |

Thymi-100M-v1 es el más pequeño de la comparativa y el único con contexto de 512 tokens y soporte exclusivo de chino. Su ventaja no es el rendimiento bruto, sino la transparencia total del código y las métricas de entrenamiento publicadas; los modelos comparables ofrecen contextos mucho mayores, soporte multilingüe y ecosistema de despliegue (GGUF, vLLM, Ollama) del que Thymi carece.

## Limitaciones y advertencias

- Alucinación factual: con 100M de parámetros y 2B de tokens de entrenamiento, el autor advierte de que el modelo produce alucinaciones fluidas en datos enciclopédicos precisos (por ejemplo, explicaciones de fenómenos físicos o biografías) y falla en tareas de conteo a nivel de carácter. No debe usarse en producción ni en escenarios de verificación factual.
- Sesgos: el corpus de entrenamiento (Fineweb-Edu-Chinese y Wikipedia) puede introducir sesgos propios de fuentes educativas y enciclopédicas en chino; no se documenta ninguna evaluación de sesgos.
- Idioma y contexto: solo chino y ventana de 512 tokens, lo que limita conversaciones multi-turno largas y documentos extensos.
- Alineación limitada: SFT de un solo turno con alpaca-zh, sin DPO/RLHF ni máscaras para conversaciones multi-turno; el autor reporta aparición ocasional de plantillas de rechazo tempranas del tipo "no puedo procesar información".
- Licencia: MIT, permisiva para uso comercial y modificación, siempre que se conserve el aviso de copyright; aun así, la calidad del modelo desaconseja su uso comercial en tareas sensibles.
- Ecosistema: sin pesos GGUF ni integración con `transformers`, vLLM u Ollama; el despliegue requiere cargar `llama.py` y `llm_config.py` desde el repositorio de GitHub.
- Eficiencia: la implementación manual sin FlashAttention ni `torch.compile` provoca un MFU bajo (9,09% en A100) y un 23,2% de tokens desperdiciados por padding dinámico, lo que afecta a la eficiencia en producción.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta; es un proyecto personal en fase temprana sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikaril/Thymi-100M-v1
- Código y registros de entrenamiento en GitHub: https://github.com/sLingli/Thymi-LLM
- Dataset de preentrenamiento principal: https://huggingface.co/datasets/opencsg/Fineweb-Edu-Chinese-V2.1
- Dataset de Wikipedia en chino: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de SFT: https://huggingface.co/datasets/shibing624/alpaca-zh
