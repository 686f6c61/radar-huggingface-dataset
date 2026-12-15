# dacert/yunque-g2p

## Resumen

yunque-g2p es un modelo de conversión grafema-fonema (G2P, *grapheme-to-phoneme*) desarrollado por el usuario dacert para español (`es-ES`, `es-419`) e inglés (`en-US`). Su función es transformar texto escrito en representaciones fonéticas utilizables por un sintetizador de voz, y ofrece dos formatos de salida: IPA canónico con división silábica y marcas de acento primario y secundario, y la notación fonética específica de Kokoro-82M, lista para alimentar directamente ese modelo de texto a voz.

Técnicamente es un transformer encoder-decoder a nivel de carácter de aproximadamente 17 millones de parámetros, exportado a ONNX (`encoder.onnx` y `decoder.onnx`) para ejecutarse en CPU con ONNX Runtime. Opera palabra por palabra, de modo que la librería `yunque-g2p` del mismo autor aporta el ensamblado de frases. El repositorio ocupa unos 0,1 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que cubre un hueco práctico: los sintetizadores neuronales como Kokoro necesitan una transcripción fonética precisa y consistente, y este modelo la genera con una tasa de error muy baja en español (0,1 % de WER) y aceptable en inglés (25,4 % de WER), con un coste de cómputo mínimo al correr en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de carácter |
| Parametros totales | ~17 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa palabra por palabra) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar) |
| Idiomas soportados | Español (`es-ES`, `es-419`) e inglés (`en-US`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`), con `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder a nivel de carácter con cerca de 17 millones de parámetros. Se exporta en dos grafos ONNX: el encoder procesa la secuencia de caracteres de entrada y el decoder genera la secuencia de fonemas paso a paso con caché. La inferencia está pensada para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU.

Los datos de entrenamiento difieren según el idioma. Para inglés se empleó el CMU Pronouncing Dictionary (licencia BSD-2-Clause), convertido tanto a IPA canónico como a la notación de Kokoro. Para español se partió de unas 105.000 palabras frecuentes, tomando la lista de palabras del Santiago Spanish Lexicon (Apache-2.0) y las frecuencias de Common Voice (CC0), con pronunciaciones generadas mediante reglas propias para ambos dialectos (`es-ES` y `es-419`). El dataset no está publicado por el momento. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Conversión grafema-fonema para español peninsular (`es-ES`), español de Latinoamérica (`es-419`) e inglés estadounidense (`en-US`).
- Salida en IPA canónico con división silábica y marcas de acento primario y secundario.
- Salida en la notación fonética de Kokoro-82M, lista para el sintetizador.
- Procesamiento palabra por palabra, con ensamblado de frases delegado a la librería `yunque-g2p`.
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Integración con el pipeline de texto a voz de Kokoro-82M.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Síntesis de voz con Kokoro-82M: el modelo genera la notación fonética exacta que espera el sintetizador, de modo que se puede encadenar `yunque-g2p` con Kokoro para producir audio en español o inglés sin escribir reglas G2P propias.
- Aplicaciones de lectura en voz alta en español: con un 0,1 % de WER en `es-ES` y `es-419`, es adecuado para asistentes de accesibilidad o lectores de documentos que conviertan texto normalizado en fonemas antes de sintetizar.
- Sistemas de texto a voz para inglés en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y ocupar 0,1 GB, encaja en dispositivos sin GPU donde no es viable un G2P neuronal grande.
- Normalización fonética en pipelines de datos: se puede usar para anotar corpus de texto con transcripciones IPA y construir datasets de entrenamiento para otros modelos de voz o de reconocimiento.
- Prototipado de dialectos: al soportar `es-ES` y `es-419` de forma explícita, permite comparar pronunciaciones entre variantes del español en un mismo pipeline.
- Integración en herramientas de transcripción y alineación: la salida IPA con sílabas y acentos sirve para alinear texto y audio o para generar etiquetas fonéticas en estudios lingüísticos.
- Evaluación de sintetizadores: permite sustituir el G2P por defecto de un TTS y medir el impacto en calidad percibida, como en la prueba ciega de 52 frases realizada con Kokoro.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre particiones de test con palabras no vistas durante el entrenamiento:

| Metrica | Español (`es-ES`, `es-419`) | Ingles (`en-US`) |
|---|---|---|
| WER, salida `kokoro` / `ipa` | 0,1 % / 0,1 % | 25,4 % / 25,7 % |
| WER solo en sonidos y acento primario | 0,1 % | 23,1 % / 23,2 % |
| Tasa de error de fonemas ignorando acento | < 0,1 % | 5,0 % / 5,3 % |

En una prueba ciega de escucha de 52 frases sintetizadas con Kokoro, ninguna sonó peor con yunque que con el G2P por defecto de Kokoro.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles ni necesarias; no se documenta uso de GPU.
- Cabe en cualquier equipo con CPU moderna; el repositorio ocupa 0,1 GB.
- Opciones de despliegue: ONNX Runtime en CPU, a través de la librería `yunque-g2p` (`pip install git+https://github.com/dacert/yunque-g2p`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos G2P en la información disponible. El único punto de comparación documentado es el G2P por defecto de Kokoro-82M, frente al cual yunque no obtuvo peores resultados en la prueba ciega de 52 frases.

## Limitaciones y advertencias

- En inglés, los nombres propios y las palabras extranjeras concentran la mayor parte de los errores, lo que explica el 25,4 % de WER frente al 0,1 % en español.
- Las dos salidas (`kokoro` e `ipa`) se generan por separado: en un 6 % de las palabras en inglés la salida `kokoro` no coincide exactamente con la `ipa`.
- El modelo no ve el contexto de la frase; la librería resuelve algunos casos (heterónimos, palabras funcionales) mediante reglas.
- Solo cubre español y inglés estadounidense; no hay soporte para otras lenguas.
- El texto de entrada debe estar normalizado (números, abreviaturas y símbolos escritos en palabras); el modelo no realiza esa normalización.
- El dataset de entrenamiento no está publicado, lo que dificulta auditar sesgos o reproducir el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones de datos recogidas en `NOTICE`, incluida la cláusula BSD del CMU Pronouncing Dictionary.

## Enlaces

- Hugging Face: https://huggingface.co/dacert/yunque-g2p
- Repositorio del paquete: https://github.com/dacert/yunque-g2p
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
