# Brutalsky111/Snapjudge

## Resumen

SnapJudge es un modelo de clasificación de texto y toma de decisiones no autorregresivo desarrollado por el usuario Brutalsky111. Se construye sobre ModernBERT-base de Answer.AI y añade una cabeza de decisión entrenada desde cero, lo que da un total de aproximadamente 164 millones de parámetros. Su propósito es responder preguntas tipadas sobre estados de juego (tres en raya, serpiente y Temple Run) devolviendo opciones concretas con probabilidades calibradas en un único paso hacia delante, sin generar texto libre.

El modelo aborda un problema específico: la evaluación rápida y calibrada de decisiones en entornos de juego representados como texto o JSON. En lugar de producir una secuencia autoregresiva que haya que parsear, SnapJudge puntúa cada opción candidata mediante marcadores dedicados y aplica softmax por pregunta. Esto elimina la posibilidad de alucinación textual y reduce la latencia, con tiempos de aproximadamente 36-38 ms en una Tesla T4 en fp16 para tres preguntas sobre un mismo estado.

Es relevante para desarrolladores que investigan agentes ligeros, routing de decisiones o modelos de "sistema 1" con calibración probabilística. Su entrenamiento combina preentrenamiento supervisado con etiquetas de solucionadores exactos y un ajuste fino mediante RLCD (aprendizaje por refuerzo contra reglas de puntuación estrictamente propias), una técnica inspirada en el modelo Laya de Convai Innovations. La licencia Apache 2.0 y el formato safetensors facilitan su integración y reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (bidireccional, encoder) + cabeza de decisión propia (2 capas transformer, scorer con marcadores de opción, act head) |
| Parámetros totales | 163.983.622 (~165M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (head_max_len = 128) |
| Tipos de cuantización | No disponible (pesos en safetensors; se menciona fp16 en benchmarks) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SnapJudge parte de ModernBERT-base (149M parámetros), un encoder bidireccional, y lo fine-tunea completamente. Sobre él se añade una cabeza de decisión entrenada desde cero con dos capas transformer, un scorer que puntúa cada opción en su propio token `[MASK]` y una cabeza de acción. El formato de entrada es `[CLS] <type> instructions [SEP] [MASK] opt0 [MASK] opt1 … [SEP] state [SEP]`, de modo que cada opción recibe una puntuación independiente y se normaliza por pregunta. Esta estructura permite añadir nuevos esquemas de decisión sin reentrenar el backbone.

El entrenamiento se desarrolla en tres fases. Primero, un preentrenamiento supervisado con entropía cruzada durante 3 épocas sobre 5.400 partidas sintéticas (16.200 decisiones tipadas) con etiquetas de solucionadores exactos: minimax para tres en raya, colisión y distancia Manhattan a la comida para serpiente, y una tabla de obstáculos para Temple Run. Después, un ajuste fino RLCD de 2 épocas con ruido gaussiano de media cero sobre los logits para exploración y una recompensa basada en log score, 0,5 por spherical y RPS para preguntas ordinales, con anclaje de entropía cruzada. Finalmente, se ajusta una temperatura por combinación de tipo de pregunta y número de opciones sobre datos reservados para calibrar las probabilidades.

## Capacidades

- Clasificación de decisiones en tres juegos: tres en raya, serpiente y Temple Run, a partir de estados en texto o JSON.
- Primitiva `choice`: devuelve la etiqueta principal, las probabilidades por opción y la confianza (por ejemplo, `next_move` con 9 celdas, `direction` con 4, `action` con 5).
- Primitiva `score`: devuelve el nivel ordinal esperado y su distribución (por ejemplo, `danger`, `risk`, `urgency` con 3 niveles cada uno).
- Primitiva `noul`: devuelve P(true) calibrada para preguntas booleanas como `must_block`, `will_die` o `game_over_soon`.
- Routing automático de juego mediante `GameRouter`, que detecta el juego y explica la decisión en `res["routing"]`.
- Predicción por lotes (`predict_batch`) con resultados idénticos en argmax a `predict()` y diferencias dentro del redondeo fp16.
- Validación estricta de preguntas mal formadas, que lanza `ValueError` indicando la pregunta afectada.
- Servidor HTTP integrado (`serve.py`) con endpoint `POST /v1/systemone` que acepta `{state, questions}`.
- No genera texto libre, por lo que no hay parsing ni alucinación textual en la salida.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Evaluación de agentes de juego en investigación: el modelo permite comparar políticas de decisión sobre estados sintéticos con etiquetas exactas de minimax, colisión o tabla de obstáculos, sirviendo como referencia rápida en experimentos de RL.
- Routing de decisiones en pipelines de agentes: `GameRouter` detecta el juego y dirige la consulta al agente adecuado, lo que facilita integrar SnapJudge como componente de enrutamiento en sistemas multiagente con estados heterogéneos.
- Prototipado de "sistema 1" para robótica o simulación: al responder en un único paso hacia delante con latencias de ~14 ms por estado en lote sobre T4, encaja en bucles de control que requieren decisiones rápidas y calibradas.
- Servicio de inferencia ligero: el servidor integrado con endpoint `/v1/systemone` permite desplegar el modelo como microservicio de scoring de decisiones sin dependencias de generación de texto.
- Benchmark de calibración probabilística: con ECE de 0,049 en estricto y 0,096 en tie-aware, el modelo sirve como caso de estudio para evaluar técnicas RLCD y ajuste de temperatura en tareas de clasificación con opciones múltiples.
- Educación y demostración de RLCD: el repositorio incluye `bench.py`, `play_ttt.py` y scripts de generación de datos, lo que permite reproducir el entrenamiento y las curvas de calibración en entornos docentes.
- Validación de esquemas de decisión nuevos: gracias a los marcadores de opción, se pueden definir preguntas con distinto número de opciones sin reentrenar el backbone, útil para prototipar interfaces de decisión personalizadas.

## Benchmarks y rendimiento

Datos de la model card sobre 600 partidas reservadas y 1.800 decisiones, en Tesla T4:

| Juego | Precisión estricta | Re-check tie-aware |
|---|---|---|
| Temple Run (action/urgency/over) | 1.000 | 1.000 |
| Serpiente (direction/risk/trapped) | 0.939 | 0.998 |
| Tres en raya (move/danger/block) | 0.772 | 0.848 |
| Global | 0.905, ECE 0.049 | 0.949, ECE 0.096 |

Curva de entrenamiento reportada: 0.824 → 0.862 → 0.876 (CE) → 0.882 → 0.905 (RLCD); ECE de 0.060 a 0.042 tras la primera época RLCD.

Latencia en Tesla T4 con fp16:

| Llamada | Latencia |
|---|---|
| 3 preguntas, un estado (caliente) | ~36–38 ms (p50) |
| 10 estados en lote (30 preguntas, un forward pass) | ~141 ms total (~14 ms/estado) |
| Primera llamada (fría, calentamiento CUDA) | ~700 ms, una sola vez |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,7 GB en safetensors; en fp16 se estima alrededor de 0,33 GB de pesos, más overhead de activaciones y contexto, por lo que cabe holgadamente en GPUs de 4 GB o superiores.
- GPU recomendadas: Tesla T4 (referencia de los benchmarks), así como cualquier GPU consumer moderna con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU para inferencia puntual, aunque sin datos de latencia publicados.
- Opciones de despliegue: el repositorio incluye `serve.py` con endpoint HTTP; al ser un modelo safetensors de transformers, puede servirse con vLLM o TGI si se adapta la cabeza de decisión, aunque no se documenta soporte nativo. No se menciona soporte para llama.cpp ni Ollama.
- Latencia y throughput: ~36–38 ms p50 para 3 preguntas sobre un estado en T4 fp16; ~14 ms por estado en lotes de 10; calentamiento inicial de ~700 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapJudge | ~165M | 256 tokens | Clasificación de decisiones en juegos | Apache 2.0 | Hugging Face (Brutalsky111/Snapjudge) |
| convaiinnovations/laya | No disponible | No disponible | Toma de decisiones con RLCD | No disponible | Hugging Face |
| ModernBERT-base | 149M | 8.192 tokens (modelo base) | Codificación de texto general | Apache 2.0 | Hugging Face (answerdotai/ModernBERT-base) |

SnapJudge se inspira directamente en Laya, del que hereda la familia de arquitectura (encoder + scorer con marcadores + act head) y el principio RLCD. Frente a ModernBERT-base, del que reutiliza el backbone, SnapJudge añade la cabeza de decisión y reduce el contexto a 256 tokens para centrarse en estados de juego compactos. No se dispone de datos de benchmarks de Laya en la información proporcionada para comparar rendimiento.

## Limitaciones y advertencias

- Las etiquetas provienen de solucionadores exactos sobre posiciones sintéticas; las distribuciones de juego humano diferirán, por lo que se recomienda ajustar fino con logs propios antes de confiar en un despliegue real.
- La cabeza de elección de 9 vías en tres en raya (0,77 de precisión estricta) es la más débil; los errores se concentran en finales de tablero estrecho.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El contexto está limitado a 256 tokens, insuficiente para estados de juego extensos o historiales largos.
- Al ser un modelo de clasificación y no generativo, no puede producir explicaciones en texto libre ni razonamiento en cadena; su salida es siempre una etiqueta con probabilidades.
- Riesgo de alucinación textual nulo por diseño, pero riesgo de calibración deficiente fuera de la distribución de los juegos entrenados (tres en raya, serpiente y Temple Run).
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor; el modelo tiene 0 descargas y 3 likes en el momento de la ficha, lo que indica escasa validación comunitaria.
- El rendimiento reportado se ha medido en T4 con fp16; no hay datos de latencia en CPU ni en otras GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Brutalsky111/Snapjudge
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo inspirador Laya: https://huggingface.co/convaiinnovations/laya
