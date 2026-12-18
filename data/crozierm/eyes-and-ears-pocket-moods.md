# crozierm/eyes-and-ears-pocket-moods

## Resumen

Pocket TTS 100M Moods (English) for Core ML es un ajuste fino (fine-tune) del modelo de síntesis de voz Pocket TTS de Kyutai, desarrollado por el usuario crozierm para el lector de iOS Eyes & Ears. El modelo parte de los pesos `english_2026-10` de `kyutai/pocket-tts` y añade dos capacidades: la interpretación de marcadores de estado de ánimo (mood) que controlan la entrega de la voz (enfadado, triste, susurro, etc.) y el énfasis de una palabra tras una etiqueta `<emph>`.

El modelo se distribuye en formato Core ML, listo para ejecutarse en el Neural Engine de dispositivos Apple, e incluye grafos específicos para ANE (`flowlm_step_ane`, `cond_prefill_ane`), decodificadores de flujo fusionados a 1 y 2 pasos LSD, el decodificador Mimi en fp32 con su estado de streaming inicial y un codificador de clonación de voz (`mimi_encoderv2`) con entrada fija de 10 segundos. Con unos 100 millones de parámetros y un repositorio de 0,4 GB, está pensado para inferencia local en iOS.

Es relevante porque demuestra una vía práctica para llevar TTS expresivo y clonación de voz a dispositivos de consumo con aceleración por hardware, aunque su licencia CC BY-NC 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural basado en Pocket TTS (flow matching / flow LM + decodificador Mimi); grafo Core ML |
| Parametros totales | ~100M (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de clonación fija de 10 s) |
| Tipos de cuantizacion | no disponible (pesos en fp32 para el decodificador Mimi; grafos ANE) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | Core ML (.mlmodel / .mlpackage) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Kyutai Pocket TTS: un modelo de flujo (flow LM) que genera representaciones latentes de audio y un decodificador Mimi que las convierte en forma de onda. La conversión a Core ML separa el cómputo en grafos optimizados para el Neural Engine (`flowlm_step_ane`, `cond_prefill_ane`), con decodificadores de flujo fusionados a 1 y 2 pasos LSD y el decodificador Mimi en fp32 acompañado de su estado de streaming inicial. También se incluye el codificador de clonación de voz `mimi_encoderv2`, con una entrada fija de 10 segundos.

El ajuste fino se realizó sobre los pesos `english_2026-10` de Kyutai (CC BY 4.0) usando el parche `ios/tools/pocket-train` del código de entrenamiento de Kyutai (run 6, énfasis). Los datos de entrenamiento fueron EARS (CC BY-NC 4.0), Expresso (CC BY-NC 4.0), ESD (licencia de investigación no comercial) y CREMA-D (ODbL). No se especifican el número de tokens ni detalles de RLHF/DPO en la información disponible.

## Capacidades

- Síntesis de voz en inglés con control de estado de ánimo mediante marcadores (enfadado, triste, susurro, etc.).
- Énfasis de palabras mediante la etiqueta `<emph>`.
- Clonación de voz mediante el codificador `mimi_encoderv2` con entrada fija de 10 segundos.
- Streaming de audio con estado inicial precalculado del decodificador Mimi.
- Ejecución en Neural Engine de Apple vía Core ML.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la clonación.

## Casos de uso

- Lectores de texto en iOS: el modelo puede narrar contenido con matices emocionales (susurro, tristeza, enfado) usando los marcadores de mood, integrándose en apps de lectura como Eyes & Ears.
- Audiolibros y narración expresiva: el énfasis con `<emph>` y los estados de ánimo permiten generar diálogos con entonación diferenciada por personaje o escena.
- Accesibilidad: lectura en voz alta de contenido en dispositivos Apple con inferencia local en el Neural Engine, sin enviar datos a la nube.
- Prototipado de asistentes de voz: la clonación de voz con 10 segundos de referencia permite crear voces personalizadas para demos y pruebas de concepto.
- Investigación en TTS expresivo: el modelo sirve como base para experimentar con control de prosodia y emoción en un tamaño de ~100M parámetros.
- Educación y formación: generación de locuciones con distintos estados de ánimo para materiales didácticos o simulaciones de conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 0,4 GB en formato Core ML; el tamaño de pesos es reducido gracias a los ~100M de parámetros.
- Diseñado para ejecutarse en el Neural Engine de dispositivos Apple (iPhone, iPad, Mac con chip Apple Silicon).
- No se especifican requisitos de VRAM ni GPU concretas (A100, H100, RTX 4090) porque el despliegue objetivo es Core ML en hardware Apple.
- Opciones de despliegue: Core ML en iOS/macOS; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| crozierm/eyes-and-ears-pocket-moods | ~100M | Clonación 10 s | CC BY-NC 4.0 | Core ML (HF) |
| kyutai/pocket-tts (base) | ~100M | no disponible | CC BY 4.0 | HF |
| crozierm/eyes-and-ears-pocket | ~100M | Clonación 10 s | no disponible | Core ML (HF) |

El modelo base de Kyutai tiene licencia CC BY 4.0 (permite uso comercial), mientras que este fine-tune pasa a CC BY-NC 4.0 por los datasets utilizados. `eyes-and-ears-pocket` es la conversión previa sin la capacidad de moods.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: uso exclusivamente no comercial, con atribución a Kyutai y a los datasets (EARS, Expresso, ESD, CREMA-D).
- Solo soporta inglés.
- Riesgo de uso indebido en clonación de voz: el autor advierte de no clonar voces sin consentimiento ni suplantar a personas reales.
- Al ser un fine-tune sobre datasets de emociones, puede presentar sesgos en la expresión emocional según el dataset de origen.
- No hay benchmarks publicados que permitan evaluar la calidad objetiva frente a alternativas.
- El despliegue está atado a Core ML y hardware Apple; no hay formatos GGUF ni soporte documentado para otros runtimes.
- Riesgo de alucinación en la prosodia o en la interpretación de marcadores no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/crozierm/eyes-and-ears-pocket-moods
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Conversión previa: https://huggingface.co/crozierm/eyes-and-ears-pocket
