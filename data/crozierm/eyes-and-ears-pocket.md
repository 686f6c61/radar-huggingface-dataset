# crozierm/eyes-and-ears-pocket

## Resumen

Eyes & Ears Pocket es una conversión a Core ML del modelo de síntesis de voz Pocket TTS de Kyutai, en su variante `english_2026-10` (pocket-tts 4.0.1). Lo publica el usuario crozierm con el objetivo de integrarlo en la aplicación iOS Eyes & Ears, de modo que la inferencia se ejecute sobre el Neural Engine de los dispositivos Apple. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales son de Kyutai y la conversión se ha realizado con la herramienta FluidInference/mobius.

El modelo resuelve el problema de llevar un TTS neuronal de unos 100 millones de parámetros a producción en iOS sin depender de servidores. Incluye grafos específicos para el Neural Engine (`flowlm_step_ane`, `cond_prefill_ane`), un decodificador de flujo fusionado con 1 paso LSD (el valor por defecto de pocket-tts 4) y un segundo decodificador a 2 pasos (`flow_decoder_fused_2`) pensado para las voces más profundas, además del decodificador Mimi en fp32 con su estado de streaming inicial.

La relevancia actual está en que demuestra un pipeline completo de TTS con clonación de voz en el dispositivo: incorpora el codificador de clonación (`mimi_encoderv2`) con la proyección de hablante ya integrada y una entrada fija de 10 segundos. El repositorio ocupa 0,4 GB y solo incluye la voz `alba` de Kyutai. La licencia es CC-BY-4.0 y los pesos originales son © Kyutai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en flow matching (pocket-tts) con decodificador Mimi; grafos convertidos a Core ML para Neural Engine |
| Parametros totales | aproximadamente 100 M (según el nombre del modelo, "Pocket TTS 100M") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el decodificador Mimi se distribuye en fp32 y los grafos ANE en el formato propio de Core ML |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 (pesos originales © Kyutai) |
| Formato de pesos | Core ML (`.mlpackage`/`.mlmodelc`), librería `coreml` |

## Arquitectura y entrenamiento

El modelo subyacente es Pocket TTS de Kyutai, un sistema de síntesis de voz que combina un modelo de flujo (flow matching) para generar representaciones acústicas con el decodificador neuronal Mimi, que convierte esas representaciones en audio. La conversión a Core ML separa el pipeline en varios grafos especializados: `flowlm_step_ane` y `cond_prefill_ane` para el paso autorregresivo y el prefill de condicionamiento sobre el Neural Engine, un decodificador de flujo fusionado a 1 paso LSD y otro a 2 pasos, y el decodificador Mimi en fp32 con su estado de streaming inicial para generación por tramos.

La clonación de voz se realiza mediante `mimi_encoderv2`, un codificador con la proyección de hablante incorporada que acepta una entrada fija de 10 segundos (se rellena y se conservan los frames propios del clip). El modelo solo incluye la voz `alba` de Kyutai. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada; esos detalles corresponden a la model card original de `kyutai/pocket-tts`. La conversión se hizo con FluidInference/mobius (Apache-2.0) en el commit `210d6b6`, con correcciones de pocket-tts 4 para los trazadores del decodificador y el codificador Mimi, y el runtime es el código de Pocket TTS de FluidAudio (Apache-2.0).

## Capacidades

- Síntesis de voz en inglés a partir de texto, con generación en streaming gracias al estado inicial del decodificador Mimi.
- Clonación de voz con el codificador `mimi_encoderv2`: entrada fija de 10 segundos con proyección de hablante integrada.
- Dos modos de decodificación de flujo: 1 paso LSD (por defecto) y 2 pasos para las voces más profundas.
- Ejecución en el Neural Engine de Apple mediante grafos Core ML dedicados (`flowlm_step_ane`, `cond_prefill_ane`).
- Voz preincluida: únicamente `alba` de Kyutai.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá del clip de referencia para clonación.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Lectura por voz en aplicaciones iOS: el modelo genera audio en el dispositivo sobre el Neural Engine, lo que permite narrar texto sin conexión y sin enviar contenido a servidores.
- Accesibilidad para personas con discapacidad visual: integrado en la app Eyes & Ears, convierte texto de la pantalla o de documentos en voz sintética con baja latencia.
- Asistentes conversacionales locales: el streaming del decodificador Mimi permite empezar a reproducir audio antes de generar la frase completa, adecuado para respuestas habladas en tiempo real.
- Audiolibros y contenido largo: la generación por tramos con estado de streaming evita cargar todo el audio en memoria, útil en dispositivos con RAM limitada.
- Personalización de la voz del asistente: el codificador de clonación con entrada fija de 10 segundos permite adaptar la voz a un hablante concreto a partir de una muestra corta, siempre con consentimiento.
- Prototipado de interfaces de voz en macOS/iOS: al ser Core ML, se puede integrar en apps Swift sin dependencias de Python ni GPU de servidor.
- Evaluación de TTS en el borde: sirve como referencia para medir latencia y consumo energético de un TTS de 100 M de parámetros en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para el Neural Engine y la memoria unificada de los dispositivos Apple. El repositorio ocupa 0,4 GB, lo que da una idea del peso en disco.
- GPU recomendadas: no aplica en el sentido tradicional; el objetivo es el Neural Engine de los chips Apple (A-series y M-series).
- Cabe en hardware de consumo: sí, está diseñado para iPhone e iPad con Neural Engine; también puede ejecutarse en Mac con Apple Silicon.
- Opciones de despliegue: Core ML a través del runtime de FluidAudio (Pocket TTS), integrado en apps iOS/macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Eyes & Ears Pocket (este) | ~100 M | no disponible | en | CC-BY-4.0 | Core ML |
| kyutai/pocket-tts (original) | ~100 M | no disponible | en | no disponible en la informacion | safetensors / pocket-tts |
| Otros TTS en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Solo incluye la voz `alba`; no se distribuyen otras voces de Kyutai.
- Riesgo de uso indebido en clonación de voz: el autor advierte explícitamente de no clonar voces sin consentimiento ni suplantar a personas reales.
- La clonación exige clips de exactamente 10 segundos (con relleno); clips más cortos o más largos pueden degradar la calidad.
- Al ser una conversión a Core ML, queda ligada al ecosistema Apple; no es portable a GPU NVIDIA ni a servidores Linux sin reconversión.
- No hay información sobre sesgos del modelo original ni sobre tasas de alucinación o errores de pronunciación.
- La licencia CC-BY-4.0 permite uso comercial con atribución a Kyutai; conviene revisar los términos del modelo base y del runtime FluidAudio (Apache-2.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/crozierm/eyes-and-ears-pocket
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Herramienta de conversión: https://github.com/FluidInference/mobius
- Runtime FluidAudio (Pocket TTS): no disponible como enlace directo en la información proporcionada
