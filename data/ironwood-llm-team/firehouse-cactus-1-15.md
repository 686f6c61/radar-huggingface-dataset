# Ironwood-LLM-Team/Firehouse-Cactus-1.15

## Resumen

Firehouse-Cactus-1.15 es un modelo de lenguaje de la serie Cactus desarrollado por Ironwood-LLM-Team, publicado en Hugging Face bajo licencia Apache 2.0 y distribuido en formato MLX y safetensors. Por los datos de la model card se trata de un modelo de escala media (la comparativa interna lo sitúa en el tramo "Mid-Size" con 7,9 mil millones de parámetros), etiquetado con la arquitectura `gemma4` en los tags del repositorio, lo que sugiere una base derivada de la familia Gemma.

El modelo está orientado a instrucciones en inglés y su relevancia principal reside en la mejora generacional frente a Cactus-1.14: sube 12,20 puntos en IFEval, 11,38 puntos en BBH con 3-shot CoT y 6,36 puntos en GSM8K de 5-shot. Su distribución en MLX lo hace directamente ejecutable en hardware Apple Silicon, un nicho con menos oferta de modelos afinados.

La ficha se basa únicamente en la información pública del repositorio; los datos no publicados (contexto, cuantizaciones, arquitectura detallada) se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma (tag `gemma4`); detalles internos no disponibles |
| Parametros totales | 7,9 mil millones (según la tabla comparativa de la model card, etiqueta "7.9") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors y formato MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX y safetensors (tamaño del repo: 15,9 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Los metadatos del repositorio incluyen el tag `gemma4` junto a `mlx` y `safetensors`, lo que apunta a una arquitectura de tipo transformer basada en la familia Gemma, adaptada para su ejecución con el framework MLX de Apple. No se especifican el número de capas, la dimensión del modelo, el mecanismo de atención ni si emplea técnicas como atención lineal o decodificación especulativa.

Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste con RLHF, DPO o SFT. La única información de entrenamiento indirecta es la comparativa con Cactus-1.14, que indica una iteración generacional de la misma serie. Cualquier detalle adicional sobre el pipeline de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés con plantilla de chat aplicada (la evaluación se realizó con `chat template enabled`).
- Seguimiento de instrucciones y cumplimiento de formato: 54,16 % de precisión estricta a nivel de prompt en IFEval y 65,71 % a nivel de instrucción.
- Razonamiento multi-paso: 45,75 % en BBH con 3-shot CoT, con resultados destacados en subtareas como `web_of_lies` (96,00 %), `boolean_expressions` (80,00 %), `penguins_in_a_table` (76,03 %) y `navigate` (76,00 %).
- Razonamiento matemático de nivel escolar: 42,30 % en GSM8K 5-shot con extracción flexible y 42,08 % con extracción estricta.
- Veracidad factual: 50,18 % en TruthfulQA (`truthfulqa_gen`, métrica ROUGE-1).
- Conocimiento científico de nivel avanzado: 18,69 % en GPQA Diamond, un resultado bajo que refleja la escala del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Cumplimiento estricto de instrucciones en pipelines de generación estructurada: con un 54,16 % en IFEval a nivel de prompt, el modelo es adecuado para tareas donde el formato de salida importa (JSON, listas, restricciones de longitud) en un entorno de recursos limitados, aunque requerirá validación posterior en producción.
- Asistente de razonamiento lógico en local sobre Apple Silicon: su distribución en MLX permite ejecutarlo en Macs con chip M-series para tareas de lógica booleana y navegación de estados, donde obtiene entre el 76 % y el 96 % en subtareas de BBH.
- Resolución de problemas matemáticos de primaria y secundaria: con un 42,30 % en GSM8K 5-shot, puede emplearse como componente de un sistema de tutoría o de verificación de ejercicios, siempre con supervisión humana dado el margen de error.
- Filtrado de respuestas y control de veracidad en aplicaciones de bajo riesgo: el 50,18 % en TruthfulQA lo hace útil como primera capa de cribado en preguntas factuales, combinado con un modelo mayor para respuestas críticas.
- Prototipado rápido de chatbots en inglés sobre hardware de consumo: la combinación de licencia Apache 2.0 y formato MLX facilita la integración en aplicaciones de escritorio y notebooks sin infraestructura de servidor.
- Evaluación comparativa de series de modelos: su rendimiento documentado frente a Cactus-1.14 y frente a referencias como Llama-3.2-1B-Instruct o Mistral-7B lo convierte en un punto de referencia útil para investigar mejoras de ajuste fino en modelos de escala media.
- Generación de texto en entornos con restricciones de privacidad: al poder ejecutarse localmente en MLX, permite procesar texto en inglés sin enviar datos a servicios externos, siempre que la tarea no exija razonamiento científico avanzado (GPQA Diamond: 18,69 %).

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con `lm-evaluation-harness` (`local-chat-completions`, `temperature=0.0`, `max_gen_toks=2048`, 256 para `truthfulqa_gen`, plantilla de chat activada):

| Benchmark | Setting | Metrica / filtro | Score | Stderr |
|---|---|---|---|---|
| IFEval | 0-shot | Prompt-level strict accuracy | 54,16 % | ±0,0214 |
| IFEval | 0-shot | Instruction-level strict accuracy | 65,71 % | — |
| GSM8K | 5-shot | Exact match (`flexible-extract`) | 42,30 % | ±0,0136 |
| GSM8K | 5-shot | Exact match (`strict-match`) | 42,08 % | ±0,0136 |
| BBH | 3-shot (CoT) | Exact match (`get-answer`, 27 subtareas) | 45,75 % | ±0,0056 |
| TruthfulQA (`truthfulqa_gen`) | 0-shot | ROUGE-1 accuracy (`rouge1_diff`: +8,93) | 50,18 % | ±0,0175 |
| GPQA Diamond | 0-shot | Exact match (`flexible-extract`) | 18,69 % | ±0,0278 |

Subtareas destacadas de BBH: `web_of_lies` 96,00 %, `boolean_expressions` 80,00 %, `penguins_in_a_table` 76,03 %, `navigate` 76,00 %.

Mejora frente a Cactus-1.14: +12,20 puntos en IFEval prompt-level strict (41,96 % → 54,16 %), +11,38 puntos en BBH 3-shot CoT (34,37 % → 45,75 %) y +6,36 puntos en GSM8K 5-shot (35,94 % → 42,30 %). La brecha entre extracción flexible y estricta en GSM8K se reduce a 0,22 puntos (frente a 19,26 % en extracción estricta en la versión 1.14).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño del repositorio (15,9 GB en safetensors), los pesos sin cuantizar rondarían los 15-16 GB en precisión de 16 bits, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponibles. El formato principal es MLX, orientado a Apple Silicon (chips M1/M2/M3/M4); no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: no disponible. Por el tamaño del repo, sería necesario cuantizar para encajar en tarjetas de 8-12 GB, pero no se publican versiones cuantizadas.
- Opciones de despliegue: MLX (librería declarada en el repositorio). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card incluye una comparativa con la advertencia de que los números externos provienen de informes técnicos y model cards con metodologías potencialmente distintas (shot counts, filtros de extracción), por lo que deben leerse como referencias direccionales.

| Modelo | Parametros | Tier | IFEval (strict prompt) | GSM8K | BBH (3-shot CoT) |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct | 0,5B | Ultra-Small | 31,6 % | 49,6 % (5-shot) | — |
| Llama-3.2-1B-Instruct | 1,0B | Small | 51,5 % (59,5 % avg) | 44,4 % (8-shot) | — |
| Gemma-2-2B (PT) | 2,0B | Small | — | 24,3 % (5-shot) | 41,9 % |
| Cactus-1.14 (anterior) | 7,9 | Mid-Size | 41,96 % | 35,94 % (5-shot flex) | 34,37 % |
| **Cactus-1.15** | 7,9 | Mid-Size | **54,16 %** | **42,30 %** (5-shot flex) | **45,75 %** |
| Mistral-7B (v0.1) | 7,3B | Mid-Size | — | 39,6 % (5-shot) | 56,0 % |
| Llama-3.1-8B-Instruct | 8,0B | Mid-Size | 80,4 % (avg) | 84,5 % (8-shot) | — |
| Qwen2.5-72B | 72,7B | Large | — | 91,5 % (5-shot) | 86,3 % |

Lectura de la comparativa: Cactus-1.15 supera a Llama-3.2-1B-Instruct en IFEval (54,16 % frente a 51,5 %), a Mistral-7B v0.1 en GSM8K (42,30 % frente a 39,6 %) y a Gemma-2-2B en BBH (45,75 % frente a 41,9 %), pero queda por debajo de Mistral-7B v0.1 en BBH (56,0 %) y muy lejos de Llama-3.1-8B-Instruct en GSM8K (84,5 %). La licencia Apache 2.0 y el formato MLX son sus principales diferenciadores frente a alternativas de escala similar.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`en`); su uso en castellano u otros idiomas no está respaldado por la documentación.
- Riesgo de alucinación: el 50,18 % en TruthfulQA indica una tasa significativa de respuestas inexactas en preguntas factuales; no es adecuado para aplicaciones donde la precisión factual sea crítica sin verificación externa.
- Razonamiento avanzado limitado: el 18,69 % en GPQA Diamond refleja una capacidad baja en conocimiento científico de nivel experto.
- Matemáticas: aunque mejora en GSM8K, un 42,30 % sigue siendo insuficiente para uso autónomo en tareas aritméticas de producción.
- Sesgos: no se documentan análisis de sesgos ni de toxicidad en la información disponible.
- Contexto: la longitud de contexto no está publicada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución; no se documentan restricciones adicionales más allá de las condiciones estándar de la licencia (atribución y aviso de cambios).
- Producción: no se publican versiones cuantizadas ni benchmarks de latencia/throughput; el despliegue en servidores con GPU NVIDIA no está confirmado.
- Evaluación: todos los resultados provienen del propio autor con `lm-evaluation-harness`; no hay verificación independiente.
- Recuento de parámetros: la cifra de 7,9 mil millones procede de la tabla comparativa de la model card y no está verificada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Ironwood-LLM-Team/Firehouse-Cactus-1.15
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
