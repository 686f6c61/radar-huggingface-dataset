# Cyronius/uncanny-valley-ai-voice

## Resumen

uncanny-valley-ai-voice es una cadena de síntesis de voz (text-to-speech) diseñada por el autor Cyronius para una única voz estilizada: una voz principal robótica con una capa de graves una octava por debajo. No es un modelo único, sino dos modelos pequeños destilados que trabajan en tándem: un estudiante de temporización de 563k parámetros que convierte fonemas, marcas de acento y una dirección de habla en duraciones por fonema y pausas, y un estudiante de voz de 12,7M parámetros que transforma esa partitura de fonemas en audio a 24 kHz.

Ambos modelos se distribuyen en formato ONNX y están pensados para ejecutarse íntegramente en CPU. El estudiante de voz incluye su propio sintetizador de armónicos más ruido dentro del grafo, de modo que produce audio directamente sin vocoder separado. La versión cuantizada en int8 ocupa 15 MB y la fp32 52 MB, lo que permite desplegar TTS en entornos con recursos muy limitados. El modelo está etiquetado como solo inglés, con una única voz y un único estilo, y su licencia no está especificada.

Su relevancia radica en la eficiencia: con un solo hilo de CPU, la versión int8 alcanza un factor de tiempo real de 0,011 (11,2 ms por segundo de audio) y una frase típica de 3 segundos se sintetiza en unos 45 ms una vez cargados los modelos. La calidad se evalúa con la tasa de error de palabras de Whisper sobre 200 frases reservadas, con resultados cercanos al pipeline docente original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante de temporización (red neuronal sobre fonemas, acento y dirección de habla) y estudiante de voz ONNX (encoder con convoluciones y transformer de 2 capas, predictor de F0/voicing/gate a nivel de trama y decoder condicionado por F0 con sintetizador armónico más ruido integrado) |
| Parametros totales | 563k (temporización) + 12,7M (voz) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos de Conv y MatMul del grafo de voz; el sintetizador permanece en float) y fp32 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 18) para la voz; JSON más binario para la temporización |

## Arquitectura y entrenamiento

La cadena se compone de dos estudiantes destilados de un pipeline mucho mayor. El estudiante de temporización (563k parámetros, archivos `timing/student-small-syn2.json` y `.bin`, 2,3 MB) recibe fonemas, marcas de acento y una dirección de habla, y devuelve duraciones por fonema y pausas; fue destilado de un LLM que resolvía la temporización. El estudiante de voz (12,7M parámetros, `voice/voice-int8.onnx` de 15 MB o `voice/voice-fp32.onnx` de 52 MB) fue destilado de una voz portadora Piper pasada por efectos de robot, timbre, desplazamiento de tono y capa de octava.

El grafo de voz funciona en cuatro etapas: un encoder con convoluciones y un transformer de 2 capas lee la secuencia de fonemas; un predictor a nivel de trama emite log-F0, voicing y una puerta de octava cada 10 ms; un decoder condicionado por F0 produce cada 5 ms 80 amplitudes armónicas principales, 120 amplitudes armónicas de octava y 64 bandas de ruido; y el sintetizador renderiza la voz principal como armónicos de F0, los graves como armónicos de F0/2 multiplicados por la puerta, y añade ruido filtrado. Como el armónico j de la voz principal comparte frecuencia con el armónico 2j de la octava, un único banco de 160 senos cubre ambos. La fonemización usa el motor eSpeak NG incluido en el runtime.

## Capacidades

- Generación de voz a partir de texto en inglés con una única voz estilizada (robot con capa de graves una octava por debajo).
- Control de dirección de habla (por ejemplo, "Speak calmly") que influye en duraciones y pausas de forma aproximada.
- Control de nivel de la capa de graves (`--bass-level`, con 1 como mezcla ajustada y 0 sin graves).
- Control de desplazamiento de tono en semitonos (`--pitch-shift`), dentro del rango de entrenamiento de unos pocos semitonos.
- Reproducibilidad mediante semilla de ruido (`--seed`): mismo texto y semilla producen el mismo audio.
- Salida directa de audio a 24 kHz sin vocoder externo, con stems separados de voz principal (`lead`) y octava (`octave`).
- Uso del modelo de voz de forma directa a partir de una partitura de fonemas y pausas (formato de una línea por fonema o pausa).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Avisos y locuciones en dispositivos embebidos: al ejecutarse en CPU con 15 MB en int8 y un factor de tiempo real de 0,011, puede integrarse en hardware sin GPU para mensajes cortos y frases de estado.
- Personajes robóticos en videojuegos y experiencias interactivas: la voz estilizada con capa de graves y el control de tono y dirección permiten generar diálogos de un personaje concreto en tiempo real sin infraestructura de GPU.
- Generación de audio para prototipos y demos: la síntesis de una frase de 3 segundos en unos 45 ms facilita iterar sobre textos y direcciones de habla en scripts de prueba.
- Accesibilidad en aplicaciones de escritorio o web: el runtime en Node.js (20 o superior) con eSpeak NG incluido permite añadir lectura en voz alta en inglés a herramientas ligeras.
- Producción de contenido con voz consistente: la semilla de ruido fija hace reproducibles las locuciones, útil para regenerar clips idénticos en pipelines de edición.
- Investigación en destilación y TTS eficiente: el repositorio de código fuente incluye entrenamiento, destilación y exportación ONNX, y sirve como referencia para reducir pipelines grandes a estudiantes de pocos millones de parámetros.
- Integración en pipelines de audio con separación de stems: las salidas `lead` y `octave` permiten mezclar o procesar por separado la voz principal y la capa de graves.

## Benchmarks y rendimiento

Velocidad con un hilo de CPU sobre 200 frases reservadas (473 s de audio):

| Voz | ms por segundo de audio | Factor de tiempo real |
|---|---|---|
| ONNX int8 | 11,2 | 0,011 |
| ONNX fp32 | 16,5 | 0,017 |
| PyTorch original | 33,2 | 0,033 |

El estudiante de temporización añade unos 10 ms por frase.

Calidad medida como tasa de error de palabras de Whisper sobre 200 frases reservadas ausentes de ambos corpus de entrenamiento, promediada sobre semillas de ruido:

| Sistema | Whisper base.en | Whisper small.en |
|---|---|---|
| Pipeline docente grande | 5,9% | 2,2% |
| Esta cadena, voz PyTorch | 6,55% | 3,2% |
| Esta cadena, ONNX fp32 | 7,4% | 3,6% |
| Esta cadena, ONNX int8 | 7,75% | 3,45% |

El sintetizador mezcla ruido de fase aleatoria, lo que por sí solo desplaza hasta 1,4 puntos la puntuación base.en de una ejecución individual; las filas son medias sobre semillas. Con el mismo ruido, el grafo ONNX fp32 coincide con el modelo PyTorch con una diferencia de hasta 5e-4 por muestra.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse solo en CPU.
- Memoria en disco: 15 MB para la voz int8, 52 MB para la voz fp32 y 2,3 MB para el estudiante de temporización; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no aplica; no se documenta soporte de aceleración por GPU.
- Cabe en cualquier CPU moderna con un solo hilo; el rendimiento reportado es de 11,2 ms por segundo de audio en int8 con un hilo.
- Opciones de despliegue: runtime propio en Node.js (20 o superior) con eSpeak NG incluido; el grafo ONNX (opset 18) puede ejecutarse con cualquier runtime compatible con ONNX.
- Latencia y throughput: unos 45 ms de extremo a extremo para una frase típica de 3 s una vez cargados los modelos; el estudiante de temporización añade unos 10 ms por frase.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con otros modelos de TTS; la model card solo compara la propia cadena (int8, fp32 y PyTorch) con su pipeline docente grande.

| Modelo | Parámetros | Contexto | Calidad (Whisper small.en WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uncanny-valley-ai-voice (int8) | 563k + 12,7M | no disponible | 3,45% | no disponible | ONNX en Hugging Face |
| uncanny-valley-ai-voice (fp32) | 563k + 12,7M | no disponible | 3,6% | no disponible | ONNX en Hugging Face |
| Pipeline docente grande | no disponible | no disponible | 2,2% | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés, una única voz y un único estilo; no hay soporte multilingüe ni voces alternativas.
- Los desplazamientos de tono mayores de unos pocos semitonos salen del rango de entrenamiento y pueden sonar mal.
- Una "A" al inicio de frase se oye a veces como "The" (6 de las 200 frases de test con Whisper small.en).
- El estudiante de temporización sigue la dirección de habla solo de forma aproximada; su función principal es generar duraciones naturales y pausas de cláusula.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El ruido de fase aleatoria introduce variabilidad en la evaluación de calidad (hasta 1,4 puntos en base.en) y en el audio generado si no se fija la semilla.
- La cuantización int8 solo afecta a los pesos de Conv y MatMul del grafo de voz; el sintetizador se ejecuta en float, por lo que el ahorro de memoria y cómputo es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/uncanny-valley-ai-voice
- Código fuente (entrenamiento, destilación, exportación ONNX y documentación): https://github.com/cyronius/model-experiments/tree/main/uncanny-valley-ai-voice
