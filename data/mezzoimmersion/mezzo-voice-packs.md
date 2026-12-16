# MezzoImmersion/mezzo-voice-packs

## Resumen

Mezzo voice packs es un repositorio de recursos de síntesis de voz (text-to-speech) publicado por MezzoImmersion para su aplicación de aprendizaje de idiomas. No se trata de un modelo entrenado desde cero, sino de un empaquetado de artefactos derivados de Kokoro-82M v1.0 en formato ONNX, preparados para su ejecución en dispositivos móviles mediante sherpa-onnx. El repositorio incluye el modelo exportado (`model.onnx`), el banco de 54 voces de Kokoro (`voices.bin`), el fichero de tokens y dos léxicos de pronunciación para inglés estadounidense y británico.

El interés práctico reside en que permite desplegar TTS neuronal de calidad en el propio teléfono, sin depender de servicios en la nube, y en que el léxico estadounidense se ha ampliado con aproximadamente 32.000 palabras ausentes en la versión original de sherpa-onnx (formas en -s, -ed e -ing derivadas de la palabra base americana, y el resto tomadas de la lista británica). El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M v1.0 exportado a ONNX para sherpa-onnx (arquitectura del modelo base no detallada en la información disponible) |
| Parametros totales | 82 millones (Kokoro-82M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | No disponible (el fichero `model.onnx` se distribuye en precisión completa) |
| Idiomas soportados | Inglés (en), español (es), francés (fr), italiano (it), portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), más `voices.bin`, `tokens.txt` y léxicos de texto plano |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: redistribuye Kokoro-82M v1.0 de hexgrad, exportado a ONNX por el proyecto k2-fsa para sherpa-onnx (variante `kokoro-multi-lang-v1_0`). La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento, el número de tokens utilizados, la composición del dataset o si hubo ajuste con RLHF o DPO; esa información corresponde al modelo original de hexgrad y no se reproduce aquí.

Los artefactos incluidos son: `model.onnx` (Kokoro-82M v1.0 en precisión completa, tal como se exporta para sherpa-onnx), `voices.bin` (las 54 voces de Kokoro), `tokens.txt` (los sonidos que el modelo lee), `lexicon-us-en.txt` (pronunciaciones de inglés americano, ampliado por Mezzo) y `lexicon-gb-en.txt` (pronunciaciones de inglés británico). Para español, francés, italiano y portugués, los sonidos se resuelven dentro de la aplicación, por lo que no se incluyen datos de pronunciación para esos idiomas en el repositorio. La modificación de Mezzo sobre `lexicon-us-en.txt` añade unas 32.000 palabras que faltaban en la versión original de sherpa-onnx, construidas a partir de la palabra base americana para las formas en -s, -ed e -ing, y tomadas de la lista británica para el resto.

## Capacidades

- Síntesis de voz (text-to-speech) neuronal en dispositivo, con 54 voces de Kokoro.
- Soporte multilingüe de cinco idiomas: inglés, español, francés, italiano y portugués.
- Pronunciación específica de inglés americano y británico mediante léxicos dedicados.
- Ejecución en teléfono mediante sherpa-onnx, sin necesidad de servidor externo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es exclusivamente un modelo TTS.

## Casos de uso

- Aprendizaje de idiomas en aplicación móvil: el modelo se integra en la app Mezzo para leer frases y ejercicios con voces naturales en los cinco idiomas soportados, funcionando íntegramente en el dispositivo.
- Pronunciación de vocabulario en inglés: el léxico estadounidense ampliado con 32.000 palabras adicionales cubre formas verbales y plurales frecuentes, útil para ejercicios de repetición y dictado.
- Diferenciación de acento inglés americano frente a británico: los dos léxicos permiten ofrecer al estudiante la variante de pronunciación que desee practicar.
- Modo sin conexión: al ejecutarse con sherpa-onnx en el teléfono, el TTS funciona sin red, útil en viajes o contextos con conectividad limitada.
- Lectura de textos de práctica generados por la app: frases y párrafos cortos en español, francés, italiano o portugués sintetizados localmente, con los sonidos resueltos por la propia aplicación.
- Prototipado de asistentes de voz multilingües: el paquete ONNX y los léxicos sirven como base para integrar TTS en aplicaciones de escritorio o móviles con sherpa-onnx como runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 82 millones de parámetros y se distribuye en precisión completa, pero no se detallan requisitos de memoria.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; el objetivo declarado del paquete es la ejecución en teléfono mediante sherpa-onnx.
- Opciones de despliegue: sherpa-onnx (runtime previsto por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mezzo voice packs (este repo) | 82 M (Kokoro-82M) | en, es, fr, it, pt | ONNX + léxicos | Apache 2.0 | Hugging Face, repo de 0,4 GB |
| Kokoro-82M (hexgrad) | 82 M | No detallado en la información disponible | Pesos del modelo base | Apache 2.0 | Hugging Face |
| Exportación sherpa-onnx `kokoro-multi-lang-v1_0` (k2-fsa) | 82 M | No detallado en la información disponible | ONNX | Apache 2.0 | GitHub releases de sherpa-onnx |

Los tres comparten el mismo modelo base; Mezzo voice packs se diferencia por empaquetar los artefactos para su app y por ampliar el léxico de inglés americano. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Es un paquete de artefactos derivados, no un modelo propio: su calidad y comportamiento dependen de Kokoro-82M v1.0 y de la exportación de k2-fsa.
- Los datos de pronunciación para español, francés, italiano y portugués no se incluyen; los resuelve la aplicación, por lo que fuera de ella esos idiomas pueden requerir trabajo adicional.
- No se documentan sesgos del modelo base ni tasas de alucinación o errores de pronunciación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las atribuciones de Kokoro-82M, sherpa-onnx y misaki que figuran en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican requisitos de memoria ni latencia, lo que obliga a medirlos en el dispositivo objetivo antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MezzoImmersion/mezzo-voice-packs
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Releases de modelos TTS de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
