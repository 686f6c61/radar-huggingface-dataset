# jun-axi-2024/rsi-o-jev-9b

## Resumen

RSI O JEV 9B es un modelo de decisión tipada derivado por ajuste fino (fine-tuning) del backbone Qwen3.5-9B, publicado por el usuario jun-axi-2024 bajo licencia Apache-2.0. No es un modelo generativo de propósito general, sino un clasificador conversacional especializado en emitir decisiones tipadas: elecciones categóricas, probabilidades de condición positiva y juicios numéricos discretos, todo ello a través de la interfaz nativa del paquete Qev 0.1.4 que se distribuye junto al checkpoint.

El modelo conserva la atención causal original de Qwen3.5-9B sin parcheo bidireccional ni bucles de capas repetidas. El ajuste fino se aplicó sobre el modelo de texto completo con una función de pérdida combinada de entropía cruzada y pérdida de Brier sumada, manteniendo congelado el codificador visual. El resultado es un checkpoint de 9.409.813.744 parámetros almacenado en formato safetensors, con un tamaño de repositorio de 18,8 GB.

Es relevante para quienes necesitan extraer decisiones estructuradas y calibradas (probabilidades sin redondear) a partir de texto e imagen, en lugar de texto libre. La model card reporta dos evaluaciones históricas separadas: un índice de decisión textual de 57,26 y uno visual de 68,80, ambas sobre la edición 0.3 del protocolo nativo. El modelo no cuenta con descargas ni datos de idiomas declarados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5-9B) con atención causal preservada, sin parcheo bidireccional |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, y mantiene la atención causal original sin modificaciones estructurales. Se realizó un ajuste fino del modelo de texto completo con una función de pérdida que combina entropía cruzada y pérdida de Brier sumada, una elección coherente con la producción de probabilidades calibradas para decisiones. El codificador visual se mantuvo congelado durante el entrenamiento, de modo que las capacidades de imagen provienen del backbone sin reentrenamiento.

La mezcla de entrenamiento preparada consta de 1.199.692 registros Lemon y 44.368 registros de juicio de imagen OneJev, sumando 1.244.060 registros totales. La inferencia se delega en la referencia Qev 0.1.4 incluida en el directorio `inference/`, que usa ramas secuenciales, `debias=1` y temperatura de calibración 1. El entorno probado es Python 3.10, PyTorch 2.7.1+cu128 y Transformers 5.17.0, con versiones exactas en `inference/requirements-tested.txt`.

## Capacidades

- Decisiones categóricas tipadas: devuelve la clave original del candidato y un diccionario completo de probabilidades normalizadas.
- Probabilidad de condición positiva (`noul`): emite la probabilidad de que se cumpla una condición dada.
- Juicios numéricos discretos: la función `score` del wrapper calcula la esperanza sobre niveles `0..N-1`.
- Probabilidades nativas sin redondear, aptas para umbrales y calibración aguas abajo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con codificador visual congelado.
- Conversacional: el modelo está etiquetado como conversational y acepta peticiones con `state` y una `question` tipada.
- No se documentan tool calling, function calling, modo thinking ni soporte de audio en la información disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el estado de la conversación y una pregunta tipada con candidatos (por ejemplo, categorías de incidencia) y devuelve la clave elegida junto con la distribución de probabilidad completa, lo que permite enrutar con umbrales de confianza.
- Moderación de contenido con imagen: usando la ruta visual con codificador congelado, se puede plantear una decisión categórica sobre una imagen y obtener probabilidades calibradas para revisión humana.
- Encuestas y etiquetado asistido: la salida de probabilidades normalizadas permite agregar anotaciones con incertidumbre en lugar de etiquetas duras, útil en pipelines de anotación.
- Evaluación de riesgo binario: mediante la probabilidad de condición positiva (`noul`) se puede estimar la probabilidad de que un ítem cumpla una condición definida, integrándolo en un sistema de scoring.
- Puntuación ordinal: con la función `score` sobre niveles `0..N-1` se obtiene una expectativa numérica para escalas tipo Likert o niveles de severidad.
- Investigación en calibración: el uso de pérdida de Brier y la emisión de probabilidades sin redondear hacen del modelo un banco de pruebas para estudiar calibración de decisiones en modelos de lenguaje.
- Automatización de triaje en pipelines internos: al ejecutarse con la referencia Qev incluida y un entorno CUDA compatible, puede desplegarse como servicio de decisión con preguntas tipadas predefinidas.

## Benchmarks y rendimiento

| Evaluacion | Puntuacion |
|---|---:|
| Text Decision Index, edicion publica 0.3 | 57,26 |
| Vision Decision Index, edicion 0.3 | 68,80 |

Las dos evaluaciones son independientes y no se combinan en una puntuación única según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,41 mil millones de parámetros en safetensors, el checkpoint completo en precisión nativa ronda los 18,8 GB, por lo que se requiere una GPU con al menos esa capacidad para cargarlo sin cuantizar.
- GPU recomendadas: no disponibles en la información proporcionada; el stack probado usa PyTorch 2.7.1+cu128, lo que implica CUDA.
- Cabe en GPU de consumo: no confirmado; un checkpoint de ~18,8 GB no cabe en GPUs de 8-12 GB sin cuantización, y no se publican variantes cuantizadas.
- Opciones de despliegue: la referencia nativa Qev 0.1.4 incluida en `inference/`, ejecutable con `python inference/run_example.py --model-dir <snapshot>`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el consumo de memoria y el tiempo de ejecución dependen de la longitud de entrada y del número de preguntas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RSI O JEV 9B | 9,41 B | no disponible | Decision tipada (texto e imagen) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B (base) | ~9 B | no disponible | Generacion de proposito general | no disponible en esta ficha | Hugging Face |
| Alternativas de clasificacion dedicada | no disponible | no disponible | Clasificacion | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un generador de texto libre; su uso previsto es la interfaz de decisión tipada de Qev, y emplearlo fuera de ese protocolo puede dar resultados no representativos.
- Sin datos de idiomas declarados: se desconoce el soporte multilingüe real y el comportamiento en castellano.
- Longitud de contexto no documentada: no se puede garantizar el manejo de estados largos.
- Riesgo de alucinación y sesgo: no evaluado en la información disponible; al ser un fine-tuning sobre Qwen3.5-9B, hereda los sesgos del backbone, que no se detallan.
- Codificador visual congelado: las capacidades de imagen no se reentrenaron, por lo que su calidad depende íntegramente del backbone.
- Licencia Apache-2.0 permite uso comercial, pero el código Qev incluido conserva su propia licencia Apache-2.0 en `inference/LICENSE`; conviene revisar ambas.
- El checkpoint tiene 0 descargas y 1 like, sin validación comunitaria; la integridad se puede verificar con el SHA256 `251a15a88ea43096b035b8b924d38ca87e31aa8064105556fa0de42f8fc64c3c` y con `release_manifest.json`.
- Dependencia de un stack concreto (Python 3.10, PyTorch 2.7.1+cu128, Transformers 5.17.0): versiones distintas pueden romper la referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jun-axi-2024/rsi-o-jev-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia Qev incluida en el repositorio: directorio `inference/` del snapshot (sin URL externa en la información disponible)
