# debdut/koyal-hi-120m-gguf-q4

## Resumen

koyal-hi-120m-gguf-q4 es una versión cuantizada en formato GGUF (Q4) del modelo de reconocimiento automático del habla (ASR) adalat-ai/koyal-hi-120m-1.0, publicada por el usuario debdut. Se trata de un modelo especializado en transcripción de audio en hindi (escritura devanagari), con 119.807.110 parámetros y un tamaño en disco de aproximadamente 97 MB tras la cuantización a 4 bits.

El modelo emplea una arquitectura híbrida Conformer con cabeceras TDT-CTC (Token-and-Duration Transducer y Connectionist Temporal Classification), de 17 capas, dimensión de modelo d_model=512 y 80 bandas mel como entrada. Está pensado para audio offline mono a 16 kHz y conserva características como la decodificación greedy TDT y la ortografía enriquecida (puntuación y numerales).

Su relevancia radica en ofrecer un modelo ASR de hindi muy ligero y desplegable en entornos con recursos limitados mediante el runtime transcribe-cpp y el formato GGUF, lo que facilita la integración en aplicaciones locales o de borde sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de texto) |
| Tipos de cuantizacion | Q4 (4 bits) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura "parakeet" en GGUF) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático del habla basado en Conformer híbrido con cabeceras TDT-CTC. La arquitectura consta de 17 capas, una dimensión de modelo de 512, entrada de 80 bandas mel, un factor de reducción temporal (striding) de x4 y un rango de duraciones de 0 a 4 para el decodificador TDT. La combinación de TDT y CTC permite una decodificación eficiente sin necesidad de modelos externos de lenguaje, mediante decodificación greedy.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card indica únicamente que el modelo preserva el audio offline mono a 16 kHz, la decodificación greedy TDT y una ortografía enriquecida con puntuación y numerales. No se documentan innovaciones técnicas adicionales más allá de las inherentes a la arquitectura Conformer TDT-CTC.

## Capacidades

- Transcripción automática de voz en hindi (devanagari) a partir de audio mono a 16 kHz.
- Decodificación greedy TDT sin necesidad de modelos de lenguaje externos.
- Salida con ortografía enriquecida: incluye puntuación y numerales.
- Procesamiento offline, adecuado para entornos sin conexión.
- No se documentan capacidades de traducción, generación de texto, visión, tool calling ni razonamiento multi-paso, al tratarse de un modelo ASR especializado.

## Casos de uso

- Transcripción de reuniones y llamadas en hindi: el modelo convierte audio mono a 16 kHz en texto devanagari con puntuación, integrándose en herramientas de actas o subtitulado offline.
- Subtitulado de vídeo en hindi: al ser un modelo ligero (97 MB en Q4), puede ejecutarse en local para generar subtítulos sin enviar audio a servicios en la nube.
- Asistentes de voz en dispositivos de borde: su reducido tamaño permite desplegarlo en Raspberry Pi o dispositivos móviles mediante transcribe-cpp para reconocimiento de comandos y dictado en hindi.
- Digitalización de notas de voz: conversión de grabaciones de audio a texto para archivo y búsqueda en aplicaciones de productividad.
- Atención al cliente en hindi: transcripción de llamadas para su posterior análisis, clasificación o almacenamiento en sistemas CRM.
- Accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva en contenido en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización Q4 (tamaño en disco de 97 MB más overhead del runtime).
- GPU recomendadas: no se especifican; por su tamaño, cualquier GPU consumer es suficiente. Funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en hardware de borde.
- Opciones de despliegue: transcribe-cpp o runtime GGUF compatible con la arquitectura "parakeet".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo original adalat-ai/koyal-hi-120m-1.0 comparte arquitectura y parámetros, pero esta versión GGUF Q4 reduce el tamaño en disco a 97 MB para facilitar el despliegue local.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-hi-120m-gguf-q4 | 119.807.110 | no disponible (ASR) | no disponible | no disponible | GGUF, transcribe-cpp |
| adalat-ai/koyal-hi-120m-1.0 | 119.807.110 (aprox.) | no disponible (ASR) | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en hindi | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado solo en hindi, no cubre otros idiomas.
- Riesgo de alucinación: no documentado; como todo modelo ASR, puede producir transcripciones erróneas en audio ruidoso o con acentos poco representados.
- Limitaciones de contexto o idioma: soporta únicamente hindi (devanagari) y audio mono a 16 kHz; no se documenta soporte multilingüe.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que debe verificarse antes de un uso comercial.
- Caveats para producción: la model card indica que la verificación se limitó a la estructura y metadatos de tensores mediante gguf.GGUFReader; no se documentan pruebas de calidad ni benchmarks. El runtime debe soportar la arquitectura "parakeet" en GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-hi-120m-gguf-q4
- Modelo original: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
