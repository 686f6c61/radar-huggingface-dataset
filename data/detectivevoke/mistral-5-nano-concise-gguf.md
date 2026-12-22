# detectivevoke/Mistral-5-Nano-Concise-GGUF

## Resumen

Mistral-5-Nano-Concise-GGUF (v2) es una colección de cuantizaciones GGUF para llama.cpp de Mistral-5-Nano-Concise, un ajuste fino del modelo Mistral 5 Nano (identificado en la model card como `NemoChonk-Nano-95B-A7B-Preview`). El objetivo del ajuste es reducir la verbosidad del razonamiento: el modelo original tiende a "pensar de más", y esta versión enseña al modelo a llegar a la misma respuesta con una cadena de pensamiento mucho más corta. Según el autor, v2 usa un 69 % menos de tokens en HumanEval, un 44 % menos en GSM8K y un 58 % menos en llamadas a herramientas, manteniéndose a pocos puntos de precisión del original.

El modelo base tiene 98.492.739.727 parámetros según los metadatos del Hub, lo que apunta a una arquitectura MoE de gran escala con expertos enrutados (la model card menciona que los expertos enrutados constituyen la mayor parte del modelo y se distribuyen en MXFP4). El repositorio pesa 586 GB e incluye cuantizaciones desde IQ1_M (27 GB) hasta BF16 (59,9 GB), todas con la capa MTP (multi-token prediction) incluida para decodificación especulativa. La licencia es la Mistral 5 Ecosystem Open Weight License.

Es relevante ahora porque ataca un problema práctico de despliegue: los modelos con modo de razonamiento consumen muchos tokens de salida, lo que encarece la inferencia y aumenta la latencia. Un ajuste que recorta el razonamiento sin degradar apenas la precisión permite servir el modelo con menor coste por consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (expertos enrutados en MXFP4, expertos compartidos, router y atención; capa MTP incluida) |
| Parámetros totales | 98.492.739.727 |
| Parámetros activos | no disponible (la model card indica "95B-A7B" en el nombre del modelo base, pero no se detalla el número de parámetros activos) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 32768`) |
| Tipos de cuantización | IQ1_M, Q2_K, Q3_K, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (dividido en partes de 45 GB o menos) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE). Los expertos enrutados se distribuyen en MXFP4 (aproximadamente 4,25 bits) y representan la mayor parte del modelo; el resto (atención, expertos compartidos y router) se mantiene en precisión más alta en las cuantizaciones. Incluye una capa MTP (multi-token prediction) en todos los ficheros, pensada para decodificación especulativa.

El ajuste fino se aplicó sobre Mistral 5 Nano (`NemoChonk-Nano-95B-A7B-Preview`) con el objetivo de acortar la cadena de pensamiento. Según la model card, el estilo de razonamiento se mantiene (notas telegráficas) pero se eliminan desvíos y recomprobaciones repetidas. En HumanEval la longitud de las respuestas finales no cambia: todo el ahorro proviene del razonamiento. Las llamadas a herramientas se evaluaron sobre 250 preguntas de ToolACE no usadas en el entrenamiento. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

Las cuantizaciones bajas (IQ1_M, Q2_K, Q3_K) reducen también los expertos enrutados y mantienen el resto en Q8_0, porque cuantizar por debajo de 8 bits las partes pequeñas y sensibles hacía el modelo inestable en las pruebas del autor. Las métricas de calidad se midieron con `llama-perplexity` sobre wikitext-2 (80 fragmentos de 512 tokens), con divergencia KL y coincidencia de token principal frente al fichero BF16.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo de pensamiento acortado (etiquetas think mencionadas en la model card; el ajuste reduce su longitud).
- Generación de código: evaluado en HumanEval con 156/164 respuestas correctas en v2.
- Matemáticas: evaluado en GSM8K con 242/250 respuestas correctas en v2.
- Llamadas a herramientas (tool calling): soportadas vía `llama-server` con la opción `--jinja`; 0 llamadas JSON inválidas en las pruebas.
- Decodificación especulativa mediante la capa MTP incluida en todos los ficheros.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno y tool calling (con `--jinja`) para consultar sistemas internos; el recorte del 58 % en tokens de llamadas a herramientas reduce el coste por interacción frente al modelo original.
- Generación de código en producción: con 156/164 en HumanEval y un 69 % menos de tokens de razonamiento, es adecuado para pipelines de CI/CD donde la latencia y el coste de salida importan y la precisión se mantiene dentro de unos pocos puntos del original.
- Agentes con razonamiento multi-paso: el modo de pensamiento acortado y la capa MTP permiten cadenas de decisión más baratas en tokens, útil en bucles de agentes donde cada paso consume presupuesto.
- Resolución de problemas matemáticos en lote: GSM8K con 242/250 y un 44 % menos de tokens hace viable el procesamiento masivo de ejercicios o cálculos con menor coste.
- Despliegue en servidor propio con llama.cpp: los GGUF permiten servir el modelo con `llama-server` (API compatible con OpenAI) en infraestructura con GPU de gran memoria; la cuantización Q3_K (45,7 GB) es el punto de equilibrio recomendado por el autor.
- Evaluación e investigación de eficiencia de razonamiento: el repositorio ofrece comparativas medidas (perplejidad, KL, coincidencia de token) entre cuantizaciones, útil para estudiar el compromiso calidad-tamaño en modelos MoE.
- Enrutado de herramientas en asistentes: 187,5/200 de acierto en elección de herramienta y 0 JSON inválidos lo hacen apto para asistentes que deciden qué API invocar.

## Benchmarks y rendimiento

Resultados publicados por el autor (dos semillas, temperatura 1.0, top_p 1.0, min_p 0.005, `reasoning_effort: high`):

| Benchmark | Original | v1 | v2 |
|---|---|---|---|
| HumanEval (164), aciertos (media) | 159,5 | 158,0 | 156,0 |
| GSM8K (250), aciertos (media) | 244,5 | 243,0 | 242,0 |
| Tool calls, coincidencia exacta (200) | 165,0 | 166,0 | 166,5 |
| Tool calls, herramienta correcta (200) | 186,0 | 189,0 | 187,5 |
| Preguntas sin llamada respondidas sin herramienta (50) | 37,5 | 39,0 | 37,0 |
| Llamadas JSON inválidas | 0 | 0 | 0 |

| Tokens usados (media de 2 semillas) | Original | v1 | v2 | v2 frente a original |
|---|---|---|---|---|
| HumanEval | 182.944 | 68.641 | 56.667 | −69 % |
| GSM8K | 92.459 | 56.190 | 51.421 | −44 % |
| Tool calls (250) | 84.406 | 40.579 | 35.472 | −58 % |

Calidad de las cuantizaciones (perplejidad en wikitext-2, KL frente a BF16, coincidencia de token principal):

| Cuantización | Tamaño | Perplejidad | KL | Coincidencia |
|---|---|---|---|---|
| IQ1_M | 27,0 GB | 16,04 | 0,918 | 62,1 % |
| Q2_K | 36,2 GB | 8,20 | 0,224 | 80,1 % |
| Q3_K | 45,7 GB | 6,95 | 0,048 | 90,5 % |
| Q4_K_M | 53,0 GB | 6,74 | 0,021 | 93,2 % |
| Q6_K | 54,0 GB | 6,68 | 0,004 | 96,9 % |
| Q8_0 | 55,2 GB | 6,69 | 0,002 | 98,0 % |
| BF16 | 59,9 GB | 6,68 | 0 | 100 % |

## Requisitos de hardware

- VRAM estimada: entre 27 GB (IQ1_M, degradado) y 59,9 GB (BF16); Q3_K ocupa 45,7 GB y Q4_K_M 53,0 GB. Hay que sumar el espacio de caché KV para el contexto deseado (el ejemplo usa 32.768 tokens).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, encajan GPU de 48-80 GB (A100 80 GB, H100, A6000) para las cuantizaciones Q3_K en adelante.
- GPU de consumo: IQ1_M (27 GB) y Q2_K (36,2 GB) podrían caber en tarjetas de 32-48 GB con reparto de capas; no hay datos confirmados de ejecución en consumer GPU.
- Despliegue: llama.cpp (build del 18 de diciembre de 2026 o posterior, con soporte NemoChonk), `llama-server` con API compatible con OpenAI y `--jinja` para tool calling. Los ficheros están divididos en partes de 45 GB o menos; se apunta a la parte `-00001-of-0000N`.
- Latencia y throughput: no disponible (la model card solo reporta ahorro de tokens, no tiempos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Concise-GGUF v2 | 98,5 B (MoE) | no disponible | HumanEval 156/164, GSM8K 242/250 | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| Mistral-5-Nano-Concise (original) | 98,5 B (MoE) | no disponible | HumanEval 159,5/164, GSM8K 244,5/250 | misma licencia | Hugging Face |
| Mistral-5-Nano-Concise v1 | 98,5 B (MoE) | no disponible | HumanEval 158/164, GSM8K 243/250 | misma licencia | rama `v1` del repositorio |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta; el ajuste solo acorta el razonamiento, sin cambios en los datos de conocimiento.
- Pérdida de precisión: v2 obtiene 156 en HumanEval frente a 157-159 de v1; el autor indica que puede ser ruido de ejecución o una pérdida real de uno o dos puntos en código difícil. Recomienda v1 si se prioriza precisión.
- IQ1_M está marcado como "emergency only" y con degradación notable (62,1 % de coincidencia con BF16, perplejidad 16,04).
- Las cuantizaciones por debajo de Q8_0 en atención, expertos compartidos y router resultaron inestables en las pruebas del autor; no se ofrecen.
- Licencia: Mistral 5 Ecosystem Open Weight License; hay que revisar `LICENSE.md` para restricciones de uso comercial.
- Idiomas soportados: no disponible.
- Longitud de contexto máxima: no disponible; el ejemplo de lanzamiento usa 32.768 tokens.
- Requiere llama.cpp con soporte NemoChonk (build posterior al 17 de diciembre de 2026) y `--jinja` para tool calling.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise-GGUF
- Modelo base: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Rama v1: disponible en el repositorio del modelo (referenciada como `v1` branch en la model card)
- Licencia: `LICENSE.md` en el repositorio del modelo
