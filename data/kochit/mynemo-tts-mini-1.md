# kochit/MynEmo-TTS-mini-1

## Resumen

MynEmo TTS mini 1 es un modelo de síntesis de voz (text-to-speech) con clonación de voz para birmano (myanmar), desarrollado por el usuario kochit y publicado en Hugging Face bajo licencia CC-BY-4.0. Deriva de Kyutai Pocket TTS (arquitectura de 24 capas) y ha sido ajustado mediante fine-tuning para el idioma birmano, con un tokenizador Unigram de 2.033 tokens y salida de audio WAV mono a 24 kHz.

Su principal valor diferencial es que funciona íntegramente en CPU y de forma offline: se distribuye en paquetes ONNX cuantizados en INT8 (~351 MB) e INT4 (~226 MB) para sherpa-onnx, sin necesidad de servidor, clave de API ni conexión a internet tras la descarga. La clonación de voz se realiza a partir de un clip de referencia de 5 a 30 segundos, y el estilo emocional se hereda directamente de esa referencia, sin etiquetas de emoción.

El modelo está pensado para despliegue en dispositivos, incluidos teléfonos Android de gama baja, aunque con una tasa de tiempo real (RTF) de aproximadamente 5,46 medida en un Redmi K30i, lo que implica generación no en tiempo real en hardware de baja gama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Kyutai Pocket TTS (24 capas), ajustada para birmano; exportada a ONNX (componentes flow LM, encoder y decoder Mimi, text conditioner) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (referencia de audio limitada a ~12 segundos; procesamiento por frases) |
| Tipos de cuantizacion | ONNX INT8 (~351 MB) y ONNX INT4 (~226 MB, ~188 MB comprimido) |
| Idiomas soportados | Birmano (my) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (paquetes `onnx-int8/` y `onnx-int4/`), más `vocab.json`, `token_scores.json` y `units.json` |

## Arquitectura y entrenamiento

El modelo parte de Kyutai Pocket TTS, una arquitectura de 24 capas, y se ha ajustado mediante fine-tuning para el idioma birmano (checkpoint step 7500, descrito como checkpoint de trabajo). El entrenamiento utilizó aproximadamente 102,4 horas de voz birmana alineada; el conjunto de datos no se ha publicado. El tokenizador es un Unigram birmano de 2.033 tokens.

La inferencia se organiza en varios grafos ONNX: flow LM principal, flow LM de flow, encoder y decoder Mimi y text conditioner. El frontend birmano (`frontend.py` junto con `units.json`) convierte el texto al estilo de segmentación usado durante el entrenamiento, paso imprescindible para una pronunciación correcta. La generación utiliza 4 pasos de sampler, temperatura 0,05 y semilla 1234 como ajustes recomendados. La clonación de voz toma los primeros ~12 segundos del clip de referencia, cortados en una pausa, y el timbre, el estilo y la emoción se derivan de esa muestra.

## Capacidades

- Síntesis de voz en birmano a 24 kHz mono en formato WAV.
- Clonación de voz a partir de un clip de referencia de 5 a 30 segundos (wav, mp3 o flac).
- Transferencia de estilo y emoción desde la referencia (voz triste, alegre, enfadada o suave), sin etiquetas de emoción.
- Funcionamiento en CPU y completamente offline tras la descarga.
- Despliegue en Android mediante la librería sherpa-onnx (AAR) y en PC con Python 3.10+ y sherpa-onnx.
- Procesamiento frase a frase con pausas de ~0,35 s entre frases.
- No dispone de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de contenidos en birmano en aplicaciones móviles offline: el modelo puede convertir texto birmano en audio en el propio dispositivo sin conexión, usando el paquete `onnx-int4/` en Android con sherpa-onnx.
- Accesibilidad para personas con discapacidad visual: integrado en una app de lectura de pantalla, permite narrar notificaciones, mensajes o artículos en una voz familiar clonada a partir de una grabación del propio usuario.
- Audiolibros y narración personalizada: con un clip de referencia del narrador se puede generar la locución de capítulos completos frase a frase, manteniendo el timbre y el estilo de la referencia.
- Asistentes de voz locales para dispositivos sin conectividad: en entornos rurales o sin red, el modelo genera respuestas habladas en birmano en CPU, sin servidor ni API.
- Aprendizaje de idiomas: generación de frases de práctica en birmano con distintas voces y estilos emocionales a partir de clips de referencia, útil para aplicaciones de estudio.
- Prototipado y demos de TTS birmano: el ejemplo `example_onnx.py` permite probar la síntesis en PC con Python y sherpa-onnx sin GPU, lo que facilita la evaluación rápida del modelo.
- Integración en aplicaciones de mensajería o kioscos: generación de avisos y respuestas habladas en birmano en dispositivos de bajo coste, aceptando la latencia de generación y reproducción posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la tasa de tiempo real medida en un Redmi K30i: RTF ≈ 5,46, lo que indica que la generación no es en tiempo real en teléfonos de gama baja (se genera primero y se reproduce después).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en hardware de consumo: sí, incluso en teléfonos Android de gama baja; se ha probado offline en un Redmi K30i.
- Opciones de despliegue: sherpa-onnx en CPU (PC con Python 3.10+ y Android mediante AAR), con los paquetes `onnx-int8/` (PC) y `onnx-int4/` (móvil).
- Latencia y throughput: RTF ≈ 5,46 en Redmi K30i; no se han publicado datos para PC ni para otros dispositivos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos disponibles no permiten establecer una comparativa con alternativas de la misma categoría (TTS birmano con clonación de voz en CPU).

## Limitaciones y advertencias

- Los dígitos y las palabras en inglés o alfabeto latino deben escribirse como palabras birmanas; no se procesan directamente.
- El texto debe pasar obligatoriamente por el frontend birmano (`frontend.py` + `units.json`) antes de la generación; omitirlo produce pronunciación incorrecta.
- La temperatura 0,05 es esencial para obtener palabras correctas; otros valores pueden degradar el resultado.
- La calidad del audio de referencia afecta directamente a la salida: ruido de fondo y eco de la sala se reproducen en el audio generado.
- La emoción y el estilo solo se controlan mediante la referencia; no existen etiquetas de emoción.
- En teléfonos de gama baja la generación no es en tiempo real (RTF ≈ 5,46 en Redmi K30i).
- El conjunto de datos de entrenamiento no se ha publicado, lo que limita la reproducibilidad del fine-tuning.
- No se dispone de información sobre sesgos del modelo ni sobre tasas de alucinación en la documentación proporcionada.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir las condiciones de atribución de la licencia.
- El repositorio contiene únicamente el modelo ONNX; no incluye APK listo para Android ni modelos por voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kochit/MynEmo-TTS-mini-1
- Librería sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
