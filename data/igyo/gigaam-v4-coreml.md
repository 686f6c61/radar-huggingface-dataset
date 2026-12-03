# igyo/gigaam-v4-coreml

## Resumen

GigaAM-v4 Core ML es una conversión a formato Core ML del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4, en su variante RNN-T con cabecera end-to-end (puntuación, mayúsculas y dígitos). El modelo original lo desarrolla ai-sage (SaluteDevices); esta conversión la publica el usuario igyo y se apoya en el trabajo previo de conversión de smkrv. Su propósito es permitir dictado offline en dispositivos iOS, ejecutando la inferencia de forma local sin depender de servicios en la nube.

Técnicamente se compone de tres submodelos Core ML (encoder, predictor y joint) más un vocabulario de 1024 piezas SentencePiece. El encoder está cuantizado a int8 (lineal simétrica por canal), mientras que predictor y joint permanecen en fp32. El resultado es un paquete de unos 0,2 GB, adecuado para su inclusión en una aplicación iOS.

Es relevante porque demuestra un flujo completo de despliegue en el borde (edge) de un modelo ASR de calidad para ruso e inglés, con licencia MIT y sin necesidad de conectividad. No obstante, se trata de un artefacto de conversión, no de un modelo nuevo: sus capacidades y limitaciones heredan las del GigaAM-v4 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder, predictor y joint), cabecera e2e con puntuación, mayúsculas y dígitos |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de features [1,64,2999] log-mel; no se especifica duración máxima en segundos) |
| Tipos de cuantización | Encoder int8 (lineal simétrica por canal, coremltools 9.0); predictor y joint fp32 |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (.mlmodelc) |
| Tamaño del repositorio | 0,2 GB |
| Frecuencia de muestreo | 16 kHz |
| Extracción de features | Ventana Hann periódica de 320 puntos, hop 160, sin centrado, espectro de potencia, 64 bandas mel HTK 0-8 kHz sin normalización, log(clamp(x, 1e-9, 1e9)) |
| Decodificación | Greedy RNN-T, hasta 10 símbolos por frame |
| Vocabulario | 1024 piezas SentencePiece (tokens.json); logits de 1025 con blank en 1024 |

## Arquitectura y entrenamiento

La arquitectura es un transductor recurrente neuronal (RNN-T) con tres componentes desacoplados en ficheros Core ML independientes. El encoder recibe features log-mel de forma [1,64,2999] en f32 junto con la longitud [1] i32 y produce una secuencia codificada [1,768,750] en f16. El predictor es un decodificador recurrente con estado (h_in/c_in de [1,1,320]) que emite dec_out [1,320]. El joint combina el vector del encoder [1,768] y el del decodificador [1,320] para producir logits [1,1025], con el token blank en la posición 1024. La decodificación es greedy, con un máximo de 10 símbolos por frame.

No se dispone de información sobre el entrenamiento del modelo original en la documentación proporcionada: no se especifican el número de tokens de audio, la composición del dataset, ni si hubo etapas de ajuste fino supervisado o preferencias. La innovación destacable de esta ficha es la propia conversión: la cuantización int8 del encoder mantiene, según el autor, la misma salida de texto que la referencia en PyTorch sobre los clips de prueba, lo que reduce el tamaño y el coste de cómputo en CPU del dispositivo.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Salida end-to-end con puntuación, mayúsculas y dígitos, sin postprocesado externo.
- Funcionamiento totalmente offline en dispositivos iOS mediante Core ML.
- Decodificación greedy RNN-T con hasta 10 símbolos por frame.
- Inferencia en CPU con encoder int8 (según el autor, misma salida de texto que la referencia PyTorch en los clips de prueba).
- No se documenta soporte de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento.

## Casos de uso

- Dictado offline en aplicaciones iOS: el paquete .mlmodelc se integra directamente en una app y permite transcribir voz a texto sin conexión, usando las tres redes Core ML en secuencia con decodificación greedy.
- Notas de voz y transcripción personal: el modelo convierte grabaciones de 16 kHz en texto con puntuación y mayúsculas, adecuado para apps de productividad que priorizan privacidad al no enviar audio a servidores.
- Subtitulado local de reuniones en ruso o inglés: al ejecutarse en el dispositivo, se puede transcribir audio capturado en tiempo real sin coste de API, siempre que la latencia del encoder int8 en CPU sea aceptable para el caso.
- Asistentes de voz embebidos: la salida con dígitos y puntuación facilita el encadenamiento con comandos o parsers posteriores en aplicaciones de accesibilidad.
- Prototipado e investigación en ASR en el borde: sirve como referencia reproducible para comparar calidad int8 frente a fp32 en Core ML sobre un conjunto de clips de prueba.
- Aplicaciones de campo sin conectividad: escenarios de inspección, sanidad o logística donde el dispositivo no tiene red y se requiere transcripción local en ruso o inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente afirma que el encoder int8 produce el mismo texto que la referencia PyTorch en los clips de prueba, sin cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en CPU de dispositivos Apple mediante Core ML.
- GPU recomendadas: no disponible; no se documenta uso de GPU ni Neural Engine.
- Cabe en dispositivos de consumo: sí, el repositorio ocupa 0,2 GB y está orientado a iOS.
- Opciones de despliegue: Core ML (.mlmodelc) en iOS; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| igyo/gigaam-v4-coreml | no disponible | no disponible | ru, en | MIT | Core ML (.mlmodelc) | Hugging Face |
| ai-sage/GigaAM-v4 | no disponible | no disponible | ru, en | MIT (según la model card citada) | no disponible en esta ficha | Hugging Face |
| smkrv/gigaam-v4-e2e-rnnt-coreml | no disponible | no disponible | ru, en | no disponible | Core ML | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversión: cualquier limitación del GigaAM-v4 original (sesgos, alucinaciones, cobertura lingüística) se hereda sin cambios.
- Solo cubre ruso e inglés; no se documenta soporte de otros idiomas.
- La decodificación es greedy, lo que puede penalizar la precisión frente a búsqueda por haz en entornos ruidosos.
- La cuantización int8 se aplica únicamente al encoder; la equivalencia de texto se afirma sobre "los clips de prueba", sin métricas públicas de WER que la respalden.
- El modelo está atado al ecosistema Core ML/iOS; no hay pesos en safetensors ni GGUF para otros runtimes.
- No se documentan requisitos mínimos de versión de iOS ni de hardware (Neural Engine, CPU concreta).
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base ai-sage/GigaAM-v4 y de la conversión intermedia de smkrv.
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o dominio muy alejado del entrenamiento; no hay datos para cuantificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igyo/gigaam-v4-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Conversión Core ML previa: https://huggingface.co/smkrv/gigaam-v4-e2e-rnnt-coreml
