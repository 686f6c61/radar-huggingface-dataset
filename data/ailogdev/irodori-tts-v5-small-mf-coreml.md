# AILogDev/Irodori-TTS-v5-Small-MF-CoreML

## Resumen

Irodori TTS v5 Small MF Core ML es una conversión comunitaria a Core ML del modelo de síntesis de voz Irodori TTS v5 Small MF, desarrollado originalmente por Aratako. El trabajo de conversión lo publica AILogDev y su objetivo es ejecutar generación de voz en japonés íntegramente en el dispositivo, tanto en iPhone (iOS 18 o superior) como en Mac con Apple Silicon (macOS 15 o superior), sin depender de servicios en la nube.

El modelo resultante mantiene la arquitectura MeanFlow del modelo base, que combina un enfoque de flow matching con un transformer para la generación de audio, e incluye capacidades de clonación de voz mediante audio de referencia y control de estilo mediante etiquetas (por ejemplo, susurro). El repositorio ocupa 3,3 GB y ofrece dos variantes de pesos: INT8 (aproximadamente 1,46 GiB de descarga) y FP16 (aproximadamente 2,23 GiB).

Su relevancia actual reside en que demuestra que la síntesis de voz con clonación puede ejecutarse en hardware móvil de consumo con latencias muy bajas: en un iPhone 17 Pro, la variante INT8 alcanza un RTF de 0,049 en lectura normal con un pico de RAM de 450 MiB, lo que la hace viable para aplicaciones de accesibilidad, asistentes locales y lectura de texto sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MeanFlow (flow matching) sobre transformer; conversión a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (aprox. 1,46 GiB) y FP16 (aprox. 2,23 GiB) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT y Apache 2.0 (licencia compuesta, ver NOTICE) |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodelc); repo de 3,3 GB |

## Arquitectura y entrenamiento

El modelo base, Irodori TTS v5 Small MF, emplea MeanFlow, una técnica de flow matching que modela directamente el campo de velocidad medio entre el ruido y el audio objetivo, lo que permite una generación de audio en pocos pasos y con menor coste computacional que los modelos de difusión clásicos. La conversión a Core ML traduce esta arquitectura a operaciones compatibles con Neural Engine y GPU de Apple, con dos niveles de precisión (INT8 y FP16) para equilibrar tamaño y calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card del repositorio de conversión tampoco detalla el proceso de calibración de la cuantización INT8 ni los pasos de inferencia exactos. La innovación destacable de esta ficha es la propia conversión: empaquetado para iOS y macOS, integración con un Swift Package (producto IrodoriTTSV5) y precarga de la primera sección de audio para reducir la latencia percibida en la primera síntesis.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con generación en el dispositivo.
- Clonación de voz mediante audio de referencia (voice cloning).
- Control de estilo mediante etiquetas en el texto de entrada, como susurro.
- Precarga del contexto inicial para acelerar síntesis posteriores con textos distintos.
- Ejecución offline en iPhone (iOS 18+) y Mac con Apple Silicon (macOS 15+).
- Dos variantes de precisión (INT8 y FP16) para comparar calidad y consumo.
- Integración con app de ejemplo y Swift Package para desarrolladores.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Lectura de texto sin conexión en aplicaciones iOS: el modelo sintetiza japonés en el dispositivo con un RTF de 0,049 en iPhone 17 Pro, adecuado para lectores de pantalla y apps de accesibilidad que no pueden enviar texto a la nube.
- Audiolibros y contenido narrado: la clonación de voz permite mantener una voz consistente en capítulos largos, y la precarga reduce la latencia entre fragmentos.
- Asistentes de voz locales: al ejecutarse íntegramente en el dispositivo con un pico de 450 MiB de RAM, encaja en asistentes que deben funcionar sin red y con requisitos de privacidad estrictos.
- Aprendizaje de idiomas: la variante de susurro y el control de estilo permiten generar ejemplos de pronunciación en distintos registros para apps de estudio del japonés.
- Prototipado de interfaces de voz en macOS: el Swift Package y la app de ejemplo facilitan integrar TTS en herramientas de escritorio para Apple Silicon sin infraestructura de servidores.
- Contenido para videojuegos y animación: la generación rápida en local permite iterar sobre diálogos con voces clonadas durante el desarrollo, sin costes por petición.
- Evaluación comparativa de cuantización: las variantes INT8 y FP16 permiten medir en el propio dispositivo la pérdida de calidad frente al ahorro de almacenamiento y memoria.

## Benchmarks y rendimiento

La model card solo publica métricas de velocidad y memoria en iPhone 17 Pro con la variante INT8 tras la precarga:

| Entrada | RTF | Pico de RAM |
|---|---:|---:|
| Lectura normal | 0,049 | 450 MiB |
| Susurro | 0,057 | 448 MiB |

No se han publicado resultados de benchmarks de calidad de voz (MOS, similitud de hablante, WER) en la información disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 1,46 GiB para INT8 y 2,23 GiB para FP16; el repositorio completo ocupa 3,3 GB.
- RAM en inferencia: pico de unos 450 MiB en iPhone 17 Pro con INT8, según la model card.
- Dispositivos objetivo: iPhone con iOS 18 o superior y Mac con Apple Silicon y macOS 15 o superior.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el modelo está empaquetado para Core ML y no se distribuye en formatos para CUDA.
- Despliegue: app de ejemplo y Swift Package del repositorio Corvelis/irodori-tts-coreml (release v0.3.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: RTF de 0,049 en lectura normal, es decir, unas 20 veces más rápido que tiempo real en el dispositivo de referencia; la primera síntesis puede tardar decenas de segundos si no se usa la precarga.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori TTS v5 Small MF Core ML | TTS con clonación, Core ML | Japonés | no disponible | MIT y Apache 2.0 | Hugging Face y GitHub |
| Irodori TTS v5 Small MF (base) | TTS con clonación, MeanFlow | Japonés | no disponible | Según modelo base (no detallada aquí) | Hugging Face (Aratako) |
| Alternativas TTS en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- La licencia es compuesta (MIT y Apache 2.0) y remite a un archivo NOTICE con licencias por componente; es imprescindible revisarlo antes de uso comercial.
- El uso de audio de referencia para clonación exige contar con permiso sobre dicha voz; la model card lo advierte explícitamente.
- La primera síntesis puede tardar decenas de segundos sin precarga, lo que afecta a la experiencia en producción si no se gestiona.
- El rendimiento y la memoria varían según dispositivo, texto y audio de referencia; las cifras publicadas corresponden a un iPhone 17 Pro.
- No hay información sobre sesgos, tasa de alucinación o errores de pronunciación en la documentación disponible.
- Es una conversión comunitaria, no oficial; la versión de pesos distribuida es v0.1.0 y puede divergir del modelo base.
- No se ofrecen formatos para GPU NVIDIA ni integraciones con servidores de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-MF-CoreML
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Repositorio de la conversión: https://github.com/Corvelis/irodori-tts-coreml
- Release v0.3.0: https://github.com/Corvelis/irodori-tts-coreml/releases/tag/v0.3.0
- Documentación de uso (japonés): https://github.com/Corvelis/irodori-tts-coreml/blob/v0.3.0/docs/V5.md
- Documentación de uso (inglés): https://github.com/Corvelis/irodori-tts-coreml/blob/v0.3.0/docs/V5.en.md
- Licencias por componente: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-MF-CoreML/blob/v0.1.0/NOTICE
- Procedencia del modelo: provenance.json (en el repositorio de Hugging Face)
