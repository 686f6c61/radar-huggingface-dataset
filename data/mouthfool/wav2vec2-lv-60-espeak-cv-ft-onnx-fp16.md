# mouthfool/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16

## Resumen

mouthfool/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16 es una exportación a ONNX con pesos en precisión media (fp16) del reconocedor de fonemas facebook/wav2vec2-lv-60-espeak-cv-ft, un modelo wav2vec2 de tipo base (unos 95 millones de parámetros) entrenado por Meta AI para reconocimiento de fonemas con vocabulario espeak. La exportación la firma el usuario mouthfool para el juego de pronunciación Mouthful en dispositivos móviles, y no introduce cambios en los pesos respecto al modelo original más allá de la conversión a ONNX y fp16.

El modelo recibe una forma de onda de audio a 16 kHz normalizada (media cero, varianza unitaria) y produce, mediante una cabeza CTC, una secuencia de logits con un frame cada 20 ms sobre un vocabulario de tokens espeak. Es relevante porque permite ejecutar reconocimiento fonético en local, sin GPU y sin depender de servicios en la nube, con un único fichero ONNX de aproximadamente 0,6 GB y licencia Apache-2.0.

La ficha se centra en la exportación ONNX; los detalles de entrenamiento y los benchmarks del modelo subyacente corresponden al modelo original de Meta AI y no se han publicado en la información disponible para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 base (transformer convolucional + encoder de atención, cabeza CTC) |
| Parametros totales | no disponible (el modelo base wav2vec2-base ronda los 95 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de longitud variable; frames cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en precisión media en formato ONNX) |
| Idiomas soportados | no disponible (el modelo base está orientado a fonemas espeak, multilingüe por diseño) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model_fp16.onnx), con vocab.json y config.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2 en configuración base: un extractor de características convolucional seguido de un encoder transformer que procesa el audio autosupervisado y una cabeza de clasificación lineal entrenada con pérdida CTC para reconocimiento de fonemas. La exportación ONNX mantiene la arquitectura y los pesos del modelo base, solo convierte los tensores a fp16 y los empaqueta en un fichero ONNX junto con vocab.json (mapa de tokens) y config.json (donde pad_token_id corresponde al blank de CTC).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. El modelo base facebook/wav2vec2-lv-60-espeak-cv-ft fue entrenado por Meta AI sobre datos multilingües con etiquetas fonéticas espeak; la variante aquí descrita no añade entrenamiento propio, según indica la model card ("Unchanged otherwise").

## Capacidades

- Reconocimiento de fonemas a partir de audio: entrada de forma de onda float32 a 16 kHz normalizada, salida de logits CTC con un frame cada 20 ms.
- Decodificación CTC para obtener la secuencia de fonemas a partir de los logits.
- Procesamiento de audio de longitud variable (sin ventana fija declarada).
- Ejecución en local mediante runtime ONNX, sin necesidad de GPU.
- Capacidad multilingüe potencial heredada del vocabulario espeak del modelo base (no confirmada en la ficha).
- No incluye generación de texto, tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Evaluación de pronunciación en aplicaciones móviles: el modelo convierte el audio del usuario en una secuencia de fonemas que se compara con la transcripción fonética esperada para dar retroalimentación, tal como hace el juego Mouthful para el que se exportó.
- Práctica de idiomas offline: al ejecutarse con ONNX Runtime en el dispositivo, permite corrección fonética sin conexión y sin enviar audio a servidores, lo que reduce latencia y problemas de privacidad.
- Subtitulado fonético y alineación forzada: los frames cada 20 ms permiten alinear fonemas con instantes concretos del audio para herramientas de anotación o análisis del habla.
- Sistemas de accesibilidad: reconocimiento de fonemas para personas con dificultades de habla, comparando la salida CTC con vocabularios fonéticos reducidos.
- Investigación en fonética computacional: extracción de transcripciones fonéticas espeak para corpus de audio y estudios comparativos entre idiomas.
- Filtrado y búsqueda por pronunciación: indexar clips de audio por su representación fonética para localizar palabras o frases homófonas en archivos grandes.
- Prototipado rápido en servidores sin GPU: el fichero ONNX fp16 de 0,6 GB se despliega en CPU con ONNX Runtime para pruebas de concepto de reconocimiento fonético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero ONNX fp16 ocupa aproximadamente 0,6 GB; en inferencia en CPU se recomienda al menos 1-2 GB de RAM libre para el modelo y los buffers de activación.
- GPU recomendadas: no disponible; al ser un modelo pequeño en fp16, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) puede ejecutarlo, aunque no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque no se han publicado mediciones.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con carga directa de model_fp16.onnx, vocab.json y config.json; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16 | no disponible (base wav2vec2, ~95 M) | audio de longitud variable | no disponible | apache-2.0 | Hugging Face (ONNX fp16) |
| facebook/wav2vec2-lv-60-espeak-cv-ft | no disponible (base wav2vec2, ~95 M) | audio de longitud variable | no disponible | apache-2.0 | Hugging Face (PyTorch) |
| Otros wav2vec2 base de reconocimiento fonético | ~95 M | audio de longitud variable | no disponible | variable | Hugging Face |

La diferencia principal frente al modelo original es el formato: esta variante ofrece pesos ONNX en fp16 para despliegue en dispositivos, mientras que el original se distribuye en PyTorch. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos ni evaluación de robustez; al ser una exportación sin cambios, hereda los sesgos y limitaciones del modelo base facebook/wav2vec2-lv-60-espeak-cv-ft.
- Riesgo de errores de transcripción fonética en audio con ruido, acentos no representados en el entrenamiento o canales de baja calidad; no hay métricas publicadas para cuantificarlo.
- La precisión fp16 puede introducir pequeñas diferencias numéricas frente a los pesos fp32 originales; no se ha publicado una comparación de exactitud.
- La entrada debe respetar el formato esperado (16 kHz, normalizada a media cero y varianza unitaria); un preprocesado incorrecto degrada la salida.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del vocabulario espeak utilizados.
- No se especifican idiomas soportados en la ficha; el vocabulario espeak es multilingüe, pero no hay confirmación de cobertura por idioma.
- El modelo solo produce fonemas; no genera texto ni realiza corrección ortográfica, por lo que requiere un decodificador o comparador posterior.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-lv-60-espeak-cv-ft-onnx-fp16
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
