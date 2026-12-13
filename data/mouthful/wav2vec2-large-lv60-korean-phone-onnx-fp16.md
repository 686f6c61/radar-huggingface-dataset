# mouthful/wav2vec2-large-lv60-korean-phone-onnx-fp16

## Resumen

El modelo `mouthful/wav2vec2-large-lv60-korean-phone-onnx-fp16` es una exportación a ONNX con pesos en media precisión (fp16) del reconocedor de fonemas en coreano `mouthful/wav2vec2-large-lv60-korean-phone`, desarrollado por el usuario mouthful para el juego de pronunciación Mouthful en dispositivos móviles. Se trata de un modelo de reconocimiento automático de voz (ASR) a nivel de fonema, construido sobre la arquitectura wav2vec2-large en su variante lv60 de Facebook/Meta, adaptado al coreano y convertido al formato ONNX para facilitar su despliegue en entornos de producción ligeros.

La relevancia de esta variante reside en su formato: al estar exportado a ONNX con pesos fp16, reduce el tamaño del repositorio a unos 0,6 GB y permite inferencia optimizada en CPUs y GPUs de consumo mediante runtime ONNX, sin necesidad de dependencias de PyTorch. El modelo recibe una forma de onda de audio a 16 kHz normalizada y emite logits CTC por cada trama de 20 ms, lo que lo hace adecuado para tareas de evaluación fonética en tiempo real.

No se dispone de información publicada sobre el número exacto de parámetros, la composición del dataset de entrenamiento ni los idiomas adicionales soportados más allá del coreano, por lo que estos datos se indican como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + encoder, CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la entrada; tramas cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en media precision); el modelo base admite otras cuantizaciones no documentadas |
| Idiomas soportados | coreano (fonemas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), con `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large, un encoder basado en transformers que procesa directamente la forma de onda de audio mediante capas convolucionales de extracción de características seguidas de un transformer. La cabeza de salida es una capa lineal con decodificación CTC (Connectionist Temporal Classification), donde el `pad_token_id` de la configuración actúa como blank de CTC. La variante "lv60" hace referencia al checkpoint base de wav2vec2-large de 60 000 horas de audio sin etiquetar (LibriVox 60k) publicado por Meta, sobre el que se ha realizado un ajuste fino para reconocimiento de fonemas en coreano.

No se dispone de información sobre el número de tokens de audio utilizados en el ajuste fino, la composición del dataset coreano ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a ASR). La innovación técnica destacable es la exportación a ONNX con pesos fp16, que según la model card mantiene veredictos de aprobado/fallo idénticos al modelo de precisión completa en todas las pruebas realizadas por el autor, lo que sugiere una pérdida de precisión despreciable para la tarea de evaluación fonética.

## Capacidades

- Reconocimiento de fonemas en coreano a partir de audio a 16 kHz.
- Salida de logits CTC por trama cada 20 ms, apta para alineamiento temporal.
- Inferencia en formato ONNX con pesos fp16, optimizada para despliegue en móviles y CPUs.
- Entrada normalizada a media cero y varianza unitaria (`input_values`, float32).
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la transcripción fonética.
- Capacidades multilingües: solo coreano documentado.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Evaluación de pronunciación en aplicaciones móviles: el modelo emite logits fonéticos cada 20 ms, lo que permite comparar la secuencia producida por el usuario con la esperada y generar veredictos de aprobado/fallo, tal como hace el juego Mouthful.
- Corrección fonética en tiempo real: al ser ONNX fp16, puede ejecutarse en el dispositivo sin conexión, reduciendo la latencia y protegiendo la privacidad del audio del usuario.
- Herramientas de aprendizaje de coreano: integración en apps de idiomas para detectar errores de articulación concretos a nivel de fonema.
- Investigación en fonética computacional: extracción de alineamientos CTC para estudiar duraciones y patrones fonéticos en corpus coreanos.
- Preprocesamiento para pipelines de ASR: uso de los logits fonéticos como características intermedias para sistemas posteriores de reconocimiento léxico.
- Despliegue en entornos sin GPU: gracias al runtime ONNX y a los pesos fp16, puede servirse en CPUs de servidor o en dispositivos edge con requisitos moderados de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que los veredictos de aprobado/fallo del juego fueron idénticos al modelo de precisión completa en todas las pruebas realizadas, sin aportar métricas cuantitativas como WER, PER ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 0,6 GB, por lo que la inferencia fp16 requerirá del orden de 1-2 GB de memoria en función del tamaño real del modelo base.
- GPU recomendadas: no documentadas; al ser ONNX fp16, es apto para GPUs de consumo (RTX 3060, RTX 4090) y para ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y el formato fp16.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), posible conversión a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-korean-phone-onnx-fp16 | no disponible | no disponible | Apache 2.0 | ONNX fp16 | Hugging Face |
| mouthful/wav2vec2-large-lv60-korean-phone (base) | no disponible | no disponible | Apache 2.0 | PyTorch | Hugging Face |
| wav2vec2-large-lv60 (Meta, original) | ~317 M (referencia) | no disponible | MIT/Apache (segun checkpoint) | PyTorch | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se documenta soporte para coreano; no se garantiza su funcionamiento en otros idiomas.
- No se han publicado métricas de precisión (PER, WER) ni evaluaciones independientes.
- Riesgo de alucinación o errores en fonemas ambiguos o en audio con ruido de fondo, habitual en modelos CTC.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del checkpoint original de wav2vec2-large-lv60.
- El formato fp16 puede introducir diferencias numéricas frente al modelo de precisión completa, aunque el autor afirma que no afectan a los veredictos del juego.
- No se documentan sesgos específicos ni limitaciones de contexto más allá de la ventana de audio procesable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone
- Checkpoint original wav2vec2-large-lv60 (Meta): no disponible en la información proporcionada.
