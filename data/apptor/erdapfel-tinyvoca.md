# apptor/Erdapfel-TinyVoca

## Resumen

Erdapfel-TinyVoca es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por apptor, un fine-tuning de Kartoffel-TinyVoca (v0.3, de Sebastian Bodza) que añade un acento austriaco ajustable mediante un parámetro continuo. Con 6,8 millones de parámetros y una frecuencia de muestreo de 24 kHz, el modelo conserva las 74 voces del modelo base e incorpora una fila de estilo adicional (`AT`) entrenada con grabaciones de 26 hablantes austriacos de Mozilla Common Voice.

Su relevancia radica en que demuestra que es posible transferir un acento regional sobre un modelo TTS minúsculo mediante un mecanismo de estilo a nivel de token, sin reentrenar el vocoder ni degradar las voces originales. Además, se distribuye con exportaciones ONNX y un port en JavaScript del fonemizador, lo que permite ejecutar la síntesis íntegramente en el navegador sobre CPU, sin subir datos a ningún servidor.

El modelo está pensado para aplicaciones ligeras de lectura en voz alta en alemán estándar de Austria, con control fino del grado de acento entre Hochdeutsch (valor 0) y un acento marcado (valor 1,6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (encoder de fonemas a estados ocultos y duraciones, decoder de tramas a mel, pitch y voicing, postnet y vocoder NSF-iSTFTNet congelados del modelo base) |
| Parametros totales | 6.799.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | alemán (`de`), con acento austriaco ajustable |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), ONNX (`erdapfel-encoder.onnx`, `erdapfel-decoder.onnx`, `kartoffel-vocoder.onnx`), `voices.bin` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura tiny-voca de Nazeem (Apache 2.0), un pipeline TTS compacto compuesto por un encoder que convierte fonemas en estados ocultos y duraciones, un decoder que genera tramas mel junto con pitch y voicing, y un vocoder NSF-iSTFTNet. El postnet y el vocoder son los del modelo base Kartoffel-TinyVoca y permanecen congelados durante el fine-tuning. La síntesis se realiza a 24 kHz y usa el front end fonético propio de Kartoffel (dizione), sin eSpeak.

El entrenamiento introdujo el acento como un interruptor de estilo. En tiny-voca cada voz tiene dos entradas: una a nivel de token (que modela pronunciación, duraciones y melodía) y otra a nivel de trama (que modela el timbre de la voz). Durante el fine-tuning se entrenaron 3.239 clips de 26 hablantes austriacos de Mozilla Common Voice (CC0) con una fila de estilo compartida `AT` a nivel de token. Al sintetizar con una voz `v` y un acento `a`, la entrada de token se interpola como `voices[v] + a * (voices[AT] - voices[v])`, mientras que la entrada de trama permanece fija. Para preservar las 74 voces originales se alternaron lotes austriacos con lotes de autodestilación en los que el Kartoffel congelado genera frases aleatorias. El entrenamiento duró 90.000 pasos en una RTX 5060 Ti, aproximadamente 1,5 horas.

Además, se aplican reglas fonéticas austriacas (`austrian.py`) que modifican sonidos sin alterar la longitud de la palabra: s sorda, ä larga pronunciada como e, ch inicial como k y t/p/k suaves entre vocal y vocal átona. Estas reglas se activan a partir de un acento de 0,5 y los transcripts de entrenamiento austriacos se escribieron con las mismas reglas.

## Capacidades

- Síntesis de voz en alemán a 24 kHz con 74 voces heredadas de Kartoffel-TinyVoca más una fila de estilo austriaca `AT`.
- Control continuo del acento austriaco mediante el parámetro `accent`: 0,0 equivale a Hochdeutsch, 1,0 a acento suave y 1,6 a acento fuerte.
- Fonemización en alemán mediante dizione, con un port en JavaScript que produce los mismos tokens que el código Python en 3.030 de 3.030 frases de prueba.
- Ejecución en CPU y en navegador mediante ONNX Runtime Web 1.20.1, sin paso de compilación ni npm.
- Reglas de pronunciación austriaca aplicadas en tiempo de síntesis (s sorda, ä larga como e, ch inicial como k, t/p/k suaves).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Lectura en voz alta en el navegador: el modelo se ejecuta íntegramente en el cliente con ONNX Runtime Web y unos 35 MB de descarga inicial en caché, por lo que es adecuado para aplicaciones web de accesibilidad que no quieren enviar texto a un servidor.
- Asistentes de voz para el mercado austriaco: el control del parámetro `accent` permite ofrecer una voz en alemán estándar de Austria (valores entre 0,5 y 1,0) sin cambiar de modelo ni de voces.
- Audiolibros y contenido narrado: con 74 voces y varias sugeridas para narración (`m07`, `m10`, `f01`, `f29`), el modelo puede generar locuciones de forma local en una RTX 5060 Ti o en CPU.
- Sistemas embebidos y de bajo consumo: con 6,8 millones de parámetros y ejecución en CPU, cabe en dispositivos sin GPU dedicada para avisos, menús o lecturas cortas.
- Aprendizaje de idiomas y variantes regionales: permite comparar la misma frase con acento 0 y acento 1,6 para ilustrar diferencias de pronunciación entre Hochdeutsch y alemán austriaco.
- Prototipado rápido de interfaces de voz: el repositorio incluye el sitio de demostración (`web/`) listo para servir con `python web/serve.py`, lo que facilita validar una idea de producto sin infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son operativos: en Chrome headless, 12,5 segundos de habla se generaron en 1,9 segundos sobre una CPU de escritorio, y el entrenamiento completo requirió 90.000 pasos en una RTX 5060 Ti durante aproximadamente 1,5 horas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,8 millones de parámetros y un repositorio de 0,1 GB, la huella es mínima y el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una RTX 5060 Ti y la inferencia está pensada para CPU.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: PyTorch con safetensors (`erdapfel_tinyvoca`), ONNX Runtime Web en navegador con los tres modelos ONNX incluidos en `web/models/`, y servidor estático con `python web/serve.py`. Para usar varios núcleos de CPU en el navegador hay que configurar las cabeceras `Cross-Origin-Opener-Policy: same-origin` y `Cross-Origin-Embedder-Policy: require-corp`.
- Latencia y throughput: 12,5 segundos de habla generados en 1,9 segundos en una CPU de escritorio con Chrome headless (factor de tiempo real aproximado de 0,15).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erdapfel-TinyVoca | 6,8 M | no aplica (TTS) | alemán con acento austriaco | CC BY 4.0 | Hugging Face, ONNX, demo web |
| Kartoffel-TinyVoca v0.3 | no disponible (modelo base) | no aplica (TTS) | alemán | CC BY 4.0 | Hugging Face |
| Modelos TTS grandes tipo XTTS | no disponible en la información | no aplica (TTS) | multilingüe | no disponible | no disponible |

La comparación se limita al modelo base, del que Erdapfel hereda voces, vocoder y fonemizador. No se dispone de datos de benchmarks ni de especificaciones de otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- El acento procede de frases leídas de Common Voice, por lo que es un acento de "voz lectora" y no de habla espontánea.
- Es un acento, no un dialecto: corresponde a alemán estándar de Austria, no a Wienerisch ni a Tirolerisch.
- Las reglas de sonido son reglas, no un diccionario, por lo que ocasionalmente alguna palabra se pronunciará mal.
- Las palabras y abreviaturas en inglés se leen tal como las interpreta dizione.
- Con `accent` en 1,6 el modelo va más allá del estilo `AT` entrenado; valores superiores distorsionan la voz.
- Las filas de voz de los hablantes de Common Voice se eliminaron de la publicación, por lo que solo están disponibles las 74 voces de Kartoffel más `AT`.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero no es una publicación oficial de Kartoffel y debe citarse tanto el modelo base como la arquitectura y el fonemizador.
- No se han publicado evaluaciones objetivas (MOS, WER) en la información disponible, lo que dificulta estimar la calidad en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apptor/Erdapfel-TinyVoca
- Modelo base Kartoffel-TinyVoca: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca
- Demo web: https://tiny-tts.apptor.at
- Arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Mozilla Common Voice (alemán): https://commonvoice.mozilla.org/de
