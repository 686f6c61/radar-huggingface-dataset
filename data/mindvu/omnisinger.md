# mindvu/OmniSinger

## Resumen

OmniSinger es un checkpoint especializado en síntesis de voz cantada (singing voice synthesis, SVS) obtenido mediante fine-tuning del modelo base OmniVoice, desarrollado por el usuario mindvu. Su particularidad es que permite control explícito de la melodía: cada palabra de la letra se anota con su nota MIDI y su duración en centésimas de segundo, de modo que el modelo canta exactamente la secuencia de notas indicada, con el timbre de una grabación de referencia corta proporcionada por el usuario.

El modelo resuelve el problema del control fino sobre la prosodia en la generación de voz cantada: en lugar de inferir una melodía a partir del texto, la recibe de forma explícita mediante etiquetas `palabra{tono:duración}` y pausas `<silence>{0:duración}`. Admite también melismas (una palabra sobre varias notas) y mezcla de idiomas dentro de una misma línea.

Con 612,6 millones de parámetros, salida mono a 24 kHz y licencia CC BY-NC-SA 4.0, se posiciona como una herramienta de investigación y experimentación más que como un componente listo para producción comercial. Su relevancia actual radica en que ofrece control determinista de la melodía sin necesidad de partituras en formato simbólico ni de pipelines separados de alineamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de OmniVoice; no se detalla en la información proporcionada) |
| Parámetros totales | 612.577.288 (612,6 M) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), vietnamita (vi); admite mezcla de ambos en una misma línea |
| Licencia | CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike) |
| Formato de pesos | safetensors (tamaño del repo: 2,5 GB) |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Librería | omnivoice |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base OmniVoice ni la del checkpoint OmniSinger. Se trata de un fine-tuning del checkpoint OmniVoice publicado en el repositorio k2-fsa/OmniVoice, que se usa exactamente igual que un checkpoint OmniVoice estándar; la única diferencia es el formato del texto de entrada, que incorpora etiquetas de tono y duración. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el mecanismo de control melódico mediante etiquetas en el propio texto: `[singing]` activa el modo canto, `palabra{P:D}` fija la nota MIDI P y la duración D en centésimas de segundo, `<silence>{0:D}` introduce un silencio y `palabra{P1:D1,P2:D2}` permite melismas. El parámetro `duration` de la llamada a `generate` debe coincidir con la suma de todas las duraciones anotadas. Si no se proporciona `ref_text`, el modelo obtiene la transcripción de la referencia mediante Whisper ASR de forma automática.

## Capacidades

- Síntesis de voz cantada a partir de texto con control explícito de tono (nota MIDI) y duración por palabra.
- Melismas: una misma palabra cantada sobre varias notas mediante pares `tono:duración` separados por comas.
- Control de pausas y respiraciones mediante etiquetas `<silence>` explícitas.
- Clonación de timbre a partir de un clip de referencia de pocos segundos hasta unos 15 s.
- Transcripción automática de la referencia con Whisper ASR cuando no se aporta `ref_text`.
- Capacidad multilingüe limitada a inglés y vietnamita, con soporte de mezcla de ambos idiomas en una misma línea.
- Modo habla: puede usarse como un OmniVoice normal omitiendo `[singing]` y las etiquetas de nota, aunque está optimizado para canto.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje conversacional).

## Casos de uso

- Prototipado de demos musicales: dado un clip de referencia y una letra anotada con notas MIDI y duraciones, se genera una maqueta cantada de una línea melódica en segundos, útil para validar melodías antes de grabar voces reales.
- Localización de canciones entre inglés y vietnamita: el modelo permite mantener la melodía anotada y cambiar la letra, generando versiones cantadas en el otro idioma con el mismo timbre de referencia.
- Generación de coros y armonías: al poder fijar la nota exacta de cada palabra, se pueden producir varias pistas con el mismo texto pero distintas secuencias de tonos para superponer armonías.
- Investigación en síntesis de voz cantada: sirve como baseline reproducible para experimentos de control prosódico, al permitir aislar la influencia del tono y la duración en la salida.
- Creación de contenido para doblaje musical o parodia: se anota la letra nueva sobre la melodía original y se clona el timbre del cantante de referencia para producir una versión alternativa.
- Pruebas de pronunciación y dicción: cantar frases concretas en inglés o vietnamita con duraciones controladas permite estudiar la inteligibilidad y la naturalidad del modelo por fonema o sílaba.
- Generación de material para videojuegos o aplicaciones interactivas no comerciales: frases cantadas cortas generadas bajo demanda con un timbre concreto, siempre dentro de los términos de la licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 612,6 M de parámetros en float16, los pesos ocupan aproximadamente 1,2 GB; sumando activaciones y buffers de audio, se estima un uso de VRAM en torno a 2-4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; se documenta explícitamente el uso en `cuda:0`, `mps` (Apple Silicon) y `xpu` (Intel Arc).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon vía MPS.
- Opciones de despliegue: la librería `omnivoice` con PyTorch (`pip install omnivoice soundfile torch`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 2,5 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, la categoría de referencia es la de modelos de síntesis de voz cantada con control de melodía, pero no se aportan cifras de parámetros, contexto ni rendimiento de alternativas que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas; además deben respetarse las licencias del modelo base OmniVoice y de los datasets de fine-tuning.
- El autor prohíbe expresamente el uso del modelo para clonación de voz no autorizada; es un riesgo relevante dado que el modelo clona el timbre a partir de un clip de referencia.
- Solo cubre inglés y vietnamita; otros idiomas no están soportados según la información disponible.
- Requiere anotar manualmente cada palabra con tono y duración; las palabras sin etiqueta no se sincronizan correctamente.
- Funciona mejor con frases cortas: para canciones completas hay que dividir en líneas o frases y concatenar el audio, lo que puede introducir discontinuidades.
- El parámetro `duration` debe coincidir exactamente con la suma de las duraciones anotadas; un desajuste puede degradar la salida.
- No se documentan sesgos específicos, pero al ser un modelo de voz clonada hereda los sesgos de los datos de referencia y de entrenamiento del modelo base.
- Riesgo de alucinación acústica: en pasajes ambiguos o con anotaciones incompletas puede generar pronunciaciones o entonaciones no deseadas.
- No es un modelo de lenguaje: no soporta razonamiento, código, tool calling ni agentes.
- El repo tiene muy poca tracción (92 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mindvu/OmniSinger
- Página de demo: https://mindvu.github.io/OmniSinger/
- Repositorio GitHub: https://github.com/MindVu/OmniSinger
- Paper (PDF): https://github.com/MindVu/OmniSinger/blob/main/docs/assets/OmniSinger.pdf
- Modelo base OmniVoice: https://github.com/k2-fsa/OmniVoice
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
