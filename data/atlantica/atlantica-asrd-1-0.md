# atlantica/atlantica-asrd-1.0

## Resumen

Atlantica ASRD 1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en dariya marroquí y árabe, desarrollado por Atlantica y publicado en Hugging Face el 30 de diciembre de 2026. Está construido sobre `mistralai/Voxtral-Mini-4B-Realtime-Arabic`, un modelo de aproximadamente 4 000 millones de parámetros orientado a transcripción en tiempo real. El objetivo es cubrir un nicho mal servido por los ASR genéricos: audio real de Marruecos, desde notas de voz de WhatsApp y llamadas telefónicas de 8 kHz hasta streaming en directo con 480 ms de latencia.

Su rasgo diferencial es la preservación del code-switching natural dariya + francés (y en menor medida inglés) sin transliterar fonéticamente la dariya al francés: el texto resultante mantiene la escritura árabe para la dariya y latina para los términos franceses. La model card reporta mejoras de entre 10 y 12,6 puntos de WER frente a Jais-ASR en dariya de Casablanca y telefonía de 8 kHz, y un 0 % de alucinaciones en clips de silencio y ruido.

La distribución es mixta: pesos potencialmente descargables desde Hugging Face bajo una licencia propietaria (`atlantica-terms`), y una API gestionada con precios en dírhams marroquíes (8 MAD/100 min en lote, 12 MAD/100 min en tiempo real) y compromiso de retención cero de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; heredada de `mistralai/Voxtral-Mini-4B-Realtime-Arabic` (modelo de audio-texto para ASR en tiempo real) |
| Parametros totales | ~4 000 millones (según el nombre del modelo base Voxtral-Mini-4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (ventana de audio; se documentan ficheros de hasta 25 MB en modo lote y frames PCM16 de 16 kHz en streaming) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Dariya marroquí (`ary`), árabe (`ar`), francés (`fr`), inglés (`en`) |
| Licencia | `atlantica-terms` (licencia propietaria; términos en https://atlantica.ma/terms) |
| Formato de pesos | No disponible (no se especifican safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Voxtral-Mini-4B-Realtime-Arabic`, un modelo de la familia Voxtral de Mistral orientado a transcripción de audio con capacidad de streaming en tiempo real. La model card no detalla la arquitectura interna (codificador de audio, proyector y decodificador de lenguaje), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del ajuste sobre el modelo base.

Lo que sí se documenta es el comportamiento operativo: transcripción por lotes de `wav`, `mp3`, `ogg`, `m4a`, `webm` y `flac` de hasta 25 MB, y streaming por WebSocket con frames PCM16 mono a 16 kHz y 480 ms de latencia. El ajuste parece centrado en robustez acústica en condiciones marroquíes (telefonía de 8 kHz, ruido de calle, silencios) y en la conservación del code-switching, un problema habitual en ASR entrenados mayoritariamente con árabe estándar o francés.

## Capacidades

- Transcripción de voz a texto en dariya marroquí, árabe estándar moderno, francés e inglés.
- Modo lote mediante API compatible con el endpoint `POST /v1/audio/transcriptions` de OpenAI, con formatos `wav`, `mp3`, `ogg`, `m4a`, `webm` y `flac` de hasta 25 MB.
- Modo streaming en tiempo real por WebSocket (`WSS /v1/realtime`) con frames PCM16 mono a 16 kHz y 480 ms de latencia.
- Preservación de code-switching dariya + francés en línea, manteniendo escritura árabe para la dariya y latina para los términos franceses.
- Manejo de audio telefónico de 8 kHz.
- Salida con `verbose_json` en el modo lote.
- Resistencia a alucinaciones en clips sin voz: 0 de 6 clips de silencio y ruido generaron texto en las pruebas publicadas.
- No se documentan capacidades de visión, audio understanding más allá de ASR, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Atención al cliente en dariya: transcripción de llamadas telefónicas de 8 kHz en centros de contacto marroquíes, donde el WER de 51,4 % del modelo frente al 64,0 % de Jais-ASR supone una reducción directa del coste de revisión manual posterior.
- Procesamiento de notas de voz de WhatsApp: transcripción por lotes de mensajes de voz de clientes en comercio electrónico, con soporte de `ogg` y `mp3` de hasta 25 MB por fichero y conservación del francés insertado en la frase.
- Subtitulado en directo de llamadas o eventos: integración del streaming WebSocket con 480 ms de latencia en herramientas de subtitulado o asistencia en vivo para reuniones con participantes marroquíes.
- Búsqueda y analítica sobre archivos de audio: indexación de grabaciones de centros de llamadas, radios locales o entrevistas mediante lotes, aprovechando la salida `verbose_json` para conservar marcas temporales.
- Moderación y auditoría de contenidos de voz: transcripción de audio subido por usuarios en plataformas UGC marroquíes para aplicar filtros de cumplimiento, con la política de retención cero de datos como argumento de privacidad (GDPR y Ley 09-08 de Marruecos).
- Asistentes de voz para aplicaciones móviles: el modo streaming permite construir interfaces de dictado o asistente con respuesta parcial en menos de medio segundo, adecuado para apps de mensajería o CRM en dariya.
- Accesibilidad para hablantes de dariya: generación de transcripciones legibles de contenido en audio para personas sordas, en un idioma con escasa cobertura en herramientas ASR convencionales.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 132 clips de audio marroquí (tasas de error, menor es mejor):

| Conjunto de evaluacion | Atlantica ASRD | Jais-ASR | Diferencia |
|---|---:|---:|---:|
| Dariya marroquí, Casablanca (60 clips) WER | 44,9 % | 55,0 % | −10,1 pts |
| Dariya marroquí, Casablanca (60 clips) CER | 16,2 % | 20,6 % | −4,4 pts |
| Telefonía marroquí 8 kHz (12 clips) WER | 51,4 % | 64,0 % | −12,6 pts |
| Árabe estándar moderno, suelo (20 clips) CER | 1,7 % | 3,0 % | −1,3 pts |
| Trampas de alucinación sin voz (6 clips de silencio/ruido) | 0,0 % (0/6) | 16,7 % (1/6) | −16,7 pts |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de audio estándar como LibriSpeech o FLEURS en la información disponible. La evaluación es interna, con 132 clips, y no se describe la metodología de anotación ni los intervalos de confianza; el tamaño muestral pequeño (especialmente 12 clips de telefonía y 6 de silencio) limita la extrapolación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base tiene unos 4 000 millones de parámetros; como referencia general, un modelo de ese tamaño en FP16 requiere del orden de 8-9 GB de VRAM solo para pesos, pero el dato no está confirmado para esta variante ni se documentan cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta despliegue mediante la API gestionada de Atlantica (endpoints REST y WebSocket). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia local.
- Latencia y throughput: 480 ms de latencia en modo streaming según el autor. No se publica throughput en lote ni latencia por petición en el modo lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlantica ASRD 1.0 | ~4 000 M (base Voxtral-Mini-4B-Realtime-Arabic) | Lote hasta 25 MB; streaming 480 ms | WER 44,9 % dariya Casablanca; WER 51,4 % telefonía 8 kHz | `atlantica-terms` (propietaria) | Hugging Face + API gestionada |
| Jais-ASR | No disponible | No disponible | WER 55,0 % dariya Casablanca; WER 64,0 % telefonía 8 kHz | No disponible en la información | Referencia de comparación en la model card |
| Voxtral-Mini-4B-Realtime-Arabic (Mistral) | ~4 000 M | No disponible | No disponible | No disponible en la información | Modelo base; Hugging Face |

La comparación se limita a los dos modelos citados por el autor. No se dispone de datos de otros ASR de árabe o dariya (por ejemplo, Whisper o MMS) en la información proporcionada, por lo que la comparativa con alternativas ampliamente conocidas queda como no disponible.

## Limitaciones y advertencias

- En ruido extremo de baja relación señal-ruido (por ejemplo, mercados callejeros), la supresión agresiva de silencios puede devolver texto vacío; el autor recomienda normalización de ganancia moderada o prefiltrado con VAD para mejorar la recuperación en grabaciones de campo.
- El WER absoluto en dariya de Casablanca es de 44,9 % y en telefonía de 8 kHz alcanza el 51,4 %: son tasas altas que implican revisión humana en aplicaciones sensibles.
- La evaluación se basa en 132 clips con conjuntos muy pequeños (12 clips de telefonía, 6 de silencio), lo que reduce la fiabilidad estadística de las mejoras reportadas.
- El modelo está entrenado y ajustado para dariya marroquí; el comportamiento fuera de ese registro (otras variantes de árabe, otros dialectos magrebíes) no está documentado.
- Licencia propietaria `atlantica-terms`: es necesario revisar los términos en https://atlantica.ma/terms antes de cualquier uso comercial, redistribución o despliegue propio. No se detallan en la información disponible las restricciones concretas.
- La API gestionada trabaja con precios en MAD prepagados y retención cero de datos; si se usa la API, el cumplimiento (GDPR, Ley 09-08) depende del proveedor y de su Trust Center.
- Riesgo de alucinación en segmentos con voz muy tenue o ruido de fondo no caracterizado: el 0 % reportado cubre solo 6 clips de prueba.
- No se documentan cuantizaciones, formatos de pesos ni recetas de despliegue local, lo que dificulta la inferencia on-premise.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atlantica/atlantica-asrd-1.0
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic
- Web de Atlantica: https://atlantica.ma
- Términos de uso: https://atlantica.ma/terms
- Trust Center: https://atlantica.ma/trust
- Documentación de la API: https://atlantica.ma/api
- Playground de voz: https://atlantica.ma/playground/voice
- Space interactivo: https://huggingface.co/spaces/atlantica/atlantica-voice
- Registro CSA STAR: https://cloudsecurityalliance.org/star/registry/atlantica
- Contacto: contact@atlantica.ma
