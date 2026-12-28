# dreamtensor/zils-lite-1228a

## Resumen

zils-lite-1228a es un modelo de decisión ("decision body") publicado por dreamtensor, especializado en responder preguntas binarias (sí/no), de elección entre opciones ("Choice") y de puntuación ("Score"). Es un fine-tune de joamCriff123/zils-lite-l1226a, que a su vez se construye sobre vllm-sr/d3-lite y Qwen/Qwen3.5-0.8B. El repositorio contiene únicamente los pesos de lenguaje y de visión; el tokenizador, la cabeza de lectura ("readout") y el código son los de vllm-sr/d3-lite, lo que obliga a usar ese chasis para la inferencia.

El modelo está pensado para promediarse con zils-lite-l1226a: según las mediciones del autor, la media aritmética simple de ambos cuerpos supera a cualquiera de los dos por separado en Brier skill calibrado. Con unos 853 millones de parámetros totales, su objetivo no es la generación libre de texto, sino la emisión de decisiones calibradas dentro de un pool de modelos.

Su relevancia radica en el enfoque: entrenamiento con entropía cruzada sobre objetivos suaves (soft targets), datos en su mayoría generados por modelos mayores (Qwen3.6-35B-A3B-FP8 y gpt-oss-120b) con filtrado por desacuerdo, y evaluación mediante Brier skill calibrado en lugar de exactitud. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-0.8B), con pesos de lenguaje y visión; tokenizador y readout heredados de vllm-sr/d3-lite |
| Parametros totales | 852.985.920 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés principalmente; otros idiomas con cobertura ligera |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de aproximadamente 853 millones de parámetros, derivado de Qwen/Qwen3.5-0.8B y adaptado al chasis d3-lite, que define el tokenizador, la cabeza de lectura y el código de inferencia. El modelo emite decisiones (sí/no, Choice, Score) en lugar de texto libre. Los pesos publicados incluyen tanto el módulo de lenguaje como el de visión.

El entrenamiento se realizó con entropía cruzada sobre objetivos suaves, optimizador AdamW y siempre partiendo de los pesos de zils-lite-l1226a. Se dividió en dos fases: una línea larga de unos 320 millones de tokens (primero sobre filas públicas con learning rate 5e-6 y después mayoritariamente sobre preguntas nuevas con 3e-6 bajando a 2.2e-6, promediando las tres últimas etapas), seguida de diez ejecuciones cortas de 12 millones de tokens cada una a 1.5e-6, cada una sobre una partición aleatoria distinta de las preguntas y promediadas entre sí. Ambas partes se suman con pesos elegidos para que la media con zils-lite-l1226a conserve cada componente en su totalidad.

La composición de los datos es aproximadamente: 70 % preguntas nuevas generadas con la receta pública del pool (scripts/author_exam.py de ooo-hq/zils) a partir de filas de entrenamiento de fuentes públicas, producidas por Qwen/Qwen3.6-35B-A3B-FP8 y openai/gpt-oss-120b, respondidas por segunda vez sin ver la primera respuesta (por Qwen o por zils-ai/z3-weekly en una pequeña parte) y descartando las filas con desacuerdo; 27 % de tasksource/tasksource-jev-typed-decisions (solo filas marcadas para uso comercial); 3 % de preguntas de function calling extraídas de glaive-function-calling-v2, ToolACE y hermes-function-calling; y When2Call de NVIDIA (CC-BY 4.0). No se usó ningún ítem del Decision Index, JevBench ni otro leaderboard público para el entrenamiento.

## Capacidades

- Respuesta a preguntas binarias (sí/no) con probabilidades calibradas.
- Respuesta a preguntas de elección entre varias opciones (Choice).
- Puntuación de opciones o afirmaciones (Score).
- Soporte de preguntas de function calling y tool selection, según la fracción de datos de entrenamiento dedicada a ello.
- Capacidades de visión, ya que el repositorio incluye pesos de visión.
- Entrada multimodal a través del chasis d3-lite (tokenizador y readout propios de ese modelo).
- Diseñado para combinarse por promedio de pesos con zils-lite-l1226a para mejorar la calibración.
- Orientado a inglés; cobertura ligera de otros idiomas.
- No está pensado para generación libre de texto extenso, razonamiento multi-paso largo ni cadenas de condiciones complejas.

## Casos de uso

- Enrutamiento y clasificación binaria en pipelines: usar las probabilidades calibradas de sí/no para decidir si un texto cumple una condición (por ejemplo, si un ticket requiere escalado) con umbral ajustable.
- Selección de herramientas (tool selection): aprovechar su entrenamiento en preguntas de function calling para elegir entre funciones candidatas o decidir si debe llamarse a una herramienta.
- Puntuación de pares respuesta-pregunta: emplear la salida Score para ordenar respuestas candidatas o filtrar generaciones de otro modelo según su adecuación.
- Control de calidad en anotación: emitir probabilidades de que una etiqueta humana sea correcta y usar el Brier skill para monitorizar la calibración del pool.
- Componente de un ensemble de decisión: promediar sus pesos con zils-lite-l1226a y servir el modelo combinado mediante el chasis d3-lite para tareas de clasificación con probabilidades mejor calibradas.
- Evaluación de políticas de contenido: clasificar solicitudes como permitidas o no permitidas antes de pasar a un modelo generativo, usando umbrales calibrados.
- Filtrado previo de datos: aplicar preguntas binarias generadas para descartar o marcar filas de un corpus de entrenamiento.

## Benchmarks y rendimiento

Medidas del autor: Brier skill calibrado, en puntos sobre 100, sobre preguntas retenidas del entrenamiento (conjuntos propios, no el banco de validadores).

| Modelo | Preguntas de Qwen3.6 (2.667) | Preguntas de gpt-oss-120b (2.981) | Filas públicas retenidas |
|---|---:|---:|---:|
| zils-lite-l1226a | 68,1 | 51,8 | 63,7 |
| zils-lite-1228a (este cuerpo) | 65,9 | 52,7 | 64,2 |
| Media de ambos | 69,5 | 55,9 | 65,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 1,7 GB (853 millones de parámetros en fp32/bf16 con overhead del repo); en fp16/bf16 se estima en torno a 1,7-2 GB de VRAM más la caché KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; en práctica, RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización (no se documentan cuantizaciones oficiales de este modelo).
- Opciones de despliegue: no se documentan recetas específicas; por el chasis d3-lite y el formato safetensors, sería compatible con frameworks estándar de transformers, vLLM o TGI una vez cargado el tokenizador y el readout de vllm-sr/d3-lite. No hay confirmación de soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Brier skill) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-1228a | 853 M | No disponible | 65,9 / 52,7 / 64,2 (Qwen3.6 / gpt-oss-120b / públicas) | Apache 2.0 | Hugging Face |
| zils-lite-l1226a | No disponible | No disponible | 68,1 / 51,8 / 63,7 | No disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8 B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| vllm-sr/d3-lite | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa relevante es entre los dos cuerpos de la familia zils-lite: zils-lite-1228a es peor que zils-lite-l1226a en preguntas de Qwen3.6, algo mejor en preguntas de gpt-oss-120b y en filas públicas retenidas, y la media de ambos supera a cada uno por separado en las tres columnas. No hay datos suficientes para comparar con modelos de decisión de terceros.

## Limitaciones y advertencias

- Modelo de 0,8 mil millones de parámetros: débil en aritmética, en cadenas largas de condiciones y en conocimiento poco frecuente.
- Las probabilidades requieren la temperatura que ajusta el pool (vllm-sr/d3-lite); sin ese ajuste la calibración puede degradarse.
- Idioma: inglés primero, con otros idiomas cubiertos solo ligeramente.
- Licencia Apache 2.0 para el modelo, pero el conjunto de datos tasksource-jev-typed-decisions se filtró para incluir solo filas marcadas para uso comercial; parte de los datos de When2Call son CC-BY 4.0, lo que introduce obligaciones de atribución.
- No debe usarse para tomar decisiones sobre personas sin verificación humana (advertencia explícita del autor).
- No sirve para generación de texto abierto ni para razonamiento encadenado largo.
- Los benchmarks propios del autor no son el banco de validadores del pool ni leaderboards públicos; las cifras no son comparables fuera de su marco de evaluación.
- No se documentan longitudes de contexto, cuantizaciones publicadas ni recetas de despliegue; hay que apoyarse en la documentación de vllm-sr/d3-lite.
- El repositorio contiene solo pesos de lenguaje y visión; sin el tokenizador y el readout de d3-lite no es directamente usable.
- Actualmente con 0 descargas y 0 likes; ecosistema y mantenimiento no verificados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dreamtensor/zils-lite-1228a
- Modelo base zils-lite-l1226a: https://huggingface.co/joamCriff123/zils-lite-l1226a
- Chasis d3-lite: https://huggingface.co/vllm-sr/d3-lite
- Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Generador de preguntas: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Respuestas de segunda pasada: https://huggingface.co/openai/gpt-oss-120b
- Respuestas de segunda pasada (alternativa): https://huggingface.co/zils-ai/z3-weekly
- Repositorio de la receta de preguntas (scripts/author_exam.py): https://github.com/ooo-hq/zils
- Dataset tasksource-jev-typed-decisions: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
