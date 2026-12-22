# Dancenteno/voz-oliver-piper

## Resumen

Voz Oliver es un modelo de síntesis de voz (text-to-speech) en inglés basado en la arquitectura Piper, desarrollado por el usuario Dancenteno. Se trata de una voz masculina sintética diseñada para narración de historias, con un tono suave, amable y ligeramente juguetón, pensada para la sección de narración en inglés de la aplicación DriveRead.

El modelo es un Piper `medium` de un solo hablante, con una frecuencia de muestreo de 22.050 Hz, distribuido en formato ONNX. Se ha generado mediante un proceso sintético completo: la voz se diseñó con Qwen3-TTS (VoiceDesign), se generaron clips leyendo frases en inglés de Common Voice (CC0), se filtraron con Whisper large-v3 y finalmente se ajustó un modelo Piper `medium` a partir del checkpoint de dominio público `ljspeech` de `rhasspy/piper-checkpoints` durante 800 épocas.

Su relevancia radica en ser un ejemplo de creación de voces sintéticas ligeras y desplegables localmente con licencia Apache 2.0, sin imitar a ninguna persona real, lo que facilita su uso en aplicaciones de narración y lectura en voz alta con requisitos de cómputo muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (TTS neuronal, modelo `medium`, un solo hablante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el modelo es `medium`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` y `.onnx.json`) |

## Arquitectura y entrenamiento

Voz Oliver sigue la arquitectura Piper, un sistema de síntesis de voz neuronal orientado a inferencia local eficiente. El modelo es de tipo `medium`, con un solo hablante y una salida de audio a 22.050 Hz. No se dispone de detalles sobre el número de parámetros ni sobre la arquitectura interna concreta (codificador de texto, decodificador acústico, vocoder) más allá de lo indicado por el formato Piper.

El proceso de entrenamiento fue completamente sintético en tres fases: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) a partir de una descripción textual; después se generaron clips leyendo frases en inglés extraídas de Common Voice (CC0); esos clips se filtraron con Whisper large-v3 para garantizar calidad; y finalmente se ajustó un modelo Piper `medium` a partir del checkpoint de dominio público `ljspeech` de `rhasspy/piper-checkpoints` durante 800 épocas. El repositorio incluye dos checkpoints: `en_US-oliver-mejor_mos-medium.onnx` (mejor puntuación MOS) y `en_US-oliver-ultimo-medium.onnx` (último checkpoint). No se menciona el uso de RLHF ni DPO, dado que no aplica a este tipo de modelo.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio a 22.050 Hz.
- Voz masculina de un solo hablante con estilo de narrador de historias (suave, amable, cálido, ligeramente juguetón).
- Diseñada específicamente para narración de cuentos y lectura en voz alta.
- Inferencia local mediante la librería `piper-tts`, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento ni capacidades de visión o audio de entrada.

## Casos de uso

- Narración de cuentos y audiolibros: el modelo está entrenado específicamente para leer historias con un tono cálido y expresivo, adecuado para aplicaciones de lectura infantil o narración literaria.
- Lectura en voz alta integrada en aplicaciones móviles: al ser un modelo Piper `medium` en ONNX, puede ejecutarse en dispositivos con recursos limitados, como la sección de narración en inglés de DriveRead.
- Asistentes de accesibilidad: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura, con inferencia local que evita enviar datos a la nube.
- Generación de contenido educativo: locución de materiales didácticos en inglés con una voz consistente y sin costes de API.
- Prototipado de interfaces de voz: evaluación de voces sintéticas en asistentes, chatbots de voz o sistemas de lectura de notificaciones.
- Producción de audio para vídeos y pódcasts: generación de locuciones en inglés para contenido narrativo o explicativo con licencia Apache 2.0, sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento mencionado en la model card es que el checkpoint `en_US-oliver-mejor_mos-medium.onnx` corresponde a la mejor puntuación MOS del entrenamiento de 800 épocas, pero no se proporciona el valor numérico de dicha puntuación ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo ligero que cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponible; al ser un modelo Piper `medium` en ONNX, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del repositorio (0,1 GB).
- Opciones de despliegue: `piper-tts` (librería oficial de Piper), con soporte de ejecución local mediante ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Voz Oliver (Dancenteno) | Piper `medium`, un hablante | Inglés | Apache 2.0 | ONNX | Hugging Face |
| Piper `ljspeech` (rhasspy) | Piper, un hablante | Inglés | Dominio público (según la model card) | ONNX | `rhasspy/piper-checkpoints` |
| Qwen3-TTS (VoiceDesign) | TTS generativo | Multilingüe (según el autor) | Apache 2.0 | no disponible | Usado para diseñar la voz |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos específicos; al ser una voz sintética diseñada a partir de una descripción textual, no imita a ninguna persona real.
- Riesgo de alucinación: no aplica en el sentido habitual de los LLM, pero un modelo TTS puede producir prosodia incorrecta o pronunciaciones erróneas en palabras poco frecuentes o nombres propios.
- Limitaciones de contexto o idioma: solo soporta inglés; no hay soporte multilingüe. La entrada se procesa por frase, sin ventana de contexto larga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de licencia y la atribución correspondiente.
- Caveats para producción: el modelo se entrenó con datos sintéticos filtrados por Whisper large-v3, lo que puede introducir artefactos propios del filtrado. No se han publicado métricas objetivas de calidad (MOS numérico, WER) ni pruebas de robustez en dominios distintos al narrativo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-oliver-piper
- Repositorio Piper: https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper: `rhasspy/piper-checkpoints` (referenciado en la model card)
