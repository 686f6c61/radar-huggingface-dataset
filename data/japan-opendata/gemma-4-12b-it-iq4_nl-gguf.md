# japan-opendata/gemma-4-12b-it-iq4_nl-gguf

## Resumen

Gemma 4 12B Instruct IQ4_NL es una cuantización GGUF de tipo IQ4_NL del modelo google/gemma-4-12B, publicada por el usuario japan-opendata. El objetivo declarado es ofrecer una versión de 6,716 GB que quepa cómodamente en GPUs de consumo de 8 GB de VRAM, manteniendo intactas las capacidades de generación de código y de razonamiento matemático en japonés. El modelo base cuenta con 11.907.350.576 parámetros, 48 bloques y una ventana de contexto de 262.144 tokens.

La propuesta es explícitamente un compromiso: se reduce el tamaño del bundle oficial (8,022 GB, Q4_K_M) en 1,306 GB, con un delta de VRAM medido de +7.000 MiB frente a los +8.416 MiB del bundle oficial en una RTX 3060 de 12 GB. A cambio, el conocimiento factual general —especialmente el QA factual en japonés— cae de forma notable (MMMLU-JA: 61,05 % frente a 76,14 %, −15,09 puntos).

Es relevante ahora porque permite ejecutar un modelo de ~12B con contexto largo en hardware de gama media, y porque el autor publica mediciones de VRAM y benchmarks reproducidos en la misma GPU con 10 semillas independientes, algo poco habitual en cuantizaciones comunitarias. No incluye el proyector multimodal (mmproj) ni pesos de draft especulativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B; 48 bloques, 3840 de dimensión oculta) |
| Parámetros totales | 11.907.350.576 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base) |
| Tipos de cuantización | IQ4_NL (general.file_type = 25); 289 tensores IQ4_NL, 40 Q4_K, 338 F32 |
| Idiomas soportados | Inglés, japonés, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF versión 3 (compatible con llama.cpp y Ollama) |

Datos adicionales del archivo: 6.716.355.488 bytes (6,716 GB decimales / 6,255 GiB), SHA-256 d9b640dbff231ee33d1eb7bf6ed4452c997663290aceafaeb120d8b0f0bd3241, 667 tensores en total y 49 entradas de metadatos KV.

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint instructivo google/gemma-4-12B, un transformer denso de 11,9B parámetros con 48 bloques y 3840 de dimensión oculta. La model card no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esa información debe consultarse en la ficha del modelo original de Google.

La innovación técnica de esta publicación es la propia receta de cuantización: mezcla de IQ4_NL para la mayoría de tensores y Q4_K para 40 de ellos, dejando 338 tensores en F32 para normas y escalas de capa. Según el autor, esta combinación preserva el rendimiento en código y matemáticas mejor que una cuantización uniforme, a costa de degradar el conocimiento factual. No se incluyen pesos de draft para decodificación especulativa ni el proyector de visión.

## Capacidades

- Generación de texto conversacional multi-turno.
- Generación de código: HumanEval al 100,00 % ± 0,00 % en las 200 pruebas realizadas (pass@1, pass@5 y pass@10 = 100,0 %).
- Razonamiento matemático en japonés: MGSM-JA al 92,50 % ± 2,64 %.
- Razonamiento científico de opción múltiple: ARC-Challenge al 93,00 % ± 1,70 %.
- Tool calling / function calling, según la model card.
- Modo de razonamiento conmutable mediante etiquetas think (think=false / think=true).
- Capacidades multilingües limitadas a inglés, japonés y multilingüe genérico.
- No incluye visión: el proyector multimodal (mmproj) no está empaquetado.

## Casos de uso

- Asistencia de programación en local: con HumanEval al 100 % en las pruebas del autor, es adecuado para autocompletado y generación de funciones Python en entornos sin conexión sobre una GPU de 8 GB.
- Razonamiento matemático y lógico en japonés: MGSM-JA al 92,5 % lo hace útil para tutores o asistentes de resolución de problemas en ese idioma.
- Agentes con tool calling en estaciones de trabajo modestas: el soporte de function calling y el contexto de 262.144 tokens permiten cadenas de razonamiento multi-paso con historial largo.
- Preguntas de opción múltiple de ámbito científico: ARC-Challenge al 93 % lo respalda para evaluaciones automatizadas o generación de material didáctico de ciencias.
- Despliegue en portátiles o equipos con RTX 3060 de 12 GB: el delta de VRAM medido de +7.000 MiB deja margen para el contexto y el sistema.
- Prototipado rápido con Ollama o llama.cpp: el formato GGUF y la integración con Ollama permiten levantar un endpoint local en minutos.
- Filtrado y clasificación de texto en inglés: aceptable para tareas de formato y extracción, aunque no para QA factual enciclopédico.

## Benchmarks y rendimiento

Evaluación del autor sobre 204 preguntas × 10 ejecuciones (2.040 inferencias por modelo), misma GPU (RTX 3060 12 GB) vía Ollama, think=false, temperature=0,7, top_p=0,95, top_k=64, semillas 1..10.

| Benchmark | Preguntas × ejecuciones | Q4_K_M oficial (8,022 GB) | Este GGUF IQ4_NL (6,716 GB) | Delta |
|---|---|---|---|---|
| HumanEval | 20 × 10 | 100,00 % ± 0,00 % | 100,00 % ± 0,00 % | ±0,00 |
| MGSM-JA | 20 × 10 | 90,00 % ± 2,36 % | 92,50 % ± 2,64 % | +2,50 |
| ARC-Challenge | 50 × 10 | 96,40 % ± 0,84 % | 93,00 % ± 1,70 % | −3,40 |
| MMLU-EN | 57 × 10 | 83,86 % ± 0,74 % | 78,42 % ± 0,85 % | −5,44 |
| MMMLU-JA | 57 × 10 | 76,14 % ± 2,77 % | 61,05 % ± 2,31 % | −15,09 |
| Media ponderada | 204 × 10 | 86,96 % | 80,64 % | −6,32 |
| Media macro | 5 benchmarks | 89,28 % | 84,99 % | −4,29 |

Resultados enfrentados por pregunta (victoria / derrota / empate): 3 / 23 / 178 en el total, con 1 caso no parseable de 2.040.

## Requisitos de hardware

- VRAM medida: +7.000 MiB (6,836 GiB / 7,340 GB) de delta en RTX 3060 12 GB con contexto de 4.096 tokens, 100 % en GPU según Ollama.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; cabe en GPUs de 8 GB con aproximadamente 1 GB de margen.
- GPU de datacenter (A100, H100): compatibles pero sobredimensionadas para este tamaño; el autor advierte de no comparar throughput entre GPUs distintas.
- Opciones de despliegue: Ollama y llama.cpp (formato GGUF v3); vLLM y TGI no se mencionan en la información disponible.
- Throughput: la model card incluye una sección de velocidad de generación (tok/s), pero el contenido proporcionado se corta antes de los valores; no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Este GGUF (IQ4_NL) | 11,9B | 262.144 | GGUF, 6,716 GB | Apache 2.0 | Mejor encaje en 8 GB; pierde QA factual |
| Bundle oficial gemma4:12b (Q4_K_M) | 11,9B | 262.144 | GGUF, 8,022 GB | Apache 2.0 | Base de comparación; +5,44 pt en MMLU-EN y +15,09 pt en MMMLU-JA |
| Otras cuantizaciones Q5_K_M o superiores | 11,9B | 262.144 | GGUF, mayor tamaño | Apache 2.0 | Recomendadas por el autor para QA factual y de dominio |

No se dispone de datos de benchmarks de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Caída marcada del conocimiento factual: −15,09 puntos en MMMLU-JA y −5,44 puntos en MMLU-EN frente al Q4_K_M oficial.
- No apto para QA enciclopédico en japonés ni para dominios con alta dependencia de conocimiento factual; el autor recomienda cuantizaciones mayores para esos casos.
- Sin visión: el proyector multimodal no está incluido.
- Sin pesos de draft especulativo, por lo que no se puede usar decodificación especulativa con este paquete.
- Los benchmarks son del autor, con 204 preguntas y 10 semillas; muestras pequeñas (20 preguntas en HumanEval y MGSM-JA) que limitan la precisión de las estimaciones.
- Las cifras de throughput no son comparables entre GPUs o motores de servicio distintos.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base google/gemma-4-12B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/gemma-4-12b-it-iq4_nl-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Benchmarks citados: cais/mmlu, openai/MMMLU, allenai/ai2_arc, juletxara/mgsm, openai/openai_humaneval (todos en Hugging Face)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
