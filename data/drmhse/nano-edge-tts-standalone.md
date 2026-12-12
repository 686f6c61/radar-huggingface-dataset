# drmhse/nano-edge-tts-standalone

## Resumen

nano-edge-tts-standalone es un modelo de síntesis de voz (text-to-speech) de 3,27 millones de parámetros desarrollado por drmhse, destilado a partir de Kokoro-82M sin ejecutar ninguna de sus redes ni instalar su software. Sustituye tanto el decodificador como el lado de texto del modelo original: de Kokoro solo conserva datos (el vocabulario de fonemas, las 28 voces inglesas y el front end de texto), mientras que todo lo aprendido es nuevo. El resultado es un sistema TTS que corre a 175,8 veces tiempo real en un solo hilo de CPU y pesa 13 MB en disco.

La relevancia del modelo está en su eficiencia extrema para despliegue en el borde: frente a los 81,8 millones de parámetros y 327 MB de Kokoro-82M, esta versión reduce el cómputo en un factor de 28 a 31 veces manteniendo una calidad cercana (UTMOS 4,487 frente a 4,51 del original). Emplea una arquitectura híbrida de análisis armónico-más-ruido (harmonic-plus-noise) con un mapper y un renderer que fijan ganancias por frecuencia sobre un tren de pulsos y ruido blanco, sintetizando el audio mediante dos STFT inversas sin que ninguna red opere a la frecuencia de audio.

La versión 2.4 (la actual) incorpora una mejora de naturalidad mediante un micro-ajuste de F0 de 513 parámetros y aspiración reforzada en la banda de 1 a 4 kHz. El modelo está publicado bajo licencia Apache 2.0, soporta únicamente inglés y se distribuye en formato PyTorch y ONNX con código reproducible para reconstruirlo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS hibrido harmonic-plus-noise con DDSP; lado de texto + mapper (80 fps) + renderer (160 fps) con dos STFT inversas |
| Parametros totales | 3,27 M (lado de texto 1,52 M, mapper 0,96 M, renderer 0,79 M, micro-F0 513) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos de 13 MB; exportacion ONNX disponible) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints), ONNX |

## Arquitectura y entrenamiento

El modelo es una destilación de conocimiento de Kokoro-82M que reemplaza por completo las redes del original. El lado de texto (1,52 M de parámetros) convierte fonemas, las etiquetas de categoría gramatical de sus palabras y el vector de voz en features, duraciones, pitch y energía. Un mapper (0,96 M) a 80 frames por segundo y un renderer (0,79 M) a 160 frames por segundo fijan ganancias por frecuencia sobre un tren de pulsos y sobre ruido blanco; dos STFT inversas generan el audio final, de modo que ninguna red neuronal opera a la frecuencia de audio. La versión 2.4 añade un micro-ajuste de F0 de 513 parámetros (suavizado sobre 62 ms y supervisado contra el espaciado armónico de pitch de Kokoro) antes del tren de pulsos, junto con aspiración reforzada en la banda media de 1 a 4 kHz y ventanas ponderadas por voces expresivas.

El entrenamiento se realizó mediante destilación desde Kokoro-82M sin ejecutar sus redes ni instalar su software (misaki, spaCy, espeak-ng). El autor publica la cadena de entrenamiento completa con cada checkpoint, sus argumentos y registros, además del código exacto y un script que va de libros públicos a estos pesos. La evaluación se realizó sobre 60 frases no vistas de tres libros no usados en ningún conjunto de entrenamiento, con 4.806 objetivos de palabras difíciles en 27 voces y sobre los cuatro conjuntos ingleses del Open TTS Leaderboard.

## Capacidades

- Síntesis de voz a partir de texto en inglés con 28 voces predefinidas.
- Generación de audio por streaming mediante `tts.stream()`, que entrega el audio en bloques mientras el resto se renderiza (primer bloque de una frase de 4 s en unos 12 ms en un hilo de CPU).
- Síntesis por lotes (batched synthesis).
- Inferencia en CPU, GPU CUDA y Apple GPUs (MPS).
- Reproducibilidad determinista: la misma semilla produce el mismo audio en todos los dispositivos.
- Envoltorio compatible con `transformers`.
- Exportación a ONNX Runtime.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura por voz en aplicaciones de borde: el modelo cabe en 13 MB y corre a 175,8 veces tiempo real en un solo hilo de CPU, por lo que puede integrarse en dispositivos con recursos limitados (Raspberry Pi, móviles, sistemas embebidos) para narrar texto sin conexión.
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de asistencia a personas con discapacidad visual, con latencia de milisegundos y sin dependencia de servicios en la nube.
- Asistentes de voz interactivos: la síntesis por streaming permite empezar a reproducir audio en unos 12 ms tras la primera frase, adecuado para diálogos conversacionales de baja latencia.
- Generación de audiolibros y pódcasts: síntesis por lotes de pasajes largos con 28 voces distintas, con un coste computacional mínimo en CPU.
- Pruebas automatizadas de pipelines de audio: al ser determinista por semilla y ligero, sirve para generar fixtures de audio reproducibles en CI/CD.
- Sistemas de navegación y avisos hablados en vehículos o kioscos sin conectividad, donde el reducido consumo de memoria (0,60 GB de pico con ONNX Runtime incluyendo el front end) es determinante.
- Investigación en destilación de modelos: la cadena de entrenamiento y los scripts publicados permiten reproducir el proceso completo desde libros públicos hasta los pesos finales.

## Benchmarks y rendimiento

| Metrica | Kokoro-82M | v2.0 | v2.4 (esta) |
|---|---:|---:|---:|
| Parametros aprendidos | 81,8 M | 3,27 M | 3,27 M |
| Pesos en disco | 327 MB | 13 MB | 13 MB |
| Factor de tiempo real, 1 hilo CPU (PyTorch) | 0,1415 | 0,0048 (29x mas rapido) | 0,0050 (28x mas rapido) |
| Factor de tiempo real, 1 hilo CPU (ONNX Runtime) | no disponible | no disponible | 0,0045 (31x mas rapido) |
| Memoria pico con front end (PyTorch) | 1,78 GB | 0,60 GB | 0,71 GB |
| Memoria pico con front end (ONNX Runtime) | no disponible | no disponible | 0,60 GB |
| Errores de palabra Whisper small.en, 60 frases no vistas | 36 | 39 | 35 |
| Palabras dificiles acertadas, dos reconocedores, 27 voces | 81,8 % | 59,3 % | 78,9 % |
| Open TTS Leaderboard EN, error de palabra / UTMOS | 0,66 % / 4,51 | 0,77 % / 4,441 | 0,68 % / 4,487 |

Los datos de Kokoro corresponden a la version 1.7.0 publicada en el leaderboard y medidos en otro hardware; los de este modelo se ejecutaron localmente en un hilo de CPU.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU el modelo es tan pequeno (13 MB de pesos) que la VRAM necesaria es marginal, dominada por el front end.
- Memoria pico: 0,71 GB con PyTorch y 0,60 GB con ONNX Runtime, incluyendo el front end.
- GPU recomendadas: cualquier GPU CUDA moderna sirve; el modelo tambien corre en Apple Silicon via MPS. No requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU de un solo hilo.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime, envoltorio de `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tamano).
- Latencia: primer bloque de una frase de 4 s en unos 12 ms en un hilo de CPU (23 ms la frase completa); unos 20 ms en GPU CUDA. Throughput de 175,8 veces tiempo real en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos | Licencia | Idioma | Calidad (UTMOS) | Software externo |
|---|---:|---:|---|---|---:|---|
| nano-edge-tts-standalone v2.4 | 3,27 M | 13 MB | Apache 2.0 | en | 4,487 | ninguno |
| Kokoro-82M | 81,8 M | 327 MB | Apache 2.0 | en (multiples) | 4,51 | misaki, spaCy, espeak-ng |
| nano-edge-tts v1 | 30,2 M | no disponible | no disponible | en | no disponible | no disponible |

Frente a Kokoro-82M, este modelo ofrece una calidad ligeramente inferior (UTMOS 4,487 frente a 4,51) pero con 25 veces menos parametros, 25 veces menos peso en disco, 28 veces mas velocidad en CPU y sin dependencias de software externo. La version v1 del propio autor (30,2 M) queda superada en eficiencia y en acierto de palabras dificiles (78,9 % frente a 59,3 %).

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La calidad, medida por UTMOS, es ligeramente inferior a la de Kokoro-82M (4,487 frente a 4,51), aunque la brecha se ha reducido a la mitad en la version 2.4.
- El acierto en palabras dificiles (78,9 %) sigue por debajo del 81,8 % de Kokoro, con confusiones en sonidos raros como /ɔɪ/ y pares como "voices"/"vices".
- El error de palabra en el Open TTS Leaderboard (0,68 %) es ligeramente superior al de Kokoro (0,66 %).
- No se han documentado sesgos especificos ni riesgos de alucinacion en la informacion disponible; al ser un modelo TTS, el riesgo principal es la mala pronunciacion o la omision de palabras.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de las voces derivadas de Kokoro.
- El front end de texto solo esta disponible para ingles; la version 2.4 depende de un micro-ajuste de F0 que puede requerir validacion adicional en voces no incluidas en las 28 predefinidas.
- El modelo no acepta audio de entrada ni realiza otras tareas distintas de la sintesis de voz.

## Enlaces

- Hugging Face: https://huggingface.co/drmhse/nano-edge-tts-standalone
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Version anterior nano-edge-tts v1: https://huggingface.co/drmhse/nano-edge-tts
- Paper (PDF): paper/paper.pdf (dentro del repositorio)
- Codigo de reconstruccion: code/ (dentro del repositorio)
- Cadena de entrenamiento: chain/ (dentro del repositorio)
- Resultados crudos: results/ (dentro del repositorio)
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
- Tags de versiones: https://huggingface.co/drmhse/nano-edge-tts-standalone/tree/v2.3, https://huggingface.co/drmhse/nano-edge-tts-standalone/tree/v2.2, https://huggingface.co/drmhse/nano-edge-tts-standalone/tree/v2.1, https://huggingface.co/drmhse/nano-edge-tts-standalone/tree/v2.0
