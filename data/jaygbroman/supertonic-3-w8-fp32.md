# JayGBroMan/supertonic-3-w8-fp32

## Resumen

Supertonic 3 W8-FP32 es una versión cuantizada del modelo de síntesis de voz multilingüe Supertonic 3, desarrollado originalmente por Supertone. Esta variante, publicada por el usuario JayGBroMan, aplica cuantización weight-only de 8 bits (int8) a los tensores de mayor tamaño del modelo original, reduciendo el peso total de los cuatro archivos ONNX de 398,1 MB a 104,6 MB, un 73,7% menos, sin reentrenamiento adicional. El objetivo es facilitar el despliegue en entornos con recursos limitados, especialmente en CPU.

El modelo conserva la arquitectura completa del original: un pipeline de TTS formado por un predictor de duración, un codificador de texto, un estimador de vectores y un vocoder, todos exportados a ONNX. Mantiene las 31 configuraciones de idioma y los 10 presets de voz (F1–F5, M1–M5) del modelo base. Está pensado para inferencia en CPU mediante ONNX Runtime, con un coste de almacenamiento y memoria notablemente inferior.

Es relevante ahora porque demuestra una vía práctica de comprimir modelos de TTS neuronales manteniendo la fidelidad de transcripción en las pruebas realizadas, lo que abre la puerta a despliegues en dispositivos de borde y servidores sin GPU. La licencia OpenRAIL-M del modelo original se hereda en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neuronal en ONNX: predictor de duración, codificador de texto, estimador de vectores y vocoder |
| Parametros totales | no disponible (no se publica el recuento de parámetros; el peso en disco es de 104,6 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only int8 con escalas por canal y enteros con signo; dequantización mediante `DequantizeLinear` en el grafo ONNX; el predictor de duración permanece en FP32 |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, heredada del modelo original de Supertone) |
| Formato de pesos | ONNX (4 archivos) y archivos de estilos de voz |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de síntesis de voz neuronal compuesto por cuatro módulos ONNX: `duration_predictor.onnx` (3,7 MB, sin cuantizar), `text_encoder.onnx` (9,7 MB tras cuantizar desde 36,4 MB), `vector_estimator.onnx` (65,5 MB desde 256,5 MB) y `vocoder.onnx` (25,7 MB desde 101,4 MB). La cuantización se aplica a los tensores de mayor tamaño de los tres últimos módulos, almacenándolos como enteros de 8 bits con signo y escalas por canal; el grafo ONNX restaura los valores en coma flotante mediante `DequantizeLinear` antes de la computación. No se realizó ningún reentrenamiento ni ajuste fino: es una conversión puramente de pesos.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La validación realizada por el autor se limita a tres frases en coreano sintetizadas con la voz F1, velocidad 1.0 y 8 pasos de síntesis en CPU con ONNX Runtime 1.32.0, comparando las transcripciones con Whisper small: en los tres pares (interrogativa, anuncio de salida de tren y oración descriptiva larga) la transcripción coincidió entre el original y la versión cuantizada. No se evaluaron otros idiomas, voces, timbre ni naturalidad.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, incluidos español, inglés, coreano, japonés, árabe, hindi y la mayoría de lenguas europeas.
- Diez presets de voz predefinidos (F1–F5 femeninos, M1–M5 masculinos) mediante archivos de estilo de voz.
- Control de velocidad de habla (parámetro `speed`) y del número de pasos de síntesis (`total_steps`, con 8 pasos en los ejemplos).
- Generación de audio WAV a 44,1 kHz.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ejecución mediante la librería `supertonic` (versión 1.3.1 en el ejemplo) con descarga automática o local de los pesos.
- No se documentan capacidades de clonación de voz, control emocional, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de TTS.

## Casos de uso

- Lectura de contenido en aplicaciones móviles sin conexión: al ocupar 104,6 MB y ejecutarse en CPU con ONNX Runtime, puede integrarse en apps que lean artículos o notificaciones en el idioma del usuario sin depender de la nube.
- Asistentes de voz en dispositivos de borde: el bajo peso en disco y la inferencia en CPU permiten desplegarlo en Raspberry Pi o mini-PC para dar respuestas habladas en 31 idiomas.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en tiempo de ejecución para lectores de pantalla, con selección de voz F/M y velocidad ajustable.
- Generación de audiolibros y pódcast automatizados: síntesis por lotes de textos largos en varios idiomas usando los presets de voz, con la ventaja de no requerir GPU para el procesamiento.
- Sistemas de anuncios y megafonía multilingüe: generación de mensajes pregrabados en español, inglés, francés u otros idiomas para aeropuertos, estaciones o comercios, con control de velocidad para claridad.
- Prototipado rápido de interfaces conversacionales: integración en pipelines de desarrollo con la librería `supertonic` para validar flujos de voz antes de invertir en modelos mayores o servicios cloud.
- Localización de vídeos y tutoriales: doblaje automatizado de guiones a los 31 idiomas soportados manteniendo un preset de voz coherente por personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es cualitativa: tres frases en coreano con la voz F1, velocidad 1.0 y 8 pasos en CPU con ONNX Runtime 1.32.0, cuyas transcripciones con Whisper small coincidieron entre el modelo original y la versión cuantizada. El autor indica explícitamente que no midió el uso de memoria en ejecución ni la velocidad de síntesis.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica para ejecución en CPU; para GPU no se han publicado mediciones. El peso en disco de los ONNX es de 104,6 MB, por lo que la memoria necesaria en ejecución será del orden de cientos de MB, pero no se ha cuantificado.
- GPU recomendadas: no se documentan; el modelo está diseñado y validado para CPU con ONNX Runtime.
- ¿Cabe en GPU de consumo? Sí, por tamaño, aunque no se han publicado pruebas en GPU concretas.
- Opciones de despliegue: ONNX Runtime (validado en versión 1.32.0 sobre CPU) y la librería `supertonic` 1.3.1 con `huggingface_hub` para la descarga de pesos y estilos de voz.
- Latencia y throughput: no medidos por el autor. Los ejemplos usan 8 pasos de síntesis y velocidad 1.0, pero no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros / peso | Idiomas | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Supertonic 3 W8-FP32 (este) | 104,6 MB en ONNX int8 | 31 | no disponible | OpenRAIL-M | CPU, ONNX Runtime |
| Supertonic 3 (original) | 398,1 MB en ONNX FP32 | 31 | no disponible | OpenRAIL-M | CPU/GPU, ONNX Runtime |
| Alternativas de TTS open source | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Supertonic 3, del que esta versión reduce el peso un 73,7% manteniendo, según la validación del autor, la fidelidad de transcripción en las tres frases coreanas probadas. No se dispone de datos para comparar con otros modelos de TTS de la misma categoría.

## Limitaciones y advertencias

- La validación se limita a tres frases en coreano con una única voz (F1); no se evaluaron los otros 30 idiomas, las otras 9 voces, el timbre ni la naturalidad percibida.
- No se midieron el uso de memoria en ejecución ni la velocidad de síntesis, por lo que las estimaciones de rendimiento en producción son desconocidas.
- La cuantización int8 puede introducir degradación sutil en la calidad de audio no detectada por la transcripción con Whisper; se recomienda evaluar perceptualemente antes de producción.
- Riesgo de alucinación o artefactos en la síntesis ante textos atípicos, símbolos, números o mezclas de idiomas no cubiertos por la validación.
- Sesgos de voz y pronunciación heredados del modelo original de Supertone; no se documentan análisis de sesgo.
- Licencia OpenRAIL-M: permite uso comercial con restricciones de uso (prohibición de usos dañinos, suplantación de identidad, desinformación, etc.); es imprescindible revisar el texto completo de la licencia antes de desplegar.
- El predictor de duración permanece en FP32, por lo que la reducción de tamaño no es uniforme entre módulos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversión de un tercero, no una publicación oficial de Supertone.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JayGBroMan/supertonic-3-w8-fp32
- Modelo base (conversión): https://huggingface.co/JayGBroMan/supertonic-3/tree/b55ce84510dbff4fad1e45af48751aa904a06f8b
- Modelo original de Supertone: https://huggingface.co/Supertone/supertonic-3
- Muestra de audio en coreano (voz F1): https://huggingface.co/JayGBroMan/supertonic-3-w8-fp32/resolve/main/examples/ko-f1.wav
- Texto de la licencia: https://huggingface.co/JayGBroMan/supertonic-3-w8-fp32/blob/main/LICENSE
