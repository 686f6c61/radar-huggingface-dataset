# ampixa/dhimal-tts

## Resumen

Dhimal-tts es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario ampixa y publicado en Hugging Face bajo el identificador `ampixa/dhimal-tts`. Está orientado específicamente al idioma dhimal (código ISO `dhi`), una lengua tibeto-birmana hablada en el este de Nepal y en zonas limítrofes de la India, con un número reducido de hablantes. Se trata, por tanto, de un recurso para una lengua de bajos recursos, un ámbito donde la mayoría de los sistemas TTS comerciales no ofrecen cobertura.

El modelo se distribuye en formato ONNX y emplea la arquitectura VITS a través de la herramienta Piper, un motor de síntesis neuronal ligero pensado para inferencia eficiente incluso en hardware modesto. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un modelo VITS compacto y con pesos exportados a ONNX para despliegue en producción sin dependencias pesadas.

Su relevancia radica en la escasez de sistemas de voz para el dhimal: la mayoría de los modelos multilingües no lo cubren y los hablantes nativos tienen pocas alternativas tecnológicas. El acceso al modelo está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo, y la licencia CC-BY-NC-ND-4.0 limita su uso a fines no comerciales y prohíbe obras derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS), exportado a ONNX y ejecutable con Piper |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ya en ONNX; Piper suele usar variantes int8/fp16, pero no se confirma en la ficha) |
| Idiomas soportados | dhimal (código `dhi`) |
| Licencia | CC-BY-NC-ND-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue. La integración con Piper implica que el modelo está empaquetado para inferencia rápida en CPU, con un formato de pesos ONNX optimizado y un pipeline de fonemización asociado al idioma dhimal.

No se dispone de información sobre el número de horas de audio empleadas, la composición del corpus, el número de tokens o pasos de entrenamiento, ni sobre si se aplicaron técnicas de RLHF o ajuste fino adicional. Tampoco se detalla si el dataset procede de grabaciones de hablantes nativos, de lectura de textos o de otras fuentes. Estos datos no están publicados en la información disponible.

## Capacidades

- Síntesis de voz a partir de texto en idioma dhimal (`dhi`), con salida de audio en formato de onda.
- Integración con el ecosistema Piper, lo que permite su uso mediante la CLI de Piper y librerías compatibles.
- Ejecución en formato ONNX, apta para despliegue en CPU y en entornos con recursos limitados.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta soporte multilingüe más allá del dhimal.
- No se documentan modos especiales como clonación de voz, control de emoción o de prosodia, ni capacidades de visión o audio de entrada.

## Casos de uso

- Preservación lingüística del dhimal: generación de audiolibros y materiales de lectura en voz alta para una lengua con pocos recursos digitales, aprovechando que el modelo está entrenado específicamente para este idioma.
- Accesibilidad para hablantes con discapacidad visual: lectura automática de textos en dhimal en dispositivos de bajo coste, gracias a la inferencia ONNX en CPU.
- Aplicaciones educativas: creación de materiales escolares con pronunciación sintética para la enseñanza del dhimal en comunidades nepalíes.
- Sistemas de anuncios públicos: generación de mensajes de voz en dhimal para radios comunitarias o altavoces en zonas rurales, donde el despliegue en hardware modesto es un requisito.
- Investigación en lenguas de bajos recursos: uso como línea base para experimentos de TTS en lenguas tibeto-birmanas, comparando calidad y naturalidad con otros sistemas.
- Integración en asistentes de voz locales: despliegue en dispositivos embebidos o Raspberry Pi mediante Piper y ONNX, sin conexión a internet y con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y la arquitectura VITS en ONNX, es plausible que el modelo quepa en menos de 1 GB de memoria, aunque no se confirma.
- GPU recomendadas: no se especifican; VITS en ONNX suele ejecutarse en CPU sin necesidad de GPU.
- Compatibilidad con GPU de consumo: probable en cualquier GPU moderna, pero no confirmado.
- Opciones de despliegue: Piper (CLI y librerías), ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ampixa/dhimal-tts | dhimal (`dhi`) | VITS + Piper | ONNX | CC-BY-NC-ND-4.0 | Gated en Hugging Face |
| Modelos Piper multilingües (p. ej. voces de nepalí) | varios | VITS + Piper | ONNX | MIT / otras | Públicos |
| Modelos TTS multilingües comerciales (p. ej. ElevenLabs, Google TTS) | cientos de idiomas | propietaria | API | propietaria | Comercial |
| Modelos TTS open source multilingües (p. ej. Coqui XTTS) | multilingüe | GPT-based TTS | varios | varias | Públicos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-ND-4.0: prohíbe el uso comercial y la creación de obras derivadas; cualquier aplicación en producción con ánimo de lucro queda excluida.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso automatizado.
- Cobertura limitada a un único idioma (dhimal), sin soporte multilingüe.
- No se documentan métricas de calidad (MOS, WER) ni evaluaciones subjetivas, por lo que se desconoce la naturalidad y la inteligibilidad reales.
- Riesgo de alucinación acústica: como todo TTS neuronal, puede generar pronunciaciones incorrectas en palabras fuera del vocabulario o en nombres propios.
- Posibles sesgos derivados de la voz o voces de los hablantes del corpus de entrenamiento (género, edad, dialecto), no documentados.
- Sin información sobre el dataset de entrenamiento, no es posible evaluar la representatividad dialectal del dhimal.
- No apto para clonación de voz ni para control fino de prosodia según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/dhimal-tts
- Piper (motor TTS): https://github.com/rhasspy/piper
- ONNX Runtime: https://onnxruntime.ai/
- Paper de VITS: https://arxiv.org/abs/2106.06103
