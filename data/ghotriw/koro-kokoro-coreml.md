# ghotriw/koro-kokoro-coreml

## Resumen

koro-kokoro-coreml es un paquete de modelos Core ML para síntesis de voz en inglés derivado de Kokoro-82M, publicado por el usuario ghotriw para la aplicación Koro. No es un modelo entrenado desde cero, sino una conversión y reempaquetado en formato Core ML orientado a la inferencia en dispositivo (Apple), con pesos compartidos y paquetes multifunción que reducen el almacenamiento redundante.

El modelo hereda la arquitectura y capacidades de Kokoro-82M y añade voces inglesas en bruto (28 voces, float32, 510×256), un vocabulario de fonemas y pesos lineales hn-NSF. Su relevancia radica en ofrecer una alternativa lista para integración nativa en aplicaciones Apple con verificación de integridad por sha256 y licencia Apache-2.0 permisiva.

El repositorio ocupa 0,4 GB y está orientado exclusivamente al pipeline text-to-speech en inglés, con un modelo base de 82 millones de parámetros.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para síntesis de voz (TTS) basada en Kokoro-82M, convertida a Core ML; incluye decodificador con generadores plegados y generador híbrido, además de hn-NSF |
| Parámetros totales | 82 millones (modelo base Kokoro-82M) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; el paquete t256 exporta duración con 256 tokens |
| Tipos de cuantización | No disponible; el repo indica base_model:quantized:hexgrad/Kokoro-82M, sin detallar el esquema |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage), voces en float32 little-endian, JSON para vocabulario y pesos hn-NSF |

## Arquitectura y entrenamiento

El paquete no documenta un entrenamiento propio: es una conversión de hexgrad/Kokoro-82M (Apache-2.0) realizada a partir del trabajo de mattmireles/kokoro-coreml en la revisión 034f7741bf938fd6b4b9c75c22bc72cd795f908a. La conversión a Core ML reempaqueta el decodificador en variantes bucketed (decoder-pre), generadores con seno nativo y generadores plegados polinómicos, y generador híbrido, fusionados en paquetes multifunción que almacenan los pesos compartidos una sola vez por paquete. Las variantes plegadas cubren duraciones de 3, 7, 10, 15 y 30 segundos.

Además, el par de duración t256 (archivos `coreml/kokoro_duration_*_t256.mlpackage`) se exporta desde hexgrad/Kokoro-82M mediante el script `export_duration_ane.py --tokens 256` del repositorio mattmireles/kokoro-coreml en el commit 6b3bbac. No se dispone de datos sobre el corpus de entrenamiento original, el número de tokens ni sobre etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz en inglés a partir de texto o fonemas, con vocabulario de fonemas incluido en `kokoro-vocab.json`.
- 28 voces inglesas predefinidas en formato float32 little-endian 510×256.
- Inferencia en dispositivo mediante Core ML, con paquetes multifunción para distintas duraciones de audio.
- Verificación de integridad por sha256 en la aplicación Koro, que fija un commit concreto del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS y macOS: integrar los paquetes Core ML para locución de texto en inglés sin depender de servicios en la nube, aprovechando la ejecución nativa en Apple.
- Accesibilidad: convertir contenido textual de apps en audio para usuarios con discapacidad visual, utilizando las 28 voces disponibles para seleccionar timbre.
- Asistentes de voz locales: generar respuestas habladas en inglés en asistentes embebidos que priorizan privacidad y baja latencia al ejecutarse en el dispositivo.
- Audiolibros y resúmenes hablados: sintetizar párrafos o resúmenes en inglés con las variantes plegadas de 3 a 30 segundos según la longitud del fragmento.
- Integración en el reproductor Koro: uso previsto por el autor, con descarga de modelos y comprobación de hash para garantizar la integridad de los archivos.
- Pruebas de investigación sobre TTS en dispositivo: evaluar el comportamiento de Kokoro-82M convertido a Core ML en Apple Silicon para experimentos de síntesis local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple compatible con Core ML; el repositorio no detalla requisitos mínimos de memoria ni chip.
- Tamaño del repositorio: 0,4 GB, lo que da una cota superior del espacio de almacenamiento necesario para el conjunto completo de paquetes y voces.
- Al ser un paquete Core ML de 82 millones de parámetros, es plausible su ejecución en Apple Silicon, pero no hay cifras verificables de VRAM o latencia en la información proporcionada.
- Opciones de despliegue: inferencia mediante Core ML en frameworks Apple; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| koro-kokoro-coreml | 82 M (base) | No disponible | Inglés | Apache-2.0 | Core ML | Conversión con 28 voces y paquetes multifunción |
| hexgrad/Kokoro-82M | 82 M | No disponible | Inglés y otros (no detallado aquí) | Apache-2.0 | No disponible | Modelo original del que deriva |
| mattmireles/kokoro-coreml | 82 M (base) | No disponible | Inglés | Apache-2.0 | Core ML | Conversión fuente en la que se basa este repositorio |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre inglés; no se documenta soporte multilingüe en este repositorio.
- Al ser una conversión y no un modelo nuevo, sus sesgos y riesgos de alucinación en TTS dependen de Kokoro-82M y no se detallan aquí.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribución de hexgrad/Kokoro-82M y de mattmireles/kokoro-coreml.
- La aplicación Koro fija un commit y verifica sha256; cambios en el repositorio pueden requerir actualización de la aplicación.
- No se publican métricas de calidad, latencia ni huella de memoria; cualquier plan de producción debe medirlas en el hardware objetivo.
- El repositorio registra 0 likes y 301 descargas en el momento de la consulta, lo que refleja una adopción limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ghotriw/koro-kokoro-coreml
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Conversión Core ML original: https://huggingface.co/mattmireles/kokoro-coreml
- Repositorio de la aplicación Koro: https://github.com/ghotriw/koro
- Repositorio de conversión: https://github.com/mattmireles/kokoro-coreml
