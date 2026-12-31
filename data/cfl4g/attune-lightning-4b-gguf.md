# cfl4g/attune-lightning-4b-gguf

## Resumen
Attune Lightning 4B (GGUF) es un ajuste fino LoRA de `h2oai/h2o-lightning-4b` desarrollado por el usuario `cfl4g` para Attune, una aplicación local de grabación de reuniones y transcripción en directo para macOS. El modelo no está pensado como chat de propósito general: resuelve preguntas de decisión de un único token (opciones y sí/no) sobre transcripciones de llamadas en tiempo real, en inglés y danés.

Su función concreta es alimentar las tareas en vivo de Attune a través del endpoint `/v1/systemone` de `llama.cpp`: segmentación y etiquetado de temas, seguimiento de bucles abiertos (preguntas, desacuerdos, puntos aparcados), decisiones, tareas y atribución de responsables, alertas personalizadas, clasificación de postura en siete categorías y atribución de nombres de hablante. La relevancia actual es práctica: demuestra un patrón de destilación desde un modelo profesor abierto de mayor tamaño hacia un decodificador compacto de 4B cuantizado a Q4_K_M (2,74 GB), con el objetivo de ejecutar inteligencia de reuniones completamente en local sobre Apple Silicon.

La versión publicada v3.2 se entrena con indicaciones generadas por los propios constructores de prompt en Rust de Attune, con historial con estado del Live Map, lo que alinea el formato de entrenamiento con el de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `h2oai/h2o-lightning-4b`; detalles completos no disponibles) |
| Parámetros totales | 4B (según el nombre del modelo; recuento sin verificar en el repositorio) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (`max_length=4096` en entrenamiento) |
| Tipos de cuantización | Q4_K_M (imatrix, por defecto) y Q5_K_M (imatrix) |
| Idiomas soportados | Inglés (`en`) y danés (`da`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento
El modelo parte de `h2oai/h2o-lightning-4b` y se ajusta mediante LoRA en BF16 con rango `r=16`, `alpha=32`, tasa de aprendizaje `6e-5`, `pos_weight=1.0` y `label_smoothing=0.05`, durante 2 épocas sobre 16 128 filas de entrenamiento y 2 769 de validación, con `max_length=4096`. Posteriormente se fusiona el adaptador y se cuantiza con imatrix a Q4_K_M.

Los prompts de entrenamiento se exportan directamente desde los constructores de prompt en Rust de Attune, incluyendo historial con estado del Live Map (temas activos, bucles abiertos e ítems de agenda) para que coincida con el formato de ejecución. La versión v3.2 añade datos de entrenamiento en inglés y danés para el Live You coach (`asked_you`, con y sin nombre de usuario configurado, más negativos de dirección directa, grupo abierto y retóricos, y `dateless_commitment`), y amplía los ejemplos de atribución de hablante, cierre de bucles, responsable de acción y alertas etiquetados por un modelo profesor abierto autoalojado (`google/gemma-4-31B-it`, Q8_0). Se mantienen los ejemplos de postura de v2 y un ancla del modelo base para el rol conversacional. No se reporta uso de RLHF ni DPO. El GGUF conserva los metadatos `qwen35.decision.*` y `tokenizer.chat_template.systemone` del GGUF base.

## Capacidades
- Respuesta a preguntas de decisión de un único token (`choice` y `noul`/sí-no) sobre transcripciones de llamadas en vivo.
- Live Map: segmentación de temas, nombrado de temas, detección de bucles abiertos (preguntas, desacuerdos, elementos aparcados), cierres de bucle, seguimiento de agenda, decisiones, tareas, atribución de responsable y detección de cierre de reunión.
- Live Alerts y Labs: condiciones de alerta personalizadas, postura de participante en 7 vías (`neutral`, `supportive`, `curious`, `uncertain`, `skeptical`, `concerned`, `frustrated`), rol conversacional, atribución de nombres de hablante y verificación de recuerdo (*recall*).
- Live You coach: detección de `asked_you` y `dateless_commitment`.
- Soporte bilingüe inglés-danés integrado en el mismo conjunto de tareas.
- No soporta tool calling general, razonamiento multi-paso libre ni generación abierta: no es un modelo de chat de propósito general.

## Casos de uso
- Grabación y análisis de reuniones en local: Attune captura el audio del sistema y el micrófono y consulta al modelo tras cada segmento para construir el mapa de temas, decisiones y tareas sin enviar datos a la nube, algo posible gracias a su tamaño de 2,74 GB en Q4_K_M.
- Segmentación y nombrado de temas en llamadas en vivo: el modelo recibe el historial de temas activos y devuelve una etiqueta de tema única, lo que permite mostrar la agenda real de la reunión mientras ocurre.
- Extracción de tareas con responsable: los ejemplos de atribución de `owner` (100 % en el conjunto de desarrollo EN+DA de v3.2) permiten asociar cada acción comprometida a un participante identificado en la transcripción.
- Detección de bucles abiertos y cierres: identificación de preguntas sin responder, desacuerdos y puntos aparcados, y marcado de cuándo se resuelven, útil para generar un resumen de pendientes al terminar.
- Alertas en tiempo real durante la reunión: condiciones como desviaciones de agenda o compromisos sin fecha, con umbrales de confianza configurables (`0.50 / 0.75 / 0.90`) para ajustar sensibilidad.
- Análisis de postura de participantes: clasificación en siete categorías por turno para detectar resistencia, escepticismo o frustración en negociaciones y sesiones de equipo.
- Coach personal en vivo: avisos al usuario cuando se le pregunta directamente (`asked_you`) o cuando alguien asume un compromiso sin fecha (`dateless_commitment`), con umbral por defecto de 0,72.
- Entornos con restricciones de privacidad: al ejecutarse en `llama-server` sobre Apple Silicon, encaja en flujos donde las transcripciones no pueden salir del dispositivo.

## Benchmarks y rendimiento
Evaluación publicada de v2 frente a v3.2, ambas en Q4_K_M, ejecutada con `llama-server` en Apple Silicon. Liv You coach con `COACH_THRESHOLD = 0.72`; Live Alerts con umbrales `0.50 / 0.75 / 0.90` (menos / normal / más).

Conjunto de desarrollo EN + DA (`dev_en_da_v31_v2.json`):

| Tarea | v2 | v3.2 | Nota |
|---|---|---|---|
| Live Map: `owner` | 33,3 % (2/6) | 100,0 % (6/6) | Mejor en v3.2 |
| Live Map: `closes` | 88,9 % (16/18, F1 0,667) | 100,0 % (18/18, F1 1,000) | Mejor en v3.2 |
| Live Map: `loop` | 81,2 % (26/32, F1 0,727) | 90,6 % (29/32, F1 0,824) | Mejor en v3.2 |
| Live Map: `agenda` | 87,5 % (28/32, F1 0,898) | 93,8 % (30/32, F1 0,941) | Mejor en v3.2 |
| Live Map: `action` | 87,5 % (28/32, F1 0,750) | 90,6 % (29/32, F1 0,800) | Mejor en v3.2 |
| Live Map: `topic` / `decision` / `wrap_up` | 93,8 % / 93,8 % / 100,0 % | 93,8 % / 93,8 % / 100,0 % | Empate |
| Live Map: `agenda_done` | 97,4 % (37/38, 1 fp) | 94,7 % (36/38, 2 fp) | Peor en v3.2 |
| Live Alerts (`normal`, 0,75) | F1 0,833 (5/7, 0 fp) | F1 0,923 (6/7, 0 fp) | Mejor en v3.2 (`more` tiene 1 fp frente a 0 en v2) |
| Live Speaker Names | 80,0 % (8/10, 1 intercambio, 0 fp de terceros) | 80,0 % (8/10, 1 intercambio, 0 fp de terceros) | Empate |
| Live Recall | F1 1,000 (2/2, 0 fp) | F1 1,000 (2/2, 0 fp) | Empate |
| Sentimiento: `stance` | 56,2 % (32 turnos) | 68,8 % (32 turnos) | Mejor en v3.2 |
| Sentimiento: `role` | 59,4 % (32 turnos) | 50,0 % (32 turnos) | Peor en v3.2 |
| Live Coach (`asked_you`, 1 positivo sin nombre) | tp=1, fp=1, fn=0 | tp=0, fp=0, fn=1 | Falso negativo en v3.2 |
| Live Coach (`dateless_commitment`) | tp=1, fp=0, fn=0 | tp=1, fp=0, fn=0 | Empate |

Conjuntos de desarrollo del Live You coach (EN + DA, umbral 0,72):

| Suite | Métrica | v2 | v3.2 |
|---|---|---|---|
| `dev_coach_en_da_v2.json` | `asked_you` | F1 0,717 (P 0,576, R 0,950; tp=19 fp=14 fn=1) | F1 0,872 (P 0,895, R 0,850; tp=17 fp=2 fn=3) |
| `dev_coach_en_da_v2.json` | `dateless_commitment` | F1 0,952 (P 0,909, R 1,000; tp=10 fp=1 fn=0) | F1 0,900 (P 0,900, R 0,900; tp=9 fp=1 fn=1) |
| `dev_coach_en_da` (sin `user_name`) | `asked_you` | F1 0,718 (P 0,560, R 1,000; tp=14 fp=11 fn=0) | F1 0,800 (P 0,909, R 0,714; tp=10 fp=1 fn=4) |
| `dev_coach_en_da` (con `user_name`) | `asked_you` | F1 0,848 (P 0,737, R 1,000; tp=14 fp=5 fn=0) | F1 0,963 (P 1,000, R 0,929; tp=13 fp=0 fn=1) |
| `dev_coach_en_da` (ambos modos) | `dateless_commitment` | F1 0,900 (tp=8 fp=1 fn=0) | F1 1,000 (tp=8 fp=0 fn=0) |

Fixtures de evaluación en vivo (`en-4spk-names-coach.json` + `da-team-sync-names.json`):

| Tarea | v2 | v3.2 | Nota |
|---|---|---|---|
| Live Speaker Names | 90,9 % (10/11, 0 intercambio, 0 fp de terceros) | 100,0 % (11/11, 0 intercambio, 0 fp de terceros) | Mejor en v3.2 |
| Live Alerts (`normal`, 0,75) | F1 0,833 (5/7, 0 fp) | F1 0,923 (6/7, 0 fp) | Mejor en v3.2 (`more` 6/7 frente a 7/7) |
| Live Recall | F1 1,000 (2/2, 0 fp) | F1 1,000 (2/2, 0 fp) | Empate |
| Sentimiento: `stance` (17 turnos) | 70,6 % | 58,8 % | Peor en v3.2 |

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: aproximadamente 2,74 GB para `Q4_K_M` y 3,09 GB para `Q5_K_M`, más el estado de contexto (hasta 4096 tokens).
- GPU recomendadas: no se indican GPU concretas en la información disponible. Las mediciones del autor se realizaron con `llama-server` en Apple Silicon (memoria unificada).
- Cabe en GPU de consumo: por volumen de pesos sería viable en tarjetas con 6-8 GB de VRAM, aunque el autor no publica pruebas en CUDA.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con el endpoint `/v1/systemone`; el repositorio está etiquetado con `endpoints_compatible`. No se menciona compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. El diseño de preguntas de decisión de un único token sugiere decodificación muy corta por consulta, pero no hay cifras publicadas.
- Almacenamiento: 8,6 GB de tamaño total del repositorio, repartidos entre tres archivos GGUF (v3.2 Q4_K_M, v2 Q4_K_M y v2 Q5_K_M).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|---|
| Attune Lightning 4B v3.2 (este) | 4B | 4096 | en, da | Apache 2.0 | GGUF en Hugging Face | Decisiones de un token para inteligencia de reuniones |
| `h2oai/h2o-lightning-4b` (base) | 4B | no disponible | no disponible | no disponible en la información | Hugging Face | Modelo base general de chat |
| Modelos de 4B etiquetados por `google/gemma-4-31B-it` (profesor) | 31B | no disponible | no disponible | no disponible en la información | Q8_0 autoalojado | Profesor usado para etiquetado, no como alternativa desplegable en local |
| Alternativas generalistas de 4B (p. ej. Qwen/Llama 3B-4B) | 3-4B | 8K-128K típicamente | 20+ en algunos casos | diversa | amplia | Chat general; no cubren las tareas de Live Map con un solo token |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para comparar con alternativas; la evaluación publicada es específica de las tareas de Attune.

## Limitaciones y advertencias
- No es un modelo de chat generalista: espera el endpoint `/v1/systemone` de `llama-server` y respuestas de un único token. Usarlo con prompts conversacionales fuera de ese formato producirá resultados no representativos.
- El recuento de parámetros (4B) está sin verificar en el repositorio; no debe inferirse VRAM exacta solo del nombre.
- Cobertura lingüística limitada: solo inglés y danés. No hay datos de rendimiento en castellano u otros idiomas.
- Regresiones documentadas en v3.2 respecto a v2: `agenda_done` baja de 97,4 % a 94,7 %; `role` en sentimiento baja de 59,4 % a 50,0 %; `stance` en los fixtures en vivo baja de 70,6 % a 58,8 %; y se pierde un positivo `asked_you` sin nombre.
- Alta tasa de falsos positivos en `asked_you` sin nombre de usuario en v2 (P 0,560) y cuatro falsos negativos en v3.2 en ese modo, lo que recomienda configurar el nombre de usuario cuando sea posible.
- Riesgo de alucinación en etiquetas: el modelo puede inventar nombres de hablante o responsables no presentes en la transcripción; los umbrales de confianza y la verificación posterior son necesarios en producción.
- Conjuntos de evaluación pequeños (entre 2 y 38 ejemplos por tarea), por lo que las diferencias porcentuales tienen alta varianza y no deben interprestarse como garantías de rendimiento.
- Dependencia de los metadatos `qwen35.decision.*` y `tokenizer.chat_template.systemone` del GGUF base: modificar o recuantizar sin conservarlos puede romper el flujo de Attune.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `h2oai/h2o-lightning-4b`; conviene verificar las condiciones del modelo base antes de redistribuir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cfl4g/attune-lightning-4b-gguf
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Repositorio de Attune: https://github.com/cfl4g/attune
