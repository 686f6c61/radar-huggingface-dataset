# mir4ge/chirplet-tts

## Resumen

Chirplet TTS es un modelo de síntesis de voz (text-to-speech) en ingles con solo 4.993 parametros aprendidos, desarrollado por el usuario mir4ge y publicado bajo licencia Apache 2.0. Su objetivo es demostrar que una voz inteligible puede caber en menos de 5.000 numeros, lo que permite almacenarla integramente en un codigo QR y ejecutarla offline en CPU con NumPy, sin dependencias de aprendizaje profundo ni GPU.

El sistema combina reglas deterministas de conversion texto-a-sonidos (basadas en el CMU Pronouncing Dictionary, 45 kB) con una red neuronal diminuta que genera 66 controles por fotograma (tono, potencia de voz y bandas de frecuencia) cada 10,7 ms, y un sintetizador aditivo sin parametros aprendidos que produce el audio final. El modelo esta destilado de Kokoro-82M utilizando el vocoder WORLD y un critico de entrenamiento supervisado por Whisper.

Es relevante porque explora el limite extremo de compresion de un sistema TTS: la voz final ocupa solo 4.993 numeros, se ejecuta en CPUs de 4 nucleos en aproximadamente una fraccion del tiempo real y mantiene una tasa de error de transcripcion (Whisper `base.en`) del 2,8 % sobre 100 frases de test nunca vistas. Aunque el timbre sigue siendo roboticamente artificial, valida un enfoque de destilacion con reglas + red minima aplicable a dispositivos con recursos extremadamente limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal minima con reglas deterministicas de texto-a-sonido + sintetizador aditivo (hasta 80 armonicos y ruido filtrado) |
| Parametros totales | 4.993 numeros aprendidos (excluyendo reglas de converscion, 45 kB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una frase completa por inferencia) |
| Tipos de cuantizacion | Cuantizacion especifica para el paquete de voz (`--quant .26`, referida en el script de entrenamiento); no se detallan formatos adicionales |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `voices/chirplet.npz` (paquete NumPy comprimido, 4.993 numeros); audio generado en WAV |

## Arquitectura y entrenamiento

La arquitectura se divide en tres etapas. Primero, un sistema de reglas convierte texto a fonemas usando arboles de decision por letra y un diccionario de 4.546 palabras irregulares; coincide con el CMU Pronouncing Dictionary en el 99,7 % de las 20.000 palabras mas frecuentes y en el 78 % de las siguientes 47.680. Segundo, una red de 4.993 parametros (dos bloques de tokens de 10 unidades y dos bloques de frames de 17 unidades, con una capa de salida que predice 18 + 6 formas coseno, tono y voicing) genera las duraciones de cada sonido y 66 controles por fotograma. Tercero, un sintetizador aditivo (sin parametros aprendidos) recomputa hasta 80 armonicos y ruido filtrado para producir audio a partir de esos controles cada 10,7 ms.

Tres decisiones tecnicas clave liberaron presupuesto parametroso: predecir formas coseno suaves en lugar de 64 bandas independientes (ahorra casi 1.000 numeros), anadir 8 entradas regladas de posicion dentro de la frase (para que una red tan pequena intua finales de pregunta o exclamacion) y aprender solo 24 intensidades de glide cercanas a fronteras. El entrenamiento es por destilacion de Kokoro-82M: el vocoder WORLD extrae tono, voicing y sonoridad como objetivos, y se anaden un "listener" (espectrograma aproximado de Whisper `tiny.en` y `small.en` con gradientes) para evitar la perdida por promediado, un "critic" entrenable que penaliza voz emborronada, y terminos separados para melodia, voicing y bandas de sonoridad. La voz final se entreno en tres etapas durante unas nueve horas en CPUs gratuitas de 4 nucleos; Whisper `base.en` se usa solo como juez y nunca se entrena sobre el.

## Capacidades

- Conversion texto-a-voz en ingles con prosodia basica (puntuacion `.`, `!`, `?` reconocida para entonacion).
- Reglas linguistica propias para expandir numeros, fechas, precios y abreviaturas antes de la fonetica.
- Etiquetas especiales para efectos: `<cough>` para tos y `<p:XXX>` para pausas de XXX milisegundos.
- Control de velocidad mediante `--pace` (por defecto 1,12 para mayor inteligibilidad) y ajustes de timbre como `--bright N` y `--noisy`.
- Ejecucion completamente offline en CPU con NumPy y Python 3.10+; no requiere GPU ni descarga de modelos adicionales.
- Paquete de voz empaquetable en un codigo QR por su tamano (menos de 5.000 numeros).

## Casos de uso

- Sintesis de voz en dispositivos embebidos sin GPU: Raspberry Pi, microcontroladores con Python o terminales de punto de venta pueden generar avisos hablados offline sin dependencias pesadas.
- Juguetes y prototipos interactivos: el paquete de voz cabe en un QR, lo que permite "cargar" una voz escaneando un codigo, ideal en talleres educativos o instalaciones de arte generativo.
- Sistemas de accesibilidad de baja complejidad: lectura de mensajes breves en pantallas con CPU integrada, sin salida a la nube y con requisitos minimos de almacenamiento (45 kB de reglas + 4.993 numeros).
- Chatbots y avisos por turnos en aplicaciones de texto-a-voz locales: con velocidad ajustable y pausas parametrizables, sirve para confirmaciones, notificaciones o menus telefonicos simples.
- Docencia de procesamiento de senal y teoria de la informacion: demuestra la frontera minima de un TTS y permite estudiar diseno de reglas foneticas frente a parametros aprendidos.
- Generacion de audio en pipelines de CI/CD de bajo coste: al no requerir GPU ni modelos externos, se puede invocar en tests automaticos que necesiten voces de ejemplo deterministicas.

## Benchmarks y rendimiento

Unica metrica publicada en la model card: sobre 100 frases de test nunca usadas, Whisper `base.en` transcribio erroneamente **30 de 1.056 palabras (2,8 %)**.

| Metrica | Valor |
|---|---|
| Tasa de error de palabra (Whisper base.en, 100 frases / 1.056 palabras) | 2,8 % |
| Coincidencia con CMUdict (20.000 palabras frecuentes) | 99,7 % |
| Coincidencia con CMUdict (siguientes 47.680 palabras) | 78 % |

No se han publicado resultados de benchmarks adicionales (MOS, MCD, RTF) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 MB. El modelo no usa GPU; los 4.993 numeros y las reglas de 45 kB se cargan en memoria RAM del orden de unos pocos MB junto al interprete de Python.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: irrelevante, pues no requiere GPU.
- CPU: entrenamiento de referencia en CPUs gratuitas de 4 nucleos (unas 9 horas para la voz aqui publicada). La inferencia es "offline en CPU con NumPy"; no se especifica RTF, pero procesar cada 10,7 ms un bloque de red de 17 unidades es del orden de tiempo real o mas rapido en CPUs modernas.
- Opciones de despliegue: paquete Python `chirplet` (instalable via `pip install -r requirements.txt`), CLI `python -m chirplet "texto" -o speech.wav`; tambien existe un Space de Hugging Face para probarlo en el navegador.
- Latencia y throughput estimados: no detallados explicitamente en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / idioma | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chirplet TTS | 4.993 + 45 kB de reglas | Ingles, por frase | 2,8 % WER (Whisper base.en) en 100 frases | Apache-2.0 | HF Hub y Space |
| Kokoro-82M | 82 millones | Ingles y otros (segun modelo) | No disponible en la informacion | Apache-2.0 (segun modelo referenciado) | HF Hub |
| Piper (esquema VITS) | Decenas de millones | Ingles y varios | No disponible en la informacion | Diversas (MIT/CC-BY) | Repos independientes |

La comparativa con Kokoro-82M y Piper se ofrece solo como referencia de categoria; no se dispone de cifras comparativas directas en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad vocal artificial: la propia model card reconoce que "todavia suena algo robotico".
- Solo ingles; no se ha entrenado ni validado en otros idiomas.
- Reglas foneticas menos fiables para nombres o palabras raras (78 % de acuerdo fuera de las 20.000 palabras mas comunes del CMUdict), por lo que pronombres propios inusuales pueden salir mal.
- Presupuesto extremadamente reducido: el modelo no puede modelar prosodia compleja ni contexto linguistico amplio; la red ve solo unos pocos sonidos a la vez.
- Depende del contexto de entrenamiento: la voz es un unico timbre, no una voz clonable.
- La inferencia requiere Python 3.10+ y NumPy; no se ofrece GGUF ni integracion con runtimes como ONNX o Rust en la informacion.
- No hay datos de benchmarks subjetivos (MOS) ni de robustez en condiciones reales mas alla del test supervisado por Whisper `base.en`.

## Enlaces

- Hugging Face: https://huggingface.co/mir4ge/chirplet-tts
- Demo en el Space: https://huggingface.co/spaces/mir4ge/chirplet-tts
- Documento de enfoque: https://huggingface.co/mir4ge/chirplet-tts/blob/main/APPROACH.md
- Muestra de audio: https://huggingface.co/mir4ge/chirplet-tts/resolve/main/sample.wav
- Profesor (destilacion): https://huggingface.co/hexgrad/Kokoro-82M
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
