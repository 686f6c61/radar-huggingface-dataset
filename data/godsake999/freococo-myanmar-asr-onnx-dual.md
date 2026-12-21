# godsake999/freococo-myanmar-asr-onnx-dual

## Resumen

`godsake999/freococo-myanmar-asr-onnx-dual` es una exportación ONNX de un sistema de reconocimiento automático del habla (ASR) para birmano, derivada del modelo `freococo/myanmar_asr` (entrenado por freococo) y de la conversión ONNX intermedia de `thura2/freococo-myanmar-asr-onnx`. La modificación consiste en exponer una segunda salida, `ctc_scores`, con los logits crudos de la capa CTC antes del `ArgMax`, de modo que un decodificador externo (por ejemplo, un decodificador con modelo de lenguaje o beam search) pueda operar sobre las puntuaciones sin reejecutar el grafo.

El modelo emplea una arquitectura Conformer con cabeza CTC y un vocabulario de 2566 tokens (identificadores 0 y 1 reservados para blank y unknown). El paquete pesa aproximadamente 0,1 GB y el archivo ONNX principal mide 78 115 260 bytes. No se ha realizado entrenamiento, fine-tuning, cuantización ni cambio de vocabulario respecto al modelo original: se trata únicamente de un reempaquetado y una modificación del grafo ONNX.

Su relevancia práctica es acotada pero concreta: permite integrar ASR birmano en entornos de producción con ONNX Runtime sin depender de Transformers, y ofrece acceso a los logits CTC para quien necesite decodificación externa. La licencia Apache 2.0 facilita el uso comercial, aunque la precisión del modelo no está documentada con benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabeza CTC (según tags de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono; longitud máxima de muestras no documentada) |
| Tipos de cuantizacion | no disponible (exportación ONNX sin cuantización adicional según la model card) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`myanmar-asr-dual-output.onnx`, 78 115 260 bytes) más `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura es un Conformer con cabeza CTC, según los tags del repositorio. La entrada es audio float32 de 16 kHz mono normalizado a −1…1 con forma `[1, samples]`. El grafo produce dos salidas: `ids` (int64 `[1, frames]`, predicciones greedy antes del colapso CTC) y `ctc_scores` (float32 `[1, frames, 2566]`, logits crudos, no probabilidades). Los identificadores 0 y 1 corresponden a blank y unknown respectivamente.

El entrenamiento original lo realizó freococo en el modelo `freococo/myanmar_asr`, con su propio pipeline y vocabulario silábico; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. thura2 exportó el modelo a ONNX incluyendo el preprocesado de waveform y las predicciones greedy CTC. La modificación posterior de godsake999 (Vaca contributors) añadió un nodo `Identity` llamado `CTCScores` a partir de `/ctc_fc/Add_output_0`, inmediatamente antes de `ArgMax`, exponiéndolo como `ctc_scores`. No hubo entrenamiento, fine-tuning, cuantización, cambio de vocabulario ni cambio de preprocesado.

## Capacidades

- Reconocimiento automático del habla en birmano a partir de audio WAV de 16 kHz mono.
- Salida greedy CTC mediante `ids`, con colapso de repeticiones y omisión de blank y unknown.
- Exposición de logits CTC crudos (`ctc_scores`) para decodificación externa con modelo de lenguaje o beam search.
- Ejecución directa con ONNX Runtime, sin dependencia de la librería Transformers.
- Compatibilidad verificada con la salida ONNX de thura2 en 670 frames de prueba (79 de un ejemplo en birmano, 13 de silencio y 578 de tres clips sintéticos con ruido).
- No incluye modelo de lenguaje, decodificador beam, restauración de puntuación ni especialización en Pāli.

## Casos de uso

- Transcripción de audio birmano en entornos de servidor sin GPU: el modelo se ejecuta con ONNX Runtime en CPU y el archivo de 78 MB cabe en memoria sin problema, lo que permite desplegar transcripción en contenedores ligeros.
- Subtitulado o indexación de contenido en birmano: se puede procesar audio de 16 kHz mono y usar `ids` para obtener una transcripción greedy, o `ctc_scores` si se quiere aplicar un decodificador con modelo de lenguaje para mejorar la precisión.
- Integración en pipelines con decodificador externo: la salida `ctc_scores` permite normalizar logits sobre el vocabulario (no sobre el tiempo) y alimentar un beam search o un modelo de lenguaje, algo útil cuando la precisión greedy no es suficiente.
- Procesamiento por lotes de grabaciones cortas: al ser un modelo pequeño y ONNX, encaja en tareas de transcripción masiva con requisitos de latencia moderados y sin infraestructura GPU.
- Aplicaciones de accesibilidad para hablantes de birmano: transcripción de voz a texto en herramientas locales o de escritorio, dado que el modelo no requiere Transformers ni servicios en la nube.
- Verificación y auditoría de transcripciones: al exponer los logits, se pueden inspeccionar las puntuaciones por frame para detectar segmentos de baja confianza y revisar manualmente contra el audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que la verificación realizada (670 frames comparados con la salida de thura2) es una prueba de compatibilidad, no un benchmark de precisión del habla.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo ONNX de 78 MB ocupa una fracción mínima de memoria, aunque no se documenta el consumo exacto.
- GPU recomendadas: no disponible; el modelo está pensado para ONNX Runtime con `CPUExecutionProvider` según el ejemplo de la model card.
- Cabe en cualquier GPU consumer y en CPU: el tamaño del archivo (78 MB) y el uso de ONNX Runtime lo permiten.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con dependencias `onnxruntime`, `numpy` y `soundfile`. No es un checkpoint de pipeline de Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La alternativa directa es el modelo base `freococo/myanmar_asr` (formato original, no ONNX) y la exportación intermedia `thura2/freococo-myanmar-asr-onnx` (ONNX con salida única `ids`). La diferencia de esta versión es la salida adicional `ctc_scores`; el resto de características (arquitectura, vocabulario, pesos) es idéntico.

| Modelo | Formato | Salidas | Licencia | Notas |
|---|---|---|---|---|
| `godsake999/freococo-myanmar-asr-onnx-dual` | ONNX | `ids`, `ctc_scores` | Apache 2.0 | Modificación del grafo para exponer logits CTC |
| `thura2/freococo-myanmar-asr-onnx` | ONNX | `ids` | no disponible | Exportación ONNX original con preprocesado y greedy CTC |
| `freococo/myanmar_asr` | no disponible | no disponible | no disponible | Modelo original entrenado por freococo |

## Limitaciones y advertencias

- No incluye modelo de lenguaje, decodificador beam, restauración de puntuación ni especialización en Pāli; la precisión depende del decodificador greedy o del que se añada externamente.
- Algunas grafías quedan fuera del vocabulario, según advierte la model card.
- La verificación realizada es de compatibilidad de grafo, no de precisión del habla; no hay benchmarks publicados.
- Riesgo de alucinación y errores de transcripción: se recomienda revisar las transcripciones importantes contra el audio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe citar el modelo original de freococo y acreditar la exportación ONNX de thura2 y esta modificación dual-output.
- No es un checkpoint de pipeline de Transformers; requiere ONNX Runtime directamente.
- La model card indica que es un empaquetado independiente para el proyecto Vaca, no una release oficial upstream, y que no implica respaldo de los autores originales.

## Enlaces

- Hugging Face: https://huggingface.co/godsake999/freococo-myanmar-asr-onnx-dual
- Modelo original: https://huggingface.co/freococo/myanmar_asr
- Revisión upstream usada por el exportador ONNX: https://huggingface.co/freococo/myanmar_asr/tree/e40d48e354f6ee1b8e15e4fc513cfba7d624e80a
- Exportación ONNX de thura2: https://huggingface.co/thura2/freococo-myanmar-asr-onnx
