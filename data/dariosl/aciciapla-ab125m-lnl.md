# DarioSL/aciciapla-ab125m-lnl

## Resumen

aciciapla-ab125m-lnl es un modelo de lenguaje de tipo decoder-only, con arquitectura estilo Llama escrita desde cero, desarrollado por DarioSL como parte de un experimento de investigación controlado (E-008b) sobre tokenizadores. Con 135.285.504 parámetros totales y una ventana de contexto de 2.048 tokens, el modelo no está pensado como asistente ni para uso en producción, sino como una de las ramas de un test A/B en el que dos modelos con arquitectura y receta de entrenamiento idénticas difieren únicamente en el tokenizador empleado, de modo que las diferencias en bits per byte (BPB) puedan atribuirse de forma limpia al tokenizador.

El modelo fue entrenado durante una única pasada sobre aproximadamente 4.000.043.782 bytes de texto en polaco (35%), inglés (28%), código (25%), trazas de agentes (7%) y matemáticas (5%), con dos semillas reproducibles (seed 1 y seed 2). La relevancia actual es metodológica: ofrece un banco de pruebas reproducible para estudiar cómo afecta el diseño del tokenizador al rendimiento por byte en modelos pequeños, con checkpoints, manifiestos de corpus y resultados crudos publicados.

No debe esperarse un comportamiento conversacional útil: el modelo es pequeño, se entrenó brevemente, nunca pasó por instruction tuning ni por ajuste de seguridad, y sus salidas pueden ser erróneas, repetitivas u ofensivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos, MHA sin GQA) |
| Parametros totales | 135.285.504 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta carga en fp32 y entrenamiento en bf16) |
| Idiomas soportados | pl, en |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); checkpoint original en `final.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un decoder-only estilo Llama implementado desde cero en `original/model.py`: RMSNorm con eps 1e-5, rotary embeddings con theta 10.000, MLP SwiGLU, embeddings de entrada y salida atados, sin términos de sesgo y atención multi-cabeza sin GQA. La configuración es d_model 768, 12 capas, 12 cabezas, d_ff 2048, contexto 2.048 y vocabulario de 65.536 tokens. Del total de 135.285.504 parámetros, 84.953.856 quedan fuera de la matriz de embeddings y 50.331.648 corresponden a embeddings compartidos con la capa de salida.

El entrenamiento consistió en una sola época sobre 4.000.043.782 bytes de texto: polaco 35% (FineWeb-2 `pol_Latn` 65% y FinePDFs-edu `pol_Latn` 35%), inglés 28% (FineWeb-Edu), código 25% (The Stack smol-xl, 25 lenguajes tras filtros de licencia permisiva y longitud), trazas de agentes 7% (trayectorias de SWE-agent) y matemáticas 5% (FineMath 4+). Se usó AdamW (betas 0.9/0.95, weight decay 0.1, sin decay en embeddings ni normas), LR pico 6e-4 con warmup lineal del 2% y decaimiento coseno hasta el 10% del pico, clipping de gradiente 1.0, 131.072 tokens por paso (64 secuencias de 2.048), autocast bf16 en A100 y dos semillas. Resultado: BPB ponderado de 1,0513 (seed 1) y 1,0498 (seed 2), con 7.252 pasos y 950,5M tokens por ejecución, lo que equivale a 4,208 bytes por token sobre el texto de entrenamiento. El tokenizador es un BPE a nivel de byte con superwords (16.128 tokens multi-palabra dentro de uno); los documentos se empaquetan como `[BOS] + tokens` sin padding.

## Capacidades

- Generación de texto autoregresiva en polaco e inglés, con soporte parcial de código y matemáticas por la composición del corpus.
- Modelado de lenguaje base: la utilidad principal es medir BPB y comparar tokenizadores, no resolver tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (solo aparece texto de trazas de agentes en el corpus de entrenamiento).
- Capacidades multilingües: limitadas a polaco e inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Compatible con `text-generation-inference` y `endpoints_compatible` según los tags del repo.

## Casos de uso

- Investigación sobre tokenizadores: usar el modelo como rama de un test A/B controlado para atribuir diferencias de BPB al diseño del tokenizador, comparando con la otra rama de arquitectura y receta idénticas.
- Reproducción de experimentos: cargar los checkpoints de seed 1 y seed 2 y verificar los resultados publicados (BPB 1,0513 y 1,0498) con los manifiestos de corpus del dataset `DarioSL/aciciapla-experiments`.
- Validación de conversiones de checkpoints: el autor verifica la conversión a `LlamaForCausalLM` en fp32 contra el `LM` original con una diferencia máxima de logits de 2,3e-05 (seed 1) y 2,4e-05 (seed 2); sirve como caso de prueba para pipelines de conversión.
- Estudio de curriculum y mezcla de datos: la proporción documentada (polaco, inglés, código, trazas de agentes, matemáticas) permite analizar el efecto de la mezcla en un modelo pequeño con presupuesto de bytes fijo.
- Docencia y experimentación con arquitecturas Llama: el código `model.py` autocontenido (solo requiere `torch`) facilita estudiar RMSNorm, RoPE y SwiGLU en un modelo de 135M parámetros.
- Pruebas de infraestructura de inferencia: al ser compatible con transformers y TGI, puede usarse como modelo de humo para validar despliegues antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la métrica de entrenamiento BPB ponderado:

| Metrica | Seed 1 | Seed 2 |
|---|---|---|
| BPB ponderado | 1,0513 | 1,0498 |
| Pasos | 7.252 | 7.252 |
| Tokens entrenados | 950,5M | 950,5M |
| Bytes por token (texto de entrenamiento) | 4,208 | 4,208 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 135,3M de parámetros ocupan aproximadamente 0,54 GB; con overhead de activaciones y contexto de 2.048 tokens, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el entrenamiento se realizó en A100 con autocast bf16.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090).
- Opciones de despliegue: transformers (carga documentada con `AutoModelForCausalLM`), text-generation-inference y endpoints compatibles según los tags; no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. Cualitativamente, los modelos de tamaño comparable (por ejemplo, familias de 100-150M parámetros con licencia permisiva) suelen estar orientados a uso general, mientras que este modelo es exclusivamente de investigación. No disponible para parámetros, contexto y rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente: no ha recibido instruction tuning ni ajuste de seguridad; las salidas pueden ser erróneas, repetitivas u ofensivas.
- Riesgo alto de alucinación y baja calidad de generación por el tamaño reducido y el entrenamiento breve (una época, 950,5M tokens).
- Contexto limitado a 2.048 tokens.
- Cobertura lingüística restringida a polaco e inglés; no se garantiza calidad en otros idiomas.
- El tokenizador no añade BOS automáticamente: es necesario prefijar `bos_token_id` (65281) manualmente, como se indica en la model card.
- `eos_token_id` en la configuración del modelo es 65281 (BOS), porque los documentos se separaron con BOS en entrenamiento y `<|eot|>` nunca se usó; el tokenizador conserva `<|eot|>` como eos. Esta discrepancia debe tenerse en cuenta al integrar el modelo.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explícitamente el uso en producción.
- El corpus de entrenamiento no se redistribuye; solo se publican manifiestos y especificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSL/aciciapla-ab125m-lnl
- Código y write-up del experimento: https://github.com/DarioRSL/tokenizer-pl-en-4b
- Resultados crudos de todos los experimentos (dataset): https://huggingface.co/datasets/DarioSL/aciciapla-experiments
