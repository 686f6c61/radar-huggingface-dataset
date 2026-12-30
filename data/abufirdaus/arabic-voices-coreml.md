# abufirdaus/arabic-voices-coreml

## Resumen

`abufirdaus/arabic-voices-coreml` es una conversión a Core ML del modelo de síntesis de voz SILMA TTS v1, orientada a la generación de voz en árabe sobre dispositivos Apple (iOS 15 y posteriores). Lo publica el usuario abufirdaus y el repositorio ocupa 0,4 GB en formato Core ML de 16 bits. El pipeline declarado es `text-to-speech` y el único idioma soportado es árabe (`ar`).

El paquete incluye tres modelos (`text`, `step` y `sound`), el fichero de vocabulario `letters.txt` y dos voces de referencia: una femenina (`female.bin`, derivada de la muestra comercial de SILMA) y una masculina (`male.bin`, derivada de una locución generada con Supertonic 3 en el preset M2). La licencia es mixta (`other`, con el identificador `mixed-see-readme`): el código y los pesos convertidos provienen de SILMA TTS v1 bajo Apache 2.0, pero las voces arrastran restricciones adicionales de sus respectivos orígenes, incluida la OpenRAIL-M para la voz masculina.

Es relevante para desarrolladores que quieran inferencia TTS local y sin conexión en el ecosistema Apple, sin depender de APIs en la nube. El repositorio no publica datos de benchmarks, latencia, throughput ni tamaño de parámetros, y no ha registrado descargas ni likes desde su creación el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) de SILMA TTS v1 convertida a Core ML; no se detalla la arquitectura interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | pesos almacenados en 16-bit (Core ML) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | mixta (`other`, `mixed-see-readme`): Apache 2.0 para los modelos convertidos y el codigo; restricciones SILMA para `female.bin`; OpenRAIL-M para `male.bin` |
| Formato de pesos | Core ML (16-bit), con ficheros auxiliares `female.bin`, `male.bin` y `letters.txt` |
| Tamano del repositorio | 0,4 GB |
| Compatibilidad | iOS 15 y posteriores |

## Arquitectura y entrenamiento

El repositorio no es un modelo entrenado desde cero, sino una conversión. El autor toma los componentes `text`, `step` y `sound` de SILMA TTS v1 junto con `letters.txt`, los convierte a Core ML y los almacena en precisión de 16 bits. No se documenta el número de parámetros, el tipo exacto de red (autoregresiva, difusión, flow matching u otra), los datos de entrenamiento ni el uso de RLHF o DPO.

Las dos voces de referencia son derivaciones: `female.bin` se construye a partir de características extraídas de la muestra `silma-ref-voice-commercial.wav` de SILMA, y `male.bin` a partir de características de una frase pronunciada por Supertonic 3 en el preset M2. La model card advierte explícitamente de que la voz generada es sintética y de que no debe usarse para engañar, suplantar ni acosar.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe con dos timbres: una voz femenina y una voz masculina.
- Ejecución local en dispositivos Apple mediante Core ML, sin necesidad de red en tiempo de inferencia.
- Conversión de texto en árabe a audio con los modelos `text`, `step` y `sound` incluidos en el paquete.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- Soporte multilingüe: solo árabe (`ar`). No hay capacidades de clonación de voz documentadas distintas del uso de los dos ficheros de referencia provistos.

## Casos de uso

- Lectura de contenido en árabe en aplicaciones iOS: integrar los modelos Core ML en una app para convertir artículos, notas o noticias a voz sin salida a Internet, aprovechando la conversión nativa para iOS 15 y posteriores.
- Accesibilidad y lectores de pantalla: usar la voz femenina o masculina para leer interfaces y textos largos a usuarios con discapacidad visual, con inferencia local que preserva la privacidad del contenido.
- Aprendizaje de idiomas: reproducir frases en árabe con pronunciación sintética en apps educativas, permitiendo al estudiante escuchar vocabulario y oraciones con dos timbres distintos.
- Navegación y avisos por voz en vehículo o movilidad: generar indicaciones breves en árabe sin conexión, donde la latencia de red sería un problema.
- Asistentes de voz embebidos en apps de iOS: servir respuestas habladas en árabe dentro de un asistente local que ya gestione el reconocimiento y la lógica de diálogo por otros medios.
- Procesamiento por lotes de locuciones: pre-generar audios en árabe para catálogos, podcasts internos o material formativo, con la condición de declarar que el audio es generado por IA según exige la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia pensada para dispositivos Apple con Core ML (iPhone, iPad, Mac con Apple Silicon); el requisito de sistema declarado es iOS 15 o posterior.
- VRAM o memoria estimada: no disponible. El repositorio ocupa 0,4 GB en 16 bits, lo que da una cota superior aproximada del peso en memoria, pero no se publica el desglose por modelo ni el pico de memoria en ejecución.
- GPU recomendadas: no disponibles. No se documenta compatibilidad con GPU NVIDIA ni con CUDA; el formato Core ML está orientado al hardware de Apple.
- Despliegue: Core ML (runtime nativo de Apple). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abufirdaus/arabic-voices-coreml` | no disponible | no aplica (TTS) | no disponible | mixta (`other`) | Core ML, iOS 15+ |
| SILMA TTS v1 (`silma-ai/silma-tts`) | no disponible | no aplica (TTS) | no disponible | Apache 2.0 (codigo MIT) | disponible; este repo es una conversion |
| Supertonic 3 (`Supertone/supertonic-3`) | no disponible | no aplica (TTS) | no disponible | OpenRAIL-M | disponible; fuente de la voz masculina |

No se dispone de datos de parámetros ni de benchmarks de estas alternativas en la información proporcionada, por lo que la comparación se limita a origen, licencia y formato.

## Limitaciones y advertencias

- Licencia mixta con restricciones: `female.bin` solo puede usarse como voz de referencia para SILMA TTS v1 y cualquier otro uso está prohibido según los términos de SILMA. La voz masculina hereda las restricciones de OpenRAIL-M.
- Obligación de declarar que el audio es generado por IA al compartirlo y prohibición explícita de usarlo para engañar, suplantar o acosar.
- Cobertura de idioma limitada al árabe; no hay soporte multilingüe declarado.
- Sin datos publicados de calidad, latencia, tamaño de parámetros ni benchmarks; el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción.
- Requiere ecosistema Apple (Core ML, iOS 15+); no es portable directamente a otros runtimes sin reconversión.
- Riesgo de alucinación o artefactos de pronunciación no cuantificado, dado que no se documentan evaluaciones del modelo convertido.
- La conversión a 16 bits puede introducir degradación respecto al original SILMA TTS v1; no se publica comparativa de fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abufirdaus/arabic-voices-coreml
- Modelo base SILMA TTS v1: https://huggingface.co/silma-ai/silma-tts
- Supertonic 3 (fuente de la voz masculina): https://huggingface.co/Supertone/supertonic-3
