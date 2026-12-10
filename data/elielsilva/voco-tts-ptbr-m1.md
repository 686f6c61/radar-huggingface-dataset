# elielsilva/voco-tts-ptbr-m1

## Resumen

Voco TTS PT-BR M1 es un modelo de síntesis de voz (text-to-speech) en portugués brasileño desarrollado por elielsilva. Se trata de un modelo extremadamente compacto, con tan solo 4.533.451 parámetros de inferencia (incluyendo un vocoder de 25.862 parámetros), construido sobre la arquitectura Tiny Broca con un vocoder de tipo `source_filter`. Genera audio mono a 24 kHz a partir de texto en portugués brasileño con información de tonicidad.

El modelo se publica como checkpoint M1 (voz masculina) en el paso 17.000 de entrenamiento, e incluye los pesos en formato SafeTensors (18,2 MB) y ONNX (21,4 MB, opset 17). Su relevancia radica en su tamaño reducido, que permite inferencia en CPU y despliegue en entornos con recursos muy limitados, algo poco habitual en el espacio TTS.

La arquitectura emplea 4 capas Transformer en el encoder, 2 en el módulo de prosodia y 5 en el decoder acústico, con dimensión interna de 192 canales y 4 cabezas de atención. El vocabulario de entrada consta de 58 símbolos. El entrenamiento se realizó en dos fases: 10.000 pasos en Google Colab y 7.000 pasos adicionales en Kaggle, partiendo del dataset `elielsilva/tiny-broca-editionBR`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Broca (Transformer encoder-decoder con módulo de prosodia) y vocoder `source_filter` |
| Parametros totales | 4.533.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada y 3.000 cuadros acústicos por frase |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | portugués brasileño (pt-BR) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors, ONNX, PyTorch (.pt para checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Tiny Broca, derivada de Tiny Broca (brenorb) y Tiny Voca (n4ze3m). Consta de un encoder Transformer de 4 capas, un módulo de prosodia de 2 capas y un decoder acústico de 5 capas, todos con dimensión interna de 192 canales y 4 cabezas de atención. La entrada es texto en portugués brasileño con 58 símbolos en el vocabulario e información de tonicidad; la salida es audio mono a 24.000 Hz con 256 muestras por cuadro acústico. El vocoder `source_filter` (25.862 parámetros) está integrado en el total.

El entrenamiento se realizó en dos etapas: hasta 10.000 pasos en Google Colab usando únicamente el lote `batch-extra` del dataset `elielsilva/tiny-broca-editionBR` (una edición del Tiny Broca de brenorb con grabaciones reales etiquetadas como M1), y de 10.000 a 17.000 pasos en Kaggle partiendo del checkpoint intermedio. No se menciona el uso de RLHF ni DPO. Los checkpoints de entrenamiento incluyen estado del optimizador para reanudar el entrenamiento.

## Capacidades

- Síntesis de voz en portugués brasileño a partir de texto, con salida WAV mono a 24 kHz.
- Control de velocidad (por ejemplo, velocidad 1.0 en las muestras) y pitch estándar.
- Manejo de tonicidad y prosodia mediante el módulo dedicado de prosodia.
- Procesamiento de números, valores monetarios, pausas y signos de interrogación en el texto de entrada (según las muestras publicadas).
- Una única voz publicada: M1 (masculina), identificada como `M1` en PyTorch e índice `0` en ONNX.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Narración de contenido largo: el modelo puede sintetizar párrafos completos (hasta 512 tokens de entrada y 3.000 cuadros acústicos por frase) para audiolibros, artículos o blogs en portugués brasileño, con una voz masculina consistente.
- Asistentes de voz embebidos: gracias a sus 4,5 millones de parámetros y a la exportación ONNX, puede integrarse en dispositivos con recursos limitados (Raspberry Pi, microcontroladores con runtime ONNX) para respuestas habladas en portugués.
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en portugués brasileño, con inferencia en CPU sin GPU dedicada.
- Generación de avisos y anuncios: síntesis de mensajes con números, fechas y valores monetarios (como en la muestra "No dia 15 de março, às 8h30, paguei R$ 24,90 por 2 passagens"), adecuada para sistemas de megafonía o notificaciones automatizadas.
- Pruebas de concepto y prototipado: al ser un modelo tiny con checkpoints de entrenamiento publicados, sirve para experimentar con pipelines TTS completos (texto, prosodia, vocoder) sin grandes requisitos de cómputo.
- Investigación en TTS de bajo coste: la publicación incluye el estado del optimizador y la receta de entrenamiento, lo que permite reproducir y continuar el entrenamiento con nuevos datos mediante `--resume`, `--init-from` y `--new-data`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (pesos de 18,2 MB en SafeTensors y 21,4 MB en ONNX); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU (las muestras se generaron con PyTorch en CPU).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de memoria; también en CPU.
- Opciones de despliegue: PyTorch con la librería `voco-tts-ptbr` (instalable desde el repositorio de GitHub), ONNX Runtime (opset 17) y el CLI `voco-tts` con opciones `--checkpoint`, `--voice`, `--text` y `--output`.
- Latencia y throughput estimados: no disponibles; las duraciones de las muestras (entre 4,68 s y 7,11 s de audio en el paso 17.000) no permiten derivar métricas de rendimiento sin datos de tiempo de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede comparar con los proyectos de los que deriva:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voco TTS PT-BR M1 | 4.533.451 | 512 tokens / 3.000 cuadros | no disponible | Hugging Face (SafeTensors, ONNX) |
| Tiny Broca (brenorb) | no disponible | no disponible | no disponible | GitHub / Hugging Face |
| Tiny Voca (n4ze3m) | no disponible | no disponible | no disponible | GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con grabaciones reales de una única voz (M1), la diversidad de hablantes es nula.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la síntesis puede producir artefactos o pronunciaciones incorrectas en palabras fuera del vocabulario o con tonicidad ambigua.
- Limitaciones de contexto e idioma: solo portugués brasileño; entrada limitada a 512 tokens y 3.000 cuadros acústicos por frase, lo que obliga a segmentar textos largos.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; es necesario contactar con el autor antes de un despliegue en producción.
- Caveats para producción: el modelo está en el paso 17.000 de entrenamiento y es un checkpoint intermedio (M1), no una versión final; las variantes de reducción de ruido y paso bajo son experimentos separados y no forman parte de la síntesis estándar. El frontend de texto requiere coincidencia de huella (`frontend.fingerprint`) con el `config.json`, lo que puede romper la compatibilidad si se actualiza el código.

## Enlaces

- [Hugging Face: elielsilva/voco-tts-ptbr-m1](https://huggingface.co/elielsilva/voco-tts-ptbr-m1)
- [Dataset: elielsilva/tiny-broca-editionBR](https://huggingface.co/datasets/elielsilva/tiny-broca-editionBR)
- [Código del proyecto Voco TTS PT-BR](https://github.com/faireye-hive/voco-tts-ptBR)
- [Documentación de entrenamiento](https://github.com/faireye-hive/voco-tts-ptBR/blob/main/docs/treino.md)
- [Tiny Broca (brenorb)](https://github.com/brenorb/tiny-broca)
- [Tiny Voca (n4ze3m)](https://github.com/n4ze3m/tiny-voca)
- [Dataset original Tiny Broca (brenorb)](https://huggingface.co/datasets/brenorb/tiny-broca)
- [Notebook de Google Colab](https://colab.research.google.com/drive/1c0XRCkyLrtLW532tlkpnO0IuyXGWTQTr)
