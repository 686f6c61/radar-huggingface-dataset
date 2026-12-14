# jafarahmadi/sokhan-goo-v1-persian-farsi

## Resumen

Sokhan-Goo v1 es un modelo de síntesis de voz (text-to-speech) en persa/farsi desarrollado por el usuario de Hugging Face jafarahmadi. Se basa en la arquitectura F5-TTS, un sistema de TTS zero-shot con voice cloning que emplea flow matching sobre representaciones latentes y un vocoder Vocos para la generación de la forma de onda final. El modelo está especializado en el idioma persa y se distribuye bajo licencia MIT, aunque con acceso restringido en el Hub.

El modelo resuelve el problema de generar voz sintética natural en farsi, un idioma con menor cobertura en sistemas TTS comerciales y open source. Al estar construido sobre F5-TTS, hereda la capacidad de clonar voces a partir de una muestra corta de referencia (zero-shot), lo que lo hace útil para doblaje, audiolibros y asistentes conversacionales en persa.

Con aproximadamente 337 millones de parámetros y un repositorio de 0,7 GB, es un modelo de tamaño moderado que puede ejecutarse en hardware de consumo. Su relevancia actual radica en la escasez de sistemas TTS de calidad para farsi y en la posibilidad de adaptarlo con fine-tuning adicional gracias a su licencia permisiva.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (flow matching + vocoder Vocos) |
| Parametros totales | 337.096.836 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa/farsi (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS, un sistema de text-to-speech no autorregresivo que combina un transformer de difusión con flow matching para predecir representaciones mel desde fonemas, junto con un vocoder Vocos que convierte esas representaciones en audio. Esta aproximación permite generación paralela (no secuencial token a token), lo que reduce la latencia frente a modelos autorregresivos.

El modelo está especializado en persa mediante fine-tuning sobre el checkpoint base de F5-TTS, aunque no se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus persa utilizado ni si se aplicaron técnicas de alineamiento o preferencia. La etiqueta "zero-shot-tts" y "voice-cloning" indica que conserva la capacidad de clonar voces con una muestra de referencia, y "phoneme-to-speech" sugiere que la entrada puede ser texto o fonemas.

## Capacidades

- Síntesis de voz en persa/farsi a partir de texto.
- Clonación de voz zero-shot: genera audio imitando el timbre de una muestra de referencia corta.
- Entrada basada en fonemas (phoneme-to-speech), útil para control preciso de pronunciación.
- Generación no autorregresiva mediante flow matching, con menor latencia que modelos AR.
- Salida de audio de alta fidelidad gracias al vocoder Vocos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: limitadas al persa según la model card.
- Capacidades especiales: voice cloning y zero-shot TTS.

## Casos de uso

- Audiolibros en persa: el modelo puede narrar textos largos con una voz consistente clonada a partir de una muestra del narrador, manteniendo el timbre a lo largo de capítulos gracias a la clonación zero-shot.
- Doblaje y localización de vídeo: se usa una muestra del actor original para generar una pista de voz en farsi que preserve el timbre, integrable en pipelines de postproducción.
- Asistentes de voz para atención al cliente: permite construir IVR o chatbots hablados en persa con una voz de marca personalizada, sin necesidad de entrenar un modelo desde cero.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o dislexia en comunidades persófonas, con voces naturales y personalizables.
- Generación de contenido para redes y pódcast: producción rápida de locuciones en farsi con una voz clonada del creador, reduciendo costes de grabación.
- Investigación en TTS de bajos recursos: sirve como checkpoint base para fine-tuning en variantes dialectales del persa o para experimentos de flow matching, dada su licencia MIT.
- Pruebas de pronunciación y aprendizaje de idiomas: generación de audio fonémico controlado para materiales de enseñanza del farsi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 337 M de parámetros en precisión completa (fp32) se requieren aproximadamente 1,3 GB solo para pesos; en fp16 alrededor de 0,7 GB, más overhead del vocoder y del pipeline de flow matching (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs integradas con suficiente memoria compartida para fp32.
- Opciones de despliegue: la librería f5-tts (referenciada en los tags) es la vía principal; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sokhan-Goo v1 (este) | 337 M | Persa | Sí (zero-shot) | MIT | Gated en HF |
| F5-TTS base | ~336 M | Multilingüe (inglés, chino) | Sí (zero-shot) | MIT (según repo original) | Público en HF |
| XTTS v2 (Coqui) | ~467 M | Multilingüe (incluye algunos idiomas) | Sí (zero-shot) | Coqui Public Model License | Público en HF |
| VITS (modelos por idioma) | Variable (~20-80 M) | Por idioma | No (requiere entrenamiento) | Variable | Variable |

La comparativa se basa en características públicas de los modelos citados; no se dispone de métricas de calidad (MOS, WER) para Sokhan-Goo v1 que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta persa/farsi; no se debe esperar calidad en otros idiomas.
- No se han publicado métricas objetivas (MOS, similitud de hablante, WER) que permitan evaluar su calidad real frente a alternativas.
- Riesgo de alucinación acústica: los modelos TTS pueden producir artefactos, pronunciaciones incorrectas o ruido en textos con números, siglas o préstamos léxicos.
- Sesgos potenciales derivados del corpus de entrenamiento (no documentado): posibles sesgos de género, acento o registro.
- La clonación de voz plantea riesgos éticos y legales (suplantación, deepfakes); la licencia MIT no exime del cumplimiento de normativas de protección de datos y consentimiento.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar el despliegue automatizado en producción.
- Sin información sobre límites de longitud de texto de entrada ni sobre estabilidad en secuencias largas.
- Sin garantías de mantenimiento o soporte por parte del autor (0 descargas, 0 likes en el momento de la ficha).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jafarahmadi/sokhan-goo-v1-persian-farsi
- Repositorio F5-TTS (arquitectura base): https://github.com/SWivid/F5-TTS
- Vocoder Vocos: https://github.com/charactr-platform/vocos
- Librería f5-tts en PyPI: https://pypi.org/project/f5-tts/
