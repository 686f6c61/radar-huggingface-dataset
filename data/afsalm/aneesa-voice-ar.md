# afsalm/aneesa-voice-ar

## Resumen

Aneesa voice-ar es una conversión a Core ML del modelo de reconocimiento automático de voz `jonatasgrosman/wav2vec2-large-xlsr-53-arabic`, publicada por el usuario afsalm para su uso en la aplicación Aneesa, orientada a seguir la recitación de dhikr y del Corán en iPhone. El modelo resuelve la tarea de transcripción de audio en árabe (ASR) directamente en dispositivo, sin depender de servicios en la nube.

Se trata de un wav2vec2-large preentrenado con XLSR-53 (multilingüe) y ajustado finamente para árabe por jonatasgrosman; la contribución de afsalm es exclusivamente la conversión al formato `.mlpackage` de Core ML con cuantización de pesos a 8 bits, sin modificar los pesos más allá de esa cuantización. El paquete incluido, `voice-ar-w2v2-q8-fp32-v2.mlpackage`, usa pesos de 8 bits y cómputo en float32 sobre CPU.

Su relevancia es acotada: no es un modelo nuevo ni un fine-tune adicional, sino un artefacto de despliegue para el ecosistema Apple (Core ML), con entrada de audio mono a 16 kHz y salida de puntuaciones CTC por fotograma sobre el vocabulario del modelo base. La licencia es Apache-2.0, igual que la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder sobre representaciones convolucionales de audio), con cabeza CTC |
| Parametros totales | no disponible (el modelo base wav2vec2-large ronda los 300M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la arquitectura wav2vec2, no especificada) |
| Tipos de cuantizacion | pesos en 8 bits, computo en float32 (variante `q8-fp32-v2`) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlpackage`); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es `jonatasgrosman/wav2vec2-large-xlsr-53-arabic`, un wav2vec2-large inicializado desde XLSR-53 (preentrenamiento multilingüe auto-supervisado sobre 53 idiomas) y ajustado finamente para reconocimiento de voz en árabe con una cabeza CTC. La conversión de afsalm no altera la arquitectura ni los pesos más allá de la cuantización a 8 bits, y mantiene el vocabulario CTC del modelo base.

No se proporcionan en la información disponible detalles sobre el conjunto de datos de entrenamiento del fine-tune, el número de tokens o horas de audio, ni sobre procesos de ajuste adicional (RLHF, DPO u otros), que no aplican a un modelo ASR de este tipo. La innovación práctica del artefacto es el empaquetado Core ML para ejecución local en iPhone con cómputo en CPU.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe a partir de audio mono a 16 kHz.
- Salida de puntuaciones por fotograma en formato CTC sobre el vocabulario del modelo base, lo que permite decodificar transcripciones o alinear el audio con texto esperado.
- Ejecución local en dispositivo Apple mediante Core ML, sin conexión a red.
- Seguimiento de recitación de dhikr y del Corán (caso de uso declarado por el autor en la app Aneesa).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- Capacidades multilingües: limitadas al árabe según la etiqueta de idioma del repositorio.

## Casos de uso

- Seguimiento de recitación coránica en una app iOS: el modelo recibe audio a 16 kHz y devuelve puntuaciones CTC por fotograma que la app puede alinear con el texto esperado para detectar errores o progreso en la recitación, todo en local.
- Contador de dhikr por voz en el iPhone: la app puede reconocer la frase recitada en tiempo real y contabilizar repeticiones sin enviar audio a servidores externos.
- Transcripción offline de audio en árabe en dispositivos Apple: útil en entornos sin conectividad o con requisitos de privacidad, al ejecutarse íntegramente en CPU mediante Core ML.
- Evaluación de pronunciación en árabe: comparando la salida CTC con la transcripción de referencia se pueden señalar segmentos mal pronunciados en aplicaciones educativas.
- Prototipado de ASR en el ecosistema Apple: sirve como punto de partida para integrar reconocimiento de voz en apps Swift sin gestionar un runtime de Python.
- Investigación sobre cuantización de wav2vec2 en Core ML: el artefacto permite medir el impacto de pesos de 8 bits con cómputo float32 en precisión y latencia frente al modelo base en PyTorch.
- Indexado de audio archivado en árabe: procesamiento por lotes en macOS con Core ML para generar transcripciones de grabaciones almacenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete está diseñado para ejecutarse en CPU en dispositivos Apple, no en GPU dedicada.
- GPU recomendadas: no aplica; el cómputo declarado es float32 sobre CPU.
- Cabe en hardware consumer: sí, en iPhone y Mac con soporte Core ML; no se especifican modelos concretos de dispositivo ni requisitos mínimos de memoria.
- Opciones de despliegue: Core ML (`.mlpackage`) en iOS y macOS. No se distribuyen pesos en safetensors, GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI; para esos runtimes habría que usar el modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-arabic`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| afsalm/aneesa-voice-ar | wav2vec2-large + CTC (Core ML) | no disponible | no disponible | arabe | Apache-2.0 | Core ML (`.mlpackage`) |
| jonatasgrosman/wav2vec2-large-xlsr-53-arabic | wav2vec2-large + CTC (modelo base) | no disponible en la informacion | no disponible | arabe | Apache-2.0 | no disponible en la informacion |
| Otros ASR en arabe (p. ej. Whisper) | encoder-decoder | no disponible | no disponible | multilingue | no disponible | no disponible |

La comparativa se limita al modelo base, del que este repositorio es una conversión cuantizada; no se dispone de datos de rendimiento para comparar con alternativas.

## Limitaciones y advertencias

- Es una conversión de despliegue, no un modelo nuevo: su calidad depende íntegramente del fine-tune de jonatasgrosman y de la pérdida introducida por la cuantización a 8 bits, que no está cuantificada en la model card.
- Solo soporta árabe; no hay evidencia de funcionamiento en otros idiomas pese al preentrenamiento multilingüe del modelo base.
- La salida es CTC por fotograma, no texto decodificado: la aplicación debe implementar la decodificación (greedy o beam search) y el alineamiento.
- Entrada restringida a audio mono a 16 kHz; cualquier otra frecuencia o número de canales requiere remuestreo previo.
- Riesgo de errores de transcripción en audio con ruido, dialectos no representados en el fine-tune o recitación rápida; no se documentan tasas de error.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Repositorio sin descargas ni likes en el momento de la consulta y con documentación mínima; no hay garantías de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/afsalm/aneesa-voice-ar
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-arabic
