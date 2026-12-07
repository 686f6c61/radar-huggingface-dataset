# Cyronius/uncanny-valley-ai-voice

## Resumen

Robot Piper Bass chain es una cadena de síntesis de voz (text-to-speech) muy ligera desarrollada por el usuario Cyronius y publicada en Hugging Face bajo el identificador `Cyronius/uncanny-valley-ai-voice`. No se trata de un modelo generativo de propósito general, sino de un sistema especializado que produce una única voz estilizada: una voz principal robótica con una capa de bajo una octava por debajo, pensada para entornos con recursos muy limitados y ejecución exclusiva en CPU.

La cadena se compone de dos modelos pequeños destilados de un pipeline mayor: un modelo de temporización de 563 000 parámetros que convierte fonemas, acentos y una indicación de estilo en duraciones y pausas, y un modelo de voz de 12,7 millones de parámetros que transforma una partitura de fonemas en audio a 24 kHz. El modelo de voz es un grafo ONNX (opset 18) que incorpora su propio sintetizador armónico más ruido, por lo que no necesita un vocoder externo.

Su relevancia radica en la eficiencia: con cuantización int8 y un solo hilo de CPU alcanza un factor de tiempo real de 0,011 (11,2 ms de cómputo por segundo de audio), lo que permite integrar una voz sintética en dispositivos sin GPU, como navegadores, sistemas embebidos o servicios de bajo coste. El repositorio ocupa 0,1 GB y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de dos modelos: estudiante de temporización (red secuencial sobre fonemas) y estudiante de voz (encoder convolucional + transformer de 2 capas, predictor de F0 a nivel de trama y decoder condicionado por F0 con sintetizador armónico más ruido) |
| Parametros totales | 563 000 (temporización) + 12 700 000 (voz) = aproximadamente 13,26 millones |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa una partitura de fonemas por frase; no se especifica un límite de tokens) |
| Tipos de cuantizacion | int8 (solo pesos Conv y MatMul del modelo de voz; el sintetizador se ejecuta en float) y fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 18) para la voz; JSON y binario para el estudiante de temporización; también existe una versión original en PyTorch |
| Frecuencia de muestreo | 24 kHz |
| Tamano de los ficheros | 2,3 MB (temporización), 15 MB (voz int8), 52 MB (voz fp32) |
| Entrada de fonemas | 40 fonemas ingleses más pausa (id 41) |
| Salidas | audio, tallo `lead` y tallo `octave`, normalizados en pico |

## Arquitectura y entrenamiento

La cadena sigue un esquema de destilación en dos etapas. El estudiante de temporización (563 000 parámetros) se destiló de un LLM que generaba temporizaciones; recibe fonemas, marcas de acento y una dirección de habla (por ejemplo, «habla con calma») y produce duraciones por fonema y pausas de cláusula. El estudiante de voz (12,7 millones de parámetros) se destiló de una voz portadora Piper procesada mediante una cadena de efectos de robot, timbre, desplazamiento de tono y capa de octava.

El modelo de voz es un grafo ONNX único con un encoder de convoluciones y un transformer de dos capas que lee la secuencia de fonemas. Un predictor a nivel de trama genera log-F0, sonoridad y una compuerta de octava cada 10 ms. Después, un decoder condicionado por F0 emite cada 5 ms 80 amplitudes armónicas para la voz principal, 120 amplitudes armónicas para la octava y 64 bandas de ruido. El sintetizador renderiza la voz principal como armónicos de F0, el bajo como armónicos de F0/2 multiplicados por la compuerta, y añade ruido filtrado. La cuantización int8 afecta únicamente a los pesos de convolución y multiplicación matricial; el sintetizador permanece en coma flotante.

La fonemización se realiza con el motor eSpeak NG incluido en el runtime de Node.js. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con una única voz robótica estilizada y una capa de bajo una octava por debajo.
- Control de duraciones y pausas de cláusula mediante un modelo de temporización independiente que acepta una dirección de habla.
- Control de la ganancia de la capa de octava mediante el parámetro `bass_level` (1 es la mezcla ajustada; 0 elimina el bajo).
- Control del desplazamiento de tono en semitonos mediante `pitch_shift`, dentro del rango de entrenamiento.
- Reproducibilidad determinista: la misma entrada de texto y la misma semilla de ruido producen el mismo audio.
- Salidas separadas de voz principal (`lead`) y octava (`octave`), además de la mezcla final.
- Generación de una partitura intermedia de fonemas con duraciones y acentos, exportable a fichero.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni capacidades multilingües.

## Casos de uso

- Asistentes de voz en navegador: el runtime de Node.js y el grafo ONNX permiten ejecutar la síntesis en el cliente sin GPU, con un coste de 45 ms para una frase típica de 3 segundos una vez cargados los modelos.
- Sistemas embebidos y dispositivos IoT: el modelo de voz int8 ocupa 15 MB y el de temporización 2,3 MB, lo que permite alojar la cadena completa en memoria de dispositivos con recursos muy limitados y sin acelerador.
- Lectura de notificaciones y avisos en aplicaciones de escritorio: la latencia de 11,2 ms por segundo de audio con un solo hilo de CPU hace viable la síntesis en tiempo real intercalada con otras tareas del proceso.
- Personajes y prototipos de videojuegos: la voz robótica con capa de bajo y los controles de tono y de nivel de bajo permiten generar variantes de un mismo personaje sin reentrenar el modelo.
- Pruebas automatizadas de pipelines de audio: la reproducibilidad con semilla fija y la exportación de la partitura intermedia facilitan la verificación de regresiones en sistemas que consumen audio sintético.
- Accesibilidad en aplicaciones web: la integración mediante eSpeak NG y ONNX permite ofrecer lectura en voz alta de contenido en inglés sin depender de servicios externos de TTS.
- Filtros creativos y arte sonoro: la separación de tallos `lead` y `octave` y el control de semitonos permiten procesar la salida por separado en un DAW o en un pipeline de postproducción.

## Benchmarks y rendimiento

La model card proporciona tasas de error de palabra (WER) de Whisper sobre 200 frases reservadas que no aparecen en ninguno de los corpus de entrenamiento, promediadas sobre distintas semillas de ruido:

| Sistema | Whisper base.en | Whisper small.en |
|---|---|---|
| Pipeline maestro grande | 5,9 % | 2,2 % |
| Esta cadena, voz PyTorch | 6,55 % | 3,2 % |
| Esta cadena, ONNX fp32 | 7,4 % | 3,6 % |
| Esta cadena, ONNX int8 | 7,75 % | 3,45 % |

En velocidad, con un solo hilo de CPU y 200 frases reservadas (473 s de audio):

| Voz | ms por segundo de audio | Factor de tiempo real |
|---|---|---|
| ONNX int8 | 11,2 | 0,011 |
| ONNX fp32 | 16,5 | 0,017 |
| PyTorch original | 33,2 | 0,033 |

El estudiante de temporización añade unos 10 ms por frase. Con la misma semilla de ruido, el grafo ONNX fp32 coincide con el modelo PyTorch con un error inferior a 5e-4 por muestra. El ruido de fase aleatoria por sí solo puede mover la puntuación de una ejecución individual de base.en hasta 1,4 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la cadena está diseñada para ejecución exclusiva en CPU.
- Memoria RAM estimada: el modelo de voz int8 ocupa 15 MB y el fp32 52 MB; el de temporización 2,3 MB. La cadena completa cabe holgadamente en menos de 100 MB de memoria.
- GPU recomendadas: no se requieren. El autor no documenta ejecución en GPU.
- Cabe en cualquier CPU de consumo, incluidos dispositivos embebidos y navegadores, con un solo hilo.
- Opciones de despliegue: runtime propio en Node.js 20 o superior (`runtime/speak.mjs`), con soporte para ONNX Runtime; también puede ejecutarse el grafo ONNX directamente desde `runtime/lib/voice-onnx.mjs`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45 ms extremo a extremo para una frase típica de 3 s una vez cargados los modelos; factor de tiempo real de 0,011 en int8 y 0,017 en fp32 con un hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robot Piper Bass chain | 13,26 M (dos modelos) | no disponible | TTS estilizado en CPU, ONNX int8 | no disponible | Hugging Face |
| Piper | no disponible en la información | no disponible | TTS ligero basado en VITS para CPU | no disponible en la información | Proyecto open source |
| Coqui TTS | no disponible en la información | no disponible | Framework TTS con múltiples arquitecturas | no disponible en la información | Proyecto open source |
| eSpeak NG | no disponible en la información | no disponible | TTS por concatenación y formantes | no disponible en la información | Proyecto open source |

No se dispone de datos de benchmarks comparativos con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés y una única voz con un único estilo; no es un modelo multilingüe ni permite clonación de voz.
- Desplazamientos de tono superiores a unos pocos semitonos salen del rango de entrenamiento y pueden sonar mal.
- Una «A» al inicio de frase se transcribe a veces como «The»: ocurrió en 6 de las 200 frases de prueba con Whisper small.en.
- El estudiante de temporización sigue la dirección de habla solo de forma laxa; su función principal es producir duraciones naturales y pausas de cláusula.
- El sintetizador mezcla ruido de fase aleatoria, lo que introduce variabilidad entre ejecuciones: hasta 1,4 puntos de WER en una sola ejecución con base.en.
- La licencia no está especificada, por lo que no puede confirmarse el uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validación externa conocida.
- No se documentan sesgos lingüísticos específicos ni tasas de alucinación, aunque al ser un sistema de TTS el riesgo de contenido inventado es bajo y se limita a errores de pronunciación.
- El repositorio no incluye información sobre el corpus de entrenamiento, lo que impide evaluar la cobertura fonética y los sesgos de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/uncanny-valley-ai-voice
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos distintos de la propia model card.
