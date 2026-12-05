# loom-ai-org/vaniq-edge-loom

## Resumen

Vaniq-Edge (exportado como `loom-ai-org/vaniq-edge-loom`) es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado originalmente por Abiray y empaquetado para el runtime loom.cpp por loom-ai-org. Se trata de una arquitectura VITS completa de 8,56 millones de parámetros que integra un codificador de texto, un predictor estocástico de duración, un flujo normalizador y un vocoder HiFi-GAN, todo operando a una frecuencia de muestreo de 24 kHz. El modelo base es `Abiray/Vaniq-Edge`.

La relevancia de esta ficha reside en su formato de distribución: un único fichero GGUF autocontenido que incluye las topologías del grafo, el tokenizador (si aplica) y el script controlador, generado mediante loom-exporter. Esto permite ejecutar el modelo con la librería `loom-py-rt` sin depender del ecosistema Python original de VITS. El modelo está pensado para síntesis de voz ligera en inglés con una única voz.

Con solo 8,56 M de parámetros y un peso de 34,4 MB en F32 (11,5 MB en la versión cuantizada q8_0), el modelo está claramente orientado a despliegues en el edge y entornos con recursos muy limitados. La licencia MIT facilita su integración comercial, aunque la calidad depende críticamente del front-end de fonemización empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (codificador de texto, predictor estocastico de duracion, flujo normalizador, vocoder HiFi-GAN) |
| Parametros totales | 8.560.963 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | F32 (34,4 MB) y q8_0_pc (int8 por canal, 11,5 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (runtime loom.cpp / loom-py-rt) |
| Frecuencia de muestreo | 24 kHz |
| Voces | una unica voz |
| Parametros de sintesis | noise_scale=0.333, noise_scale_w=0.8, length_scale ajustable, seed configurable |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un modelo generativo condicional de extremo a extremo para síntesis de voz. Consta de cuatro componentes: un codificador de texto que transforma la secuencia de fonemas en una representación latente; un predictor estocástico de duración que modela la alineación entre fonemas y frames de audio; un flujo normalizador que mapea la distribución latente a una distribución gaussiana; y un vocoder HiFi-GAN que genera la forma de onda final a 24 kHz. El export a loom.cpp conserva los parámetros sin modificar en el fichero F32, y las versiones cuantizadas empaquetan las convoluciones y proyecciones (el 91 % de los pesos) en int8 por canal.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo original utiliza espeak-ng (`english_cleaners2`) como front-end de fonemización, con normalización de texto mediante `num2words` para números y divisas. La exportación a loom.cpp no reproduce ese front-end: el "text door" de loom emplea orthography2ipa con un léxico de pronunciación opcional, y para obtener la calidad original es necesario fonemizar externamente con espeak-ng y pasar el argumento `phonemes`.

## Capacidades

- Síntesis de voz en inglés a 24 kHz a partir de texto o de fonemas IPA.
- Generación de audio con control de velocidad mediante `length_scale` y control de variabilidad mediante `noise_scale`, `noise_scale_w` y `seed`.
- Salida en streaming por frases: el stream procesa el texto una frase por llamada a `infer` (con `stream.exact` en False, ya que las uniones difieren de una llamada única sobre todo el texto).
- Aceptación de fonemas IPA precalculados mediante el argumento `phonemes`, lo que permite usar cualquier motor de fonemización externo (por ejemplo, espeak-ng) para obtener la calidad del modelo original.
- Soporte de léxico de pronunciación externo mediante `loom.phonemizers.set_lexicon`, con el léxico `en_US-misaki.tsv` incluido en el repositorio.
- Acceso al driver embebido en el GGUF mediante `model.driver_source`, que documenta todos los argumentos aceptados.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo puede convertir texto a voz en inglés con un consumo de recursos mínimo (11,5 MB en q8_0), adecuado para integrarse en lectores de pantalla o aplicaciones móviles sin conexión.
- Asistentes de voz embebidos en dispositivos edge: con 8,56 M de parámetros y un peso de 34,4 MB en F32, cabe en microcontroladores y sistemas embebidos con RAM limitada, permitiendo síntesis local sin dependencia de la nube.
- Generación de avisos y notificaciones habladas: la API de streaming por frases permite reproducir cada pieza a medida que se genera, útil para sistemas de megafonía, domótica o notificaciones de aplicaciones.
- Prototipado rápido de interfaces conversacionales: la instalación vía `pip install loom-py-rt[hub,phonemes]` y la carga con `loom.Model.from_pretrained` permiten integrar el TTS en un pipeline Python en pocos minutos.
- Síntesis de voz para pruebas de calidad en pipelines de ASR: el modelo puede generar audios de referencia controlados (con seed y parámetros de ruido fijos) para evaluar sistemas de reconocimiento de voz, como demuestra la propia model card con evaluaciones mediante Whisper.
- Generación de contenido educativo o narración de tutoriales: para textos largos, el streaming por frases permite narrar párrafos completos secuencialmente, aunque la calidad depende de usar espeak-ng como fonemizador externo.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las tasas de error de palabra (WER) medidas con Whisper small sobre síntesis del propio modelo, comparando configuraciones de fonemización y cuantización:

| Configuracion | WER | Conjunto de evaluacion |
|---|---|---|
| F32 con espeak-ng (fonemas externos) | 9,8 % | 30 frases de LibriSpeech |
| F32 con text door + lexico misaki | 18,3 % | 30 frases de LibriSpeech |
| F32 (referencia de cuantizacion) | 14,0 % | 60 sintesis |
| q8_0_pc | 14,3 % | 60 sintesis |
| Lexico CMUdict via text door | 24,7 % | no especificado |
| Lexico ipa-dict via text door | 21,7 % | no especificado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el fichero F32 ocupa 34,4 MB y el q8_0_pc 11,5 MB, por lo que la huella en memoria es mínima.
- GPU recomendadas: cualquier GPU con soporte para el runtime loom.cpp; dada la escala del modelo, no requiere GPU dedicada y puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en iGPU y sistemas embebidos; el cuello de botella no es la memoria sino la velocidad de cómputo del vocoder.
- Opciones de despliegue: `loom-py-rt` (PyPI) con el runtime loom.cpp; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada. El streaming por frases añade latencia por llamada pero permite reproducir audio antes de completar el texto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada. A continuación se comparan características estructurales con alternativas del mismo segmento (TTS ligero en inglés), marcando como "no disponible" los datos que no se han podido verificar:

| Modelo | Parametros | Frecuencia | Licencia | Formato | Contexto/idiomas |
|---|---|---|---|---|
| Vaniq-Edge (loom) | 8,56 M | 24 kHz | MIT | GGUF (loom.cpp) | en, una voz |
| Piper (referencia) | no disponible | 22,05 kHz tipico | MIT | ONNX | multi-idioma |
| Coqui TTS VITS (referencia) | variable | 22,05 kHz tipico | MPL-2.0 | PyTorch | multi-idioma |
| Kokoro (referencia) | 82 M | 24 kHz | Apache-2.0 | PyTorch/ONNX | en y otros |

Los datos de Piper, Coqui TTS y Kokoro son orientativos y no proceden de la información proporcionada; no se han verificado en esta ficha y deben contrastarse antes de usarse en una decisión técnica.

## Limitaciones y advertencias

- El "text door" de loom no es el front-end original: usa orthography2ipa en lugar de espeak-ng, lo que eleva el WER del 9,8 % al 18,3 % en la evaluación con LibriSpeech. Sin el léxico incluido, el inglés resulta ininteligible.
- La normalización de texto original (números y divisas con `num2words`) no se reproduce; es necesario escribir los números y símbolos monetarios con letras antes de la síntesis.
- El modelo solo soporta inglés y una única voz; no hay soporte multilingüe ni selección de hablante.
- La fonemización de calidad requiere dependencias externas (espeak-ng, GPL-3) que no forman parte de loom, lo que puede introducir conflictos de licencia en algunos entornos.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en palabras fuera del léxico o en textos con ortografía atípica.
- El streaming no es exacto (`stream.exact` es False): las uniones entre frases difieren de una síntesis única sobre el texto completo, lo que puede afectar a la prosodia en textos largos.
- Aunque la licencia es MIT, el léxico `en_US-misaki.tsv` incluido tiene licencia Apache-2.0 y el front-end de referencia espeak-ng es GPL-3; conviene revisar la compatibilidad si se redistribuye el modelo con esas dependencias.
- El proyecto se declara "work in progress"; la API y el formato pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/vaniq-edge-loom
- Modelo base: https://huggingface.co/Abiray/Vaniq-Edge
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Léxico misaki: https://github.com/hexgrad/misaki
- Léxico incluido: https://huggingface.co/loom-ai-org/vaniq-edge-loom/resolve/main/lexicons/en_US-misaki.tsv
- Paquete PyPI: https://pypi.org/project/loom-py-rt/
