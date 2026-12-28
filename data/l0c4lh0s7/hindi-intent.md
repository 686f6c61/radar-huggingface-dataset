# l0c4lh0s7/Hindi-intent

## Resumen

Hindi-intent es un sistema de clasificación multietiqueta de intenciones para hindi hablado, desarrollado por el usuario l0c4lh0s7 como componente del pipeline de datos de Syrinx-3B. El modelo detecta siete intenciones independientes —`question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`— a partir de la transcripción, del audio o de ambos mediante una capa de fusión con compuerta aprendida. Combina el encoder de texto `google/muril-base-cased` con `microsoft/wavlm-base-plus` y rasgos prosódicos extraídos con Praat.

La relevancia del enfoque radica en el uso de prosodia para detectar entonación interrogativa: la compuerta de fusión decide cuánto peso dar a la señal acústica frente a la textual, lo que resulta útil en hindi, donde la puntuación de la transcripción puede no reflejar la intención real. El modelo se entrenó sobre 28.571 clips del corpus AI4Bharat Rasa Hindi con etiquetas plateadas generadas por reglas y análisis de dependencias.

Es importante señalar que este repositorio publica únicamente código de entrenamiento y documentación: los pesos no están disponibles. Las instrucciones de carga que aparecen en la model card requieren ese artefacto no publicado, por lo que el modelo no puede ejecutarse tal cual se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto MuRIL-base-cased + MLP de audio sobre WavLM-base-plus y prosodia Praat (9 rasgos), con capa de fusión con compuerta y cabeza de 7 logits con sigmoides independientes |
| Parametros totales | No disponible (variante fusion de aproximadamente 950 MB por fold; variante audio de 1,6 MB por fold y variante text basada en MuRIL-base-cased) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como contexto generativo; la entrada de texto está limitada a 64 tokens y el audio a 16 kHz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | other |
| Formato de pesos | No disponible: los pesos no están publicados en este repositorio; la librería declarada es pytorch |

## Arquitectura y entrenamiento

El modelo procesa dos modalidades en paralelo. La transcripción sin puntuación pasa por MuRIL-base-cased con un máximo de 64 tokens y se resume mediante el promedio de sus representaciones (768 dimensiones). El audio a 16 kHz se procesa con WavLM-base-plus promediando las capas 4 a 8 y calculando la media sobre el clip completo (768) y sobre el último segundo (768). A esto se añaden nueve rasgos prosódicos de Praat normalizados por voz: duración, tasa de habla en palabras por segundo, proporción de sonido sonoro, mediana y rango de tono, tono final relativo a la mediana, pendiente y ascenso final de tono y pendiente final de intensidad. Esa concatenación de 1.545 dimensiones pasa por LayerNorm, dropout 0,2, una capa lineal a 256 y activación GELU.

La fusión aplica una compuerta `g = sigmoid(Linear([t, a]))` que modula la representación de audio antes de concatenarla con la textual. La cabeza final aplica dropout 0,1 y una capa lineal a 7 logits, con una sigmoide independiente por intención para permitir coocurrencia. Se entrenaron tres variantes (`fusion`, `text` y `audio`) con cinco folds de validación cruzada cada una, es decir, 15 checkpoints.

Los datos de entrenamiento son los 28.571 clips de AI4Bharat Rasa Hindi (dos voces, habla de estudio, licencia CC BY 4.0). Las etiquetas son plateadas: `question` se deriva de la presencia de signo de interrogación en la transcripción y las otras seis de reglas en hindi más un análisis de dependencias de Stanza, cubriendo marcadores cerrados (नहीं / मत, अगर…तो, नहीं चाहिए, हाँ जी), formas verbales imperativas y de cortesía, `Polarity=Neg`, `Voice=Pass` y formas causativas.

## Capacidades

- Clasificación multietiqueta de siete intenciones en una sola pasada: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`.
- Funcionamiento en tres modos: solo texto con MuRIL, solo audio con WavLM y prosodia, o fusión multimodal con compuerta aprendida.
- Detección de entonación interrogativa a partir de prosodia centrada en los últimos 0,6 segundos del clip, complementando una transcripción sin puntuación.
- Inferencia con un ensemble de cinco folds por variante.
- Soporte de coocurrencia de intenciones mediante salidas sigmoideas independientes.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso: es un modelo discriminativo de clasificación.

## Casos de uso

- Enrutado de llamadas de atención al cliente: clasificar cada intervención en hindi por intención (petición, queja como negación, confirmación) para dirigirla al agente o flujo adecuado, usando la salida multietiqueta para capturar turnos con varias intenciones.
- Transcripción asistida con restitución de puntuación: aprovechar la detección de `question` basada en audio para insertar signos de interrogación en transcripciones automáticas que carecen de ellos.
- Limpieza y etiquetado de corpus de voz hindi: filtrar segmentos de rechazo o condicionales antes de entrenar modelos conversacionales, mediante la variante solo texto cuando no hay audio.
- Detección de confirmaciones y negaciones en sistemas de diálogo de voz: usar los heads `confirmation` y `negation` para validar respuestas sí/no en flujos de reserva o verificación de identidad.
- Análisis de intención en investigación lingüística del hindi: estudiar la distribución de construcciones causativas, pasivas y condicionales en habla de estudio con las etiquetas del modelo como preanotación.
- Análisis de prosodia en preguntas: emplear la variante solo audio (1,6 MB por fold) como detector ligero de tono interrogativo en dispositivos con recursos limitados, sin necesidad de transcripción.
- Preprocesado de pipelines de datos para modelos de lenguaje: usar la clasificación como etapa de anotación dentro de un pipeline mayor, tal como se plantea en su uso previsto para Syrinx-3B, siempre que se obtengan los pesos.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Macro F1 en conjunto sintético de referencia (fusion) | Aproximadamente 0,90 |
| Mejora sobre MuRIL solo texto | Aproximadamente +0,10 macro F1 (intervalos del 95 % emparejados que excluyen cero) |
| Mejora sobre reglas por palabras clave | Aproximadamente +0,13 macro F1 |
| Mejora sobre Qwen con prompt directo | Aproximadamente +0,17 macro F1 |
| Rango de F1 por intención en el conjunto de referencia | 0,79 a 1,00 |
| Intenciones con F1 igual o superior a 0,93 | `question`, `confirmation`, `negation`, `causative_passive` |
| AUC out-of-fold frente a etiquetas plateadas | 0,97 a 1,00 en todos los heads |
| AUC de la variante solo audio en `question` | 0,974 |
| Recuerdo en `question` (prueba humana, 75 clips) | 0,86 para la fusión frente a 0,50 para el signo `?` de la transcripción |

Los datos comparativos de la sección de benchmarks proceden de una ejecución original de entrenamiento del 25 de octubre de 2026 citada en la model card; los checkpoints del repositorio se reentrenaron con el mismo código y ajustes, y el entrenamiento en GPU no es bit-exacto. Los pesos no están publicados, por lo que los resultados no son reproducibles directamente por terceros a partir del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, la variante `fusion` ocupa aproximadamente 950 MB por fold y la variante `audio` 1,6 MB por fold, lo que sugiere que la primera requiere cifras de VRAM de un encoder base completo (MuRIL-base y WavLM-base-plus) y la segunda es ejecutable en CPU.
- GPU recomendadas: no disponibles; la información solo menciona entrenamiento en GPU sin especificar modelo.
- Ajuste en GPU de consumo: no confirmado en la documentación. Por tamaño de checkpoint, la variante `audio` es la candidata realista para CPU o GPUs de gama baja; las variantes `text` y `fusion` no tienen estimaciones publicadas.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). La librería declarada es `pytorch` y la documentación describe inferencia en PyTorch con checkpoints por fold, pero sin pesos publicados no hay despliegue posible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi-intent (fusion) | MuRIL-base + WavLM-base-plus + prosodia, fusión con compuerta, 7 sigmoides | 64 tokens de texto y 16 kHz de audio | Macro F1 ≈ 0,90 en conjunto sintético de referencia | other | Código y model card sí; pesos no publicados |
| MuRIL solo texto (variante `text` del mismo repositorio) | MuRIL-base-cased | 64 tokens de texto | Aproximadamente 0,10 macro F1 por debajo de la fusión | other | Incluida como variante, sin pesos |
| Modelo solo audio (variante `audio` del mismo repositorio) | WavLM-base-plus + MLP de prosodia | Audio de 16 kHz | AUC de 0,974 en `question` | other | Incluida como variante, sin pesos |
| Reglas por palabras clave (línea base del autor) | Sistema basado en reglas | Transcripción | Aproximadamente 0,13 macro F1 por debajo de la fusión | No aplica | No es un modelo publicable |
| Qwen con prompt directo (línea base del autor) | Modelo generativo con instrucciones | Variable | Aproximadamente 0,17 macro F1 por debajo de la fusión | No especificada para la evaluación | Usado solo como línea base en la documentación |

No se dispone de comparativas con otros clasificadores públicos de intención en hindi en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio: solo se distribuyen código de entrenamiento y model card. Los fragmentos de código de la model card que cargan `l0c4lh0s7/Hindi-intent` no son ejecutables sin artefactos externos.
- Las etiquetas de entrenamiento son plateadas, derivadas de reglas y análisis de dependencias, no anotación humana. Los rendimientos reportados frente a esas etiquetas miden acuerdo con el esquema de etiquetado, no con intención humana real.
- El conjunto de pruebas descrito en la model card es sintético; las cifras de macro F1 no equivalen a rendimiento en habla espontánea.
- La clasificación de `question` depende en parte de la prosodia de los últimos 0,6 segundos y de una transcripción sin puntuación; entonaciones atípicas, hablantes con prosodia no estándar o audio de baja calidad pueden degradar la detección.
- Los corpus de entrenamiento son de habla leída de estudio con dos voces; el rendimiento en voz espontánea, ruido ambiente, acentos regionales o voces fuera de distribución no está documentado.
- La cabeza `refusal` tiene solo 105 positivos de 28.571 clips, lo que supone un desequilibrio severo y un riesgo alto de baja precisión en ese head.
- La licencia figura como `other`, sin condiciones explícitas en la información proporcionada; no se puede confirmar su uso comercial. El corpus subyacente AI4Bharat Rasa es CC BY 4.0.
- Las métricas provienen de una ejecución anterior de entrenamiento y los checkpoints se reentrenaron sin reproducibilidad bit-exacta; no se publica el `intent_train_summary.json` de la ejecución actual.
- El modelo es discriminativo y solo soporta hindi; no debe esperarse generalización a otros idiomas ni capacidades generativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/l0c4lh0s7/Hindi-intent
- Modelo base de texto: https://huggingface.co/google/muril-base-cased
- Modelo base de audio: https://huggingface.co/microsoft/wavlm-base-plus
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/Rasa
- Proyecto relacionado Syrinx-3B: https://huggingface.co/l0c4lh0s7/syrinx-3B
