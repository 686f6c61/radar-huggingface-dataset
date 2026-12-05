# 10X-Technologies/lyric-voice-tts-ta

## Resumen

Lyric Voice — Tamil es un modelo de síntesis de voz (text-to-speech) monolingüe desarrollado por 10X Technologies, un equipo de dos personas, y publicado en Hugging Face bajo la Lyric Community License. Convierte texto en tamil escrito en script tamil a audio de 24 kHz con una única voz predefinida llamada "Ahana". El modelo resuelve la necesidad de TTS de calidad para tamil en dispositivos locales (on-device), sin depender de servicios en la nube.

Técnicamente se apoya en la arquitectura Kyutai Pocket TTS: un transformer causal que genera la voz en tramas de 80 ms mediante una cabeza de muestreo por flujo (flow sampling head) y el códec de audio Mimi. El modelo totaliza 336,1 millones de parámetros (316,0 M entrenados más 20,1 M del códec Mimi), con un backbone de 24 capas, anchura 1024 y 16 cabezas de atención. Fue afinado a partir de Pocket TTS English de Kyutai, reemplazando el tokenizador y el embedding de texto por unos específicos para tamil.

Es relevante ahora porque ofrece una alternativa abierta y ligera para TTS en una lengua con poca cobertura en modelos de voz comerciales, con un enfoque explícito en ejecución en CPU y dispositivos modestos. La versión publicada es V1 y el autor anuncia futuras versiones con mayor expresividad, code-switching y menos parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kyutai Pocket TTS: transformer causal con flow sampling head y códec Mimi |
| Parámetros totales | 336.068.290 (316,0 M entrenados + 20,1 M códec Mimi) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Tamil (ta) únicamente |
| Licencia | Lyric Community License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Kyutai Pocket TTS, un transformer causal que sintetiza voz de forma autorregresiva generando una trama de audio de 80 ms en cada paso. Sobre el backbone de 24 capas (302,1 M de parámetros) se sitúa una flow sampling head de 9,8 M de parámetros que modela la distribución de las tramas acústicas, y un embedding de texto de 4,1 M de parámetros. La salida se decodifica con el códec Kyutai Mimi (20,1 M de parámetros), incluido sin modificaciones, que produce audio PCM a 24 kHz.

El tokenizador es un SentencePiece unigram de 4.000 tokens entrenado específicamente para tamil por 10X Technologies. El modelo parte de Pocket TTS English (24 capas) y se afina completamente con un tokenizador y un embedding de texto nuevos. Los datos de entrenamiento consisten en aproximadamente 1.013 horas de voz sintética en tamil, generada con Maya 2 Native (Maya Research) en la voz "Ahana". El ajuste fino se realizó en 2× NVIDIA A100 de 40 GB. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz a partir de texto en tamil escrito en script tamil, con salida de audio a 24 kHz.
- Voz única predefinida ("Ahana"); el modelo ignora otras indicaciones de hablante.
- Ejecución en CPU: la inferencia de referencia funciona sin GPU, cargando aproximadamente 1,3 GB de pesos.
- Lectura de texto con estilo de lectura en voz alta (no conversacional).
- Acepta palabras en inglés siempre que estén transcritas en script tamil.
- No soporta clonación de voz, tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- No soporta números en dígitos ni inglés en alfabeto latino.

## Casos de uso

- Lectura de artículos y contenido web en tamil: el modelo convierte texto en audio para aplicaciones de accesibilidad o consumo de noticias, aprovechando su ejecución en CPU para integrarse en servidores sin GPU.
- Audiolibros y narración de documentos largos: al leer en voz alta con prosodia estable, es adecuado para convertir textos divididos en frases con comas; conviene segmentar manualmente las oraciones largas.
- Asistentes de voz on-device: al ejecutarse en CPU y con un peso de 1,3 GB, puede embeberse en aplicaciones de escritorio o dispositivos con recursos limitados para respuestas habladas en tamil.
- Aprendizaje de tamil: estudiantes y profesores pueden generar pronunciaciones de frases escritas en script tamil, dentro de los usos gratuitos que permite la licencia para uso individual y educativo.
- Localización de interfaces y avisos: empresas con ingresos por debajo de 1 M USD pueden generar mensajes de voz en tamil para apps, webs o dispositivos, con la atribución "Powered by Lyric by 10X Technologies".
- Prototipado de productos de voz para el mercado tamil: investigadores y desarrolladores pueden evaluar la calidad del TTS sin depender de APIs comerciales, con la limitación de una sola voz y sin clonación.
- Generación de contenido de audio para formación interna: lectura de guiones y materiales escritos en tamil, siempre que se respeten las restricciones de la licencia sobre redistribución como servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el modelo pasó por revisión de oyentes humanos para control de calidad y que la variante Lyric Lite es casi 3× más pequeña (418 MB) y 3,2× más rápida que tiempo real en un smartphone Android de gama baja, pero no se aportan métricas objetivas (MOS, WER, RTF) para Lyric Voice.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el flujo de referencia, que se ejecuta en CPU; el modelo carga aproximadamente 1,3 GB de pesos.
- GPU recomendadas: no se especifican; el ajuste fino se hizo en 2× NVIDIA A100 de 40 GB, pero la inferencia documentada es en CPU.
- ¿Cabe en GPU de consumo? Sí, con 1,3 GB de pesos cabría en cualquier GPU de consumo moderna, aunque el autor no documenta un flujo GPU.
- Opciones de despliegue: script `inference.py` incluido en el repositorio, con dependencias de Python 3.10+ y la librería Pocket TTS instalada desde GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para Lyric Voice; solo se indica que Lyric Lite corre 3,2× más rápido que tiempo real en un smartphone de gama baja.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Lyric Voice — Tamil (10X Technologies) | 336,1 M | Tamil | No disponible | Lyric Community License | Voz única, ejecución en CPU, 24 kHz |
| Lyric Lite — Tamil (10X Technologies) | No disponible (418 MB) | Tamil | No disponible | Lyric Community License | Casi 3× más pequeño, 3,2× más rápido que tiempo real en smartphone |
| Lyric Voice — Telugu / Hindi / Malayalam / Kannada (10X Technologies) | 336,1 M (misma familia) | Respectivo idioma | No disponible | Lyric Community License | Misma arquitectura y voz "Ahana" en otros idiomas |
| Kyutai Pocket TTS English | No disponible | Inglés | No disponible | No disponible en la información | Modelo base del que parte el ajuste fino |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Una sola voz: no soporta clonación ni cambio de hablante; ignora otras indicaciones de voz.
- No admite números en dígitos ni inglés en alfabeto latino; solo script tamil.
- Las frases largas sin comas pueden perder palabras; hay que segmentar en pausas naturales.
- Puede producir ocasionalmente un primer sonido suave, palabras mal pronunciadas o repeticiones en pasajes largos.
- Prosodia de lectura en voz alta, no conversacional.
- Riesgo de alucinación acústica y de usos fraudulentos: el autor prohíbe suplantar personas sin consentimiento y engañar o defraudar.
- Licencia restrictiva: uso comercial gratuito solo por debajo de 1 M USD de ingresos anuales; instituciones educativas y edtech solo para investigación y pilotos de hasta 90 días y 100 usuarios; se requiere licencia comercial para ofrecer el modelo o una versión modificada como modelo, API o servicio alojado, y para trabajos a clientes por encima de 1 M USD.
- Prohibida la destilación y el uso de Lyric o sus salidas para entrenar otros modelos.
- Atribución obligatoria: "Powered by Lyric by 10X Technologies".
- El resumen de licencia de la model card no es vinculante; prevalece el texto legal completo del archivo LICENSE.
- Entrenado con voz sintética (Maya 2 Native), lo que puede introducir sesgos o artefactos propios del generador de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10X-Technologies/lyric-voice-tts-ta
- Lyric Lite — Tamil: https://huggingface.co/10X-Technologies/lyric-lite-tts-ta
- Lyric Voice — Telugu: https://huggingface.co/10X-Technologies/lyric-voice-tts-te
- Lyric Voice — Hindi: https://huggingface.co/10X-Technologies/lyric-voice-tts-hi
- Lyric Voice — Malayalam: https://huggingface.co/10X-Technologies/lyric-voice-tts-ml
- Lyric Voice — Kannada: https://huggingface.co/10X-Technologies/lyric-voice-tts-kn
- Muestras de voz: https://huggingface.co/datasets/10X-Technologies/lyric-voice-samples
- Licencia (LICENSE en el repositorio): https://huggingface.co/10X-Technologies/lyric-voice-tts-ta/blob/main/LICENSE
- Contacto para licencia comercial: manibhavan@10xtechnologies.tech
