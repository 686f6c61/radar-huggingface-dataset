# erickdoppler/liltts-english

## Resumen

liltts-english es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario de Hugging Face erickdoppler, consistente en un ajuste fino del modelo base skypro1111/liltts. El modelo combina un sintetizador de unos 14 millones de parámetros con un banco de 247 voces en su primera versión, además de una segunda versión (v2) con seis voces construidas a partir de habla generada por Kokoro-82M. Genera audio mono a 24 kHz y está pensado para ejecutarse tanto en CPU como directamente en el navegador mediante ONNX Runtime.

Su relevancia práctica radica en el reducido tamaño del modelo (repositorio de 0,3 GB, pesos ONNX y PyTorch) y su licencia MIT, lo que facilita la integración en aplicaciones ligeras de lectura en voz alta, asistentes locales o demos web sin depender de infraestructura GPU. La v2 añade seis voces identificables (Eric, Liam, Bella, Heart, River y Sarah) entrenadas sobre datos sintéticos, evitando el uso de grabaciones de personas reales para esa versión.

El modelo se publicó en diciembre de 2026 y se distribuye junto a utilidades de instalación y un frontend basado en el diccionario de pronunciación CMU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | liltts (síntesis de voz), distribución ONNX y PyTorch; detalles internos de arquitectura no disponibles |
| Parámetros totales | Aproximadamente 14 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de TTS); límites de longitud de texto en `voices.json`, valor no disponible |
| Tipos de cuantización | No especificados; el autor distribuye pesos ONNX y PyTorch sin detallar cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`liltts-english.pt`, `liltts-english-v2.pt`) y ONNX (`model.onnx`) |

Otros datos técnicos: frecuencia de muestreo de 24 kHz, audio mono, 247 voces en la versión original y 6 voces en la v2, diccionario de pronunciación CMU incluido (`cmudict.dict.gz`), tamaño del repositorio 0,3 GB, pipeline `text-to-speech`, librería `liltts`.

## Arquitectura y entrenamiento

El modelo parte del modelo base skypro1111/liltts, concretamente de su voz base en ucraniano bajo licencia MIT, y se ajusta en inglés sobre el corpus LibriTTS-R `train-clean-100`: aproximadamente 42 horas de habla y 27.423 grabaciones. El entrenamiento se realizó en tres fases: 104.000 pasos para la voz base y después dos etapas de audio de 20.000 pasos cada una. Las cinco voces base originales se eliminaron del archivo resultante.

La versión v2 se entrenó con liltts v2 y sus seis voces aprendieron de habla generada con Kokoro-82M (Apache-2.0), no de grabaciones de personas reales. El texto de entrenamiento procede de Tatoeba (CC BY 2.0 FR), transcripciones de LibriTTS-R (CC BY 4.0) y libros de Project Gutenberg. El model card no describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal, ni detalla la composición exacta del dataset más allá de las fuentes citadas.

## Capacidades

- Síntesis de voz en inglés a 24 kHz mono a partir de texto.
- 247 voces en la versión original, con índice y género en `voices.json`.
- Seis voces en la v2: Eric y Liam (hombres), Bella, Heart, River y Sarah (mujeres).
- Ejecución en CPU y en navegador mediante ONNX Runtime.
- Pronunciación apoyada en el diccionario CMU; palabras ausentes se resuelven con reglas ortográficas simples.
- Inferencia en Python con el paquete `liltts` (comando `liltts speak`).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo exclusivamente de texto a voz.
- Sin etiquetas de emoción ni de estilo.

## Casos de uso

- Lectura en voz alta en aplicaciones web: el modelo puede integrarse en el navegador con ONNX Runtime para narrar artículos, correos o respuestas de un asistente sin enviar texto a servidores externos, gracias a los pesos ONNX incluidos.
- Asistentes locales en CPU: al rondar los 14 millones de parámetros y ejecutarse en el procesador, es apto para dispositivos sin GPU que necesiten avisos o respuestas habladas, usando cualquiera de las 247 voces según el contexto.
- Generación de audiolibros y pódcast automatizados: con 247 voces disponibles se puede asignar voces distintas a personajes o secciones; la licencia MIT permite su uso en proyectos comerciales.
- Accesibilidad: conversión de texto a audio para personas con discapacidad visual en aplicaciones de escritorio o móviles, con despliegue local y sin dependencia de APIs de pago.
- Narración de contenidos educativos: la v2 ofrece seis voces consistentes para lecciones o cuentos, y el modelo base cubre mayor variedad de timbres para cursos largos.
- Pruebas de voz en prototipos y demos: el flujo de instalación reproducible (`install.py`, descarga con `hf download`) permite montar una demo de TTS en minutos para validar productos antes de contratar un servicio de voz.
- Traducción y doblaje de contenido en inglés: combinado con un sistema de traducción previo, puede generar pistas de voz para vídeos o presentaciones en inglés aprovechando la ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card indica explícitamente que no se realizó una prueba formal de escucha ("No formal listening test was made"), por lo que no hay métricas objetivas de calidad (MOS u otras) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con unos 14 millones de parámetros y pesos en ONNX/PyTorch, el modelo es apto para ejecución en CPU y el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU consumer o integrada es suficiente y no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, con margen amplio, dado el reducido número de parámetros.
- Opciones de despliegue: ONNX Runtime (incluido el demo de navegador), Python mediante el paquete `liltts` y PyTorch para entrenamiento posterior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liltts-english (este modelo) | ~14 M | Texto; límites en `voices.json`, no disponibles | Inglés | MIT | Hugging Face (erickdoppler/liltts-english) y GitHub |
| skypro1111/liltts (base) | No disponible | No disponible | Ucraniano (voz base usada para el ajuste) | MIT | Hugging Face (skypro1111/liltts) |
| Kokoro-82M | 82 M | Texto | Multilingüe (según su model card) | Apache-2.0 | Hugging Face (hexgrad/Kokoro-82M) |

La comparación se limita a los modelos citados en la documentación disponible; no hay datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Sin etiquetas de emoción ni de estilo: no permite controlar tono o expresividad.
- Solo inglés: no admite otros idiomas.
- Las palabras ausentes del diccionario CMU se pronuncian con reglas ortográficas simples y pueden sonar incorrectas.
- La calidad varía entre voces: los lectores con más grabaciones recibieron más entrenamiento.
- No se realizó una prueba formal de escucha, por lo que la calidad subjetiva no está validada.
- Las voces de la versión original se modelan a partir de personas reales que leyeron para LibriVox; no avalan el modelo. No deben usarse para suplantar a esas personas ni para engañar.
- Las voces de la v2 se entrenaron con habla sintética de Kokoro-82M, no con grabaciones reales.
- Riesgo de alucinación no aplica en el sentido habitual de un LLM, pero sí existe riesgo de pronunciación errónea y de artefactos de audio no medidos.
- Licencia MIT permisiva para uso comercial, con la condición de respetar las atribuciones de LibriTTS-R (CC BY 4.0), Tatoeba (CC BY 2.0 FR), CMU Pronouncing Dictionary (BSD 2-clause) y Kokoro-82M (Apache-2.0) recogidas en `NOTICE.txt`.
- En Windows es necesario definir `PYTHONUTF8=1` antes de ejecutar los scripts.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte demostrado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/erickdoppler/liltts-english
- Repositorio GitHub del modelo: https://github.com/ErickDoppler/liltts-english
- Repositorio GitHub de liltts (base): https://github.com/skypro1111/liltts
- Modelo base en Hugging Face: https://huggingface.co/skypro1111/liltts
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- LibriTTS-R (OpenSLR): https://www.openslr.org/141/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Muestras de audio v2: https://huggingface.co/erickdoppler/liltts-english/resolve/main/v2/samples/eric.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/v2/samples/liam.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/v2/samples/bella.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/v2/samples/heart.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/v2/samples/river.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/v2/samples/sarah.wav
- Muestras de audio versión original: https://huggingface.co/erickdoppler/liltts-english/resolve/main/samples/L1088.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/samples/L6147.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/samples/L6209.wav, https://huggingface.co/erickdoppler/liltts-english/resolve/main/samples/L8088.wav
