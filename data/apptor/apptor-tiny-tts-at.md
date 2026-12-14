# apptor/apptor-tiny-tts-at

## Resumen

apptor-tiny-tts-at es un modelo de síntesis de voz (text-to-speech) en alemán con acento austriaco ajustable, desarrollado por apptor. Se trata de una versión afinada del modelo base apptor-tiny-tts, construido sobre la arquitectura tiny-voca de n4ze3m, y su propósito es ofrecer una salida de voz que se acerque más al habla austriaca en aplicaciones ligeras donde los modelos grandes no caben. El modelo tiene 4,5 millones de parámetros y se distribuye como un único archivo ONNX de 21 MB, lo que permite ejecución en CPU y directamente en el navegador sin servidor ni dependencias de eSpeak.

La innovación principal es un parámetro de entrada `accent` que interpola entre Hochdeutsch (valor 0) y austriaco (valor 1.0), con posibilidad de llegar hasta 1.6. Incorpora dos voces sintéticas (M2 masculina y F2 femenina) generadas con Qwen3-TTS, y un modelo G2P propio (conv + BiGRU + CTC, 12 MB) que sustituye a eSpeak NG para la conversión de grafemas a fonemas. La frecuencia de muestreo es de 24 kHz.

Se publica como versión 0.2, una preview temprana según el autor, con licencia Apache-2.0 y soporte únicamente para alemán. Es relevante para desarrolladores que necesiten TTS embebido de bajo coste computacional, especialmente en entornos web o de borde, y para quienes trabajen con variantes regionales del alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (basada en la arquitectura de n4ze3m), con modelo G2P conv + BiGRU + CTC y vocoder Vocos |
| Parametros totales | 4,5 M (modelo de voz); G2P: no disponible en detalle; Vocos: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maximo 512 tokens por llamada (se divide el texto largo en frases) |
| Tipos de cuantizacion | int8 para el vocoder Vocos; el resto de pesos en el formato ONNX original |
| Idiomas soportados | aleman (de), con variante austriaca ajustable |
| Licencia | Apache-2.0 (modelo y G2P); MIT (Vocos y ONNX Runtime Web) |
| Formato de pesos | ONNX (apptor-tiny-tts-at.onnx, apptor-g2p-de.onnx, apptor-vocos-de.int8.onnx) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura tiny-voca de n4ze3m (no es una release oficial de tiny-voca). La cadena de síntesis consta de tres componentes: un front end de texto en alemán (tinyvoca) que normaliza números, fechas, horas y tokens; un modelo G2P (conv + BiGRU + CTC, 12 MB) que convierte grafemas a fonemas y sustituye a eSpeak NG; y un modelo de voz que transforma tokens de fonemas en audio a 24 kHz, con entradas `tokens`, `stress`, `voice`, `speed`, `pitch_shift`, `pitch_range` y `accent`. El vocoder es Vocos afinado sobre las dos voces y cuantizado a int8.

El entrenamiento del acento se realizó en dos fases: primero 24.000 pasos en una RTX 5060 Ti con 8.208 grabaciones austriacas de Mozilla Common Voice alemán (CC0) junto a las dos voces sintéticas; después, en la v0.2, 10.000 pasos adicionales en una RTX 3090 en los que solo los 26 hablantes con acento austriaco más claro conforman el estilo, de modo que el acento resulta más fuerte con el mismo ajuste. Los hablantes reales se eliminaron del modelo exportado, que solo puede hablar con las dos voces sintéticas. El G2P se entrenó para reproducir las lecturas de eSpeak NG de aproximadamente 480.000 palabras extraídas de las frases de Common Voice, con un 98% de coincidencia en datos de validación, más una lista manual para nombres propios y lecturas austriacas. No se menciona RLHF ni DPO.

## Capacidades

- Síntesis de voz en alemán a 24 kHz con dos voces sintéticas: M2 (masculina) y F2 (femenina).
- Control de acento ajustable mediante el parámetro `accent`: 0 para Hochdeutsch, 1.0 para austriaco y hasta 1.6 (por encima se degrada).
- Control de velocidad (`speed`), desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`).
- Normalización de texto en alemán: números, fechas, horas y tokens mediante el front end tinyvoca.
- Conversión de grafemas a fonemas sin eSpeak NG, mediante modelo G2P propio.
- Ejecución en CPU y en navegador con ONNX Runtime Web 1.20.1, sin servidor.
- Lecturas austriacas específicas para un conjunto de palabras (Kaffee, Tabak, Mathematik, Chemie, China, entre otras) cuando el acento está activo (≥ 0.5).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras modalidades (visión, audio de entrada).

## Casos de uso

- Síntesis de voz en aplicaciones web: el modelo se ejecuta íntegramente en el navegador con ONNX Runtime Web, sin servidor ni claves de API, lo que permite añadir lectura en voz alta a una página con un consumo de descarga inicial de unos 50 MB y caché posterior.
- Asistentes de voz embebidos en dispositivos de borde: con 4,5 M de parámetros y un archivo ONNX de 21 MB, cabe en entornos con recursos limitados y se ejecuta en CPU, adecuado para Raspberry Pi o dispositivos similares.
- Aplicaciones de accesibilidad para usuarios austriacos: el control de acento permite ofrecer una pronunciación más cercana al habla local en lectores de pantalla o sistemas de lectura de documentos.
- Prototipado rápido de interfaces de voz: la API de Python (`Speaker.speak`) y la de JavaScript (`voice.speak`) permiten integrar TTS en pocas líneas sin infraestructura de inferencia dedicada.
- Generación de audiolibros o contenido narrado en alemán austriaco: el modelo divide el texto largo en frases de hasta 512 tokens, lo que permite procesar párrafos completos de forma secuencial.
- Demostraciones educativas de TTS y procesamiento de voz: al ser un modelo pequeño con pesos ONNX y código de ejemplo incluido, sirve para estudiar la cadena completa G2P + síntesis + vocoder en un entorno reproducible.
- Integración en asistentes de voz completos: el autor enlaza el proyecto flash-voice, que combina escucha, decisión y habla usando este modelo como salida de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el G2P reproduce las lecturas de eSpeak NG en el 98% de las palabras en datos de validación, y que el acento en la v0.2 es más fuerte que en la v0.1 con el mismo ajuste, sin cifras objetivas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para CPU. El conjunto de archivos ocupa unos 0,1 GB en el repositorio.
- GPU recomendadas: no se especifican para inferencia; el entrenamiento se realizó en una RTX 5060 Ti y una RTX 3090.
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU dedicada; el autor lo describe como ejecutable en CPU.
- Opciones de despliegue: ONNX Runtime (Python), ONNX Runtime Web 1.20.1 (navegador), servidor web estático con las cabeceras `Cross-Origin-Opener-Policy: same-origin` y `Cross-Origin-Embedder-Policy: require-corp` para usar varios núcleos de CPU; sin ellas funciona en un solo núcleo.
- Latencia y throughput estimados: no disponibles. La primera visita en web descarga unos 50 MB que se guardan en la caché del navegador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| apptor-tiny-tts-at (este) | 4,5 M | 512 tokens por llamada | Apache-2.0 | Hugging Face, ONNX |
| apptor-tiny-tts (base) | no disponible | no disponible | no disponible | Hugging Face |
| Modelos TTS grandes (p. ej. basados en Qwen3-TTS) | no disponible | no disponible | Apache-2.0 (Qwen3-TTS) | no disponible |

No se conocen otros modelos comparables de TTS alemán austriaco de tamaño similar en la información disponible.

## Limitaciones y advertencias

- La versión 0.2 es una preview temprana: el acento es suave, no dialectal, y no está presente en todas las palabras; los ajustes más altos (alrededor de 1.6) suenan algo distorsionados.
- Algunas palabras y nombres propios se pronuncian de forma extraña.
- Solo alemán; las palabras en inglés se leen con pronunciación alemana.
- No es calidad de estudio; sin el filtro de sonido (Vocos) la voz se degrada.
- El modelo exportado solo puede hablar con las dos voces sintéticas; no reproduce voces reales.
- Límite de 512 tokens por llamada; el texto largo debe dividirse en frases.
- Licencia Apache-2.0 para el modelo y el G2P, MIT para Vocos y ONNX Runtime Web; el uso comercial está permitido según la licencia, pero conviene verificar las dependencias.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede haber pronunciaciones incorrectas o unnaturales.
- No se han publicado métricas objetivas de calidad (MOS u otras) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apptor/apptor-tiny-tts-at
- Demo web: https://tiny-tts.apptor.at
- Perfil en X: https://x.com/apptor_at
- Proyecto flash-voice: https://github.com/ViktorsGitUser/flash-voice
- Arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Vocos: https://github.com/gemelo-ai/vocos
- Mozilla Common Voice: https://commonvoice.mozilla.org
- ONNX Runtime: https://onnxruntime.ai
