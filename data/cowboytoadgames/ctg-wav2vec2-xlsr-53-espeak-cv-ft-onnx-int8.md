# CowboyToadGames/ctg-wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8

## Resumen

Este repositorio contiene una exportación a ONNX con cuantización int8 del modelo `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, desarrollado originalmente por Meta AI y convertido por Cowboy Toad Games LTD. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión de formato pura en la que los pesos originales se han cuantizado a int8 mediante cuantización dinámica de ONNX Runtime, limitada a las operaciones `MatMul` y `Gemm`.

El modelo base resuelve un problema muy concreto: el reconocimiento fonético multilingüe zero-shot. En lugar de transcribir texto, emite log-probabilidades por fotograma sobre un vocabulario de 392 tokens IPA de eSpeak, lo que lo hace idóneo para alineamiento forzado (forced alignment) de una secuencia fonética conocida contra audio grabado. La arquitectura es wav2vec2 con preentrenamiento XLSR-53 y una cabeza CTC afinada por los autores originales sobre Common Voice.

Su relevancia práctica radica en el formato: al estar en ONNX int8 con opset 18, se puede ejecutar en CPU con ONNX Runtime sin dependencias de PyTorch ni GPU, lo que facilita su integración en pipelines de procesamiento de audio y en herramientas de anotación fonética. El repositorio ocupa 0,4 GB y la licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLSR-53) con cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio entre 400 muestras (25 ms) y 1.920.000 muestras (120 s) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre `MatMul` y `Gemm`) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base XLSR-53 es multilingue y el vocabulario es IPA de eSpeak) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18), pesos int8 |

## Arquitectura y entrenamiento

La arquitectura es wav2vec2, un transformer convolucional que procesa audio PCM mono a 16 kHz y produce representaciones latentes. Sobre ellas se aplica una cabeza CTC que proyecta a un vocabulario de 392 tokens IPA de eSpeak, donde el último token es el blank de CTC. El preentrenamiento corresponde a XLSR-53 (multilingüe, 53 idiomas) y el ajuste fino lo realizaron los autores originales de Meta AI sobre Common Voice, según indica la model card y el paper de referencia (Xu, Baevski y Auli, arXiv:2109.11680).

La innovación de este repositorio no está en el entrenamiento sino en el despliegue: la exportación a ONNX con opset 18 y la cuantización dinámica int8 reducen el peso y permiten inferencia en CPU. La salida es un tensor `logprobs` de forma `[1, frames, 392]`, con un fotograma cada 20 ms y una ventana de 25 ms por fotograma. No se documentan datos de RLHF ni DPO, ya que no es un modelo generativo de texto.

## Capacidades

- Reconocimiento fonético: emite log-probabilidades por fotograma sobre tokens IPA de eSpeak, no texto ortográfico.
- Alineamiento forzado: permite alinear una secuencia fonética conocida contra audio grabado, útil para anotación y análisis.
- Procesamiento multilingüe: hereda el preentrenamiento XLSR-53 del modelo base, aunque la model card no detalla la lista de idiomas.
- Inferencia en CPU: al estar en ONNX int8, se ejecuta con ONNX Runtime sin GPU.
- Entrada de audio flexible: acepta desde 25 ms hasta 120 s de audio a 16 kHz mono.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo acústico-fonético, no un LLM.

## Casos de uso

- Anotación fonética de corpus: el modelo permite obtener log-probabilidades por fotograma para alinear transcripciones IPA conocidas contra grabaciones, acelerando la creación de corpus fonéticos anotados.
- Investigación en fonética y lingüística: útil para estudiar realizaciones fonéticas y variación alofónica en distintas lenguas, ya que el vocabulario IPA es independiente de la ortografía.
- Verificación de pronunciación: en herramientas de aprendizaje de idiomas, se puede comparar la secuencia fonética esperada con la producida por el hablante para detectar desviaciones.
- Preprocesamiento en pipelines de TTS: el alineamiento fonético sirve para entrenar o ajustar modelos de síntesis de voz que requieren correspondencias audio-fonema.
- Despliegue en entornos sin GPU: al ser ONNX int8, se puede integrar en servidores CPU, dispositivos embebidos o aplicaciones de escritorio con ONNX Runtime.
- Evaluación de calidad de audio: las log-probabilidades permiten detectar segmentos con baja confianza fonética, útil para control de calidad en grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el repositorio ocupa 0,4 GB, por lo que la memoria RAM necesaria es del orden de ese tamaño más el overhead de ONNX Runtime.
- GPU recomendadas: no se especifican; el proveedor documentado en el ejemplo es `CPUExecutionProvider`.
- Cabe en GPU consumer: sí, por tamaño, aunque no es el objetivo del formato.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con proveedores como `CPUExecutionProvider` o `CUDAExecutionProvider`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ctg-wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8 | no disponible | audio de 25 ms a 120 s | ONNX int8 | Apache-2.0 | Conversion cuantizada del base |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | no disponible | audio de 25 ms a 120 s | PyTorch (safetensors/bin) | Apache-2.0 | Modelo original de Meta AI |
| Otros modelos de alineamiento fonetico | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de transcripcion de texto: su salida son log-probabilidades sobre tokens IPA, no palabras.
- La model card no detalla sesgos conocidos; al derivar de Common Voice, puede heredar los sesgos de cobertura y calidad de ese corpus.
- Riesgo de alucinacion no aplica en el sentido generativo, pero sí puede producir alineamientos erróneos en audio ruidoso o con hablantes fuera de dominio.
- La lista de idiomas soportados no está documentada en la información proporcionada, lo que dificulta evaluar su cobertura real.
- La cuantización int8 puede introducir pequeñas pérdidas de precisión respecto al modelo original en PyTorch; no se documentan métricas de degradación.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus Common Voice.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CowboyToadGames/ctg-wav2vec2-xlsr-53-espeak-cv-ft-onnx-int8
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Paper de referencia: https://arxiv.org/abs/2109.11680
