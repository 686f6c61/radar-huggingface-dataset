# Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-v3-3.5bpw es una cuantización de 3,5 bits por peso (bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Mia-AiLab en formato EXL3 v3 para el motor ExLlamaV3 (v1.7.1 o superior) y TabbyAPI. El modelo base es un MoE (mixture of experts) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, capaz de procesar entradas de texto e imagen (pipeline `image-text-to-text`) en inglés y chino.

La relevancia de esta build radica en su equilibrio entre calidad y huella de memoria: los pesos de texto en GPU ocupan 15,78 GiB y el repositorio completo 27,31 GiB (frente a los ~29,18 GiB de la variante de 4,0 bpw), con una divergencia KL media de 0,01751 nats respecto al BF16 original y un 96,09 % de acuerdo Top-1 en una evaluación de 123 conversaciones de 4K tokens. Incluye además soporte completo de visión, decodificación especulativa MTP y una tabla Engram cuantizada en RAM de host (~9,8 GiB, frente a ~40 GiB en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen4), con atención dispersa QSA y decodificación especulativa MTP |
| Parametros totales | ~35.000 millones (modelo base Qwen4-35B-A3B); 9.333.000.688 parámetros en los tensores del repo cuantizado |
| Parametros activos | ~3.000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explícita; la evaluación cubre conversaciones de hasta 4.096 tokens con atención dispersa más allá de la posición 2.051 |
| Tipos de cuantizacion | EXL3 v3 a 3,5 bpw (media real 3,56 bpw); serie completa disponible en 4,0 / 3,5 / 3,0 / 2,5 / 2,0 bpw |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados EXL3 (librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con aproximadamente 35.000 millones de parámetros totales y ~3.000 millones activos por token. La model card de esta cuantización menciona atención dispersa QSA (query-sparse attention) para el tramo de contexto largo (posiciones superiores a 2.051) y decodificación especulativa MTP (multi-token prediction), además de una tabla Engram en RAM de host que en BF16 ocuparía ~40 GiB y aquí se reduce a ~9,8 GiB cuantizada. La model card no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicó RLHF o DPO.

La cuantización EXL3 v3 de Mia-AiLab se construyó a partir del commit `c93e56b8` de Qwen/Qwen4-35B-A3B y se evaluó con teacher forcing sobre vocabulario completo (248.320 tokens) en 123 conversaciones reservadas de 4K tokens (255.894 tokens totales, 128.946 tokens de asistente puntuados) repartidas en 11 dominios, con 43.409 tokens dispersos más allá de la posición 2.051 y sin solapamiento con datos de calibración. Respecto a la versión EXL3 v2 previa, la build de 3,5 bpw reduce la KL un 9,6 % (0,01751 frente a 0,01937 nats) y eleva el acuerdo Top-1 del 95,89 % al 96,09 %.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto (pipeline `image-text-to-text`) con soporte completo de visión en la build cuantizada.
- Razonamiento, matemáticas y generación y edición de código, evaluados por dominio en la model card (Matemáticas, Code Generation, Code Editing, Agentic Coding).
- Tool calling y function calling: llamadas simples y paralelas, llamadas multi-paso y abstención de herramientas, con acuerdo Top-1 superior al 94 % en todos esos dominios.
- Uso agéntico y razonamiento multi-paso, incluyendo coding agéntico.
- Conversación multi-turno con contexto largo (hasta 4K tokens evaluados, con atención dispersa QSA más allá de 2.051).
- Decodificación especulativa MTP para acelerar la inferencia.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de varios miles de tokens (evaluado hasta 4K) y mantiene un 94,47 % de acuerdo Top-1 en el dominio Multi-Turn Chat, adecuado para hilos de soporte con historial largo.
- Asistentes de código en producción: con soporte de tool calling y un 95,60 % de acuerdo Top-1 en generación de código y 97,67 % en edición, puede integrarse en pipelines de CI/CD o IDE como asistente de parcheo y revisión.
- Agentes autónomos con herramientas: las llamadas paralelas (98,41 % Top-1) y multi-paso (94,09 % Top-1) permiten orquestar agentes que consultan APIs, ejecutan comandos y encadenan pasos.
- Análisis de documentos con imágenes: al ser multimodal image-text-to-text, sirve para extraer información de capturas, diagramas o formularios combinados con texto.
- Razonamiento matemático asistido: el dominio de Matemáticas alcanza 96,75 % de acuerdo Top-1 sobre 26.820 tokens puntuados, útil para tutores o verificadores de cálculos.
- Despliegue en estaciones de trabajo con GPU de 24 GB: al ocupar 15,78 GiB de pesos de texto en GPU, cabe en RTX 4090 o RTX 3090 con margen para caché KV y visión, mediante ExLlamaV3 o TabbyAPI.
- Evaluación de modelos y experimentación en investigación: la serie de cinco niveles de bpw (de 4,0 a 2,0) permite estudiar la curva calidad-memoria con métricas KL y Top-1 publicadas.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K); publica métricas de fidelidad de cuantización frente al BF16 original.

| Metrica | EXL3 v3 (por defecto) | EXL3 v3 (kernels FP16) | EXL3 v2 previo |
|---|---:|---:|---:|
| KL global vs BF16 (nats) | 0,01751 | 0,01647 | 0,01937 |
| Acuerdo Top-1 global | 96,09 % | 96,25 % | 95,89 % |
| PPL cuantizada (BF16: 1,9880) | 1,9848 | 1,9880 | no disponible |
| KL contexto disperso (>2.051) | 0,01317 | 0,01206 | no disponible |
| Pesos de texto en GPU / tamano total | 15,78 GiB / 27,31 GiB | 15,78 GiB / 27,31 GiB | no disponible |

Resultados por dominio (build de 3,5 bpw, configuración por defecto):

| Dominio | Tokens puntuados | KL | Top-1 |
|---|---:|---:|---:|
| Parallel Tool Calls | 6.109 | 0,00955 | 98,41 % |
| Code Editing | 13.420 | 0,01386 | 97,67 % |
| Mathematics | 26.820 | 0,01397 | 96,75 % |
| Short Chat | 6.803 | 0,01637 | 96,19 % |
| General Chat | 13.472 | 0,01675 | 95,22 % |
| Single Tool Calls | 5.719 | 0,01710 | 98,46 % |
| Multi-Step Tools | 9.423 | 0,01816 | 94,09 % |
| Code Generation | 23.425 | 0,01833 | 95,60 % |
| Tool Abstention | 8.586 | 0,02152 | 94,42 % |
| Multi-Turn Chat | 10.134 | 0,02312 | 94,47 % |
| Agentic Coding | 5.035 | 0,03661 | 97,06 % |

Fidelidad por posición de contexto: 0,02317 KL (95,47 % Top-1) en posiciones 1-512; 0,01873 (95,95 %) en 513-2.048; 0,01321 (96,57 %) en 2.049-4.096; y 0,01317 (96,56 %) en el tramo disperso >2.051.

## Requisitos de hardware

- VRAM para pesos de texto: 15,78 GiB en GPU; el total del repositorio (incluyendo Engram, MTP y visión) es de 27,31 GiB, con la tabla Engram (~9,8 GiB) alojada en RAM de host.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para la build de 3,5 bpw con margen para caché KV; A100/H100 para mayor contexto o concurrencia. La variante de 4,0 bpw (17,65 GiB de pesos de texto, 29,18 GiB totales) también está pensada para 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; para 16 GB existe la build de 2,5 bpw (12,03 GiB de pesos de texto) y para 12 GB la de 2,0 bpw (10,15 GiB).
- Opciones de despliegue: ExLlamaV3 v1.7.1+ y TabbyAPI. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP está soportada y orientada a reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / metrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v3-3.5bpw (este) | ~35B totales, ~3B activos | hasta 4K evaluados | KL 0,01751; Top-1 96,09 % vs BF16 | Apache 2.0 | Hugging Face, formato EXL3 |
| Qwen4-35B-A3B-EXL3-v3-24GB (4,0 bpw) | ~35B totales, ~3B activos | hasta 4K evaluados | KL 0,01375; Top-1 96,65 % | Apache 2.0 | Hugging Face, formato EXL3 |
| Qwen4-35B-A3B-EXL3-v3-3.0bpw | ~35B totales, ~3B activos | hasta 4K evaluados | KL 0,02274; Top-1 95,48 % | Apache 2.0 | Hugging Face, formato EXL3 |
| Qwen/Qwen4-35B-A3B (BF16) | ~35B totales, ~3B activos | no disponible | Referencia (KL 0) | Apache 2.0 | Hugging Face, safetensors BF16 |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado solo en inglés y chino, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; las métricas disponibles miden solo fidelidad de cuantización, no calidad absoluta.
- Limitaciones de contexto: la evaluación cubre hasta 4.096 tokens; no se especifica la longitud máxima nativa del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Caveats de producción: requiere ExLlamaV3 v1.7.1+ o TabbyAPI (no funciona en vLLM, llama.cpp u Ollama); la tabla Engram (~9,8 GiB) consume RAM de host; el dominio Agentic Coding muestra la mayor divergencia (KL 0,03661), por lo que conviene validar tareas agénticas complejas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Variante 4,0 bpw (24GB): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-24GB
- Variante 3,0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-3.0bpw
- Variante 2,5 bpw (16GB): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-16GB
- Variante 2,0 bpw (12GB): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v3-12GB
