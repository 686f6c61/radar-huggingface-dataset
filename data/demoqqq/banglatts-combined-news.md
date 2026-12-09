# demoqqq/banglatts-combined-news

## Resumen

BanglaTTS Combined News es un modelo de síntesis de voz (text-to-speech) en bengalí, publicado por el usuario demoqqq en Hugging Face, orientado específicamente a la lectura de textos periodísticos. Se trata de un ajuste fino del modelo EMTIAZZ/bangladeshi-bangla-tts-vits, basado en la arquitectura VITS, y se distribuye en formato ONNX para su ejecución offline en Android mediante la librería sherpa-onnx. Su función es servir como motor de voz de la aplicación BanglaTTS, convirtiendo texto bengalí en audio de una única voz con entonación de locutor de noticias.

El modelo se entrenó sobre 1.262 fragmentos de audio durante 100 épocas, con un conjunto de datos diseñado para cubrir las dificultades específicas del bengalí escrito: conjuntos de consonantes (conjuncts), dígitos, años, cantidades en takas, porcentajes, horas, nombres de distritos y nombres de personas. El repositorio ocupa 1,2 GB e incluye únicamente el modelo ONNX y la tabla de tokens (84 entradas), sin pesos en otros formatos ni código de inferencia.

Se trata de un modelo de nicho, con 12 descargas y sin métricas publicadas, cuya relevancia radica en ser una pieza de infraestructura para una aplicación concreta de TTS offline en bengalí, un idioma con relativamente pocos recursos de voz abiertos. No es un modelo de lenguaje, sino un sistema acústico de conversión texto-a-voz de un solo hablante; no dispone de control emocional y el propio autor indica que las variantes de alegría o tristeza quedan para futuros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS), ajuste fino |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS); la app segmenta el texto por puntuación |
| Tipos de cuantizacion | no disponible (se distribuye un único `model.onnx`) |
| Idiomas soportados | bengalí |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) compatible con sherpa-onnx, más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma directa desde texto sin necesidad de un vocoder separado, lo que facilita su despliegue en dispositivos móviles. En este caso se parte de los pesos de EMTIAZZ/bangladeshi-bangla-tts-vits y se realiza un ajuste fino sobre un corpus propio.

El conjunto de entrenamiento consta de 1.262 clips pertenecientes a la denominada "Kiki lineage": lecturas de noticias originales más frases de cobertura que incorporan conjuncts bengalíes, dígitos, años, importes en takas, porcentajes, horas, distritos y nombres de personas. El entrenamiento se extendió durante 100 épocas. No se documentan en la model card el número de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a TTS). La innovación principal es de ingeniería de despliegue: el modelo se exporta a ONNX con metadatos y se acompaña de una tabla de tokens de 84 líneas para su uso con sherpa-onnx, y la aplicación segmenta el texto solo tras signos de puntuación (। ? ! . , ') para evitar cortes a mitad de palabra.

## Capacidades

- Síntesis de voz en bengalí a partir de texto, con una única voz de locutor.
- Lectura de textos periodísticos con entonación adecuada a noticias.
- Pronunciación entrenada específicamente para conjuncts bengalíes, dígitos, años, cantidades en takas, porcentajes, horas, distritos y nombres propios.
- Segmentación controlada por puntuación en la app: pausas breves en cada signo, sin cortes a mitad de palabra.
- Ejecución offline en Android mediante sherpa-onnx (modelo VITS + tokens.txt).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de control emocional: alegría, tristeza u otras emociones quedan para modelos futuros según el autor.
- No es multimodal: no procesa visión, audio de entrada ni texto generado.

## Casos de uso

- Lectura de noticias en una app Android: el modelo convierte titulares y cuerpo de noticias en audio offline, con pausas naturales tras la puntuación, lo que encaja con el consumo de prensa en movilidad sin conexión.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o apps de accesibilidad en bengalí, permite escuchar contenido escrito con una voz entrenada para cifras, fechas y nombres propios.
- Locución de boletines informativos breves: para radios comunitarias o podcasts que necesiten generar un boletín en bengalí a partir de texto, el modelo ofrece una voz consistente de locutor de noticias.
- Anuncios y avisos institucionales: lectura automatizada de comunicados con importes en takas, porcentajes y fechas, campos cubiertos explícitamente por el corpus de entrenamiento.
- Contenido educativo en bengalí: narración de materiales que incluyan distritos, nombres de personas y cifras, gracias a la cobertura específica de esas categorías en el ajuste fino.
- Pruebas de integración TTS en pipelines móviles: al ser un ONNX compatible con sherpa-onnx, sirve para validar flujos de síntesis offline en Android antes de escalar a otros idiomas o voces.
- Generación de audio para prototipos de asistentes por voz en bengalí: útil en entornos sin conectividad donde no se puede recurrir a APIs de TTS en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 1,2 GB y el modelo es un VITS de un solo hablante, por lo que la huella en memoria es moderada, pero no se documenta el tamaño exacto de parámetros.
- GPU recomendadas: no disponible; el destino principal es CPU en dispositivos Android mediante sherpa-onnx.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo ONNX de TTS, es probable su ejecución en CPU, pero no hay datos publicados.
- Opciones de despliegue: sherpa-onnx (modelo VITS + tokens.txt) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BanglaTTS Combined News (demoqqq) | VITS ajustado | Bengalí | ONNX | no disponible | Hugging Face, 12 descargas |
| EMTIAZZ/bangladeshi-bangla-tts-vits | VITS | Bengalí | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas TTS multilingües open source (p. ej. Coqui TTS, Piper) | VITS / otros | Multilingüe | ONNX / otros | varía según proyecto | Repositorios públicos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a arquitectura, idioma, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo de un solo hablante: no permite seleccionar voces ni estilos.
- Sin control emocional: el autor indica explícitamente que las variantes de alegría o tristeza serán modelos futuros.
- Entrenado para lectura de noticias: su comportamiento fuera de ese dominio (conversación, poesía, textos técnicos) no está validado.
- Corpus de entrenamiento pequeño (1.262 clips): riesgo de pronunciación deficiente en palabras fuera de las categorías cubiertas.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Sin benchmarks ni métricas de calidad (MOS, WER) publicadas.
- Dependencia de sherpa-onnx y de la segmentación por puntuación de la app: un uso fuera de ese entorno requiere adaptar el pipeline.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas o artefactos en texto ambiguo o mal puntuado.
- Repositorio con muy poca tracción (12 descargas, 0 likes): escaso soporte comunitario y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/demoqqq/banglatts-combined-news
- Modelo base: https://huggingface.co/EMTIAZZ/bangladeshi-bangla-tts-vits
- sherpa-onnx (runtime de despliegue): https://github.com/k2-fsa/sherpa-onnx
