# Lucasgitguy-co/LvW-Answer-2B

## Resumen

LvW-Answer-2B es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, desarrollado por Lucasgitguy-co, especializado en responder preguntas a partir de hasta cinco fragmentos de resultados de búsqueda web. El modelo debe generar una respuesta con citas numeradas que referencien los fragmentos proporcionados, o devolver exactamente la cadena `Not in these results` cuando la respuesta no esté presente en los resultados. Está pensado para integrarse en pipelines de generación aumentada por recuperación (RAG) donde la trazabilidad de las fuentes es crítica.

El modelo se distribuye en múltiples formatos (MLX, GGUF, ONNX y safetensors) y está etiquetado con `base_model: Qwen/Qwen3.5-2B`, licencia Apache-2.0 para los pesos y CC BY-SA 4.0 para la adaptación. La model card advierte explícitamente de que el lanzamiento **no superó la puerta de calidad** definida por el autor: la precisión de citas mejoró hasta el 89,01 % (objetivo ≥90 %), pero la precisión de respuesta cayó 30,77 puntos porcentuales respecto al modelo base, y la tasa de falsos rechazos alcanzó el 47,69 % (objetivo ≤10 %). Es, por tanto, un modelo experimental con métricas mixtas.

El interés técnico reside en su enfoque: un ajuste LoRA de rango 8 sobre las últimas 4 capas de un modelo de 2B cuantizado a 4 bits, entrenado con 648 iteraciones y un conjunto de 648 ejemplos (NQ-open, HotpotQA y preguntas sin respuesta), con datos de texto provenientes de Wikipedia y destilados por un Qwen3.5-9B. El tamaño del repositorio es de 12,7 GB, aunque los pesos cuantizados individuales (Q4_K_M, Q8_0, int8, fp16) ocupan entre 1,27 GB y 3,77 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B), adaptado con LoRA de rango 8 en las ultimas 4 capas |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el modelo base se denomina Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | 4-bit (base MLX), Q4_K_M, Q8_0, int8, fp16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (pesos); adaptacion bajo CC BY-SA 4.0 |
| Formato de pesos | safetensors, GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (Apache-2.0) y se adapta mediante MLX LoRA sobre una base cuantizada a 4 bits. El ajuste emplea rango 8 en las últimas 4 capas, durante 648 iteraciones con una tasa de aprendizaje de 5e-05. El conjunto de entrenamiento consta de 648 ejemplos (265 de NQ-open, 383 de HotpotQA y 162 sin respuesta) y 32 de validación (12 de NQ-open, 20 de HotpotQA y 8 sin respuesta). Las preguntas provienen de NQ-open (CC BY-SA 3.0) y HotpotQA (CC BY-SA 4.0); los textos, de Wikipedia vía HotpotQA, búsquedas locales en SearXNG y el dataset `Lucasgitguy-co/wiki-model-facts`. Los fragmentos se acortaron, se mezclaron con distractores y se barajaron.

Las etiquetas de entrenamiento se generaron con una conversión 4-bit de Qwen3.5-9B ejecutada en un Mac: una primera pasada generó respuestas y una segunda verificó la equivalencia con la referencia y el soporte de cada cita en su fragmento. Los rechazos requirieron un juicio separado de "no respondible". El propio autor advierte de que estas etiquetas son automáticas y pueden ser erróneas, especialmente en preguntas multi-salto. TriviaQA se excluyó por no poder verificar su licencia, y MS MARCO se excluyó por estar restringido a evaluación no comercial. El modelo requiere desactivar el modo de razonamiento (etiquetas think) y usar decodificación greedy.

## Capacidades

- Generación de texto orientada a respuesta de preguntas sobre un conjunto de hasta cinco fragmentos de búsqueda.
- Citación numerada obligatoria: cada afirmación debe terminar en una cita `[n]` que referencie un fragmento concreto.
- Rechazo controlado: devuelve `Not in these results` cuando la respuesta no está soportada por los fragmentos.
- Formato de entrada específico mediante el formateador `answer.py` del repositorio del autor, como un único mensaje de usuario.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.
- Modo de razonamiento (etiquetas think) presente en el modelo base, pero debe desactivarse para este ajuste.

## Casos de uso

- Respuesta a preguntas en pipelines RAG con trazabilidad de fuentes: el modelo recibe hasta cinco fragmentos recuperados y devuelve una respuesta con citas numeradas, lo que permite auditar qué fragmento respalda cada afirmación en sistemas de búsqueda empresarial o asistentes documentales.
- Verificación de hechos con rechazo explícito: cuando la respuesta no está en los resultados, el modelo devuelve `Not in these results`, útil en sistemas que prefieren abstenerse antes que alucinar, siempre que se asuma su alta tasa de falsos rechazos (47,69 %).
- Despliegue en navegador o dispositivos con recursos limitados: el GGUF Q4_K_M (1,27 GB) cabe en el límite de 1,5 GB y se ejecuta con Webia/wllama sobre WebGPU, con 27,93 tokens/s medidos en un M4, lo que permite asistentes de búsqueda en cliente sin servidor.
- Motor de respuestas en aplicaciones de búsqueda local: integrado con SearXNG u otro recuperador local, el modelo responde consultas sobre los resultados recuperados en tiempo real, con la ventaja de que el formato de entrada está pensado exactamente para ese flujo.
- Evaluación de sistemas de recuperación: como el modelo cita fragmentos concretos, puede usarse para medir la calidad de los fragmentos recuperados por un buscador, analizando qué citas son correctas y cuáles no.
- Prototipado de asistentes de preguntas y respuestas sobre Wikipedia: con NQ-open y HotpotQA como dominios de entrenamiento, sirve para experimentos académicos de QA extractivo con citas, siempre que se documenten sus limitaciones de precisión.
- Integración en entornos MLX en Apple Silicon: la variante `mlx/` permite cargar el modelo con mlx-lm en Mac para prototipos locales de QA con citas, aprovechando el ecosistema MLX del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto congelado de 300 búsquedas reales de SearXNG con preguntas de NQ-open dev; el juez marcó 130 como respondibles. Ambas columnas usan MLX con el mismo prompt. La precisión mide la concordancia con las referencias en ese subconjunto.

| Metrica | Qwen3.5-2B | LoRA (LvW-Answer-2B) | Objetivo |
|---|---:|---:|---:|
| Precisión de citas | 52,25 % | 89,01 % | ≥90 % |
| Rechazo correcto | 0,59 % | 86,47 % | ≥80 % |
| Falso rechazo | 0,00 % | 47,69 % | ≤10 % |
| Precisión (accuracy) | 73,85 % | 43,08 % | +15 puntos porcentuales |

La precisión cambió -30,77 puntos porcentuales respecto al base. El GGUF Q4_K_M generó 27,93 tokens/s en un M4 con Chromium y Webia wllama (WebGPU), excluyendo prefill y el primer chunk. Webia coincidió con el texto del adaptador MLX en 8 de 10 prompts de benchmark en caliente.

Paridad de formatos (coincidencias exactas de texto frente al adaptador en una prueba greedy pequeña):

| Formato | Bytes de pesos o grafo | Coincidencias exactas |
|---|---:|---:|
| mlx | 3.763.692.313 | 2/2 |
| LvW-Answer-2B-Q4_K_M.gguf | 1.274.396.256 | 2/2 |
| LvW-Answer-2B-Q8_0.gguf | 2.012.012.128 | 2/2 |
| fp16 | 3.765.108.114 | 2/2 |
| int8 | 1.885.510.063 | 2/2 |

Q8_0 supera el límite de tamaño de despliegue (1,5 GB); el autor recomienda Q4_K_M para Webia. El hash SHA-256 de la puerta de calidad es `cbb88ec678ed78a0c1754fde8a8826f5af8d7bc588657428a1d5b3ac6ebcd2fb`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; según el tamaño de los pesos, Q4_K_M (1,27 GB) requiere aproximadamente 1,5-2 GB, Q8_0 (2,01 GB) alrededor de 2,5-3 GB, int8 (1,89 GB) similar, y fp16/MLX (3,76 GB) en torno a 4-5 GB, más el overhead de contexto.
- GPU recomendadas: no se especifican; el autor mide en Apple M4 con WebGPU. Por tamaño, cabe en GPU de consumo con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.) en cuantización Q4_K_M o Q8_0.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M, Q8_0 e int8; fp16 requiere más margen.
- Opciones de despliegue: llama.cpp / llama-server (con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`), mlx-lm (directorio `mlx/`), ONNX Runtime CPU (decodificador de un token por llamada con archivo de datos externo), Webia con wllama sobre WebGPU.
- Latencia y throughput: 27,93 tokens/s medidos con Q4_K_M en M4 con Chromium y Webia wllama (WebGPU), excluyendo prefill y primer chunk. No hay datos de throughput en GPU dedicada.
- Contexto de despliegue de ejemplo: `-c 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Answer-2B | Base 2B (no verificado) | No disponible (ejemplo 4096) | QA con citas sobre fragmentos de búsqueda | Apache-2.0 (pesos) / CC BY-SA 4.0 (adaptación) | Hugging Face, GGUF/MLX/ONNX |
| Qwen/Qwen3.5-2B | 2B | No disponible en la informacion | Modelo base generalista | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (profesor) | 9B | No disponible en la informacion | Generacion de etiquetas de entrenamiento | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de QA con citas en la información proporcionada para una comparación cuantitativa más amplia. La comparación principal es con su propio modelo base: el LoRA mejora la precisión de citas (52,25 % → 89,01 %) y el rechazo correcto (0,59 % → 86,47 %), pero empeora la precisión de respuesta (73,85 % → 43,08 %) y dispara los falsos rechazos (0,00 % → 47,69 %).

## Limitaciones y advertencias

- El lanzamiento no superó la puerta de calidad del autor: precisión de citas por debajo del objetivo (89,01 % vs ≥90 %), falsos rechazos muy por encima (47,69 % vs ≤10 %) y caída de precisión de -30,77 puntos porcentuales.
- Etiquetas de entrenamiento automáticas generadas por un profesor (Qwen3.5-9B 4-bit), potencialmente erróneas, especialmente en preguntas multi-salto.
- Riesgo de alucinación mitigado solo parcialmente: la métrica de citas no garantiza que la cita respalde realmente la afirmación; el autor recomienda verificar cada fuente.
- Solo inglés; no hay soporte multilingüe documentado.
- Requiere desactivar el modo de razonamiento (etiquetas think) y usar decodificación greedy; otros ajustes pueden alterar el formato de salida.
- La cuantización y las diferencias de runtime pueden cambiar la respuesta; la paridad entre formatos se verificó solo con una prueba greedy pequeña (2/2 y 8/10 prompts).
- Los datos de entrenamiento tienen términos separados (CC BY-SA 3.0/4.0); la adaptación se libera bajo CC BY-SA 4.0, lo que impone obligaciones de atribución y compartir-igual en obras derivadas.
- TriviaQA y MS MARCO se excluyeron por licencia; los resultados de la puerta de web general también se excluyeron.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El repositorio ocupa 12,7 GB, aunque cada formato individual es mucho menor; hay que descargar solo el formato necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Answer-2B
- Repositorio de código: https://github.com/Gitguy268/lvw-answer
- Formateador de entrada: https://github.com/Gitguy268/lvw-answer/blob/main/answer.py
- Script de verificación: https://github.com/Gitguy268/lvw-answer/blob/main/verify.py
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Answer
- Dataset wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- NQ-open: https://huggingface.co/datasets/google-research-datasets/nq_open
- HotpotQA: https://hotpotqa.github.io/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Aviso de MS MARCO: https://microsoft.github.io/msmarco/Notice.html
