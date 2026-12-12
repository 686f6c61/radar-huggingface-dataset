# ctrltokyo/eeh-1

## Resumen

eeh es un modelo de síntesis de voz (text-to-speech) para japonés desarrollado por el usuario ctrltokyo, publicado bajo licencia Apache-2.0. Su rasgo definitorio es el tamaño: 4.534.219 parámetros en total, generador de forma de onda incluido, lo que permite ejecutarlo en una única hebra de CPU a 120 veces el tiempo real o íntegramente dentro de una pestaña de navegador mediante WebAssembly. No emplea vocoder neuronal: un transformer lee los fonemas y tonos de acento producidos por un front end propio compatible con OpenJTalk, predice la duración de cada fonema y, a continuación, predice tono, sonoridad y los ajustes de un pequeño sintetizador de fuente-filtro que construye la onda a partir de un tren de pulsos y ruido.

El modelo se entrenó desde cero sobre 18,6 horas de audio del dataset Irodori-TTS v4.1 Small Yomi y no incorpora pesos preentrenados de terceros. Ofrece dos voces en japonés de Tokio: F1 (femenina, veintitantos años, tono calmado y claro) y M1 (masculina, treinta y pocos, cálida), con salida mono a 24 kHz. La latencia declarada es de 9 ms de mediana hasta el primer sonido en CPU y de 30 a 50 ms en navegador.

Su relevancia actual reside en la combinación de huella mínima (18,2 MB de pesos en float32), ausencia de dependencias en el paquete Python, procesamiento local sin envío de datos y streaming por frases mediante `speak_each`. Es una alternativa práctica para entornos con recursos muy limitados o con requisitos estrictos de privacidad, no un competidor de los grandes sistemas TTS neuronales en naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para predicción de duración, tono y sonoridad, seguido de sintetizador de fuente-filtro (tren de pulsos y ruido); sin vocoder neuronal |
| Parametros totales | 4.534.219 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto por frases, sin límite de longitud de entrada) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en float32) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32, 18,2 MB) más diccionario japonés binario `eeh-dict.bin` (36 MB) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en dos etapas. El front end, escrito en Rust, reproduce el comportamiento de OpenJTalk con el diccionario NAIST: segmenta el texto en palabras, resuelve la lectura de kanji y números y asigna tonos de acento; el autor indica que la salida es idéntica a la de OpenJTalk en más de 500.000 textos de prueba. Sobre esa secuencia de fonemas y tonos, un transformer predice la duración de cada fonema y, después, el tono, la sonoridad y los parámetros de un sintetizador de fuente-filtro que genera la forma de onda a 24 kHz a partir de una señal de excitación compuesta por tren de pulsos y ruido. Prescindir del vocoder neuronal es lo que explica tanto el tamaño reducido como la velocidad.

El entrenamiento se realizó desde cero sobre 18,6 horas de habla del dataset Irodori-TTS v4.1 Small Yomi, con dos voces (F1 y M1) y acento de Tokio. La model card no detalla el número de tokens, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO; tampoco menciona innovaciones como decodificación especulativa o atención lineal. El repositorio incluye el registro de entrenamiento (`eval/metrics.jsonl`) y un informe de evaluación (`eval/report.json`) para quien necesite los detalles empíricos.

## Capacidades

- Síntesis de voz en japonés a 24 kHz mono con dos voces seleccionables (F1 y M1).
- Lectura correcta de kanji, kana y números, con acento tonal de Tokio.
- Control de velocidad (`speed`), desplazamiento de tono (`pitch_shift`, 0,058 equivale aproximadamente a un semitono), rango de tono (`pitch_range`) y semilla (`seed`).
- Streaming por frases mediante `speak_each(text, callback)`, que entrega cada frase tan pronto como se genera.
- Segmentación automática del texto por 。！？, conservación de citas seguidas de と o って en su frase y corte por 、 cuando una frase excede la capacidad de una llamada.
- Ejecución en CPU (120x tiempo real en una hebra, 280x en cuatro sobre Apple M4 Max) y en navegador vía WebAssembly (unas 50x, primer sonido en 30-50 ms).
- API en Python sin dependencias (devuelve array de NumPy si está instalado), programa de línea de comandos, biblioteca C con cabecera `eeh.h` y FFI probada desde Go, Node, Java, Ruby y Swift.
- Sintetizador compartible entre hilos; los errores se devuelven como códigos de estado, nunca como caídas.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura por voz en aplicaciones web: el motor compilado a WebAssembly (26 MB en gzip en la primera visita, con caché posterior) permite locutar texto japonés dentro de la pestaña sin enviar datos a ningún servidor, adecuado para lectores de artículos o interfaces de accesibilidad.
- Asistentes de voz en dispositivos embebidos: con 18,2 MB de pesos y ejecución a 120x tiempo real en una sola hebra de CPU, cabe en hardware modesto (Raspberry Pi, routers, electrodomésticos) donde un modelo TTS neuronal no sería viable.
- Sistemas con requisitos estrictos de privacidad: al funcionar íntegramente en local, el texto del usuario nunca sale del dispositivo, lo que encaja en entornos sanitarios, jurídicos o corporativos con datos sensibles.
- Locución de notificaciones y avisos en japonés: la lectura fiable de números y fechas (el ejemplo de la model card cubre horas y minutos) lo hace útil para anuncios de transporte, turnos o recordatorios.
- Integración en pipelines de servidor mediante la biblioteca C: Go, Node, Java, Ruby y Swift pueden invocarlo por FFI, lo que permite añadir TTS a servicios existentes sin reescribirlos en Python ni desplegar una GPU.
- Generación de audiolibros o contenido largo por streaming: `speak_each` entrega cada frase al completarse, de modo que la reproducción puede comenzar antes de sintetizar el texto completo, con control de velocidad y tono para ajustar la locución.
- Pruebas y prototipado de interfaces conversacionales: el paquete Python sin dependencias y la CLI permiten generar muestras de audio en segundos dentro de un ciclo de desarrollo, sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de velocidad y latencia, recogidas en la tabla siguiente.

| Metrica | Valor declarado |
|---|---|
| Velocidad en CPU, 1 hebra | 120x tiempo real |
| Velocidad en CPU, 4 hebras (Apple M4 Max) | 280x tiempo real |
| Velocidad en navegador | ~50x tiempo real |
| Primer sonido en CPU (mediana) | 9 ms |
| Primer sonido en navegador | 30-50 ms |
| Fidelidad del front end frente a OpenJTalk | idéntica en más de 500.000 textos de prueba |

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos en float32 ocupan 18,2 MB y el diccionario 36 MB, por lo que el consumo de memoria es del orden de decenas de MB.
- GPU recomendadas: no aplica; el motor está diseñado para CPU.
- GPU de consumo: irrelevante para este modelo, ya que no necesita aceleración gráfica.
- Despliegue: paquete Python (ruedas para macOS arm64, Linux aarch64 y x86_64), binario de línea de comandos por plataforma, biblioteca C (`libeeh_ffi` con `eeh.h`) y demo web servida con `python -m http.server`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9 ms de mediana hasta el primer sonido en CPU, 120x tiempo real en una hebra y 280x en cuatro sobre Apple M4 Max; en navegador, 30-50 ms hasta el primer sonido y unas 50x tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, eeh se distingue de los sistemas TTS neuronales habituales por su tamaño (4,5 millones de parámetros frente a decenas o cientos de millones), la ausencia de vocoder neuronal, la ejecución en CPU y navegador, y una licencia Apache-2.0 permisiva para uso comercial.

| Modelo | Parametros | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|
| eeh-1 | 4.534.219 | no aplica | Apache-2.0 | CPU y navegador (WASM) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües ni de otros idiomas.
- Dos únicas voces (F1 y M1) y un solo acento (Tokio); no permite clonación de voz ni voces adicionales.
- Al no emplear vocoder neuronal, la naturalidad y expresividad quedan por debajo de los grandes sistemas TTS neuronales; la model card no aporta métricas subjetivas (MOS) que lo cuantifiquen.
- Riesgo de errores de lectura en texto ambiguo: aunque el front end replica OpenJTalk, la resolución de kanji y números depende del diccionario y puede fallar en nombres propios, neologismos o jerga.
- No se detallan en la model card los sesgos del corpus de entrenamiento (18,6 horas de una única fuente), lo que limita la diversidad de estilos y registros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó en noviembre de 2026; no hay evidencia de uso en producción ni validación externa.
- El binario de línea de comandos requiere otorgar manualmente el permiso de ejecución (`chmod +x`), ya que el Hub no conserva el bit ejecutable.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento (Irodori-TTS v4.1 Small Yomi) si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctrltokyo/eeh-1
- Dataset de entrenamiento (Irodori-TTS v4.1 Small Yomi): https://huggingface.co/takuma104/Irodori-TTS-v4.1-Small-Yomi
- Muestras de audio F1: https://huggingface.co/ctrltokyo/eeh-1/resolve/main/samples/F1-hello.wav
- Muestras de audio M1: https://huggingface.co/ctrltokyo/eeh-1/resolve/main/samples/M1-hello.wav
- Informe de evaluación: https://huggingface.co/ctrltokyo/eeh-1/resolve/main/eval/report.json
- Registro de entrenamiento: https://huggingface.co/ctrltokyo/eeh-1/resolve/main/eval/metrics.jsonl
