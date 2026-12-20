# Mezzofluent/mezzo-voice-packs

## Resumen

Mezzo voice packs es un repositorio de recursos de síntesis de voz (text-to-speech) publicado por Mezzofluent, pensado para alimentar la app de aprendizaje de idiomas Mezzo. No es un modelo entrenado desde cero, sino un empaquetado reproducible de Kokoro-82M v1.0 en formato ONNX, junto con los ficheros auxiliares necesarios para ejecutarlo en el teléfono mediante sherpa-onnx: voces, tokens y léxicos de pronunciación.

El paquete se apoya en tres piezas de código abierto: el modelo Kokoro-82M de hexgrad (Apache 2.0), la exportación multi-idioma `kokoro-multi-lang-v1_0` de k2-fsa/sherpa-onnx (Apache 2.0) y los léxicos de inglés derivados de misaki y del CMU Pronouncing Dictionary. Su relevancia radica en que resuelve un problema práctico de despliegue: ofrece un conjunto coherente y versionado de artefactos listos para inferencia local en dispositivo, con mejoras concretas en los léxicos de inglés (unas 32.000 palabras añadidas por Mezzo y unas 73.000 procedentes del CMU).

El repositorio ocupa 0,4 GB y declara soporte para inglés, español, francés, italiano y portugués. Las pronunciaciones de español, francés, italiano y portugués se calculan dentro de la propia app, por lo que el paquete solo incluye datos léxicos de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M v1.0 (modelo TTS neuronal) exportado a ONNX para sherpa-onnx; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 82 millones (Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el fichero incluido es `model.onnx` en precision completa) |
| Idiomas soportados | en, es, fr, it, pt |
| Licencia | Apache 2.0 (con licencia BSD-style adicional del CMU Pronouncing Dictionary en `LICENSE-cmudict`) |
| Formato de pesos | ONNX (`model.onnx`), mas `voices.bin`, `tokens.txt` y léxicos de texto |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: redistribuye Kokoro-82M v1.0 de hexgrad en su exportación ONNX para sherpa-onnx, denominada `kokoro-multi-lang-v1_0`. El detalle arquitectónico interno de Kokoro no se describe en la model card; lo que sí se documenta es el conjunto de artefactos que acompañan al modelo: `model.onnx` (pesos en precisión completa), `voices.bin` (las 54 voces de Kokoro), `tokens.txt` (el conjunto de sonidos que lee el modelo) y dos léxicos de pronunciación, `lexicon-us-en.txt` y `lexicon-gb-en.txt`.

La aportación propia de Mezzofluent está en los léxicos de inglés. Sobre la base de sherpa-onnx (construida con misaki, Apache 2.0), Mezzo añade unas 32.000 palabras que faltaban en la lista estadounidense, en su mayoría formas en -s, -ed e -ing derivadas de su palabra base americana, y el resto tomadas de la lista británica. Además, ambos léxicos incorporan unas 73.000 palabras procedentes del CMU Pronouncing Dictionary (sobre todo nombres propios como Burnham, Starmer o Netanyahu), convertidas de ARPAbet al conjunto de sonidos de Kokoro. No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, español, francés, italiano y portugués.
- 54 voces incluidas en `voices.bin` (Kokoro).
- Pronunciación de inglés americano y británico mediante léxicos dedicados, con cobertura ampliada de formas verbales y nombres propios.
- Pronunciación de español, francés, italiano y portugués calculada en la app, sin datos léxicos incluidos en el paquete.
- Ejecución local en dispositivo mediante sherpa-onnx (orientado a móvil).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Aprendizaje de idiomas en móvil: la app Mezzo puede generar locuciones en cinco idiomas con pronunciación controlada por léxico, lo que permite practicar vocabulario y frases con voces naturales sin depender de la nube.
- Lectura en voz alta de textos en inglés con acento americano o británico: los léxicos `lexicon-us-en.txt` y `lexicon-gb-en.txt` permiten seleccionar la variante y cubrir formas verbales y nombres propios que los léxicos originales no incluían.
- Pronunciación de nombres propios en contenidos informativos: las ~73.000 entradas añadidas desde el CMU Pronouncing Dictionary (Burnham, Starmer, Netanyahu) reducen los errores de pronunciación en noticias y textos con nombres.
- Integración en pipelines de accesibilidad: generación de audio para lectores de pantalla o narración de contenidos en aplicaciones móviles, aprovechando el despliegue ONNX con sherpa-onnx en el propio dispositivo.
- Prototipado de asistentes de voz multilingües: al cubrir cinco idiomas con un único paquete y 54 voces, sirve para validar experiencias conversacionales antes de invertir en modelos TTS mayores.
- Evaluación comparativa de TTS en dispositivo: el repositorio permite reproducir una configuración exacta (Kokoro-82M v1.0, voces y léxicos concretos) para medir latencia y calidad en móvil frente a otras alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el modelo tiene 82 millones de parámetros en precisión completa, lo que sitúa el peso de los parámetros en el orden de cientos de MB, coherente con un repositorio de 0,4 GB.
- GPU recomendadas: no disponible; el caso de uso declarado es ejecución en teléfono con sherpa-onnx, no en GPU de servidor.
- Cabe en GPU de consumo: no disponible como dato explícito; por tamaño de parámetros es plausible en GPUs de consumo, pero no se documenta.
- Opciones de despliegue: sherpa-onnx (runtime declarado, orientado a móvil y dispositivo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mezzo voice packs (Kokoro-82M v1.0 ONNX) | 82 M | no disponible | en, es, fr, it, pt | Apache 2.0 (+ CMU BSD-style) | Hugging Face, 0,4 GB |
| Kokoro-82M (hexgrad) | 82 M | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Exportación `kokoro-multi-lang-v1_0` (k2-fsa/sherpa-onnx) | 82 M | no disponible | multi-idioma (no detallado) | Apache 2.0 | GitHub Releases de sherpa-onnx |

La diferencia principal de Mezzo voice packs frente a sus fuentes es el empaquetado y la ampliación de los léxicos de inglés; el modelo subyacente es el mismo Kokoro-82M v1.0.

## Limitaciones y advertencias

- El repositorio no incluye datos léxicos para español, francés, italiano ni portugués: esas pronunciaciones dependen de la lógica implementada en la app Mezzo, por lo que su calidad fuera de esa app no está garantizada.
- El fichero `model.onnx` se distribuye en precisión completa; no se documentan variantes cuantizadas en el repositorio.
- No hay benchmarks publicados que respalden la calidad de las voces ni de las pronunciaciones ampliadas.
- La licencia Apache 2.0 permite uso comercial, pero los léxicos incorporan material del CMU Pronouncing Dictionary bajo licencia BSD-style, cuyos términos deben respetarse (fichero `LICENSE-cmudict`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria documentada.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto; al ser un modelo TTS, el riesgo principal es de pronunciación incorrecta en palabras fuera de los léxicos.
- La fecha de creación del repositorio (2026-12-16) y la ausencia de métricas de uso aconsejan tratar el paquete como reciente y poco contrastado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mezzofluent/mezzo-voice-packs
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Exportación sherpa-onnx `kokoro-multi-lang-v1_0`: https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
