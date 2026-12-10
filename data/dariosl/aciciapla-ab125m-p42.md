# DarioSL/aciciapla-ab125m-p42

## Resumen

aciciapla-ab125m-p42 es un modelo de lenguaje de 135.285.504 parámetros desarrollado por DarioSL como parte de un experimento de investigación controlado (E-008) sobre tokenizadores. No es un asistente ni un modelo destinado a producción: es una de las ramas de un test A/B en el que varios modelos con arquitectura y receta de entrenamiento idénticas difieren únicamente en el tokenizador, de modo que las diferencias en bits por byte (BPB) puedan atribuirse a esa variable. El modelo se entrenó durante una única pasada sobre aproximadamente 4.000 millones de bytes de texto en polaco, inglés, código, trazas de agentes y matemáticas.

La arquitectura es un decoder estilo Llama escrito desde cero: RMSNorm, embeddings rotatorios, SwiGLU, embeddings de entrada y salida atados, sin sesgos y con atención multi-cabeza clásica (sin GQA). Cuenta con 12 capas, dimensión de modelo 768, 12 cabezas, dimensión de feed-forward 2048, contexto de 2048 tokens y un vocabulario de 65.536 entradas. Se publican dos semillas (seed 1 en la raíz del repositorio y seed 2 en el subdirectorio `seed2/`).

Su relevancia es metodológica más que práctica: sirve para estudiar cómo afecta el tokenizador al rendimiento por byte en un régimen de cómputo fijo y para reproducir el experimento completo, cuyos resultados crudos y manifiestos de corpus se publican en el repositorio de datasets `DarioSL/aciciapla-experiments`. El autor advierte explícitamente que no debe esperarse respuestas útiles: el modelo es pequeño, se entrenó brevemente, no recibió ajuste por instrucciones ni alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados, sin sesgos, MHA sin GQA) |
| Parametros totales | 135.285.504 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (el autor solo documenta carga en fp32; no se publican pesos GGUF ni cuantizados) |
| Idiomas soportados | Polaco (pl), ingles (en); el entrenamiento incluye tambien codigo, trazas de agentes y matematicas |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); checkpoint original `final.pt` en `original/` y `seed2/original/` |

## Arquitectura y entrenamiento

El modelo es un decoder transformer autoregresivo escrito desde cero en `original/model.py`. Usa RMSNorm con epsilon 1e-5, embeddings rotatorios con theta 10.000, MLP SwiGLU, atención multi-cabeza estándar (12 cabezas sobre d_model 768, sin grouped-query attention), sin términos de sesgo y con la matriz de embeddings compartida entre entrada y salida. La conversión a formato Hugging Face verificó que la convención de RoPE coincide con `rotate_half` (sin permutación de pesos q/k) y dividió las matrices fusionadas `qkv` y `gate_up` en las proyecciones correspondientes; la diferencia máxima absoluta de logits frente al checkpoint original en fp32 es de 2,1e-05 (seed 1) y 2,5e-05 (seed 2), con argmax idéntico en todas las posiciones.

El entrenamiento consistió en una sola época sobre 4.000.043.782 bytes de texto con la siguiente composición por bytes: polaco 35% (FineWeb-2 `pol_Latn` 65% y FinePDFs-edu `pol_Latn` 35%), inglés 28% (FineWeb-Edu), código 25% (The Stack smol-xl, 25 lenguajes tras filtro de licencia permisiva y longitud), trazas de agentes 7% (trayectorias de SWE-agent) y matemáticas 5% (FineMath 4+). Los documentos se deduplicaron por hash y se filtraron por longitud; el texto de evaluación (3 MB por dominio) procede de archivos distintos a los de entrenamiento. La receta usa AdamW (betas 0,9/0,95, weight decay 0,1 sin decaimiento en embeddings ni normas), LR pico 6e-4 con warmup lineal del 2% y decaimiento coseno hasta el 10% del pico, clipping de gradiente 1,0, 131.072 tokens por paso (64 secuencias de 2048), autocast bf16 en A100 y dos semillas. Cada ejecución completó 7.221 pasos y 946,5 millones de tokens, con 4,226 bytes por token sobre el texto de entrenamiento. El tokenizador es un BPE a nivel de byte con superwords (tokens multi-palabra dentro de una línea) y un vocabulario de 65.536 entradas; los documentos se empaquetan como `[BOS] + tokens`.

## Capacidades

- Generación de texto autoregresiva en polaco e inglés, condicionada por el tokenizador específico del experimento.
- Modelado de lenguaje sobre código fuente (25 lenguajes de programación presentes en el corpus).
- Modelado de trazas de agentes y de texto matemático, por su presencia en el corpus de entrenamiento.
- No dispone de ajuste por instrucciones: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso guiado ni modo de pensamiento.
- Sin capacidades de visión ni audio.
- Capacidad multilingüe limitada a los dos idiomas del corpus (pl, en) más el código.
- Tokenizador con superwords para comparación controlada de eficiencia por byte.

## Casos de uso

- Investigación sobre tokenizadores: el modelo sirve como una de las ramas de un A/B test controlado para atribuir diferencias de BPB al tokenizador, manteniendo arquitectura y receta idénticas entre brazos.
- Reproducción de experimentos de scaling en régimen pequeño: con 135M parámetros y 946,5M tokens por ejecución, es viable reentrenar o comparar semillas en hardware asequible.
- Estudio de eficiencia por byte en corpus multilingües: permite medir bytes por token (4,226 en este brazo) y su relación con la pérdida ponderada.
- Evaluación de conversión de checkpoints: el repositorio documenta y verifica numéricamente la conversión de un modelo escrito desde cero a `LlamaForCausalLM`, útil como referencia de interoperabilidad.
- Análisis de composición de corpus: al publicarse los manifiestos y especificaciones de datos, sirve para estudiar el efecto de mezclas con código, trazas de agentes y matemáticas en modelos pequeños.
- Pruebas de infraestructura de inferencia: al ser un `LlamaForCausalLM` estándar de 2,2 GB de repositorio, es adecuado para validar pipelines de carga, generación determinista y despliegue con transformers o text-generation-inference en entornos de prueba.
- Docencia y experimentación con tokenizadores byte-level BPE: el tokenizador exacto de entrenamiento se incluye con su sha256, lo que permite reproducir tokenizaciones de forma verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la pérdida ponderada en BPB sobre el texto de evaluación: 1,0496 para la semilla 1 y 1,0439 para la semilla 2, ambas tras 7.221 pasos y 946,5 millones de tokens por ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB para los pesos (135,3M parámetros × 4 bytes), más overhead de activaciones y contexto; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en bf16/fp16: aproximadamente 0,27 GB para los pesos, aunque el autor solo documenta carga en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en A100 con autocast bf16.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores, siempre que se respete el contexto máximo de 2048 tokens.
- Opciones de despliegue: transformers (ruta documentada y verificada), text-generation-inference (el modelo está etiquetado como `endpoints_compatible` y `text-generation-inference`), y carga del checkpoint original con solo `torch` mediante `original/model.py`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| aciciapla-ab125m-p42 | 135,3M | 2048 | MIT | Investigacion de tokenizadores, sin ajuste por instrucciones | Hugging Face (`DarioSL/aciciapla-ab125m-p42`) |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Modelo base y ajustado por instrucciones para uso general | Hugging Face (HuggingFaceTB) |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Modelo base e instructivo multilingüe | Hugging Face (Qwen) |

La comparación con SmolLM-135M y Qwen2.5-0.5B es aproximada en categoría (modelos pequeños), pero no en propósito: aciciapla-ab125m-p42 es una pieza de un experimento controlado, no un modelo de uso general. No se dispone de resultados de benchmarks comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente: no está ajustado por instrucciones ni alineado, por lo que las salidas pueden ser incorrectas, repetitivas u ofensivas.
- Riesgo elevado de alucinación y de texto incoherente por el tamaño reducido y el entrenamiento breve (una época, 946,5M tokens).
- Entrenamiento sin tuning de seguridad: no debe exponerse a usuarios finales ni en producción.
- Contexto limitado a 2048 tokens, insuficiente para muchas tareas de documento largo.
- Cobertura lingüística restringida a polaco e inglés; el rendimiento fuera de esos idiomas no está caracterizado.
- El tokenizador no añade BOS automáticamente: es necesario anteponer `bos_token_id` (65281) manualmente para replicar las condiciones de entrenamiento.
- El `eos_token_id` del config apunta a 65281 porque los documentos se separaban con `<|bos|>` en entrenamiento; el tokenizador mantiene `<|eot|>` (65280) como eos, lo que puede provocar confusión en pipelines de generación.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explícitamente el uso en producción por la calidad del modelo.
- No se redistribuye el corpus de entrenamiento; solo se describen los datos y se publican manifiestos y especificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSL/aciciapla-ab125m-p42
- Repositorio de código y write-up: https://github.com/DarioRSL/tokenizer-pl-en-4b
- Resultados crudos de experimentos (dataset): https://huggingface.co/datasets/DarioSL/aciciapla-experiments
