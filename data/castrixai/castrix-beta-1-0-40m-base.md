# CastrixAI/castrix-beta-1.0-40m-base

## Resumen

castrix-beta-1.0-40m-base es un modelo de lenguaje de tipo base (no instruido) desarrollado por CastrixAI, un laboratorio que lo presenta como su primer modelo entrenado desde cero. Se trata de un transformer decoder-only de 40,4 millones de parámetros con código de arquitectura, tokenizer y bucle de entrenamiento propios del autor. El modelo se publica principalmente como registro histórico del punto de partida del laboratorio, no como una herramienta para uso real.

El modelo resuelve un problema muy acotado: servir como banco de pruebas y material didáctico para experimentos con modelos de lenguaje de muy pequeño tamaño. Su ventana de contexto es de 1.024 tokens, fue entrenado con 280 millones de tokens en aproximadamente nueve horas sobre la GPU de un portátil Apple M4 Pro (MPS, fp32) y solo soporta inglés. La arquitectura se carga mediante la clase `Qwen3ForCausalLM` de transformers, aunque el diseño interno (8 capas, anchura 512, GQA con 8 cabezas de atención y 4 de clave/valor, SwiGLU, RoPE, QK-norm y embeddings atados) es propio.

Su relevancia es fundamentalmente metodológica: demuestra que es posible entrenar un transformer funcional desde cero en hardware de consumo y publicar los pesos con licencia Apache-2.0. Los resultados zero-shot son modestos pero medibles (7,6 puntos por encima del azar de media en el conjunto de benchmarks reportado), y el autor es explícito al señalar que no debe usarse en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (se carga como `Qwen3ForCausalLM`) |
| Parámetros totales | 40.379.904 (40,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con anchura de modelo 512, 8 cabezas de atención y 4 cabezas de clave/valor (grouped-query attention), MLP SwiGLU de dimensión 1.408, RoPE con theta 10.000, QK-norm, RMSNorm, embeddings de entrada y salida atados y sin sesgos. El tokenizer es un BPE byte-level propio de 32.768 tokens denominado `castrix-32k-v1`.

El preentrenamiento se realizó durante 2.136 pasos (279.969.792 tokens) con contexto de 1.024, usando un schedule warmup-stable-decay en fp32 sobre Apple MPS, con una duración total de 9,0 horas. La mezcla de datos en la fase estable fue 65% FineWeb-Edu, 20% FineWeb, 10% código Python y 5% FineMath; en la fase de decaimiento final, 60/10/15/15. El código Python proviene de codeparrot/github-code-clean filtrado por licencias permisivas (MIT, Apache-2.0, BSD-2, BSD-3, ISC, Unlicense, CC0-1.0), eliminando ficheros con licencias copyleft. No se usaron datos de instrucciones, de herramientas, texto generado por modelos ni datos de usuarios. El autor indica que los pesos exportados reproducen exactamente el checkpoint original (diferencia máxima de logits de 0,0 en fp32).

## Capacidades

- Generación de texto por continuación de documento (text completion), sin plantilla de chat.
- Razonamiento y respuesta a preguntas muy limitados: el modelo no está instruido ni alineado.
- Generación de código: entrenado con un 10-15% de Python, pero sin capacidad fiable de programación.
- Matemáticas elementales: exposición limitada a FineMath (5-15% de la mezcla).
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Multilingüe: solo inglés.
- Sin modo de razonamiento (thinking), visión ni audio.
- Sin plantilla de chat ni ajuste por instrucciones.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: sirve para ilustrar el pipeline completo (tokenizer, arquitectura, bucle de entrenamiento) con un modelo cuyo coste de entrenamiento cabe en un portátil.
- Experimentos de investigación con modelos pequeños: permite probar técnicas de tokenización, schedules de learning rate o arquitecturas alternativas sobre una base reproducible y de código abierto.
- Pruebas de infraestructura de inferencia: al pesar 0,2 GB, es útil para validar despliegues con transformers, TGI o llama.cpp antes de pasar a modelos mayores.
- Análisis de sesgos y contaminación de datos web: al estar entrenado solo con FineWeb, FineWeb-Edu, código y FineMath, permite estudiar qué sesgos introduce una mezcla de datos de preentrenamiento pura.
- Reproducibilidad y auditoría: los hashes y la configuración de entrenamiento publicados permiten verificar la equivalencia entre el checkpoint original y los pesos exportados.
- Generación de texto de relleno o sintético para pruebas de pipelines: útil para generar datos de prueba con sampling y penalización de repetición, sin expectativas de calidad.
- Referencia de línea base en benchmarks: sirve como punto de comparación para modelos de tamaño similar en tareas zero-shot.

## Benchmarks y rendimiento

Resultados zero-shot con lm-eval 0.4.13 (acc_norm para HellaSwag/ARC/PIQA/SciQ/OpenBookQA, acc para WinoGrande/LAMBADA; wikitext en bits por byte, menor es mejor).

| Modelo | Tokens de entrenamiento | HellaSwag | ARC-e | ARC-c | PIQA | Wino | SciQ | OBQA | LAMBADA | Media | wikitext bpb |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pythia-70m | 300B | 27,4 | 35,2 | 21,8 | 59,2 | 52,9 | 56,4 | 25,4 | 22,7 | 37,6 | 1,106 |
| castrix-beta-1.0-40m-base | 0,28B | 26,7 | 35,6 | 22,6 | 55,8 | 50,7 | 55,0 | 26,4 | 12,8 | 35,7 | 1,266 |

Pérdida de validación final: 3,533 (FineWeb-Edu 3,72; FineWeb 3,94; Python 1,97; FineMath 2,62). El autor reporta 7,6 puntos por encima del azar de media.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (40,4 M de parámetros ≈ 162 MB de pesos); en fp16 o cuantizado, muy por debajo de 200 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se hizo en una GPU de Apple M4 Pro vía MPS.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (probado con la versión 5.17), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castrix-beta-1.0-40m-base | 40,4 M | 1.024 | 0,28B tokens | Apache-2.0 | Hugging Face |
| pythia-70m | 70 M | 2.048 | 300B tokens | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | 2B tokens | Apache-2.0 | Hugging Face |

Frente a pythia-70m, castrix obtiene una media ligeramente superior (35,7 frente a 37,6) con dos órdenes de magnitud menos de tokens de entrenamiento, aunque con peor LAMBADA (12,8 frente a 22,7) y peor wikitext bpb (1,266 frente a 1,106). SmolLM2-135M es un modelo de mayor tamaño, contexto mucho mayor y entrenamiento más extenso, por lo que no es directamente comparable en escala.

## Limitaciones y advertencias

- Modelo base diminuto: continúa texto, no sigue instrucciones ni responde preguntas de forma fiable, y con decodificación greedy repite frases en uno o dos tokens.
- Sin ajuste de seguridad de ningún tipo: puede generar contenido dañino, sesgado u ofensivo aprendido de datos web.
- Riesgo alto de alucinación y de repetición en bucle; el autor recomienda sampling con temperatura 0,8 y repetition_penalty de 1,2.
- Solo inglés y contexto de 1.024 tokens, insuficiente para la mayoría de aplicaciones reales.
- Datos web y de código: FineWeb eliminó correos e IPs pero no números de teléfono; el código se filtró por licencia pero no se escaneó en busca de secretos como claves de API.
- Uso previsto: investigación y docencia, experimentos con modelos pequeños y registro histórico. Fuera de alcance: cualquier uso en el mundo real.
- La licencia Apache-2.0 cubre los pesos, pero los datos de entrenamiento tienen sus propias atribuciones (ODC-By 1.0 y términos de CommonCrawl).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/CastrixAI/castrix-beta-1.0-40m-base)
- [Organización CastrixAI](https://huggingface.co/CastrixAI)
- [castrix-tooluse-1.0-500m](https://huggingface.co/CastrixAI/castrix-tooluse-1.0-500m)
- [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- [FineWeb](https://huggingface.co/datasets/HuggingFaceFW/fineweb)
- [FineMath](https://huggingface.co/datasets/HuggingFaceTB/finemath)
- [codeparrot/github-code-clean](https://huggingface.co/datasets/codeparrot/github-code-clean)
- [SmolLM2 (arXiv:2502.02737)](https://arxiv.org/abs/2502.02737)
