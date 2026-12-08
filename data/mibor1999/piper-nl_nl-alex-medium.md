# Mibor1999/piper-nl_NL-alex-medium

## Resumen

Piper Dutch — Alex (Medium) es un modelo de síntesis de voz (text-to-speech) para neerlandés de los Países Bajos (`nl-NL`) construido sobre el motor Piper TTS y distribuido en formato ONNX. Lo publica el usuario Mibor1999 como un reempaquetado del modelo original de la voz Alex del repositorio oficial de voces de Rhasspy, adaptado para que sea compatible con el registro de modelos de Speaches. No se trata de un modelo entrenado desde cero por este autor, sino de una redistribución con la estructura de ficheros que espera Speaches.

La relevancia de este repositorio es práctica: facilita el despliegue de una voz neerlandesa de calidad media dentro de infraestructuras que ya usan Speaches como servidor de TTS, sin necesidad de descargar manualmente los artefactos del repositorio de Rhasspy ni de adaptar la configuración. El modelo ocupa aproximadamente 0,1 GB y genera audio a 22.050 Hz.

Se trata de un modelo pequeño y especializado, no de un LLM: no procesa instrucciones ni mantiene conversaciones, sino que convierte texto neerlandés en una forma de onda de audio. Su licencia MIT permite uso comercial sin restricciones adicionales, lo que lo hace adecuado para integrarse en productos de accesibilidad, lectura de contenidos o asistentes de voz en neerlandés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Piper TTS (modelo acústico neuronal con sintetizador vocacional, exportado a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-speech; procesa texto de entrada, sin ventana de contexto publicada) |
| Tipos de cuantización | no disponible (el repositorio solo distribuye `model.onnx`) |
| Idiomas soportados | neerlandés (`nl-NL`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `config.json`) |
| Frecuencia de muestreo | 22.050 Hz |
| Voz | Alex (calidad medium) |
| Tamaño del repositorio | ~0,1 GB |
| Motor | Piper TTS |
| Compatibilidad | Speaches (modelo Piper personalizado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Piper TTS, un sistema de síntesis de voz neuronal ligero pensado para inferencia en CPU y en dispositivos de recursos limitados. Piper combina un modelo acústico que predice representaciones intermedias a partir del texto fonemizado con un vocoder que genera la forma de onda final; el conjunto se exporta a ONNX para su ejecución con ONNX Runtime. El repositorio no detalla la topología interna concreta (número de capas, dimensión oculta ni parámetros), por lo que esos datos no están disponibles.

Según la model card, la voz Alex se entrenó con los OHF Voice Datasets (licencia CC0) y se obtuvo mediante fine-tuning a partir de la voz neerlandesa RDH medium. El autor del reempaquetado no aporta información sobre número de tokens, horas de audio, composición exacta del dataset ni sobre si se aplicaron técnicas de alineamiento o ajuste fino adicionales más allá de lo indicado. Tampoco se documentan innovaciones técnicas propias de esta redistribución: el valor añadido es la estructura de ficheros compatible con Speaches.

## Capacidades

- Síntesis de voz a partir de texto en neerlandés (`nl-NL`) con la voz Alex en calidad medium.
- Generación de audio a 22.050 Hz en formato ONNX, ejecutable con ONNX Runtime.
- Integración directa con Speaches como modelo Piper personalizado, identificado por `Mibor1999/piper-nl_NL-alex-medium`.
- Conversión de texto a voz orientada a lectura de contenidos y respuestas habladas; no realiza razonamiento, traducción ni generación de texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al neerlandés; no se documentan otras lenguas.
- No dispone de modo de razonamiento, visión ni audio de entrada.

## Casos de uso

- Lectura de artículos y contenidos web en neerlandés: el modelo convierte el texto de una página en audio a 22.050 Hz, adecuado para integrarse en extensiones de lectura o sistemas de accesibilidad para usuarios neerlandeses.
- Asistentes de voz para atención al cliente en neerlandés: se puede encadenar un LLM que genere la respuesta y usar este modelo para vocalizarla, aprovechando su licencia MIT y su bajo coste de inferencia en CPU.
- Sistemas de navegación y avisos hablados: la voz medium ofrece una latencia baja y un tamaño reducido (~0,1 GB), lo que permite desplegarla en dispositivos embebidos o en el edge para instrucciones de conducción o mensajes de estado.
- Accesibilidad para personas con discapacidad visual: lectura de documentos, correos o interfaces en neerlandés dentro de aplicaciones de escritorio o móviles que ejecuten ONNX Runtime.
- Generación de audio para contenidos educativos y podcasts: producción de narraciones en neerlandés para cursos, audiolibros o material formativo, con la ventaja de que la licencia MIT permite uso comercial.
- Pruebas y prototipado de pipelines TTS con Speaches: al estar reempaquetado para el registro de Speaches, sirve para validar flujos de síntesis en entornos de desarrollo sin tener que preparar manualmente los artefactos de Rhasspy.
- Integración en sistemas de megafonía o anuncios automatizados: generación de avisos pregrabados o dinámicos en neerlandés para estaciones, aeropuertos o comercios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (MOS, WER, MCD) ni comparaciones objetivas con otras voces Piper o sistemas TTS comerciales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es probable que quepa en memoria de CPU sin GPU dedicada, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponibles; Piper está diseñado para ejecutarse en CPU con ONNX Runtime, por lo que no requiere GPU.
- ¿Cabe en GPU de consumo? Sí, con toda probabilidad, dado el tamaño del repositorio, aunque no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: Speaches (compatibilidad declarada), ONNX Runtime y, por herencia del ecosistema Piper, herramientas compatibles con modelos Piper en formato ONNX. No se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Calidad | Formato | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| Piper nl_NL Alex medium (este) | neerlandés | medium | ONNX | MIT | no aplica | Hugging Face (reempaquetado para Speaches) |
| Piper nl_NL RDH medium | neerlandés | medium | ONNX | MIT | no aplica | Repositorio rhasspy/piper-voices |
| Piper nl_NL otras voces (medium) | neerlandés | medium | ONNX | MIT | no aplica | Repositorio rhasspy/piper-voices |
| Coqui TTS (voces neerlandesas) | neerlandés | variable | varios | según modelo | no aplica | Repositorios comunitarios |

La comparación directa con alternativas comerciales (ElevenLabs, Azure TTS) no está disponible en la información proporcionada. Frente a otras voces Piper, la diferencia principal de este repositorio es el reempaquetado para Speaches y la voz Alex concreta; el rendimiento objetivo no se ha publicado.

## Limitaciones y advertencias

- Es un modelo TTS, no un LLM: no razona, no responde preguntas ni mantiene conversaciones; cualquier expectativa de ese tipo es un error de uso.
- Solo soporta neerlandés (`nl-NL`); el texto en otros idiomas puede producir una pronunciación incorrecta o ininteligible.
- No se han publicado métricas de calidad (MOS, WER) ni evaluaciones de sesgos o naturalidad; la calidad medium de Piper es funcional pero inferior a la de sistemas TTS neuronales de mayor tamaño.
- Riesgo de prosodia incorrecta en textos con abreviaturas, siglas, números o nombres propios no cubiertos por el fonemizador de Piper.
- La licencia MIT permite uso comercial, pero el autor del reempaquetado no ofrece garantías sobre el modelo original; conviene conservar el aviso de copyright incluido en el repositorio.
- El modelo es una redistribución, no un entrenamiento nuevo: los fallos o limitaciones de la voz Alex original se heredan sin cambios.
- No se documentan requisitos de hardware ni latencias, por lo que la planificación de producción debe basarse en pruebas propias.
- El repositorio tiene muy pocas descargas (40) y ningún like, lo que sugiere poca validación comunitaria; conviene verificar la integridad de los ficheros antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mibor1999/piper-nl_NL-alex-medium
- Repositorio original de voces Piper (Rhasspy): https://huggingface.co/rhasspy/piper-voices/tree/main/nl/nl_NL/alex/medium
- OHF Voice Datasets: https://github.com/OHF-Voice/voice-datasets
- Proyecto Piper TTS: https://github.com/rhasspy/piper
- Speaches: no se ha proporcionado enlace en la información disponible.
