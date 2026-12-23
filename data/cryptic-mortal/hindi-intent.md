# cryptic-mortal/Hindi-intent

## Resumen

Hindi-intent es un modelo multimodal de detección de intenciones en hindi desarrollado por el usuario de Hugging Face cryptic-mortal, concebido como componente del pipeline de datos del proyecto Syrinx-3B (Inter IIT Tech Meet 15.0, patrocinado por Sarvam). El modelo combina un codificador de texto MuRIL-base-cased con un codificador de audio WavLM-base-plus y características prosódicas extraídas con Praat, fusionando ambas modalidades mediante una capa de gating aprendida. Su salida son siete puntuaciones sigmoideas independientes, una por cada intención: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`.

La relevancia del modelo reside en que resuelve la detección de intención en hindi hablado combinando transcripción y prosodia, algo crítico para detectar, por ejemplo, tono interrogativo que no aparece en el texto sin puntuación. Fue entrenado sobre 28.571 clips del corpus AI4Bharat Rasa Hindi con etiquetas plateadas (silver labels) generadas mediante reglas y análisis de dependencias con Stanza.

Es importante señalar que, según la model card, los pesos del modelo no están publicados en el repositorio: solo se publica el código de entrenamiento. El repositorio ocupa 0.0 GB y no hay descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuRIL text encoder + WavLM/prosody audio MLP, gated fusion, cabeza multi-etiqueta de 7 logits |
| Parametros totales | no disponible (variante fusion ≈ 950 MB por fold) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (transcripción); audio a 16 kHz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | other |
| Formato de pesos | no disponible (los pesos no están publicados) |

## Arquitectura y entrenamiento

El modelo procesa la transcripción sin puntuación con `google/muril-base-cased` (máximo 64 tokens, pooling por media sobre tokens, vector de 768 dimensiones). El audio a 16 kHz se procesa con `microsoft/wavlm-base-plus`, promediando las capas 4 a 8 y aplicando pooling por media sobre el clip completo y sobre el último segundo (768 dimensiones cada uno). A esto se añaden 9 características prosódicas extraídas con Praat y normalizadas z-score por voz: duración, tasa de habla (palabras/s), proporción de segmentos sonoros, mediana de tono, rango de tono, tono final relativo a la mediana, pendiente de tono final, subida de tono final y pendiente de intensidad final (los últimos 0,6 s capturan el tono interrogativo). El vector de audio resultante de 1.545 dimensiones pasa por LayerNorm, Dropout 0.2, una capa Linear de 256 y activación GELU.

La fusión se realiza mediante un gate aprendido: `g = sigmoid(Linear([t, a]))` y `a' = g * a`, de modo que el modelo decide cuánto confiar en el audio. La cabeza final aplica Dropout 0.1 y una capa Linear que produce 7 logits con sigmoideos independientes. Existen tres variantes: `fusion` (texto y audio, ≈ 950 MB por fold), `text` (solo MuRIL) y `audio` (WavLM más MLP de prosodia, 1,6 MB por fold), con 5 checkpoints de validación cruzada por variante (15 archivos en total). El entrenamiento usó los 28.571 clips de AI4Bharat Rasa Hindi (dos locutores, habla de estudio, CC BY 4.0) con etiquetas plateadas: `question` se deriva de la presencia de `?` en la transcripción y las otras seis de reglas en hindi más un análisis de dependencias con Stanza (marcadores de clase cerrada, formas verbales imperativas y de cortesía, `Polarity=Neg`, `Voice=Pass` y formas causativas). No se indica uso de RLHF ni DPO.

## Capacidades

- Detección de intención multi-etiqueta en hindi hablado con 7 cabezas independientes: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`.
- Funcionamiento en tres modos: solo texto (MuRIL), solo audio (WavLM más prosodia) o fusión de ambos con gate aprendido.
- Detección de tono interrogativo a partir de la prosodia final del clip (últimos 0,6 s), incluso cuando la transcripción carece de puntuación.
- Capacidad de combinar múltiples intenciones en una misma emisión (por ejemplo, pregunta y negación simultáneas).
- Ensamblado de 5 folds de validación cruzada por variante.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento agéntico: es un modelo discriminativo de clasificación.

## Casos de uso

- Enrutamiento de consultas en asistentes de voz en hindi: el modelo clasifica cada emisión del usuario como pregunta, petición, negación o confirmación, permitiendo dirigir la conversación al módulo adecuado (búsqueda, ejecución de acción o aclaración) sin depender de puntuación en la transcripción.
- Detección de preguntas en transcripciones sin puntuar: gracias a la prosodia del último tramo del audio, el modelo identifica interrogaciones que un clasificador puramente textual perdería (recall 0.86 frente a 0.50 del signo `?` en una comprobación humana con 75 clips).
- Filtrado y etiquetado de corpus de habla hindi: el modelo puede anotar automáticamente miles de clips de un dataset (como Rasa) con las siete etiquetas de intención, alimentando pipelines de entrenamiento posteriores como el de Syrinx-3B.
- Análisis de llamadas de atención al cliente: clasificar emisiones de clientes en hindi para detectar rechazos, condiciones o peticiones y activar flujos de escalado o registro de incidencias.
- Sistemas de diálogo con control de confirmación: la cabeza `confirmation` (F1 ≥ 0.93 en el conjunto de referencia) permite verificar si el usuario ha asentido antes de ejecutar una acción irreversible.
- Investigación en procesamiento de habla multilingüe: el modelo sirve como referencia para estudiar el efecto de la fusión multimodal texto-audio en tareas de intención en lenguas de bajos recursos.
- Moderación o análisis de contenido: detectar negaciones y condicionales en emisiones para interpretar correctamente el sentido de una respuesta antes de actuar sobre ella.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al conjunto de referencia sintético y a las etiquetas plateadas del entrenamiento original (25 de octubre de 2026). Los checkpoints del repositorio se reentrenaron con el mismo código y ajustes, pero el entrenamiento en GPU no es bit-exacto.

| Metrica | Resultado |
|---|---|
| Macro F1 en conjunto de referencia sintético | ≈ 0.90 (el más alto de los seis sistemas comparados) |
| Mejora sobre modelo MuRIL solo texto | ≈ +0.10 macro F1 (intervalos pareados del 95 % excluyen cero) |
| Mejora sobre reglas por palabras clave | ≈ +0.13 macro F1 |
| Mejora sobre Qwen con prompt directo | ≈ +0.17 macro F1 |
| F1 por intención en conjunto de referencia | 0.79 a 1.00; ≥ 0.93 en `question`, `confirmation`, `negation` y `causative_passive` |
| AUC out-of-fold frente a etiquetas plateadas | 0.97 a 1.00 en todas las cabezas |
| AUC del modelo solo audio en `question` | 0.974 |
| Recall de `question` en comprobación humana (75 clips, un oyente) | 0.86 (fusión) frente a 0.50 del `?` en transcripción |

## Requisitos de hardware

- VRAM estimada para la variante `fusion`: aproximadamente 950 MB por fold en precisión de entrenamiento; en inferencia con cuantización no se especifica. La variante `audio` ocupa 1,6 MB por fold y la variante `text` corresponde al tamaño de MuRIL-base-cased (no indicado).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, la variante `fusion` cabe en cualquier GPU consumer con al menos 2-3 GB de VRAM libre (por ejemplo, RTX 3060 o superior).
- Cabe en GPU consumer: sí, previsiblemente, dado que el checkpoint de fusión ronda los 950 MB.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no son aplicables directamente a un clasificador multimodal de este tipo; requeriría un servidor PyTorch propio).
- Latencia y throughput: no disponibles.

Advertencia: los pesos no están publicados, por lo que estos requisitos son estimaciones basadas en el tamaño declarado y no permiten un despliegue real sin acceso a los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi-intent (fusion) | ≈ 950 MB por fold (no detallado) | 64 tokens texto; audio 16 kHz | Macro F1 ≈ 0.90 en referencia sintética | other | Pesos no publicados |
| MuRIL-base-cased (solo texto, base del modelo) | no disponible | 512 tokens (típico de BERT-base) | ≈ 0.10 macro F1 por debajo de la fusión según la model card | Apache 2.0 (no confirmado en la información) | Público en Hugging Face |
| WavLM-base-plus (solo audio, base del modelo) | no disponible | audio 16 kHz | AUC 0.974 en `question` como modelo solo audio | MIT (no confirmado en la información) | Público en Hugging Face |
| Qwen con prompt directo | no disponible | no disponible | ≈ 0.17 macro F1 por debajo de la fusión | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos del modelo no están publicados en el repositorio; solo se ofrece el código de entrenamiento, por lo que no es posible utilizarlo directamente sin reentrenar.
- Las etiquetas de entrenamiento son plateadas (generadas por reglas y Stanza), no anotaciones humanas, lo que introduce sesgo en la definición de cada intención.
- El conjunto de evaluación principal es sintético; los resultados en habla real no están validados más allá de la comprobación humana de 75 clips para `question`.
- El modelo solo cubre hindi y está entrenado con dos locutores de habla de estudio (Rasa), por lo que su generalización a otros acentos, ruido ambiental o habla espontánea es incierta.
- La longitud de contexto textual está limitada a 64 tokens, insuficiente para emisiones largas.
- La licencia es "other" sin términos detallados en la información disponible; debe revisarse antes de cualquier uso comercial.
- Las clases están desbalanceadas (`refusal` tiene solo 105 positivos frente a 4.156 de `negation`), lo que puede afectar la fiabilidad en intenciones poco frecuentes.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de mantenimiento o soporte de la comunidad.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí existe riesgo de falsos positivos y negativos en las cabezas con menos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cryptic-mortal/Hindi-intent
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Modelo base de texto: https://huggingface.co/google/muril-base-cased
- Modelo base de audio: https://huggingface.co/microsoft/wavlm-base-plus
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/Rasa
