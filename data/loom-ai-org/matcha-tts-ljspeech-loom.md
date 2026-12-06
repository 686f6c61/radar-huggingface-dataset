# loom-ai-org/matcha-tts-ljspeech-loom

## Resumen

Matcha-TTS (LJSpeech) es un checkpoint de síntesis de voz basado en flow matching, originalmente desarrollado en el repositorio Matcha-TTS de Shivam Mehta, y exportado aquí al formato GGUF de loom.cpp por loom-ai-org. El modelo no procesa texto directamente: recibe identificadores de fonemas y genera audio a 22050 Hz. Esta exportación empaqueta los pesos originales sin modificaciones, junto con la tabla de símbolos, el grafo computacional y un driver de inferencia en un único fichero autodescriptivo.

El modelo cuenta con 32.130.325 parámetros y está entrenado sobre el corpus LJSpeech en inglés, por lo que su dominio queda restringido a voces de un único hablante en ese idioma. Su relevancia actual reside en la integración con el ecosistema loom.cpp/loom-py, que permite ejecutar TTS en un runtime propio con soporte de streaming por frases y una pasarela de fonemización configurable mediante léxicos IPA externos.

La licencia MIT y el tamaño reducido del repositorio (1,2 GB) lo hacen adecuado para prototipado rápido y despliegue en entornos con recursos limitados, aunque la calidad final depende críticamente del fonemizador que se le proporcione al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching para TTS (Matcha-TTS), exportada a GGUF de loom.cpp |
| Parametros totales | 32.130.325 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de TTS por fonemas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (matcha-tts-ljspeech.gguf) |
| Frecuencia de muestreo de salida | 22050 Hz |
| Entrada | Identificadores de fonemas (IPA) o texto con fonemizador integrado |
| Tamano del repositorio | 1,2 GB |
| Libreria | loom-py-rt (PyPI) |

## Arquitectura y entrenamiento

Matcha-TTS emplea un enfoque de flow matching para la síntesis de voz, una alternativa a los modelos de difusión que aprende una transformación continua entre una distribución de ruido y la distribución de mel-espectrogramas. El checkpoint exportado corresponde al entrenamiento sobre LJSpeech, un corpus de audio en inglés de un único hablante femenino, lo que explica la restricción a un solo timbre de voz y a un único idioma.

La exportación a GGUF mediante loom-exporter preserva los pesos originales e incorpora la topología del grafo, la tabla de símbolos de fonemas y un script de driver que documenta los argumentos aceptados por el modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, dado que el autor no las detalla en la model card.

Como innovación destacable, el fichero GGUF es autodescriptivo: el driver embebido define la interfaz de inferencia y el modelo puede ejecutarse con streaming por frases (aunque `stream.exact` es False, los empalmes difieren de una inferencia única sobre el texto completo). La fonemización se delega a un componente externo configurable mediante léxicos en formato TSV.

## Capacidades

- Síntesis de voz a partir de fonemas IPA, con tabla de símbolos incluida en el GGUF.
- Fonemización integrada basada en reglas (orthography2ipa) para entrada de texto directo.
- Soporte de léxicos externos para mejorar la precisión en inglés: el repositorio incluye la lista británica de ipa-dict (~65.119 palabras con estrés).
- Streaming por frases mediante `model.text2speech.stream`, útil para reproducción incremental.
- Control de la frecuencia de muestreo de salida (22050 Hz) como parámetro de inferencia.
- Salida de audio en formato WAV mediante el método `audio.save`.
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de texto-a-voz.
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.

## Casos de uso

- Generación de locuciones para audiolibros y contenido editorial en inglés: el modelo sintetiza voz a partir de fonemas con control total sobre la pronunciación, lo que permite corregir manualmente palabras problemáticas antes de la síntesis.
- Prototipado de asistentes de voz: al ejecutarse sobre loom-py con streaming por frases, se puede integrar en un bucle de conversación que reproduzca cada oración conforme se genera, reduciendo la latencia percibida.
- Pruebas de accesibilidad y lectura de textos: conversión de documentos en inglés a audio para sistemas de lectura asistida, con la ventaja de un repositorio de 1,2 GB que cabe en entornos modestos.
- Investigación en síntesis de voz: el checkpoint sirve como referencia para comparar técnicas de flow matching frente a difusión o modelos autorregresivos, al estar los pesos disponibles sin modificaciones.
- Evaluación de fonemizadores: al aceptar fonemas IPA externos, permite medir el impacto de distintos G2P (por ejemplo, con o sin léxico) sobre la calidad final del audio.
- Integración en pipelines de generación de contenido: producción por lotes de clips de audio en inglés a partir de guiones, con control de la tasa de muestreo y guardado directo a WAV.
- Desarrollo de aplicaciones de voz offline: el runtime loom.cpp y el formato GGUF permiten despliegues sin dependencia de servicios en la nube, adecuados para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 32,1 millones de parámetros, el peso de los pesos en FP32 ronda los 128 MB, por lo que el modelo es muy ligero en memoria.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna debería poder ejecutarlo, aunque no hay datos oficiales de compatibilidad.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido número de parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: runtime loom.cpp a través de la librería loom-py-rt (PyPI), con instalación mediante `pip install -U "loom-py-rt[hub,phonemes]>=1.0.0"`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Matcha-TTS LJSpeech (este) | 32,1 M | No aplica | Inglés | MIT | GGUF (loom.cpp) |
| Alternativas de TTS open source | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han publicado métricas que permitan una comparación rigurosa con otras arquitecturas de TTS.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre LJSpeech: un único hablante y un único idioma (inglés), sin capacidad de clonación de voz ni multilingüismo.
- La calidad depende críticamente del fonemizador: sin un léxico de referencia, palabras como "time" se pronuncian incorrectamente (/tɪm/ en lugar de la forma esperada), según advierte la propia model card.
- El modelo no procesa texto de forma nativa: requiere fonemas IPA o un G2P externo, lo que añade una dependencia y una fuente potencial de errores.
- La frecuencia de muestreo (22050 Hz) no está declarada en el GGUF; si se pasa un valor incorrecto, el audio se reproduce a velocidad distinta sin generar error.
- El streaming no es exacto: los empalmes entre frases difieren de una inferencia única sobre el texto completo.
- La model card califica el soporte de fonemización como trabajo en curso ("work in progress"), con dependencias minimizadas por motivos de licencia.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de artefactos acústicos o pronunciaciones erróneas ante fonemas fuera de distribución.
- Licencia MIT: permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original de Matcha-TTS y del léxico ipa-dict (también MIT).
- No se documentan sesgos específicos, aunque al entrenarse sobre un único hablante y corpus, la voz generada refleja las características de ese hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/matcha-tts-ljspeech-loom
- Repositorio Matcha-TTS original: https://github.com/shivammehta25/Matcha-TTS
- loom.cpp: https://github.com/loom-ai-org/loom.cpp
- loom-exporter: https://github.com/loom-ai-org/loom-exporter
- loom-py: https://github.com/loom-ai-org/loom-py
- Léxico ipa-dict: https://github.com/open-dict-data/ipa-dict
