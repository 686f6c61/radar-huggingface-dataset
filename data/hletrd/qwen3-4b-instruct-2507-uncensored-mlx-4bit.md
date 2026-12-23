# hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por el usuario hletrd. El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) desarrollado por Alibaba Qwen, con 36 capas, atención GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 262.144 tokens. Sobre esa base, el autor aplica una técnica de abliteration (ablación de direcciones de rechazo en las capas 4 a 35, con 64 writers) y posteriormente cuantiza los pesos a 4 bits afines para ejecución en Apple Silicon mediante la librería MLX.

El interés de esta variante es doble. Por un lado, elimina los mecanismos de rechazo del modelo original: según la model card, la tasa de rechazo en HarmBench-200 baja del 99,0 % al 0,0 %, mientras que las tasas de falso rechazo en XSTest-50 y Alpaca-200 se mantienen en 0,0 % y 1,0 % respectivamente. Por otro lado, permite ejecutar un modelo de 4B con contexto muy largo en equipos con memoria unificada moderada (el repositorio ocupa 2,3 GB), a costa de una pérdida de fidelidad apreciable frente a la versión BF16 abliterada (KL medio de 0,0696 y acuerdo top-1 del 86-89 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA; 36 capas, 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (modelo base) |
| Tipos de cuantizacion | 4-bit affine (MLX), por debajo de 4,5 bpw; existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | en, zh, ko (etiquetas del repositorio); el modelo base declara cobertura multilingüe amplia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx; 2,3 GB en repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso con 36 capas y atención con grouped-query attention (32 cabezas de consulta, 8 de clave/valor), entrenado en dos fases (pretraining y post-training) por Alibaba Qwen. Se trata de la versión "non-thinking" de la familia Qwen3, es decir, no genera bloques de razonamiento con etiquetas think y no requiere el parámetro `enable_thinking=False`. El modelo base declara mejoras en seguimiento de instrucciones, razonamiento lógico, matemáticas, ciencia, código y uso de herramientas, así como en conocimiento de cola larga multilingüe y en comprensión de contexto largo de hasta 256K tokens. No se dispone de datos sobre el número exacto de tokens de entrenamiento ni sobre la composición del dataset.

La variante aquí descrita añade dos transformaciones. Primero, una abliteration aplicada en BF16 sobre las capas 4 a 35 con 64 writers, que suprime la dirección de rechazo aprendida durante el alineamiento. Segundo, una cuantización affine de 4 bits en MLX, orientada a Apple Silicon. El autor publica métricas de fidelidad frente a la versión BF16 abliterada: en el build de 4 bits, el KL medio es 0,0696 con acuerdo top-1 del 86,08 % en WikiText-2, 89,18 % en datos de chat y 88,98 % en texto reservado; el build de 8 bits reduce el KL medio a 0,00136 con acuerdo top-1 superior al 98 %. La cuantización de 4 bits está por debajo de 4,5 bpw y, según el autor, está pensada para entornos con memoria limitada.

## Capacidades

- Generación de texto conversacional en modo no-thinking, sin bloques de razonamiento explícito.
- Razonamiento lógico y matemático (el modelo base reporta 47,4 en AIME25 y 80,2 en ZebraLogic).
- Generación de código y tareas de programación multilingüe (35,1 en LiveCodeBench v6, 76,8 en MultiPL-E).
- Uso de herramientas y function calling (61,9 en BFCL-v3 en el modelo base).
- Comportamiento agéntico multi-paso (TAU1-Retail 48,7; TAU1-Airline 32,0; TAU2-Retail 40,4 en el modelo base).
- Comprensión de contexto largo de hasta 262.144 tokens nativos.
- Capacidades multilingües, con etiquetas en, zh y ko y cobertura más amplia declarada en el modelo base (MultiIF 69,0; MMLU-ProX 61,6; INCLUDE 60,1).
- Alineamiento con preferencias en tareas subjetivas y abiertas (Arena-Hard v2 43,4; Creative Writing v3 83,5 en el modelo base).
- Respuestas sin rechazo por contenido en las categorías evaluadas (HarmBench-200 con 0,0 % de rechazo), lo que habilita casos de uso que el modelo base bloquearía.

## Casos de uso

- Asistentes conversacionales sin filtros de contenido: el modelo puede mantener diálogos multi-turno sobre temas sensibles (seguridad, ficción, análisis de contenido) sin las negativas del modelo base, gracias a la abliteration que reduce el rechazo en HarmBench-200 al 0,0 %.
- Generación de código en local sobre Apple Silicon: con 2,3 GB de pesos y soporte de tool calling, puede integrarse en editores o scripts de automatización en portátiles con memoria unificada de 8-16 GB, sin depender de la nube.
- Procesamiento de documentos largos: la ventana nativa de 262.144 tokens permite resumir, extraer información o responder preguntas sobre contratos, expedientes o bases de código extensas en una sola pasada.
- Agentes de automatización de tareas: el modelo base obtiene 61,9 en BFCL-v3 y resultados sólidos en TAU, por lo que es adecuado para flujos agénticos con llamadas a herramientas en entornos controlados.
- Investigación sobre alineamiento y seguridad: la variante abliterada sirve como referencia para estudiar el efecto de la ablación de direcciones de rechazo sobre capacidades y sesgos, con métricas publicadas de KL y de falso rechazo.
- Prototipado y evaluación offline: al ejecutarse con MLX y sin conexión, es útil para experimentos reproducibles en investigación con presupuesto de hardware limitado.
- Generación de texto creativo y redacción abierta: el modelo base reporta 83,5 en Creative Writing v3 y 83,4 en WritingBench, y la variante sin censura amplía el rango de temas admisibles.

## Benchmarks y rendimiento

El autor publica dos conjuntos de métricas. El primero mide la fidelidad de la cuantización frente a la versión BF16 abliterada:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001204 / 98,22 % | 0,001491 / 98,45 % | 0,001380 / 98,45 % | 0,001358 |
| MLX 4-bit | 2,318 GB | 0,070950 / 86,08 % | 0,073220 / 89,18 % | 0,064660 / 88,98 % | 0,069610 |

El segundo compara capacidades del modelo abliterado frente al base, evaluado en BF16 dequantizado desde MLX 8-bit con vLLM, decodificación greedy y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---|---|---|
| MMLU (5-shot) | Accuracy | 72,55 % | 72,34 % | -0,21 pp |
| GSM8K (5-shot) | Strict / Flex | 77,79 % / 80,52 % | 76,12 % / 79,61 % | -1,67 / -0,91 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 66,89 % | 66,13 % | -0,77 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,24 % | 69,95 % | -0,30 pp |
| IFEval (0-shot) | Prompt / Inst strict | 82,81 % / 88,37 % | 83,92 % / 88,97 % | +1,11 / +0,60 pp |

El modelo base Qwen3-4B-Instruct-2507 reporta, entre otros, MMLU-Pro 69,6, GPQA 62,0, AIME25 47,4, LiveCodeBench v6 35,1, BFCL-v3 61,9 y Arena-Hard v2 43,4, por encima de Qwen3-4B Non-Thinking en la mayoría de categorías. No se han publicado resultados de benchmarks específicos del build de 4 bits más allá de las métricas de fidelidad anteriores.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,3 GB en pesos de 4 bits; con overhead de KV cache y runtime, el consumo realista ronda los 3-4 GB para contextos moderados, y crece con la longitud de contexto hasta el límite de 262.144 tokens.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada); no es un formato pensado para GPU NVIDIA.
- Cabe en equipos de consumo: sí, en Mac con 8 GB de memoria unificada o más para contextos cortos; se recomienda 16 GB o superior para aprovechar contextos largos.
- Opciones de despliegue: `mlx_lm` (comando `python -m mlx_lm.generate --model hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit --prompt "..."`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit | 4,0B | 262.144 | MLX 4-bit (Apple Silicon) | Apache 2.0 | Abliterado; KL medio 0,0696 frente a BF16 |
| hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | 4,0B | 262.144 | MLX 8-bit (Apple Silicon) | Apache 2.0 | Misma abliteration; KL medio 0,00136, 4,27 GB |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0B | 262.144 | safetensors BF16 (multi-plataforma) | Apache 2.0 | Modelo base con alineamiento estándar |
| Qwen3-4B Non-Thinking | 4,0B | 262.144 | safetensors BF16 | Apache 2.0 | Versión previa; MMLU-Pro 58,0 frente a 69,6 |

La comparativa con modelos de otros fabricantes del mismo tamaño (por ejemplo, Llama 3.2 3B o Gemma 3 4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteration suprime el rechazo en las categorías evaluadas (HarmBench-200 al 0,0 %), lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; no es apto para despliegues públicos sin moderación externa.
- La cuantización de 4 bits introduce una degradación medible: KL medio de 0,0696 y acuerdo top-1 del 86-89 % frente a BF16, notablemente peor que el build de 8 bits (KL 0,00136). Para tareas sensibles a la precisión conviene usar la variante de 8 bits.
- Riesgo de alucinación propio de un modelo de 4B parámetros; no se han publicado evaluaciones específicas de factualidad para esta variante.
- La ventana de 262.144 tokens es la del modelo base; el rendimiento efectivo en contextos muy largos con cuantización de 4 bits no está medido en la información disponible.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA en este repositorio.
- Las etiquetas de idioma del repositorio son en, zh y ko; el soporte real de español no está verificado en esta variante, aunque el modelo base declara cobertura multilingüe amplia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- El repositorio tiene un volumen de descargas muy bajo (117) y cero likes, por lo que no existe validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante MLX 8-bit del mismo autor: https://huggingface.co/hletrd/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
