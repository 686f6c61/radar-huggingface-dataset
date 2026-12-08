# Elenagilarte/ecc-flashcards-qwen2.5-0.5b

## Resumen

ECC-Flashcards es un ajuste fino del modelo Qwen2.5-0.5B-Instruct orientado a la generación de tarjetas de estudio (flashcards) para la asignatura de Componentes y Circuitos Electrónicos (ECC). Lo desarrollan Elena Gilarte Álvarez y Egoitz Aguirregoitia López como proyecto final de la micro-credencial «Más allá de ChatGPT» de la UC3M en 2026. El modelo resuelve dos tareas concretas: convertir un texto técnico en una pregunta con respuesta copiada literalmente del texto, y resolver ejercicios numéricos de fórmulas escribiendo fórmula, operación y resultado.

Se trata de un transformer decoder-only de arquitectura Qwen2 con 24 capas y 494 millones de parámetros, derivado del modelo base Qwen2.5-0.5B-Instruct mediante LoRA fusionado en los pesos. La ventana de contexto heredada del modelo base es de 32.768 tokens, aunque el entrenamiento se limita a pasajes de menos de 350 tokens. El modelo está entrenado exclusivamente en inglés y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en el enfoque de diseño: en lugar de confiar en la aritmética interna de un modelo de 0,5 B, el sistema delega el cálculo en una herramienta Python externa y el modelo solo redacta la operación. Esta separación permite alcanzar un 100% de acierto en ejercicios con plantillas vistas cuando se evalúa la operación con Python, frente al 46% de acierto si se confía en el número que escribe el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, 24 capas) |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; entrenamiento con pasajes < 350 tokens) |
| Tipos de cuantización | 8-bit y 4-bit evaluados por los autores; no se especifican formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen2, con 24 capas y 494 M de parámetros, que parte de Qwen2.5-0.5B-Instruct y aplica un ajuste fino supervisado (SFT) con LoRA en dos fases, fusionando después los adaptadores en los pesos. La plantilla de chat es ChatML con un único mensaje de sistema para ambas tareas; la instrucción del usuario selecciona la tarea. El cálculo de la pérdida se restringe únicamente a la respuesta (etiquetas del prompt a -100).

Los datos de entrenamiento combinan tres fuentes. Para teoría se usa SQuAD (Rajpurkar et al., CC BY-SA 4.0): 2.500 pasajes de entrenamiento y 200 de validación del split `train`, con una pregunta humana por pasaje, descartando pasajes de más de 350 tokens. Se añaden 72 flashcards de teoría ECC sobre 56 párrafos escritos por los autores (vistos tres veces) y 30 párrafos de test nunca usados en entrenamiento. Para fórmulas se generan 1.600 ejercicios a partir de 20 fórmulas de la hoja de fórmulas ECC (componentes pasivos, circuitos RC, rectificadores, regulador Zener, fotones, fotodiodos, potencia óptica y enlaces, BJT y MOSFET), con tres redacciones por fórmula y valores realistas (serie E12); cada ejercicio se verifica evaluando la operación objetivo contra un cálculo independiente en unidades SI.

Los hiperparámetros son LoRA con r=16, alpha=32, dropout 0,05 sobre q/k/v/o/gate/up/down, una época por fase, micro-batch 2 con 4 pasos de acumulación (efectivo 8), lr 0,0002 con 20 pasos de warm-up y decaimiento lineal, clipping de gradiente 1,0, fp16 mixto y semilla 0. El entrenamiento se realizó en una Tesla T4 en Google Colab: 8 minutos la fase 1 y 6 minutos la fase 2. La pérdida de validación pasó de 1,560 a 1,014 en la fase 1 y de 1,660 a 0,375 en la fase 2.

## Capacidades

- Generación de flashcards de teoría: a partir de un texto en inglés produce una pregunta y una respuesta copiada literalmente del texto, lo que reduce la invención de hechos.
- Resolución de ejercicios de fórmulas: redacta `Formula`, `Operation` y `Answer`, con la operación pensada para ser evaluada externamente por Python.
- Tool calling implícito: el diseño asume que la operación se evalúa con una herramienta Python externa, ya que la aritmética mental del modelo de 0,5 B no es fiable.
- Soporte de conversación multi-turno mediante la plantilla ChatML heredada del modelo base.
- Capacidades multilingües: limitadas al inglés, idioma de entrenamiento.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).
- No está diseñado para preguntas abiertas del tipo «¿por qué…?» ni para razonamiento libre.

## Casos de uso

- Generación de material de estudio para asignaturas técnicas: el modelo convierte apuntes en inglés sobre componentes electrónicos en pares pregunta-respuesta listos para repasar, con la ventaja de que la respuesta se extrae literalmente del texto y no se inventa.
- Verificación de ejercicios de circuitos con calculadora externa: el alumno introduce un enunciado numérico, el modelo redacta la fórmula y la operación, y un script Python evalúa la operación para obtener el resultado fiable; es adecuado porque separa el razonamiento simbólico del cálculo.
- Autoevaluación guiada en plataformas educativas: integrado en un cuaderno Jupyter o en un pipeline de generación de cuestionarios, permite crear baterías de flashcards a partir de temarios de electrónica.
- Asistente de repaso en inglés técnico: útil para estudiantes que preparan asignaturas de electrónica en inglés y necesitan practicar vocabulario y relaciones causa-efecto presentes en el texto.
- Prototipado rápido de asistentes educativos de bajo coste: al caber en una GPU consumer y entrenarse en una T4 en menos de 15 minutos, sirve como base para experimentar con ajuste fino de modelos pequeños en dominios acotados.
- Generación de ejercicios con plantillas controladas: a partir de las 20 fórmulas de la hoja ECC, se pueden producir variantes con valores realistas para prácticas de laboratorio, siempre que se validen con la herramienta Python.

## Benchmarks y rendimiento

Los autores publican una evaluación con generación greedy sobre cuatro conjuntos de test: 100 pasajes SQuAD no vistos, 30 párrafos de teoría ECC escritos por los autores, 200 ejercicios de fórmulas con plantillas vistas y valores nuevos, y 30 ejercicios de 2 plantillas nunca vistas (CMRR en dB y efecto Miller).

| Métrica | Baseline | Fase 1 (teoría) | Fase 2 (fórmulas) | 8-bit | 4-bit |
|---|---|---|---|---|---|
| Teoría válida · SQuAD | 5% | 81% | 85% | 89% | 82% |
| Teoría válida · ECC | 7% | 77% | 70% | 70% | 73% |
| Teoría respondible · SQuAD | 14% | 60% | 58% | — | — |
| Fórmulas correctas · modelo | 0% | 0% | 46% | 46% | 34% |
| Fórmulas correctas · herramienta | 0% | 0% | 100% | 100% | 84% |
| Fórmulas OOD correctas · modelo | 0% | 0% | 0% | 0% | 0% |
| Fórmulas OOD correctas · herramienta | 0% | 0% | 3% | 3% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los 494 M de parámetros, más overhead de activaciones y contexto.
- VRAM estimada en 8-bit: aproximadamente 0,5-0,7 GB; en 4-bit, alrededor de 0,3-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; una Tesla T4, RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe holgadamente en GPU consumer, incluidas tarjetas de gama de entrada y portátiles.
- Opciones de despliegue: transformers con pipeline de text-generation, text-generation-inference (TGI) y endpoints compatibles; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no se han publicado mediciones específicas en la información disponible; el entrenamiento en una T4 sugiere que la inferencia es rápida para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ECC-Flashcards (este) | 494 M | 32.768 | Apache 2.0 | Ajuste fino educativo para flashcards y fórmulas ECC |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Apache 2.0 | Modelo base generalista de instrucciones |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Apache 2.0 | Modelo generalista de mayor tamaño, sin ajuste educativo |
| SmolLM2-360M-Instruct | 360 M | 8.192 | Apache 2.0 | Modelo pequeño generalista para instrucciones |

La comparación con alternativas de la misma categoría se limita a los datos de parámetros, contexto y licencia; no se dispone de resultados de benchmarks comparables publicados en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado en inglés; no soporta castellano ni otros idiomas de forma fiable.
- La aritmética interna es poco fiable: el 46% de acierto en fórmulas vistas y el 0% en plantillas fuera de distribución obligan a evaluar la operación con Python y no a confiar en el número de `Answer`.
- Generalización limitada a las 20 plantillas de fórmulas de entrenamiento; con plantillas nuevas el acierto cae al 0-3%.
- Las respuestas de teoría son siempre un fragmento literal del texto, por lo que no sirven para preguntas abiertas o de razonamiento causal.
- Riesgo de alucinación en contextos fuera de dominio o cuando el texto de entrada no contiene la respuesta; la métrica de «teoría respondible» es del 58-60% en SQuAD.
- No debe usarse para calificación automática de estudiantes ni como fuente de conocimiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset SQuAD (CC BY-SA 4.0) imponen sus propias condiciones de atribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación externa de la comunidad.
- La cuantización a 4-bit degrada el acierto con herramienta del 100% al 84%, un caveat relevante si se despliega en entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elenagilarte/ecc-flashcards-qwen2.5-0.5b
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Cuaderno de entrenamiento: https://huggingface.co/Elenagilarte/ecc-flashcards-qwen2.5-0.5b/blob/main/ECC_Flashcards.ipynb
