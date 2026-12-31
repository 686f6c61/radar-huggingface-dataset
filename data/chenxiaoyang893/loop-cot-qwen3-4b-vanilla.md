# chenxiaoyang893/Loop-CoT-Qwen3-4B-Vanilla

## Resumen

Loop-CoT-Qwen3-4B-Vanilla es un checkpoint de investigación publicado por Xiaoyang Chen y un equipo de coautores (entre ellos Zefeng He, Xinyu Zhang y Yun Cheng) junto al paper "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). El modelo parte de Qwen3-4B-Base y se somete a un ajuste supervisado de cadena de razonamiento larga (long-CoT SFT) sin bucle, sirviendo como una de las 16 variantes controladas del estudio, concretamente la que implementa el "Protocolo 2: backbone no bucleado con SFT vanilla de una sola pasada".

Resuelve un problema metodológico concreto: aislar el efecto del bucle (looped transformer) frente al del propio entrenamiento long-CoT en la longitud y precisión de las cadenas de razonamiento. Al mantener una arquitectura estándar de 36 capas y 4.022 millones de parámetros, este checkpoint actúa como línea base para comparar con las variantes bucleadas del mismo experimento.

Es relevante ahora porque permite reproducir de forma controlada el debate sobre si el bucle reduce la longitud del CoT en modelos de razonamiento, y porque ofrece un modelo Qwen3-4B afinado específicamente en matemáticas con ventanas de hasta 32.768 tokens de razonamiento, todo bajo licencia Apache 2.0 y en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-4B-Base estándar, 36 capas, sin bucle (non-looped) |
| Parámetros totales | 4.022.468.096 (4,02 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento y la evaluación usan trayectorias de hasta 32.768 tokens |
| Tipos de cuantización | No disponible (checkpoint publicado en bfloat16; se asume compatibilidad con cuantizaciones estándar de Qwen3 pero no se documenta) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-4B-Base estándar de 36 capas y 4.022 millones de parámetros, sin mecanismo de bucle. Se afina con el recetario de SFT long-CoT: 5 épocas, batch global de 128, optimizador AdamW con LR coseno de 4×10⁻⁵ a 4×10⁻⁶ y 10 pasos de warmup, semilla 42. Se emplea una única pasada de núcleo (1× core pass) y el peso se publica en bfloat16 en formato safetensors.

Los datos provienen del subconjunto de matemáticas del dataset SII-GAIR-NLP/801, filtrado a trayectorias con L ≤ 32.768 tokens y dividido de forma problem-disjoint (13.324 de entrenamiento, 656 de validación, 1.304 de test). El estudio evalúa 16 checkpoints controlados para comparar arquitecturas con y sin bucle; este checkpoint es la variante "Vanilla" de referencia. No se documenta RLHF ni DPO, solo SFT supervisado.

## Capacidades

- Generación de texto en inglés y razonamiento matemático de cadena larga (hasta 32.768 tokens).
- Resolución de problemas de competición matemática (AIME, HMMT, IMO) mediante CoT largo.
- Razonamiento científico en GPQA-Diamante.
- Generación de cadenas de razonamiento explícitas y verificables con amplio presupuesto de tokens.
- Fine-tune base Qwen3-4B-Base: hereda las capacidades de generación general del backbone, aunque el ajuste se centra en matemáticas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Línea base de investigación en razonamiento: sirve para comparar el efecto del bucle frente a un backbone idéntico sin bucle en la misma tarea y presupuesto de tokens, gracias a su diseño controlado.
- Evaluación reproducida de CoT largo en matemáticas: permite replicar los experimentos del paper con exactamente las mismas condiciones (L ≤ 32.768, semilla 42) y métricas `avg@32` / `avg@8`.
- Generación de soluciones matemáticas paso a paso en entornos educativos: las trayectorias largas y verificables resultan adecuadas para material de estudio en inglés.
- Aprendizaje de razonamiento por imitación: el modelo produce cadenas de 22.000–29.000 tokens que pueden usarse como datos de destilación para modelos más pequeños.
- Investigación sobre eficiencia de inferencia: al permitir medir la longitud media del CoT (25.548 tokens en el macro de 6 benchmarks) frente a variantes bucleadas, facilita estudiar coste y precisión.
- Análisis de trade-off precisión-longitud: con su macro del 23,42 % y una longitud media concreta, es útil como referencia para calibrar si reducir el CoT reduce la precisión.

## Benchmarks y rendimiento

Resultados del paper (temperatura 1.0, top_p 0.7, max_tokens 32.768, gradados con math-verify 0.8.0, 8.720 trayectorias en 6 benchmarks):

| Métrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6-bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| Exactitud (%) | 32,40 | 17,29 | 23,85 | 20,74 | 14,69 | 31,57 | 23,42 |
| Longitud media (tok) | 22.059 | 26.397 | 26.089 | 27.176 | 29.489 | 22.081 | 25.548 |

No se han publicado en la información proporcionada comparativas numéricas frente a los otros 15 checkpoints del estudio.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 8–9 GB solo para pesos; añadir el KV cache de hasta 32.768 tokens (variable según cuantización y batch).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para inferencia con lote y contexto completo; RTX 4090 (24 GB) para bfloat16 con batch pequeño.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) en bfloat16 con lotes reducidos; en RTX 3060/4060 de 12–16 GB sería necesario cuantizar (AWQ/GPTQ/GGUF), aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (ejemplo del autor), y presumiblemente vLLM, TGI o llama.cpp/Ollama si se generan o convierten cuantizaciones, aunque no se documentan oficialmente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Qwen3-4B-Vanilla | 4,02 B | Qwen3-4B-Base sin bucle, long-CoT SFT | Hasta 32.768 en entrenamiento/eval | Apache 2.0 | Hugging Face |
| Qwen3-4B-Base | 4,02 B | Qwen3-4B estándar | No disponible | Apache 2.0 | Hugging Face |
| Otras variantes del estudio Loop (15 checkpoints) | ~4 B | Variantes con bucle | Hasta 32.768 | Apache 2.0 | Repositorio del estudio |

Nota: no se dispone de datos numéricos comparativos con esos modelos en la información proporcionada; la comparativa es solo estructural.

## Limitaciones y advertencias

- Solo inglés; el model card no declara capacidades multilingües.
- Es un checkpoint de investigación, no un modelo de producción; no hay documentación sobre sesgos, alucinaciones ni robustez general.
- Riesgo de alucinación en razonamiento matemático fuera de distribución: el ajuste se limita al subconjunto de matemáticas del dataset SII-GAIR-NLP/801.
- Longitudes medias de razonamiento muy altas (22.000–29.000 tokens) implican costes elevados de inferencia y latencia.
- Licencia Apache 2.0 permite uso comercial, pero el model card advierte de que es una línea base experimental.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.
- No se documentan cuantizaciones oficiales ni formatos GGUF; la disponibilidad para despliegues ligeros queda a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3-4B-Vanilla
- Paper arXiv:2612.45939: https://arxiv.org/abs/2612.45939
- Código GitHub: https://github.com/Lankshdj/Loop
- Dataset SII-GAIR-NLP/801: https://huggingface.co/datasets/SII-GAIR-NLP/801
