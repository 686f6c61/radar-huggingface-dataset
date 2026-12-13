# mx-2026/qwen3.5-2b-text-candidate-scorer

## Resumen

Qwen3.5-2B Text Candidate Scorer es un modelo de puntuación de candidatos (candidate scoring) desarrollado por el usuario independiente mx-2026 sobre el backbone de texto de Qwen/Qwen3.5-2B. No es un modelo generativo: recibe una pregunta y entre un conjunto de 2 a 5 opciones, y devuelve una puntuación escalar por opción, normalizada con Softmax dentro del propio conjunto de candidatos. Resuelve el problema de selección y reordenación (reranking) en tareas de opción múltiple, donde el objetivo es discriminar entre alternativas ya dadas en lugar de producir texto libre.

El modelo parte de un backbone de texto de 1.881.825.088 parámetros, con 24 capas de decodificador, dimensión oculta de 2.048 y una mezcla de 18 capas de atención lineal y 6 de atención completa. Sobre ese backbone se aplica un adaptador LoRA (r=8, alpha=16, dropout=0.05) y una cabeza lineal de puntuación con sesgo. El proyecto es un experimento independiente, sin afiliación con TypeSafe AI, y se inspira en el enfoque Jev de esa entidad.

La relevancia actual reside en su enfoque de bajo coste: entrenamiento con LoRA sobre un modelo de 2B y ejecución verificada en una GPU de portátil de 8 GiB (RTX 4060 Laptop) a BF16, con unas 5,6 preguntas por segundo en un conjunto fijo de 200 preguntas. La versión publicada en Hugging Face corresponde al paso 5.000 de la fase de 80.000 preguntas; el autor advierte de que existen checkpoints más recientes (paso 9.000) y scripts multimodales en el repositorio GitHub, aún sin pesos publicados ni evaluación independiente de imagen-texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (18 capas de atención lineal, 6 de atención completa) con LoRA y cabeza lineal de puntuación |
| Parámetros totales | 1.881.825.088 (backbone de texto) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | máximo 1.024 tokens por rama de candidato (límite del script de inferencia; el backbone subyacente puede soportar más) |
| Tipos de cuantización | no disponible (la inferencia publicada usa BF16) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (con condiciones adicionales de las fuentes de datos de entrenamiento) |
| Formato de pesos | safetensors (backbone), LoRA en adapter, cabeza de puntuación en score_head.pt |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de texto de Qwen3.5-2B, del que se excluyen los pesos de visión y de MTP. Cada candidato se evalúa en una rama de prompt independiente que contiene la pregunta, la lista completa de candidatos y el candidato concreto a puntuar, con la estructura "Pregunta / Lista completa de candidatos / Candidato a evaluar / Juicio". Se toma el estado oculto del último token válido de cada rama y se pasa por una cabeza lineal con sesgo que emite un escalar. Todas las ramas comparten parámetros, pero la inferencia actual las calcula de forma secuencial, sin reutilizar la caché del prefijo común. El script procesa dos ramas por lote y trunca o rechaza entradas que superen los 1.024 tokens.

El entrenamiento se realizó en dos fases. La primera usó 20.000 preguntas bilingües durante dos épocas (2.500 pasos). La segunda heredó el LoRA y la cabeza de puntuación, amplió el conjunto a 80.000 preguntas y reinició el optimizador; el primer ciclo terminó en el paso 5.000 y el entrenamiento se detuvo en el paso 6.500. Los datos provienen de BoolQ, AI2 ARC, CommonsenseQA, MMLU, OCNLI, C3, C-Eval y CMMLU. No se documenta RLHF ni DPO; el ajuste es supervisado sobre tareas de elección. El autor señala que el backbone multimodal original permite reconectar el codificador visual, pero la evaluación de tareas complejas de imagen y texto sigue pendiente.

## Capacidades

- Puntuación de candidatos: asigna una puntuación escalar a cada una de las 2 a 5 opciones proporcionadas y normaliza con Softmax dentro del conjunto.
- Selección de opción múltiple: identifica la opción más probable en tareas de elección simple.
- Reordenación (reranking): ordena los candidatos por puntuación y permite recuperar los N mejores mediante post-procesado.
- Bilingüe chino-inglés: entrenado y evaluado con preguntas en ambos idiomas.
- Razonamiento implícito de elección: no genera explicaciones ni cadena de pensamiento; la decisión se deriva de la representación interna del backbone.
- Sin interfaz de chat: no ofrece respuesta en texto libre, rechazo de preguntas ni conversación multi-turno.
- Capacidad multimodal experimental: el autor informa de la reconexión del codificador visual de Qwen con pruebas simples de reconocimiento de color, pero sin evaluación formal publicada.
- Sin soporte documentado de tool calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Evaluación automática de exámenes de opción múltiple: el modelo puntúa cada alternativa de preguntas tipo MMLU, C-Eval o ARC y selecciona la más probable, lo que permite construir pipelines de corrección sin generación de texto.
- Reranking en sistemas de recuperación: dado un conjunto de respuestas candidatas generadas por otro modelo, se reordenan según la puntuación del scorer para elegir la mejor, con un coste de 1.024 tokens por rama.
- Filtrado de respuestas en asistentes: en un pipeline de generación, se generan varias respuestas y el scorer selecciona la más coherente con la pregunta, actuando como verificador ligero.
- Clasificación de intenciones con etiquetas predefinidas: se presentan las etiquetas como candidatos y se elige la de mayor puntuación, útil en enrutamiento de consultas en atención al cliente.
- Validación de pares pregunta-respuesta en control de calidad de datos: se puntúa la coherencia de respuestas candidatas frente a una pregunta para descartar pares de baja calidad antes de usarlos en entrenamiento.
- Experimentación académica de bajo presupuesto: el modelo se ejecuta en una GPU de portátil de 8 GiB a BF16, lo que permite reproducir el pipeline completo de puntuación y evaluar variantes de LoRA sin infraestructura dedicada.
- Selección de candidatos en tareas de razonamiento de sentido común: con preguntas de CommonsenseQA u OCNLI, el scorer discrimina entre opciones plausibles, aunque el autor advierte de que no hay evaluación sistemática fuera de las fuentes de entrenamiento.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a conjuntos de retención propios y a un conjunto de preguntas autoformuladas, no a los benchmarks oficiales. El autor advierte expresamente que parte de los datos de entrenamiento provienen de particiones etiquetadas como test en sus fuentes, por lo que estas cifras no deben interpretarse como resultados oficiales de MMLU, ARC, BoolQ, C3 u OCNLI.

| Checkpoint | Retención nueva (200 preguntas) | NLL | Preguntas autoformuladas (20) |
|---|---:|---:|---:|
| 20.000 preguntas, paso 1.250 | 162 / 200 | 0,4660 | 14 / 20 |
| 20.000 preguntas, paso 2.500 | 166 / 200 | 0,5893 | 16 / 20 |
| 80.000 preguntas, paso 5.000 (publicado) | 169 / 200 | 0,4418 | 20 / 20 |
| 80.000 preguntas, paso 6.500 | 169 / 200 | 0,5313 | 20 / 20 |

El conjunto de retención se compone de 40 preguntas por fuente (BoolQ, CommonsenseQA, ARC, C3 y OCNLI), con exclusión por huella de las preguntas presentes en entrenamiento y en la validación original. El autor seleccionó el paso 5.000 como peso por defecto por su menor NLL frente al paso 6.500, pese a empatar en aciertos, y señala que la validación original de 1.000 preguntas mostró un aumento de NLL en la segunda época.

En rendimiento de inferencia, sobre RTX 4060 Laptop (8 GiB), BF16, 2 ramas por lote y máximo de 1.024 tokens, el paso 5.000 resolvió 200 preguntas de retención en 35,99 segundos, aproximadamente 5,6 preguntas por segundo. La medición incluye tokenización e inferencia, pero no la carga inicial del modelo ni la entrada manual.

## Requisitos de hardware

- VRAM estimada: el autor verificó la ejecución en 8 GiB de VRAM con BF16, lo que sugiere un consumo ajustado al tamaño del backbone de 2B más el adaptador y la cabeza. No se publican mediciones de VRAM pico.
- GPU recomendadas: RTX 4060 Laptop (verificada por el autor); no hay datos publicados para A100, H100, RTX 4090 u otras GPU.
- GPU de consumo: sí, cabe en una GPU de portátil de 8 GiB en BF16 según la verificación del autor.
- Opciones de despliegue: el repositorio incluye scripts propios (`jev/play.py`, `jev/setup_env.sh`) sobre PyTorch y Transformers con CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 5,6 preguntas por segundo en el conjunto fijo de 200 preguntas con RTX 4060 Laptop; el coste por pregunta varía con la longitud de entrada, el número de candidatos y el estado del hardware.
- Sistema operativo: verificado en Linux con CUDA y NVIDIA; no hay datos de compatibilidad en otros sistemas o aceleradores.

## Comparativa con modelos similares

La información disponible no incluye comparaciones con otros scorers o rerankers, por lo que la comparativa se limita a las alternativas estructurales conocidas.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B Text Candidate Scorer | 1.881.825.088 | 1.024 tokens por rama (script) | Puntuación de candidatos con LoRA y cabeza escalar | Apache-2.0 | Pesos publicados en Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | no disponible en la información | no disponible | Generación de texto y multimodal | Apache-2.0 | Hugging Face |
| Rerankers genéricos de la familia Qwen | no disponible | no disponible | Reranking con clasificación | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo puntúa candidatos ya proporcionados; no genera respuestas en texto libre, no rechaza preguntas y no ofrece interfaz de chat.
- Las probabilidades se normalizan únicamente dentro del conjunto de candidatos actual y no están calibradas entre escenarios distintos; el orden, la redacción y el número de opciones pueden alterar el resultado.
- La selección de los N mejores es un post-procesado sobre puntuaciones de un modelo entrenado para elección simple; no ha sido entrenado para múltiples respuestas correctas.
- La inferencia calcula cada rama por separado, sin caché de prefijo común, lo que penaliza el rendimiento con listas largas de candidatos y entradas extensas.
- El límite de 1.024 tokens por rama obliga a truncar o rechazar entradas largas; no hay evaluación sistemática en textos extensos ni en tareas de fuentes distintas a las de entrenamiento.
- Riesgo de sobreajuste a las fuentes de entrenamiento: parte de los datos provienen de particiones test de MMLU, ARC, BoolQ, C3, OCNLI, CommonsenseQA, C-Eval y CMMLU, por lo que los resultados publicados no equivalen a rendimiento en benchmarks oficiales.
- Las fuentes de datos tienen condiciones propias; C-Eval se distribuye bajo CC BY-NC-SA 4.0, lo que exige revisar cada licencia antes de un uso comercial, aunque el modelo se publique como Apache-2.0.
- El autor solo ha verificado el entorno en Linux con CUDA y RTX 4060 Laptop; no hay datos de compatibilidad ni rendimiento en otras GPU, sistemas operativos o backends de inferencia.
- El proyecto es un experimento independiente sin afiliación con TypeSafe AI; no se ofrece soporte ni garantías de mantenimiento.
- La capacidad multimodal está en fase experimental: solo se ha probado con ejemplos simples de reconocimiento de color y no cuenta con evaluación independiente de imagen-texto.
- No se han publicado mediciones de sesgo; al tratarse de un scorer entrenado sobre fuentes mayoritariamente en inglés y chino, su comportamiento en otros idiomas no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mx-2026/qwen3.5-2b-candidate-scorer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub: https://github.com/moX1-2/qwen3.5-2b-candidate-scorer
- Model card y notas de publicación: https://github.com/moX1-2/qwen3.5-2b-candidate-scorer/blob/main/docs/%E6%A8%A1%E5%9E%8B%E5%8D%A1.md
- Registro completo del proceso de entrenamiento: https://github.com/moX1-2/qwen3.5-2b-candidate-scorer/blob/main/docs/%E5%85%A8%E6%B5%81%E7%A8%8B%E5%A4%8D%E7%8E%B0.md
- Informe de evaluación: https://github.com/moX1-2/qwen3.5-2b-candidate-scorer/blob/main/result/evaluation-2026-09-25/REPORT.md
- Datos de viabilidad en RTX 4060: https://github.com/moX1-2/qwen3.5-2b-candidate-scorer/blob/main/result/analysis/4060_feasibility.json
- Dataset C-Eval: https://huggingface.co/datasets/ceval/ceval-exam
