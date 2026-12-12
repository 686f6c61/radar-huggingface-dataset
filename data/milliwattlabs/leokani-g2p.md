# milliwattlabs/leokani-g2p

## Resumen

Leokani G2P es un fonemizador de inglés americano desarrollado por Milliwatt Labs que convierte texto en los códigos fonéticos compatibles con Kokoro y misaki, sin depender de espeak-ng ni de sus ficheros de datos. Es un componente puramente de front-end de texto: no genera audio, sino la secuencia de fonemas que un modelo TTS (Kokoro o Leokani-tts) puede sintetizar. Su relevancia radica en que elimina la dependencia de espeak-ng en pipelines TTS ligeros, reduciendo el tamaño del despliegue a unos 10 MB y permitiendo inferencia en CPU en menos de un milisegundo por línea.

El modelo se distribuye en dos variantes: `micro` (2,22 M parámetros en el modelo letter-to-sound, 10,2 MB de ficheros) y `mini` (2,94 M parámetros, 10,8 MB), esta última con mejor cobertura de nombres propios y palabras raras. Se ejecuta exclusivamente con `numpy` y `onnxruntime`, lo que lo hace adecuado para entornos sin GPU, navegador o dispositivos embebidos.

La versión actual es la 1.3, publicada en noviembre de 2026, con mejoras marginales sobre la 1.2 en la lectura de nombres no vistos. Los pesos, el léxico y los goldens están bajo CC BY 4.0, mientras que el código de runtime es MIT, lo que permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX con modelo de contexto (1,34 M params) y encoder/decoder letter-to-sound (2,22 M params en micro, 2,94 M en mini) |
| Parámetros totales | 3,56 M (micro: 1,34 M contexto + 2,22 M LTS); 4,28 M (mini) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; se distribuyen pesos ONNX en precisión original |
| Idiomas soportados | Inglés americano únicamente |
| Licencia | CC BY 4.0 (pesos, léxico, goldens); MIT (código) |
| Formato de pesos | ONNX (context.onnx, oov-encoder.onnx, oov-decoder.onnx) más ficheros de léxico `.data` |

## Arquitectura y entrenamiento

Leokani G2P no es un transformer generativo al uso, sino un pipeline de dos etapas. La primera es un modelo de contexto (`context.onnx`, 1,34 M parámetros) que determina cómo se pronuncia cada palabra dentro de su cláusula, resolviendo ambigüedades como los heterónimos ("read", "lead", "wind", "lives") a partir de las palabras vecinas. La segunda es un par encoder/decoder (`oov-encoder.onnx` y `oov-decoder.onnx`, 2,22 M parámetros en micro) que aplica reglas letter-to-sound para palabras fuera del léxico, decodificando la pronunciación en el primer uso y cacheándola.

El sistema incluye un léxico precompilado en dos ficheros: `leokani-g2p.data` (0,48 MB) con formas débiles, palabras numéricas y las palabras más comunes, y `leokani-g2p-words.data` (5,9 MB) con el resto del vocabulario. Antes de la fonemización, un normalizador textual expande números, importes monetarios, fechas, horas, unidades, teléfonos, correos, direcciones web y versiones a palabras ("$4.99" se lee como "4 dollars and 99 cents"). No se han publicado detalles sobre el corpus de entrenamiento, el número de tokens ni si se empleó RLHF o DPO.

La innovación principal es la eliminación completa de espeak-ng: los códigos fonéticos producidos son compatibles con los de Kokoro y misaki, pero generados desde cero con modelos propios y un léxico propio, sin código ni datos de espeak-ng. Los goldens (`goldens.json`) permiten verificar que cualquier port reproduce exactamente las salidas esperadas.

## Capacidades

- Conversión de texto a fonemas en códigos compatibles con Kokoro y misaki (no IPA de espeak-ng).
- Normalización textual de números, monedas, fechas, horas, unidades, teléfonos, correos, URLs y versiones antes de la fonemización.
- Fonemización por cláusulas mediante `phonemize_chunks`, que devuelve una cadena por fragmento de cláusula.
- Resolución de heterónimos por contexto local (palabras vecinas dentro de la cláusula).
- Letter-to-sound para palabras fuera del léxico, con caché tras el primer uso.
- Selección de variante en tiempo de carga (`micro` o `mini`) mediante `leokani_g2p.load(variant="mini")`.
- Ejecución en CPU pura con `numpy` y `onnxruntime`, sin GPU ni dependencias pesadas.
- Uso como front-end de Kokoro (`generate_from_tokens`) y de Leokani-tts 7M (`--g2p leokani`).
- Interfaz de línea de comandos (`leokani-g2p "texto"`) y API Python (`leokani_g2p.phonemize`).

## Casos de uso

- Síntesis de voz en producción con Kokoro: el modelo sustituye al front-end de texto de Kokoro manteniendo los mismos códigos fonéticos, lo que permite generar audio con `generate_from_tokens` sin instalar espeak-ng en el contenedor de despliegue.
- TTS en navegador o en el edge: con 10 MB de ficheros y 0,42 ms por línea en un hilo de CPU, es viable ejecutarlo en WebAssembly o en dispositivos embebidos donde no cabe un fonemizador basado en espeak-ng.
- Pipelines de accesibilidad y lectura de pantalla: la normalización de importes, fechas, horas y unidades permite leer en voz alta contenidos financieros o de agenda sin preprocesado adicional.
- Asistentes de voz con nombres propios: la variante `mini` mejora la lectura de nombres no vistos (93,07 % frente a 91,51 % en micro sobre 577 frases con nombres desconocidos), útil en atención al cliente o agendas con nombres de personas.
- Generación de datasets fonéticos: `phonemize_chunks` facilita producir alineaciones texto-fonema por cláusula para entrenar o evaluar modelos TTS.
- Sustitución de espeak-ng en entornos con restricciones de licencia o tamaño: al no contener código ni datos de espeak-ng y ser MIT el runtime, simplifica la auditoría de dependencias en productos comerciales.
- Verificación de ports: los `goldens.json` permiten validar implementaciones alternativas (Rust, C++, WebAssembly) contra las salidas de referencia.
- Preprocesado en sistemas de diálogo por voz de baja latencia: sub-milisegundo por línea en un solo hilo de CPU elimina el cuello de botella del front-end en pipelines en tiempo real.

## Benchmarks y rendimiento

Los datos publicados son de exactitud de fonemización frente a referencias (espeak-ng vía misaki 0.9.4 para frases; referencias propias para letras y homógrafos), no benchmarks estándar de NLP.

| Test | 1.2 micro | 1.3 micro (por defecto) | 1.2 mini | 1.3 mini |
|---|---:|---:|---:|---:|
| Frases reservadas, cinco conjuntos (1.940), excluyendo texto leído distinto a propósito | 99,38 % | 99,43 % | 99,38 % | 99,43 % |
| Frases con nombres no vistos (577) | 91,33 % | 91,51 % | 93,07 % | 93,07 % |
| Más frases con nombres no vistos (600) | 85,0 % | 85,5 % | 87,5 % | 87,5 % |
| Palabras raras no vistas (2.871) | 80,4 % | 80,7 % | 81,6 % | 81,6 % |
| Tipos de palabra reservados (30.387) | 86,21 % | 86,21 % | 87,26 % | 87,30 % |
| Números, unidades, URLs, abreviaturas (165) | 78,2 % | 78,2 % | 78,2 % | 78,2 % |
| Letras deletreadas e iniciales (148) | 88,5 % | 88,5 % | 88,5 % | 88,5 % |
| Homógrafos con distinta pronunciación (213) | 87,3 % | 87,3 % | 87,3 % | 87,3 % |

Latencia medida en un hilo de CPU (núcleos Arm de NVIDIA GB10): 0,42 ms por línea cuando todas las palabras ya se han visto y 0,92 ms la primera vez (versión 1.2: 0,38 y 0,40 ms), porque las palabras resueltas por letter-to-sound se decodifican en el primer uso.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU.
- RAM: no especificada; el conjunto de ficheros ocupa 10,2 MB (micro) o 10,8 MB (mini), más el runtime de Python, numpy y onnxruntime.
- GPU recomendadas: no aplica; no se ha diseñado para GPU.
- GPU consumer: irrelevante; funciona en cualquier CPU x86 o Arm.
- Despliegue: paquete pip `leokani-g2p`, script directo `leokani_g2p.py` con `numpy` y `onnxruntime`, o descarga directa desde el repositorio de Hugging Face con `hf download`.
- Latencia: 0,42 ms por línea en caché caliente y 0,92 ms en frío, por hilo de CPU (medido en Arm GB10).
- Throughput: no se publica una cifra agregada; con una sola hebra se pueden procesar más de 1.000 líneas por segundo en régimen caliente.
- Compresión: los ficheros con Brotli quedan en 4,9 MB (micro) y 6,0 MB (mini).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Dependencias |
|---|---|---|---|---|---|
| Leokani G2P (micro/mini) | G2P ONNX específico para Kokoro | 3,56–4,28 M params; 10,2–10,8 MB | Inglés americano | CC BY 4.0 (pesos) / MIT (código) | numpy, onnxruntime |
| espeak-ng | Sintetizador y fonemizador basado en reglas | No aplica (C) | Multilingüe | GPLv3 | Ninguna relevante |
| misaki | Front-end G2P para Kokoro | No disponible | Inglés (y otros según configuración) | No disponible en la información | espeak-ng, entre otras |
| Kokoro-82M (front-end interno) | Modelo TTS con fonemizador integrado | 82 M params | Principalmente inglés | Apache 2.0 | espeak-ng, misaki |

No se dispone de datos de benchmarks comparativos directos entre Leokani G2P y espeak-ng o misaki en la información proporcionada; las cifras de exactitud del modelo se miden contra espeak-ng como referencia, no como comparación de rendimiento.

## Limitaciones y advertencias

- Solo inglés americano; no soporta otras variedades ni idiomas.
- La salida son fonemas estilo Kokoro/misaki, no IPA de espeak-ng; no es intercambiable con pipelines que esperen la salida nativa de espeak-ng.
- No genera audio: es únicamente el front-end de texto.
- Los nombres inusuales y las palabras raras fuera del léxico pueden leerse mal; la exactitud cae al 80,7 % en palabras raras no vistas (micro 1.3) y al 85,5 % en frases con nombres desconocidos.
- Los heterónimos se resuelven por palabras vecinas y la elección puede ser errónea.
- Cierto texto se lee deliberadamente distinto a espeak-ng: importes, unidades, correos y versiones se dicen como palabras, y el pronombre "I" siempre se marca con acento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de pronunciación incorrecta en dominios con vocabulario especializado (fármacos, topónimos, marcas).
- Licencia CC BY 4.0 en pesos y léxico: el uso comercial requiere atribución; el runtime es MIT.
- No se han publicado detalles sobre sesgos del léxico ni sobre la composición del corpus de entrenamiento.
- La caché de letter-to-sound implica que la primera aparición de una palabra tiene mayor latencia (0,92 ms frente a 0,42 ms).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milliwattlabs/leokani-g2p
- Repositorio de código: https://github.com/Milliwatt-Labs/leokani-g2p
- Leokani-tts 7M: https://huggingface.co/milliwattlabs/leokani-tts-7M
- Demo en el navegador: https://huggingface.co/spaces/milliwattlabs/leokani-tts-7M-demo
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio de Milliwatt Labs: https://milliwattlabs.com
